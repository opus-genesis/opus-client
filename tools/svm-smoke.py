#!/usr/bin/env python3
"""Smoke runs of the svm_run executable (native/svm, //cli:svm_run) on small hand-made programs.

Each case states its expected exit status and observation, worked out by hand from the spec's
step order (cu test, overrun test, charge, execute). This is a smoke test only: it is not a referee
result and not a comparison with the original Lean or Firedancer (that is P0-07).

Usage: python3 -B tools/svm-smoke.py [path/to/svm_run]
"""
import struct
import subprocess
import sys

ROOT = __import__('os').path.dirname(__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
BIN = sys.argv[1] if len(sys.argv) > 1 else ROOT + '/native/svm/bazel-bin/cli/svm_run'
RO, ST, HP, INP = 0x100000000, 0x200000000, 0x300000000, 0x400000000


def le(v):
    return struct.pack('<Q', v % 2**64)


def ins(op, dst=0, src=0, off=0, imm=0):
    return bytes([op, dst | (src << 4)]) + struct.pack('<h', off) + struct.pack('<i', imm)


def header(cu, pc=0, regs=None, flags=(0, 1, 1, 1)):
    regs = regs or [0] * 11
    return le(cu) + le(pc) + b''.join(le(r) for r in regs) + le(RO) + le(ST) + le(HP) + le(INP) + bytes(flags)


def run(text, hdr, ro=b'', st=b'', hp=b'', inp=b''):
    p = subprocess.run([BIN, text.hex(), hdr.hex(), ro.hex(), st.hex(), hp.hex(), inp.hex()],
                       capture_output=True, timeout=30)
    return p.returncode, p.stdout


def obs(code, cu, pc, regs, st=b'', hp=b'', inp=b''):
    return (bytes([code]) + le(cu) + le(pc) + b''.join(le(r) for r in regs) + st + hp + inp).hex()


def regs_with(**kw):
    r = [0] * 11
    for k, v in kw.items():
        r[int(k[1:])] = v % 2**64
    return r


EXIT = ins(0x95)
cases = []
# mov64 r0, 42; exit: two charges, halts ok at pc 1.
cases.append(('mov-exit', ins(0xb7, 0, imm=42) + EXIT, header(100), {},
              0, obs(0, 98, 1, regs_with(r0=42))))
# add64/sub64 with a negative immediate (sign extension), then exit.
cases.append(('add-sub', ins(0xb7, 1, imm=5) + ins(0x07, 1, imm=-7) + ins(0x1f, 0, 1) + EXIT, header(10), {},
              0, obs(0, 6, 3, regs_with(r0=2, r1=-2))))
# ja -1 loops until cu runs out: out of compute on the unchanged state at cu 0.
cases.append(('loop-ooc', ins(0x05, off=-1), header(3), {},
              0, obs(1, 0, 0, regs_with())))
# signed cu <= 0 (bit 63 set): out of compute before anything.
cases.append(('neg-cu', EXIT, header(2**63), {},
              0, obs(1, 2**63, 0, regs_with())))
# falling off the end: execution overrun at pc 1.
cases.append(('overrun', ins(0xb7, 0, imm=1), header(5), {},
              0, obs(3, 4, 1, regs_with(r0=1))))
# stxdw then ldxdw through the stack.
# (r1 starts at the stack's address, given in the header.)
cases.append(('store-load', ins(0xb7, 2, imm=0x1234) + ins(0x7b, 1, 2, off=8)
              + ins(0x79, 0, 1, off=8) + EXIT, header(20, regs=regs_with(r1=ST)), {'st': bytes(16)},
              0, obs(0, 16, 3, regs_with(r0=0x1234, r1=ST, r2=0x1234), st=bytes(8) + le(0x1234))))
# a store to read-only data: access violation on the charged state.
cases.append(('ro-store', ins(0x7b, 1, 1) + EXIT, header(9, regs=regs_with(r1=RO)), {'ro': bytes(8)},
              0, obs(2, 8, 0, regs_with(r1=RO))))
# jeq taken / jne not taken.
cases.append(('jeq-jne', ins(0xb7, 1, imm=3) + ins(0x15, 1, off=1, imm=3) + ins(0xb7, 0, imm=9)
              + ins(0x55, 1, off=1, imm=3) + EXIT + EXIT, header(9), {},
              0, obs(0, 5, 4, regs_with(r1=3))))
# an opcode outside the subset (0x04, add32): refused, exit status 3, no output.
cases.append(('refused', ins(0x04, 0, imm=1) + EXIT, header(9), {}, 3, ''))
# a header of the wrong length: exit status 2.
cases.append(('bad-header', EXIT, header(9)[:-1], {}, 2, ''))
# wiring: distinguishable nonempty heap and input (sentinel bytes), one word stored only into input
# at offset 4, so the input's sentinels survive on both sides of the write. Run once more with the
# heap and input arguments swapped below: that must not meet the same expectation.
HEAP_S = bytes(range(0xa0, 0xb0))
INP_S = bytes(range(0xc0, 0xd0))
WORD = 0x1122334455667788
cases.append(('heap-input', ins(0x7b, 1, 2, off=4) + EXIT, header(10, regs=regs_with(r1=INP, r2=WORD)),
              {'hp': HEAP_S, 'inp': INP_S},
              0, obs(0, 8, 1, regs_with(r1=INP, r2=WORD), hp=HEAP_S, inp=INP_S[:4] + le(WORD) + INP_S[12:])))

# Expected stdout, exactly: the hex observation and one newline on success, nothing otherwise.
failed = 0
for name, text, hdr, regions, want_status, want_out in cases:
    status, out = run(text, hdr, **regions)
    want = (want_out + '\n').encode() if want_status == 0 else b''
    ok = status == want_status and out == want
    failed += not ok
    print(('ok    ' if ok else 'FAIL  ') + name + ('' if ok else f'  status {status} want {want_status}\n  got  {out!r}\n  want {want!r}'))

# Control: the heap-input case with the two region arguments swapped must miss its expectation.
name, text, hdr, regions, want_status, want_out = cases[-1]
status, out = run(text, hdr, hp=regions['inp'], inp=regions['hp'])
swapped_differs = (status, out) != (want_status, (want_out + '\n').encode())
print(('ok    ' if swapped_differs else 'FAIL  ') + 'heap-input with heap and input swapped differs from the expectation')
failed += not swapped_differs
print(f'{len(cases) + 1 - failed} of {len(cases) + 1} checks as expected (including the swap control)')
sys.exit(1 if failed else 0)
