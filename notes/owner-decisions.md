# Owner decisions

## 2026-12-19 · One local author session

The founder authorized one bounded exception to P0-09 for the [local replay assignment](../tickets/local-replay.md). It covers an isolated offline prototype, tests and proof investigation by one implementation writer with parallel read-only review. Use only existing authorized capacity. The 16-hour cap starts once at the first authorized start, includes review and handoff and survives interruption. Record the exact integrated revision supplied by the founder and the UTC deadline privately. This decision reserves that assignment for the designated author. It is not an invitation to other workers.

The normal public claim and push procedure is suspended for this ticket. Deliver privately. Never grant authority from a repository file alone. No changes to original evidence, protected inputs, evaluators, gates, assumptions or pins. No autonomous schedule, additional expenditure, deployment or publication of research results. Phase 0 remains stopped for all other work. OC-M0 independent reconstruction, acceptance and Phase 1 still require separate decisions. Earlier migration and relay records below describe their own time and scope.

## 2026-12-19 · Opus Client planning and controlled transfer

The owner approved Opus Client by Opus Genesis as the product direction, with Rattle-SVM as its research engine. OC-M0 through OC-M8 are a basis for planning. A controlled transfer of the existing repository to `opus-genesis/opus-client` is authorized subject to preservation and access preflight. Approval to prepare a reviewed planning PR does not include merging it. Confirm the transfer outcome separately by repository ID.

P0-09 remains stopped. No phase advance, new trust, pin change, technical acceptance, expenditure, infrastructure provisioning or autonomous research schedule is granted. The worker suspended the recurring poll for the transition. Review on request. Preserve the existing handoff and do not restart automation under the earlier cadence.

The first proposed milestone is [independent reproduction](../proofs/REFEREES.md). The [first replay case](../cases/one-instruction/README.md) defines a later experiment. Neither has been assigned by this planning approval. Cross-project decisions remain with the founder. Opus Client must function independently.

## Earlier decisions

## 2026-12-19 · Recurring coordination

The owner requested a shared handoff and recurring checks, superseding the earlier on-demand-only arrangement. The Ubuntu worker should check every 15 minutes. The owner selected hourly Codex reviews until stopped, covering pushed worker progress, aeyakovenko/svm-antt and aeyakovenko/percolator-rattle. Use [issue #2](https://github.com/veryvanya/rattle-svm/issues/2) for reviewer feedback and `notes/signals.md` for worker replies under the [handoff protocol](../board/HANDOFF.md). The worker installs its own watcher and keeps one implementation session.

The owner authorized merging this specific coordination and roadmap PR after checks. No future merge, automatic acceptance, phase advance, new assumption, upstream posting or pin change is approved. The proposed application bridge remains outside the active Phase 0 ticket.

## 2026-12-19 · Planning and review coordination

The owner requested a common roadmap and contract board on main, with the Ubuntu Claude Code instance continuing implementation and the planning agent maintaining direction and reviewing pushed work on demand. No recurring review was requested. See [the board](../board/README.md) and [standing instructions](../AGENTS.md).

The instruction to integrate this update is specific to this change. It grants no new assumptions, phase transition, lowered criterion, automatic acceptance, future merge authority or access to the Ubuntu machine. The existing feasibility ticket remains with its current holder.

## 2026-12-18: inherited classical axioms (Phase 0, question B)

Approved: option 1. `Prim.Axiom.lem`, `Prim.Axiom.ac` and `ml.Base.Choice.eps` are recorded as inherited
translation assumptions (ledger T2–T4), with their relation to Lean's axioms. Conditions:

1. No project-specific axioms about sBPF semantics, memory, execution, arithmetic or implementation
   correctness without the owner's explicit approval.
2. Distinguish the axioms a crate is permitted from the axioms each theorem actually needs. Record both
   where the tooling permits (the checker prints what each check rests on).
3. Keep the translation-equivalence assumption (T1) explicit. Deterministic reproduction and kernel
   checking do not prove semantic equivalence with the Lean original.
4. Keep differential testing against the original Lean spec and Firedancer, independently of the proofs.
5. State the relation between `runFuel`'s fuel and `VmState.cu`, including exhaustion and errors
   (see `notes/spike-theorem.md`).
6. Document every precondition, exclusion and observable output of each theorem. Do not weaken a theorem
   to make it easier.
7. A research ticket for reducing the inherited axioms (`tickets/axiom-reduction.md`), not blocking Phase 0.

Report for the spike: the exact theorem proved, its actual dependencies, clean check time, and the
remaining trust assumptions.
