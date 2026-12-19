# Phase 0 report: is a verified Rattle SVM feasible?

Written 2026-12-19 by the worker (Claude Code), for the owner's decision. Everything here is research
output on Rattle, a research preview with known soundness holes. None of it is a referee verdict:
the eight board submissions (P0-01 to P0-08) are waiting for review. This file stops the Phase 0
queue (AGENTS.md); the worker now waits for the owner.

Active Rattle commit: `3237c1496bb7566637d2bacf51c67d8c984d4e56`. Last tested source: `89a39df`.

## Short answers

- **B. Can a Rattle contract refer to the specification? Yes.** The specification (lean-svm-jit's
  `Sbpf.lean` and `SbpfSem.lean`) translates into AnTT reproducibly. Rattle contracts are stated
  against it, through a model whose step function is proved equal to the translated `stepInsn` for
  the subset. The resulting theorem, `Binding.End.end-to-end`, is stated in the specification's own
  terms: `runFuel`, `VmState`, `ExitCode`.
- **A. Can an agent prove real code in Rattle at a tolerable cost? Yes, for this subset.**
  - About 452 proof obligations were closed in about 18.5 agent hours in all, including planning,
    tooling and failed effort. That averages 2.5 minutes per obligation, falling from 5.0 in the
    first half to 2.1 in the second (`tools/loop-report.sh`).
  - Checking is fast: one edit-to-trial cycle takes about 7 s, and a clean build of the library and
    the verified executable takes 127 s.
- **Recommendation: go**, with the conditions below. The theorem is partial in two named places:
  the driver's wiring and program admission. The replay found places where the specification's v3
  differs from Firedancer. The owner should settle those against Agave before Phase 1 builds on
  them.

## What is proved, in plain language

For the v3 subset (add64, sub64, mov64 in immediate and register forms, ja, jeq, jne, ldxdw, stxdw,
exit; opcodes 07 0f 17 1f b7 bf 05 15 1d 55 5d 79 7b 95 9d), with compute-unit metering and
bounds-checked memory:

1. **One step** (P0-05, `Binding.OneStep.step-ok`). For every v3 program whose instruction table
   encodes the model program, and every pair of related states, the specification's `stepInsn` and
   the model's step give related outcomes. That covers every exit code, the signed cu, the state
   after a fault, and all four memory regions.
2. **A whole run** (P0-06, `Binding.Run`).
   - `run-ok`: the same holds for `runFuel` at every fuel.
   - `fuel-stable`: every fuel above toNat(cu) gives the specification the same answer.
   - `spike-run`: the claim holds at fuel toNat(cu) + 1.
3. **The Rattle code** (P0-06, `native/svm`). Every function is `#[total]`, so it terminates and
   never panics. Contracts are stated against that model:
   - `exec`, `step` and `run` equal the model's.
   - `decode_text` is exact, with stated refusals.
   - `interpret` decodes and then runs.
   - `report` prints the exit code and the observation.
   - `unhex` and `hex` match their specifications.
4. **Down to the specification** (`Binding.End.end-to-end`).
   - Take any machine the crate builds; `fits_widths` shows all of them are in range.
   - Start the specification from the matching state, with no call frames.
   - If the Rattle run halts with code c, then `runFuel` halts with the same c.
   - What the final state shows (cu, pc, r0–r10, and the stack, heap and input bytes) is exactly
     what the executable prints after the code (`obs-rel`).
5. **The executable** (`//cli:svm_run`). The verdict says it is memory safe and free of undefined
   behaviour, using only the axioms ac, lem and eps (T2–T4).
   - sha256 `f1ed5756…3e80d`, the same at every tested commit since 3c3cbfd.

The full statement and every gap are in `native/svm/CLAIM.md`. Each key lemma reaches only lem,
or lem and eps, and 16 deliberately wrong changes are each refused by the checker.

### Gaps between that and the target theorem

The target theorem is "for every program, input and budget, the executable's observable result
equals the specification's".

- **Driver wiring.** `cli/src/main.rt` is `#[unconfined]` and has no functional contract, as in
  Rattle's own exprc example. Its roughly 40 lines are checked by reading and by smoke tests,
  including the heap/input wiring case the review asked for. They are not proved.
- **Admission.** `Encodes prog P` is a premise of the theorem. It is not yet derived from
  `verifyProgram v3`, although every slot the decoder accepts is proved equal to `decodeAt`
  (`list-dec-ok`).
  - The executable also runs programs the verifier rejects: jumps out of bounds and writes to r10.
    The specification gives no answer for those programs.
- **Coverage.** Opcodes outside the 15 are refused, though the specification accepts some of them.
  Memory accesses are 8 bytes wide only. Runs start with zero call frames.
- **Trusted base.** T1 (the translation means what the Lean means, unproved), R1–R7 (Rattle's
  compiler frontend, checker, linking and x86 model) and S1–S4 (that the Lean spec describes Solana).

## Comparison coverage (P0-07), separate from the theorem

- **Official v3 tests.** Firedancer's `instr_test/v3/jump.instr` has 126 rows, and 0 use a covered
  opcode. The executable refuses all 126. The original step-9 target therefore has an empty
  population. That is reported as unmet, not passed. All 2,827 official rows are censused (P0-02).
