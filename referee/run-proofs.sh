#!/usr/bin/env bash
# The referee's proof runner. Rebuilds one candidate from clean and writes results/proofs.result only
# when every proof target checked.
#
#   referee/run-proofs.sh [REV]      REV defaults to HEAD; it is resolved once to a full SHA
#
# What it does, in order (docs/ENGINE.md section 8.1):
#   1. Resolves REV to a full commit SHA and checks that vendor/rattle is at the active pin in PINS.
#   2. Moves any existing results/proofs.result aside first, so a failed or interrupted run never
#      leaves an older success visible.
#   3. Checks the SHA out into a fresh git worktree. The worktree reads nothing from the caller's
#      working tree except vendor/, which it links to.
#   4. Checks the binding library with `antt check --no-cache` (every declaration, with no cache).
#   5. Builds the library and the executable (//:svm //cli:svm_run) with Bazel. It uses a fresh
#      output base, no disk cache and no remote cache, so no earlier build output is reused.
#   6. Requires exit status 0 from every step. It requires the verdict's axioms to be exactly the
#      approved set (ledger T2-T4) and the executable to be byte-identical to its verdict copy.
#   7. Writes the run record to results/runs/<run>/. Only on full success does it publish
#      results/proofs.result in the format score.sh reads, atomically (temporary file, then mv).
#
# It never reads a worker's result files or build output. Exit status: 0 on success, 1 when the
# candidate fails, 2 on a usage or host error.
set -euo pipefail

root="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
results="${RESULTS_DIR:-$root/referee/results}"
rev="${1:-HEAD}"
approved_axioms=$'Prim.Axiom.ac\nPrim.Axiom.lem\nml.Base.Choice.eps'

active="$(awk '$1 == "rattle" {print $3}' "$root/PINS")"
[ -n "$active" ] || { echo "PINS has no rattle entry" >&2; exit 2; }
sha="$(git -C "$root" rev-parse --verify "$rev^{commit}" 2>/dev/null)" || { echo "unknown revision: $rev" >&2; exit 2; }
checkout="$(git -C "$root/vendor/rattle" rev-parse HEAD 2>/dev/null || true)"
if [ "$checkout" != "$active" ]; then
  echo "vendor/rattle is at ${checkout:-nothing}, not the active pin $active" >&2
  exit 2
fi
antt="$root/vendor/rattle/antt/target/release/antt"
[ -x "$antt" ] || { echo "no AnTT checker at vendor/rattle/antt/target/release/antt" >&2; exit 2; }

run="$(date -u +%Y%m%dT%H%M%SZ)-${sha:0:12}"
record="$results/runs/$run"
mkdir -p "$record"
work="$(mktemp -d "${REFEREE_WORK:-${TMPDIR:-/tmp}}/rattle-svm-referee.XXXXXX")"
tree="$work/tree"
outbase="$work/bazel"

# A failed or interrupted run must not leave an older success in place.
if [ -f "$results/proofs.result" ]; then
  mv "$results/proofs.result" "$record/previous-proofs.result"
fi

cleanup() {
  if [ -d "$tree/native/svm" ]; then
    (cd "$tree/native/svm" && bazel --output_base="$outbase" shutdown >/dev/null 2>&1) || true
  fi
  git -C "$root" worktree remove --force "$tree" >/dev/null 2>&1 || true
  chmod -R u+w "$work" 2>/dev/null || true
  rm -rf "$work"
}
trap cleanup EXIT

note() { printf '%s\n' "$1" >> "$record/record.txt"; }
note "run=$run"
note "source=$sha"
note "rattle=$active"
note "started=$(date -u +%Y-%m-%dT%H:%M:%SZ)"

fail() {
  note "result=failed"
  note "reason=$1"
  note "ended=$(date -u +%Y-%m-%dT%H:%M:%SZ)"
  echo "FAILED: $1 (record: referee/results/runs/$run)" >&2
  exit 1
}

git -C "$root" worktree add --detach "$tree" "$sha" >"$record/worktree.log" 2>&1 || fail "worktree"
ln -s "$root/vendor" "$tree/vendor"
start=$(date +%s)

set +e
(cd "$tree/native/binding" && "$antt" check --no-cache src) >"$record/binding.log" 2>&1
binding_status=$?
note "binding_status=$binding_status"
[ "$binding_status" -eq 0 ] || { set -e; fail "binding check exit $binding_status"; }

(cd "$tree/native/svm" && bazel --output_base="$outbase" build --disk_cache= --noremote_accept_cached \
    --noremote_upload_local_results //:svm //cli:svm_run) >"$record/build.log" 2>&1
build_status=$?
set -e
note "build_status=$build_status"
[ "$build_status" -eq 0 ] || fail "bazel build exit $build_status"

bin="$tree/native/svm/bazel-bin/cli"
[ -f "$bin/svm_run.verdict" ] && [ -f "$bin/svm_run.verdict.axioms" ] || fail "missing verdict outputs"
cmp -s "$bin/svm_run" "$bin/svm_run.verdict" || fail "executable differs from its verdict"
axioms="$(sed -n 's/^axiom \([^,]*\),.*/\1/p' "$bin/svm_run.verdict.axioms" | sort)"
[ "$axioms" = "$(sort <<<"$approved_axioms")" ] || fail "verdict axioms are not the approved set: $(tr '\n' ' ' <<<"$axioms")"
cp "$bin/svm_run.verdict.axioms" "$record/verdict.axioms"
digest="$(sha256sum "$bin/svm_run.verdict" | cut -d' ' -f1)"
theorem="$(sha256sum "$tree/native/svm/bazel-bin/svm.theorem" | cut -d' ' -f1)"
seconds=$(( $(date +%s) - start ))
note "executable_sha256=$digest"
note "library_theorem_sha256=$theorem"
note "seconds=$seconds"
note "result=passed"
note "ended=$(date -u +%Y-%m-%dT%H:%M:%SZ)"

tmp="$(mktemp "$results/.proofs.result.XXXXXX")"
{
  echo "rattle=$active"
  echo "checked=yes"
  echo "clean=yes"
  echo "source=$sha"
  echo "run=$run"
  echo "executable_sha256=$digest"
  echo "seconds=$seconds"
} > "$tmp"
mv "$tmp" "$results/proofs.result"
echo "passed: $sha (run $run, ${seconds}s, executable $digest)"
