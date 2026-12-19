# State

> **Start with the [local replay assignment](../tickets/local-replay.md).** One bounded author session is authorized by [owner decision](owner-decisions.md). A fresh reader needs the founder's direct handoff. No run, result or acceptance can be inferred from this record.
>
> **P0-09 still stops the general queue.** The [feasibility ticket](../tickets/phase0-feasibility.md) is done. The [report](phase0-report.md) and eight submissions await review. Worker polling is suspended. The [product roadmap](../board/PROGRAM.md) cannot dispatch work.
>
> The worker reports preserving the local records separately. In P0-07, `89a39df` is the attributed source for reconstruction. The final replay files did not record their source revision. Keep historical attribution separate from a new clean run.

## Historical Phase 0 snapshot

The table, scoreboard and work log below describe the original feasibility session. Keep new author records private.

| | |
|---|---|
| Last updated | 2026-12-19 (rig session) |
| Phase | 0 |
| Current step | Phase 0 STOPPED for the owner: notes/phase0-report.md written (P0-09); P0-01..P0-08 submitted, pending review |
| Ticket at report time | None. Feasibility report submitted. |
| Active Rattle commit | `3237c1496bb7566637d2bacf51c67d8c984d4e56` (see `PINS`) |
| Rattle on build rig | yes: bootstrapped from scratch at the pin (stages 4 = 5), about 101 min; exit code not captured (unknown). Smoke test, exprc and x86 model pass |
| lean-svm-jit on build rig | yes: `lake build` at its pin, 84 jobs, 0 warnings, 2 min 20 s |
| Upstream Rattle has moved | no (checked 2026-12-18) |

## Scoreboard at last build-rig update

```
rattle-svm scoreboard

active Rattle       3237c1496bb7566637d2bacf51c67d8c984d4e56
proofs              not run
ledger, project     0
ledger, inherited   12

phase suite                  pass / total                   reference
1     instr_test             not run                        2827
1     vmdiff                 not run                        380000
3     vm_serialization       not run                        1000
3     elf_loader             not run                        1955
3     syscall                not run                        7571
4     instr_vm_programs      not run                        3342
4     instr_system           not run                        7400
4     instr_bpf_loader_v3    not run                        2850
4     instr_vote             not run                        8486
4     instr_misc             not run                        2690
4     instr_precompile       not run                        19292
4     instr_zk_sdk           not run                        3124
4     txn                    not run                        7727
5     block                  not run                        607
5     mainnet_blocks         not run                        562
```

## Done so far

- 2026-12-19, P0-07 (tested `89a39df`): three-way replay (Rattle executable, original Lean,
  Firedancer). Rattle vs Lean 0 mismatches in 4,430 compared cases over six named populations;
  Firedancer vs spec differences all under rules K1-K5 (notes/spec-proposals/v3-firedancer-differences.md).

