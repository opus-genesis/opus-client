# Where the spec's v3 and Firedancer's v3 differ (found by the P0-07 replay)

Status: findings for the owner. Nothing here changes the spec, the contracts or the claim. Which
side matches Agave (the reference client) was **not** checked; these are not reported as faults
in Firedancer, and fixes, if any, belong upstream in lean-svm-jit.

Source: `harness/replay/replay.py` on the populations `spike-v3-fd-*` (2026-12-19), comparing
lean-svm-jit's `verifyProgram .v3` and `runFuel` at the pin with Firedancer's VM at `1cebc9c`
through `harness/fd-adapter`. The Rattle executable agrees with the spec on every compared case, so
wherever the spec and Firedancer differ, the Rattle executable differs from Firedancer the same way.

## Execution differences (the classification rules in replay.py)

| Rule | What happens | Effect |
|---|---|---|
| K1 | On execution overrun (pc past the end), Firedancer charges the instruction before testing for overrun. The spec tests first (`stepInsn`: cu test, overrun test, then charge) | remaining cu differs by 1 |
| K2 | Firedancer's v3 maps the program text at virtual address 0, so loads from small addresses read the text. The spec's v3 memory has only rodata, stack, heap and input, and faults | outcome differs (spec: access violation) |
| K3 | On a bad call target, the spec fails before moving r10, Firedancer after | r10 differs |
| K4 | An unknown syscall: the spec's default handler aborts (`syscallAbort`), Firedancer reports an unsupported instruction | outcome name differs |
| K5 | With rodata set to the text, Firedancer's v3 does not let the text be read at the rodata address, while the spec reads it | outcome differs (Firedancer: access violation) |

## Admission differences (verifier)

| | What happens |
|---|---|
| A1 | Firedancer's v3 verifier rejects opcode 0x9d (invalid opcode, -25); the spec's v3 accepts it as exit |
| A2 | Firedancer rejects a destination field of r10 on instructions that do not write it (exit, conditional jumps), as invalid destination register (-27); the spec accepts them |
| A3 | Instruction 0x95 with nonzero fields: Firedancer exits; the spec, and so the Rattle executable, continue to the next instruction |
| A4 | Firedancer admits some opcodes the spec's v3 rejects as invalid (`fd-only`, 9 + 3 cases in v2) |

## Masked

On out-of-compute, Firedancer stops at a different instruction (it meters by block), so pc and
registers differ (108 + 29 cases in the v2 populations). Only the outcome and cu are compared there.

## Suggested next step for the owner

Check K1, K2, A1–A3 against Agave's v3 interpreter and verifier. If Agave sides with Firedancer,
the spec's v3 model differs from production there, and the right fix is upstream in lean-svm-jit;
the Rattle work would follow the corrected spec.
