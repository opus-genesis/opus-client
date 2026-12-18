#!/usr/bin/env bash
# Builds harness/fd-adapter/fd_replay against vendor/firedancer (built first with
#   (cd vendor/firedancer && MACHINE=linux_gcc_x86_64 make -j test_vm_instr)),
# reusing exactly the compile and link commands Firedancer's make prints for test_vm_instr, with
# fd_replay.c in place of test_vm_instr.c. Output: harness/fd-adapter/build/fd_replay (not committed).
set -euo pipefail
here="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
fd="$here/../../vendor/firedancer"
out="$here/build"
mkdir -p "$out"
cd "$fd"
obj=build/linux/gcc/x86_64/13.3.0
rm -f "$obj/obj/flamenco/vm/test_vm_instr.o" "$obj/unit-test/test_vm_instr"
log="$(MACHINE=linux_gcc_x86_64 make -j12 Q= test_vm_instr 2>&1)"
cc="$(grep -E '^gcc .* -c .*test_vm_instr\.c' <<<"$log")"
ld="$(grep -E 'unit-test/test_vm_instr( |$)' <<<"$log" | grep -E '^mkdir')"
[ -n "$cc" ] && [ -n "$ld" ] || { echo "could not find Firedancer's commands for test_vm_instr" >&2; exit 2; }
cc="${cc//src\/flamenco\/vm\/test_vm_instr.c/$here\/fd_replay.c}"
cc="${cc//$obj\/obj\/flamenco\/vm\/test_vm_instr.o/$out\/fd_replay.o}"
cc="$(sed -E 's/ -MD -MF [^ ]+//; s/ -MT [^ ]+//; s/ -MP//' <<<"$cc")"
ld="${ld//$obj\/obj\/flamenco\/vm\/test_vm_instr.o/$out\/fd_replay.o}"
ld="${ld%% && mv -f *}"
ld="${ld//-o $obj\/unit-test\/test_vm_instr.tmp/-o $out\/fd_replay}"
bash -c "$cc"
bash -c "$ld"
# Leave Firedancer's own test binary as it was.
MACHINE=linux_gcc_x86_64 make -j12 test_vm_instr >/dev/null
sha256sum "$out/fd_replay"
