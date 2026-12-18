#!/usr/bin/env bash
# Failing controls for referee/run-proofs.sh and the scoreboard (docs/ENGINE.md section 8.2).
# Each control must be refused. Nothing here writes to referee/results: every run uses its own
# temporary RESULTS_DIR. Throwaway commits are made on a local branch in a separate worktree and
# deleted afterwards. They are never pushed.
#
#   tools/referee-controls.sh            all controls (each broken build takes a few minutes)
#   tools/referee-controls.sh fast       only the controls that need no build
set -u

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
active="$(awk '$1 == "rattle" {print $3}' "$root/PINS")"
mode="${1:-all}"
passed=0
failed=0
scratch="$(mktemp -d "${TMPDIR:-/tmp}/rattle-svm-controls.XXXXXX")"
trap 'rm -rf "$scratch"' EXIT

ok()  { echo "REFUSED (good)  $1"; passed=$((passed + 1)); }
bad() { echo "ACCEPTED (BAD)  $1"; failed=$((failed + 1)); }

# A results directory holding an older success, to check that a failed run never leaves it visible.
seed() {
  mkdir -p "$1"
  printf 'rattle=%s\nchecked=yes\nclean=yes\nsource=older\n' "$active" > "$1/proofs.result"
}

# 1. Empty results: the scoreboard says "not run" and does not count a proof result.
mkdir -p "$scratch/empty"
if RESULTS_DIR="$scratch/empty" "$root/referee/score.sh" 2>&1 | cat | grep -q 'proofs *not run'; then
  ok "empty results read as not run"
else bad "empty results"; fi

# 2. Stale result: a proofs.result from another Rattle commit counts as nothing.
mkdir -p "$scratch/stale"
printf 'rattle=0000000000000000000000000000000000000000\nchecked=yes\nclean=yes\n' > "$scratch/stale/proofs.result"
if RESULTS_DIR="$scratch/stale" "$root/referee/score.sh" 2>&1 | cat | grep -q 'stale'; then
  ok "stale result reads as stale"
else bad "stale result"; fi

# 3. Checked but not from clean does not count.
mkdir -p "$scratch/unclean"
printf 'rattle=%s\nchecked=yes\nclean=no\n' "$active" > "$scratch/unclean/proofs.result"
if RESULTS_DIR="$scratch/unclean" "$root/referee/score.sh" 2>&1 | cat | grep -q 'NOT from clean'; then
  ok "unclean check does not count"
else bad "unclean check"; fi

# 4. An unknown revision is a usage error and publishes nothing.
seed "$scratch/unknown"
RESULTS_DIR="$scratch/unknown" "$root/referee/run-proofs.sh" no-such-revision >/dev/null 2>&1
status=$?
if [ "$status" -eq 2 ] && grep -q 'source=older' "$scratch/unknown/proofs.result"; then
  ok "unknown revision refused (exit 2), nothing published"
else bad "unknown revision (exit $status)"; fi

if [ "$mode" = fast ]; then
  echo "$passed refused, $failed accepted (fast controls only)"
  [ "$failed" -eq 0 ]; exit $?
fi

# broken NAME FILE OLD NEW: commit one wrong change on a throwaway branch and run the referee on it.
# The run must fail, and the older success must not remain visible as results/proofs.result.
broken() {
  local name="$1" file="$2" old="$3" new="$4" want="$5"
  local branch="referee-control-$$-$RANDOM" wt="$scratch/wt-$RANDOM" res="$scratch/res-$RANDOM"
  git -C "$root" worktree add -q -b "$branch" "$wt" HEAD || { bad "$name (setup)"; return; }
  if ! OLD="$old" NEW="$new" python3 -I -c '
import os, sys
p = sys.argv[1]; s = open(p).read(); o = os.environ["OLD"]
if s.count(o) != 1: sys.exit(1)
open(p, "w").write(s.replace(o, os.environ["NEW"]))' "$wt/$file"; then
    bad "$name (anchor not found once)"
  else
    git -C "$wt" -c user.name=referee-control -c user.email=control@invalid commit -q -am "control: $name (local only)"
    local sha; sha="$(git -C "$wt" rev-parse HEAD)"
    seed "$res"
    RESULTS_DIR="$res" "$root/referee/run-proofs.sh" "$sha" >"$scratch/$branch.log" 2>&1
    local status=$?
    local reason; reason="$(sed -n 's/^reason=//p' "$res"/runs/*/record.txt 2>/dev/null | head -n1)"
    if [ "$status" -eq 1 ] && [ ! -f "$res/proofs.result" ] && [[ "$reason" == "$want"* ]]; then
      ok "$name (exit 1, reason: $reason; older success moved aside, nothing published)"
    else
      bad "$name (exit $status; reason: ${reason:-none}; proofs.result present: $([ -f "$res/proofs.result" ] && echo yes || echo no))"
    fi
  fi
  git -C "$root" worktree remove --force "$wt" >/dev/null 2>&1
  git -C "$root" branch -q -D "$branch" >/dev/null 2>&1
}

# 5. A wrong model instruction breaks the binding proofs (step-ok).
broken "binding: addi adds the immediate twice" native/binding/src/Model.antt \
  'exec (addi d i) M = mcont (setpc (setreg M d ((at M.regs d + sx32 i) % 2 ^ 64)) (M.pc + 1))' \
  'exec (addi d i) M = mcont (setpc (setreg M d ((at M.regs d + sx32 i + sx32 i) % 2 ^ 64)) (M.pc + 1))' \
  'binding check exit'

# 6. A wrong Rattle body breaks the crate's proofs (unhex), with the binding intact.
broken "crate: unhex keeps the high digit twice" native/svm/src/lib.rt \
  '        out.push(x * 16 + y);' '        out.push(x * 16 + x);' 'bazel build exit'

echo "$passed refused, $failed accepted"
[ "$failed" -eq 0 ]
