# phase0-feasibility

Status: done
Owner: claude-code@build-rig
Claimed: 2026-12-18
Branch: main
Phase: 0

## What

All of Phase 0, as set out in `AGENTS.md` under "Phase 0: is this feasible?". Answer two questions with evidence: can an agent prove real code in Rattle at a tolerable cost, and can a Rattle contract refer to the specification.

This is one ticket because the steps depend on each other and suit one agent on one machine. If a step turns out to be separable, split it into its own ticket.

## Done when

`notes/phase0-report.md` exists, is pushed, and contains everything `AGENTS.md` says the report must include. Or a stop condition was reached and written up.

## Notes

If you were already working on Phase 0 before this ticket existed, claim it and carry on.
- 2026-12-19: done. notes/phase0-report.md pushed (aec7555); P0-01..P0-08 submitted for review, the
  owner decides Phase 0. Left behind: Binding library (429 declarations), native/svm crate and
  verified svm_run, referee/run-proofs.sh with controls, harness/lean-oracle, harness/fd-adapter,
  harness/replay, docs/PLAYBOOK.md entries, notes/spec-proposals/v3-firedancer-differences.md.