- 2026-12-19, P0-08 (tested `0b07e7e`): protected referee proof runner `referee/run-proofs.sh`
  (commit 4884587, for owner review); controls `tools/referee-controls.sh` 6/6 refused. Ratchet floor
  not initialized (owner's call).

- 2026-12-19, P0-06 (partial, tested `6b2cd27`): verified executable `//cli:svm_run` (sha256 f1ed5756…),
  library contracts against Binding.Model, `Binding.End.end-to-end` in spec terms. Gaps: driver has no
  functional contract; Encodes not derived from verifyProgram. [CLAIM](../native/svm/CLAIM.md).

- 2026-12-19, P0-05: one-step equivalence (tested `d1ed369`). `OneStep.step-ok` (decoded execution:
  14 forms, cu/overrun precedence, access violations) and `Decode.dec-ok` (decodeAt v3 on the 15
  accepted opcodes against the model's table decoder). 377 of 377 from clean, 1.5 s; no ac, eps only
  via the spec; 12 of 12 negative controls refused; clean svm build 127 s.
  [COVERAGE](../native/binding/COVERAGE.md). Review controls for saved-frame exit and missing slots.

- 2026-12-19, P0-03: the first Rattle contract against the translated spec. `native/svm`
  (outside Bazel module mounting `ml` and `Binding`): `#[total] add64`, contract over the translated
  `evalAlu64` for every version, form and operand pair. `bazel build //:svm` exit 0 after
  `bazel clean --expunge`, 136 s, at `2025c6b`. Three negative controls. Library theorem only: no
  binary, verdict or I/O claim yet. [README](../native/svm/README.md).
- 2026-12-19, P0-01: smoke test (`cat`) exit 0; exprc builds and its compiler's program prints -21;
  x86 model `build_all.sh` exit 0 and a `--no-cache` AnTT recheck. Evidence in `board/submissions/`.
- 2026-12-19, P0-02: census reproduced. `instr_test` is Firedancer's 13 files, 2,827 rows; its
  only v3 file has 0 of 126 rows eligible for the spike. [notes/v3-coverage.md](v3-coverage.md).
- 2026-12-19: Binding at 20 of 20 (Word: u64/UInt64 bridge, add64-word; Controls).
  `tools/run-logged.sh` records each long job's exit status.

- Step 1: `referee/check-host.sh` passes (0 failed, 0 warnings).
- Step 2: `tools/fetch-upstreams.sh`: rattle already at the pin, lean-svm-jit fetched at its pin.
  Also present: `ar-lean-svm` (built under an earlier brief; oracle only) and `firedancer`, both at pin.
- Step 4: lean-svm-jit builds and its proofs check: `lake build`, 84 jobs, exit 0, no warnings (so no
  `sorry`), no `axiom` declarations in `LeanSvmJit/`. Log in `notes/logs/` (not committed).
- Step 3: bootstrap started in the background (`notes/logs/bootstrap.log`).
- Step 5: exprc read; building it waits for the bootstrap.
- Step 6: the specification itself translates: both lean-svm-jit files compile unchanged under
  Lean 4.35.0, and the translation of the whole semantics passes both kernels (2338 of 2338),
  with inherited assumptions T2–T4 and translation fidelity T1. At `be7f639` the
  [binding notes](../native/binding/README.md) report 13/13 clean checks (about 1.5 s)
  covering add64, sub64 and mov64. Their per-lemma audit reaches lem and eps, with
  no ac reported for those lemmas. A Rattle contract is still a separate step.
- Step 6 groundwork: the translator works end to end on our own small Lean file (`native/lean-route`,
  `notes/lean-route.md`), with a caveat: the output rests on excluded middle.
- Step 7 groundwork: SBPFv3 chosen; semantics read from solana-sbpf 0.27.0; a hand-written AnTT spec
  of the subset with checked examples (`native/spike/spec`), the fallback if translation fails.
  Not used by any contract, so no `P` entry yet.

## Planning and tooling

- [Phase 0 board](../board/README.md) and [engineering guide](../docs/ENGINE.md) added
  for the feasibility ticket. See the [handoff](../board/HANDOFF.md) for the current review arrangement.
- Static census of the pinned Firedancer v3 jump file found zero primary matches in 126
  rows. This is a selection gap. Preserve the original target and report generated v3
  comparisons separately. A substitution would need an owner decision.
- Offline diagnostics passed 20 tests. No Linux build, proof or execution score is
  inferred. The planning branch reads 0 project and 15 inherited ledger rows
  after the T2–T4 decision. The rig snapshot above predates those rows.
  At the planning base there was no tracked ratchet floor to compare.

## Next

1. Only the founder-designated author may follow the [local ticket](../tickets/local-replay.md). Keep the report stop and the original feasibility timebox closed.
2. Await a separate independent reproduction assignment and the owner’s Phase 0 disposition.
3. Keep driver wiring, admission, official eligibility and external differences open. Read [the new decision](owner-decisions.md) before considering later work.
4. The original feasibility clock began at bootstrap completion on 2026-12-18 at 20:06 UTC. The report closed that window. The author ticket has its own nonrenewable deadline.

## For the owner

- Feasibility clock started when the bootstrap finished (2026-12-18 about 20:06 UTC).
- The board's P0-02 record was resubmitted once: revision 1 misidentified the `instr_test` suite.

- `protected:` commit `a7e1903` updates PINS comments and documentation in spec,
  fixtures and referee only. Pin values, generated code, targets, scripts and floor are unchanged.
- Earlier review items remain separate. `2ea6b08` added the translated specification
  and reproducer. The previous ratchet-guard change affected referee/score.sh and
  referee/README.md. This planning update makes no ruling on those items.
- Decided 2026-12-18: `lem`, `ac`, `eps` approved as inherited (ledger T2–T4), with seven conditions
  in `notes/owner-decisions.md`. Ledger rows added; ticket `axiom-reduction` opened.
- Reminder: `docs/OWNER.md` recommends a ruleset on `main` that blocks force pushes and deletions.
  Only the owner can set it.
- Keep the earlier hand-written subset as a historical experiment. It has no role in the active correctness claim.

## Protected changes for owner review

- 4884587 `protected: add the referee proof runner (P0-08)`: referee/run-proofs.sh, referee/README.md (additive).
