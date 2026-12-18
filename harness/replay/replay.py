#!/usr/bin/env python3
"""Differential replay for P0-07: the Rattle executable (native/svm //cli:svm_run) against the original
Lean semantics (harness/lean-oracle: lean-svm-jit's verifyProgram v3 and runFuel at the pin).

Each population has its own name and is generated from a fixed seed by a fixed generator version, so
it is reproduced exactly from this file. Cases are identified by the SHA-256 of their canonical bytes.

    python3 -B harness/replay/replay.py run POPULATION [--svm PATH] [--lean PATH] [--out DIR]
    python3 -B harness/replay/replay.py control [--svm PATH] [--lean PATH]
    python3 -B harness/replay/replay.py list

Populations:
    spike-v3-generated-v1   development corpus, seed 1, 2000 cases
    spike-v3-holdout-v1     held-out corpus, seed 0x5eed_4001, 1000 cases; generated with the same
                            generator but never used while developing the interpreter or this script

Every case falls in exactly one class, by what the two sides do with the text:
    compared        both admit it and run it: outcome and every field compared
    svm-only        svm_run runs it, Lean's verifyProgram v3 rejects it (the spec gives no answer
                    for the program; the theorem's Encodes premise does not hold)
    lean-only       Lean admits it, svm_run refuses it (outside the Rattle subset)
    both-refuse     neither admits it
    error           a side crashed, timed out or printed something unparseable (never a match)

Fields compared for 'compared' cases: outcome, cu, pc, r0..r10, stack bytes, heap bytes, input bytes.
Rodata is not printed by either side (it cannot change). This is a development comparison, not a
referee result.
"""
import hashlib
import json
import os
import struct
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SVM = ROOT + '/native/svm/bazel-bin/cli/svm_run.verdict'
LEAN = ROOT + '/harness/lean-oracle/.lake/build/bin/lean-oracle'
GENERATOR = 'replay.py generator v1'
POPULATIONS = {
    'spike-v3-generated-v1': (1, 2000),
    'spike-v3-holdout-v1': (0x5eed4001, 1000),
}
RO, ST, HP, INP = 0x100000000, 0x200000000, 0x300000000, 0x400000000
STARTS = [RO, ST, HP, INP]
SVM_CODES = {0: 'ok', 1: 'out_of_compute', 2: 'access_violation', 3: 'execution_overrun'}
SUBSET = [0x07, 0x0f, 0x17, 0x1f, 0xb7, 0xbf, 0x05, 0x15, 0x1d, 0x55, 0x5d, 0x79, 0x7b, 0x95, 0x9d]
# Other v3 opcodes, so that refusals are exercised too (a small share of instructions).
OUTSIDE = [0x04, 0x0c, 0x14, 0x24, 0x27, 0x2f, 0x37, 0x47, 0x57, 0x67, 0x77, 0x87, 0xa7, 0xc7,
           0x25, 0x2d, 0x35, 0x45, 0x65, 0x85, 0x8d, 0x18, 0x00, 0xff]
IMMS = [0, 1, -1, 2, 7, 8, -8, 0x7fffffff, -0x80000000, 0x1234, -0x1234]
WORDS = [0, 1, 2**63, 2**64 - 1, 2**63 - 1, 0xdeadbeefcafef00d]


class Rng:
    """splitmix64: fixed output for a fixed seed, independent of the Python version."""

    def __init__(self, seed):
        self.s = seed % 2**64

    def u64(self):
        self.s = (self.s + 0x9e3779b97f4a7c15) % 2**64
        z = self.s
        z = ((z ^ (z >> 30)) * 0xbf58476d1ce4e5b9) % 2**64
        z = ((z ^ (z >> 27)) * 0x94d049bb133111eb) % 2**64
        return z ^ (z >> 31)

    def below(self, n):
        return self.u64() % n

    def pick(self, xs):
        return xs[self.below(len(xs))]

    def chance(self, num, den):
        return self.below(den) < num


def le(v):
    return struct.pack('<Q', v % 2**64)


def ins(op, dst, src, off, imm):
    return bytes([op, (dst & 15) | ((src & 15) << 4)]) + struct.pack('<h', off) + struct.pack('<i', imm)