- **Rattle against the original Lean.** Six named, seeded, generated populations, two of them held
  out, give 4,430 cases both sides admit, with 0 mismatches and 0 errors. The fields compared are
  outcome, cu, pc, r0–r10, and the stack, heap and input bytes. Every one-sided admission is
  explained.
- **Firedancer against the specification.** On Firedancer-model populations, every mismatch falls
  under five fixed rules, and none is unexplained:
  - K1: on overrun, Firedancer charges one more compute unit.
  - K2: Firedancer's v3 maps the text at address 0.
  - K3: on a bad call target, the sides differ in when r10 moves.
  - K4: an unknown syscall gets a different outcome name.
  - K5: Firedancer does not let the text be read as rodata.

  There are also verifier differences: 0x9d, r10 in a destination field, and 0x95 with nonzero
  fields. Agave was not run, so which side is right is open. These are written up for you in
  `notes/spec-proposals/v3-firedancer-differences.md` and are not claimed as Firedancer faults.
- **Controls.** 4 of 4 comparer controls were detected.

## The independent check (P0-08)

`referee/run-proofs.sh` is a protected addition, commit 4884587, listed in STATE for your review.
- It rebuilds one revision in a fresh worktree and a fresh Bazel output base, with no caches.
- It requires the approved axiom set and an executable identical to its verdict.
- It publishes `results/proofs.result` only on full success.
- The worker's test run passed at 0b07e7e in 127 s, and 6 of 6 failing controls were refused.
- The ratchet floor is not initialized. That is yours to do after the referee's own run on its own
  machine.

## Cost

| Piece | Obligations | Attempts | Agent minutes | Clean check |
|---|---|---|---|---|
| Translation and binding lemmas (P0-03/04 groundwork) | 166 | 49 | 303 | 1.2–1.5 s |
| First Rattle contract, add64 (P0-03) | 1 | 9 | 70 | 136 s |
| One-step equivalence (P0-05) | 190 | 56 | 240 | 1.5 s |
| Run lift, interpreter, decoder, I/O, link to spec (P0-06) | 71 | 54 | 270 | 126–128 s |
| Non-proof work: baseline, census, plan, referee runner, replay | 0 | 27 | 208 | n/a |
| Abandoned or superseded: the hand-written spec and the Lean-route trial | 24 | 6 | 23 | 1–1.4 s |

Rows are grouped from `notes/costs.tsv` (22 rows, 1,114 minutes). The bootstrap's wall time (about
5 h of machine time) is not agent time and is not included.
- Edit to trial: about 7 s for the svm crate (`bazel run //:svm.dev`).
- Library verdict after a proof edit: about 7 s.
- Clean build of the library and executable: 127 s.
- Clean check of the binding library: 1.4 s for 429 declarations.

## Toolchain gaps hit, and the workarounds

- Lean 4.36.0 without Mathlib translated with the documented tooling; the recipe is recorded in
  `spec/`.
- Arithmetic reads differently in AnTT:
  - `Nat-mul_native` and `Nat-add_native` state the commuted form.
  - `grind` does not look inside constructor applications with abstract arguments (`mdecode`).
    Workaround: prove the field equalities and combine them with a cubical path.
- Rattle clauses have specific scopes:
  - `suc` is not in clause scope; write `+ 1`.
  - Vec range facts appear only when a function takes the Vec itself.
  - A loop measure sees `now.m`, not `now.m.old`.
  - A join after a nested `if` needs a helper function.
  - Workarounds are in `docs/PLAYBOOK.md`.
- A binary crate needs an identifier name and Bazel visibility.
- Building Firedancer's VM test did not need its `deps.sh`, which can install system packages with
  sudo; it was not run.

No local patch to Rattle was needed. The project's own ledger has 0 `P` rows.

## The ledger

0 project rows. Inherited:
- R1–R7: Rattle's compiler frontend, checker, static linking, x86 and Linux model, resource
  exhaustion, foreign contracts, honest build files.
- T1–T4: translation fidelity, and the axioms lem, ac and eps.
- S1–S4: that the spec describes Solana, Lean-checked links to the Asymmetric Research model, that
  model's reach, and nothing specified beyond the sBPF machine.

The replay bears on S1: in K1, K2 and A1–A3 the specification's v3 differs from Firedancer.

## Recommendation: go, with conditions

Reasons for go:
- The binding works. Contracts can name the translated specification, and the end-to-end statement
  is in the specification's terms.
- Proof cost per obligation is low and falling.
- Clean checks take minutes.
- The executable is verified and agrees with the original Lean on every compared case.

Conditions for Phase 1:
1. **Settle the v3 differences against Agave** (K1, K2, A1–A3). If Agave sides with Firedancer, the
   specification needs an upstream fix before the interpreter grows on it.
2. **Close admission** (derive `Encodes` from `verifyProgram`). Either give the driver a functional
   contract or accept its reviewed wiring as a ledger entry. Until both are done, the claim stays
   partial.
3. **Have the referee rerun `referee/run-proofs.sh` on its own machine** and initialize the ratchet.
4. **Grow coverage** (the remaining opcodes, memory widths, calls and frames) in ladder order. The
   cost data suggests that is the main Phase 1 expense.

Decisions that are yours:
- whether v0/v2 rows may stand in for the empty v3 population;
- whether to accept the driver's wiring as reviewed rather than proved;
- the ratchet's first floor;
- the Percolator bridge, which is queued behind this decision.