def gen_case(r):
    n = 1 + r.below(10)
    text = b''
    for pc in range(n):
        op = r.pick(OUTSIDE) if r.chance(1, 25) else r.pick(SUBSET)
        dst = 10 if r.chance(1, 30) else r.below(10)
        src = r.below(11)
        if op in (0x05, 0x15, 0x1d, 0x55, 0x5d):
            # Mostly in-range targets, sometimes out of range or a self-loop.
            off = r.pick([-1, n]) - pc - 1 if r.chance(1, 8) else r.below(n + 1) - pc - 1
        elif op in (0x79, 0x7b):
            off = r.pick([0, 8, 16, 24, -8, 1, 4096, -4096]) if r.chance(1, 3) else 8 * r.below(4)
        else:
            off = r.pick([0, 0, 0, 1, -1])
        imm = r.pick(IMMS) if r.chance(2, 3) else (r.u64() % 2**32) - 2**31
        text += ins(op, dst, src, off, imm)
    if r.chance(3, 4):
        text += ins(r.pick([0x95, 0x95, 0x95, 0x9d]), 0, 0, 0, 0)
    sizes = [r.pick([0, 8, 16, 32]) for _ in range(4)]
    regions = [bytes(r.below(256) for _ in range(s)) for s in sizes]
    regs = []
    for i in range(11):
        k = r.below(4)
        if k == 0:
            regs.append(r.pick(STARTS) + 8 * r.below(5))
        elif k == 1:
            regs.append(r.pick(WORDS))
        elif k == 2:
            regs.append(r.below(64))
        else:
            regs.append(r.u64())
    cu = r.pick([0, 1, 2, 3, n, n + 1, 50, 1000, 2**63, 2**64 - 1]) if r.chance(1, 3) else 1 + r.below(40)
    flags = bytes([0, 1, 1, 1]) if r.chance(9, 10) else bytes(r.below(2) for _ in range(4))
    header = le(cu) + le(0) + b''.join(le(v) for v in regs) + b''.join(le(s) for s in STARTS) + flags
    return [text.hex(), header.hex()] + [b.hex() for b in regions]


def population(name):
    seed, count = POPULATIONS[name]
    r = Rng(seed)
    cases = [gen_case(r) for _ in range(count)]
    return [(hashlib.sha256('\0'.join(c).encode()).hexdigest(), c) for c in cases]


def run(binary, args):
    try:
        p = subprocess.run([binary] + args, capture_output=True, timeout=60)
    except subprocess.TimeoutExpired:
        return ('timeout', None, b'')
    return (p.returncode, p.stdout, p.stderr)


def svm_side(binary, args):
    status, out, _ = run(binary, args)
    if status == 3 and out == b'':
        return ('refused', None)
    if status == 0 and out.endswith(b'\n') and out.count(b'\n') == 1:
        h = out[:-1].decode()
        code = int(h[:2], 16) if len(h) >= 2 else -1
        if code in SVM_CODES:
            return (SVM_CODES[code], h[2:])
    return ('error', f'status {status} stdout {out[:80]!r}')


def lean_side(binary, args):
    status, out, _ = run(binary, args)
    line = out.decode(errors='replace').strip()
    if status == 3 and line.startswith('vfy '):
        return ('refused', line[4:])
    if status == 0 and ' ' in line and '\n' not in line:
        name, h = line.split(' ', 1)
        return (name, h)
    return ('error', f'status {status} stdout {out[:80]!r}')


def fields(h, case):
    """Split an observation into named fields, using the region sizes of the case."""
    st, hp, inp = (len(case[3]), len(case[4]), len(case[5]))
    out = {'cu': h[0:16], 'pc': h[16:32]}
    for i in range(11):
        out[f'r{i}'] = h[32 + 16 * i:48 + 16 * i]
    at = 208
    out['stack'], at = h[at:at + st], at + st
    out['heap'], at = h[at:at + hp], at + hp
    out['input'], at = h[at:at + inp], at + inp
    out['_rest'] = h[at:]
    return out


def compare(cases, svm, lean, mutate=None):
    result = {'classes': {}, 'field_mismatches': {}, 'mismatches': [], 'errors': [], 'outcomes': {}}
    for cid, case in cases:
        s = svm_side(svm, mutate(case) if mutate else case)
        l = lean_side(lean, case)
        if 'error' in (s[0], l[0]) or l[0] == 'cont':
            cls = 'error'
            result['errors'].append({'id': cid, 'svm': s, 'lean': l})
        elif s[0] == 'refused' and l[0] == 'refused':
            cls = 'both-refuse'
        elif s[0] == 'refused':
            cls = 'lean-only'
            ops = {int(case[0][i:i + 2], 16) for i in range(0, len(case[0]), 16)}
            why = 'has an opcode outside the subset' if ops - set(SUBSET) else 'ONLY SUBSET OPCODES'
            result.setdefault('lean_only_reasons', {})
            result['lean_only_reasons'][why] = result['lean_only_reasons'].get(why, 0) + 1
        elif l[0] == 'refused':
            cls = 'svm-only'
            why = l[1].split(' ')[0].split('(')[0].strip('.')
            result.setdefault('svm_only_lean_errors', {})
            result['svm_only_lean_errors'][why] = result['svm_only_lean_errors'].get(why, 0) + 1
        else:
            cls = 'compared'
            fs, fl = fields(s[1], case), fields(l[1], case)
            bad = [k for k in ['outcome'] + list(fs) if (s[0] != l[0] if k == 'outcome' else fs[k] != fl[k])]
            result['outcomes'][s[0]] = result['outcomes'].get(s[0], 0) + 1
            for k in bad:
                result['field_mismatches'][k] = result['field_mismatches'].get(k, 0) + 1
            if bad:
                result['mismatches'].append({'id': cid, 'fields': bad, 'case': case, 'svm': s, 'lean': l})
        result['classes'][cls] = result['classes'].get(cls, 0) + 1
    return result


def digest(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def main():
    argv = sys.argv[1:]
    opt = {k: argv[argv.index(k) + 1] for k in ('--svm', '--lean', '--out') if k in argv}
    svm, lean = opt.get('--svm', SVM), opt.get('--lean', LEAN)
    if not argv or argv[0] not in ('run', 'control', 'list'):
        print(__doc__)
        return 2
    if argv[0] == 'list':
        for name in POPULATIONS:
            ids = [cid for cid, _ in population(name)]
            print(name, len(ids), 'cases, id-set sha256', hashlib.sha256('\n'.join(ids).encode()).hexdigest())
        return 0
    if argv[0] == 'control':
        # Negative controls: a comparer that cannot see these differences is useless.
        cases = population('spike-v3-generated-v1')[:300]
        swap = compare(cases, svm, lean, mutate=lambda c: c[:4] + [c[5], c[4]])
        drop = compare(cases, svm, lean, mutate=lambda c: c[:1] + [c[1][:-8] + '00000000'] + c[2:])
        ok1 = len(swap['mismatches']) > 0
        ok2 = len(drop['mismatches']) > 0 and drop['classes'].get('error', 0) == 0
        ok1 = ok1 and swap['classes'].get('error', 0) == 0
        def cu_plus(c):
            h = bytes.fromhex(c[1])
            return c[:1] + [(le(struct.unpack('<Q', h[:8])[0] + 1) + h[8:]).hex()] + c[2:]
        bump = compare(cases, svm, lean, mutate=cu_plus)
        ok3 = len(bump['mismatches']) > 0 and bump['classes'].get('error', 0) == 0
        print(('ok    ' if ok3 else 'FAIL  ') + f"svm given one more compute unit: {len(bump['mismatches'])} mismatches found")
        print(('ok    ' if ok1 else 'FAIL  ') + f"svm given heap and input swapped: {len(swap['mismatches'])} mismatches found")
        print(('ok    ' if ok2 else 'FAIL  ') + f"svm given all regions read-only: {len(drop['mismatches'])} mismatches found")
        return 0 if ok1 and ok2 and ok3 else 1
    name = argv[1]
    cases = population(name)
    ids = [cid for cid, _ in cases]
    res = compare(cases, svm, lean)
    res.update({
        'population': name, 'generator': GENERATOR, 'seed': POPULATIONS[name][0], 'cases': len(cases),
        'id_set_sha256': hashlib.sha256('\n'.join(ids).encode()).hexdigest(),
        'duplicate_ids': len(ids) - len(set(ids)),
        'svm_sha256': digest(svm), 'lean_oracle_sha256': digest(lean),
        'firedancer': 'unavailable: not built on this rig',
    })
    summary = {k: v for k, v in res.items() if k not in ('mismatches', 'errors')}
    summary['mismatch_count'], summary['error_count'] = len(res['mismatches']), len(res['errors'])
    print(json.dumps(summary, indent=1))
    if 'out' in [k[2:] for k in opt]:
        os.makedirs(opt['--out'], exist_ok=True)
        with open(os.path.join(opt['--out'], name + '.json'), 'w') as f:
            json.dump(res, f, indent=1)
    unexplained = res.get('lean_only_reasons', {}).get('ONLY SUBSET OPCODES', 0)
    return 0 if not res['mismatches'] and not res['errors'] and not unexplained else 1


if __name__ == '__main__':
    sys.exit(main())
