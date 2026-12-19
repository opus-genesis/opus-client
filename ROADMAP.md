# Opus Client roadmap

The [local replay assignment](tickets/local-replay.md) is the only authorized prototype. It tests the design of one OC-M1 case in parallel with preparations for OC-M0. It cannot establish either milestone or release the P0-09 gate.

Start with the [current state](notes/STATE.md), [owner decisions](notes/owner-decisions.md) and [working rules](AGENTS.md). The [engineering guide](docs/ENGINE.md) breaks each goal into implementation steps, including the proposed replay and evidence tools. [The scoreboard](referee/README.md) is the authority for product scores. None of the proposed tools can advance it.

## The outcome

A developer or agent can submit a reproducible SVM execution question, get a scoped result, replay the exact case, identify why two implementations differ and see which claims are supported by checked proofs. Each accepted contribution should strengthen that service or reduce the measured cost of the next contribution. Preserve both the VM correctness targets and the proof-cost target. Publish the two independently.

**Phase 0 report delivered. P0-09 stop remains active.** See [status](notes/STATE.md), [historical submissions](board/README.md) and [the report](notes/phase0-report.md). The owner approved planning the product milestones below. The numbered engineering phases still govern machine coverage. Neither list dispatches work.

## What each generation should inherit

**A map it can question.** Start with the [15 recognized opcode bytes](machine/map.json). Grow from an instruction to a program, a transaction, a block and a ledger. At every scale a person or an agent should be able to ask which rule applied, what was observed, which proof covers the claim and what is missing.

**An engine it can improve.** Turn a disagreement into a small case. Freeze the benchmark and the behavioral contract before generating alternatives. Check each candidate independently. Keep a failed attempt as a regression case and a successful one as a versioned technique. Test whether that technique lowers the full cost of an unseen problem. [The experiment](research/README.md) counts the cost of keeping it useful.

**A world it can build in.** Begin with a [two-budget view](product/README.md) in Opus Universe. Extend it to account changes, interacting programs and competing designs for services and exchange. A builder should be able to challenge one link and find which larger claims depend on it. Organism can coordinate an investigation across worker changes. Client must still explain it offline.

## Product milestones

| ID | What a user can do | Evidence required to demonstrate it |
|---|---|---|
| OC-M0 · Establish truth | Distinguish an independently reproduced claim from an unresolved one | [Proof and replay receipts](proofs/REFEREES.md) at an identified revision, including partial results and failures |
| OC-M1 · Replay | Repeat [one four-instruction case](cases/one-instruction/README.md) locally | Five budgets, two observers, ten typed observations and outcome-sensitive controls |
| OC-M2 · Compare | Explain a difference between programs or observers | Reproducible field-level comparison with explicit admission, failure and exclusion counts |
| OC-M3 · Verify | Inspect which behavioral claims reach the executable | Checked verifier-to-encoding link and functional driver argument with explicit assumptions |
| OC-M4 · Reuse | Apply a proven relation to a second problem | A second checked consumer and a comparable cost record |
| OC-M5 · Workbench | Inspect the same evidence in a terminal, machine record and browser | Independent readers agree on scope, observations, gaps and verdicts |
| OC-M6 · Accelerate | Evaluate a candidate improvement under fixed rules | Held-out reproduction of a measured benefit without weakened guarantees |
| OC-M7 · Compose | Trace an application promise to metered execution | Same artifact, relevant runtime assumptions, failure and commit behavior, and a second consumer |
| OC-M8 · Build | Use an established capability in an Opus Genesis application | Independent replay of an application claim without a private coordinator |

The [planning inventory](board/program.json) records dependencies and negative controls. A workbench can display partial evidence before full proof coverage. Independent evaluation precedes autonomous optimization. Start with [OC-M0 and OC-M1](board/PROGRAM.md) only after their respective owner decisions. No application bridge is commissioned.

## Engineering phases

The checklists below retain the original targets. An unchecked target may have partial worker evidence. Review actual submissions before proposing any repeated work. The original feasibility timebox ended at the report.

## Phase 0 • Feasibility and one credible replay

Resolve the two original questions.

| Question | Evidence required |
|---|---|
| A. Can an agent verify substantial Rattle code through to the executable at a tolerable cost? | A subset interpreter, full functional claim, clean proof and executable result, precise platform and assumptions, total effort including failed attempts, and enough comparisons to make the limitations visible. |
| B. Can a Rattle contract use the chosen spec? | Reproduce the pinned translation, check it with both AnTT kernels, prove arithmetic bindings, and build a real Rattle function with its contract connected to those definitions. Track AnTT-only and end-to-end status separately. |

- [ ] Verify bootstrap on the required Linux host and reproduce a small upstream example with the full checker. Document the artifact and its actual contract.
- [ ] Start with `add64`. Connect the executable implementation, its contract, the translated operation and the wraparound result. Demonstrate a failing control by changing a local copy of the implementation while keeping the contract fixed.
- [ ] Cover the agreed 14 v3 encodings, the mapped state and error behavior. Prove a step, iteration and the budget-to-fuel relation. Check input/output assumptions and totality separately.
- [ ] Measure direct eligibility in the pinned `instr_test` suite. Preserve empty coverage explicitly. Add an independently labeled set of valid v3 cases and keep a blind set out of development. Get a decision on any change to a phase target.
- [ ] Record source revision, proof target, effective axioms, replay instructions, observed field masks, comparison disputes and cost. Demonstrate one reproducible failure that the evidence checker refuses to accept.
- [ ] Deliver `notes/phase0-report.md` with separate answers to A and B and a go/no-go recommendation. Stop for the owner's decision. Report immediately if bootstrap cannot be completed, if an unapproved assumption would be required, or if the spike theorem remains open after about three working days of effort after bootstrap. Do not extend this window for tooling.

## Phase 1 • The sBPF machine

- [ ] Implement decode, verification, execution and compute metering for v0 through v3. Define the version and feature table once. Show that accepted raw bytes produce the modeled decoded program. Track decoding, verifier acceptance and execution independently.
- [ ] Prove the agreed relation to the pinned lean-svm-jit semantics with clean checks and zero project assumptions. Compare to independent clients, carry every Phase 0 case forward and surface unresolved differences by version.
- [ ] Meet the full `instr_test` and `vmdiff` targets. Reconstruct the exact populations, excluded inputs, seeds and versions behind published reference counts before using them as baselines. Report unique cases and suite membership. The original signals remain all `instr_test` cases passing and all `vmdiff` random programs agreeing. A generated v3 subset cannot discharge this phase.
- [ ] Extract shared machine-integer, byte, memory and control-flow lemmas. Show a second consumer. Measure whether later comparable work actually takes less effort.
- [ ] Ship a local, versioned VM replay and comparison interface with explicit unsupported results, recorded provenance and a stable regression format.

## Phase 2 • The JIT

- [ ] Implement a reference sBPF-to-x86-64 JIT and prove generated-code behavior against the Rattle x86 model. Relate entry state, code layout, branches, memory, error exits, call convention and return state to the interpreter. A proof of the compiler executable alone leaves this goal open.
- [ ] Preserve every Phase 1 suite and every accepted semantic observation. Retain interpreter fallback as a distinct reported path.
- [ ] Add one optimization per proof and measurement. Include a switch to disable it and a regression case that exercises it. Retain only demonstrated improvements under the existing metric rules.
- [ ] Use the benchmark programs reported by lean-svm-jit, with Agave and lean-svm-jit on the same host. Separate compile time, first execution, repeated execution, code size, resources and evidence collection overhead. Publish equivalent inputs and outcomes before speed claims.

## Phase 3 • Loading and syscalls

- [ ] Bind input serialization and memory mapping to `vm_serialization`. Check account layout, permissions, alignment and feature-dependent behavior against the approved source of truth.
- [ ] Bind ELF loading and relocation to `elf_loader`. Keep malformed-input outcomes separate from interpreter outcomes. Record loader version and source bytes.
- [ ] Cover `syscall` fixtures, including cryptographic operations through reviewed interfaces. Specify input domains, deterministic host inputs, output buffers, error mapping, CU and side effects. Expose every external dependency and unproved implementation.
- [ ] Before leaving this phase, select and approve a specification for the remaining runtime. Record version, maintenance, redistribution limits, comparison strategy, proof plan and residual assumptions. A good sBPF spec alone cannot answer account or bank questions.

## Phase 4 • Programs and transactions

- [ ] Define account state transitions, ownership and signer rules, CPI and nested invocation, native programs, shared state, fees, failure and rollback in the approved runtime model.
- [ ] Preserve coverage for `instr_vm_programs`, `instr_system`, `instr_bpf_loader_v3`, `instr_vote`, `instr_misc`, `instr_precompile`, `instr_zk_sdk` and `txn`. Track partial adoption by suite, feature set and observation.
- [ ] Deliver the planned C interface compatible with lean-svm-jit and run its C integration test against Opus Client. Keep foreign code, marshaling and host integration explicitly outside the theorem until separately checked. Compare complete post-state on both successful and failed transactions.
- [ ] Expose offline transaction replay with captured account data, feature set, slot inputs and sysvars. Return account changes, charges and assumptions. Missing state yields an explicit incomplete result.

## Phase 5 • Blocks

- [ ] Pass the `block` fixtures through the bank hash. Reproduce `mainnet_blocks` against pinned snapshots and fresh held-out data. Compare bank hashes at each required slot. Retain the first divergence and an independently reproducible context.
- [ ] Establish a serial reference. Add parallel scheduling only with a clean proof of equivalence to serial execution and checks covering dependencies, conflict resolution, order and adjustments on failure. Report serial and parallel wall times and resource use on comparable hardware. Measure whether a busy block completes within its slot time.
- [ ] Publish a scoped compatibility matrix. A successful replay concerns that state, rules and slot range. Live validator operation, network consensus, voting and custody require separate decisions.

## Validator progression

An independently implemented validator is the most demanding test of the map. Each demonstration should also deliver a useful research tool. These are proposed capabilities. Product milestones and engineering phases still govern work. No row below authorizes a network action.

| Scope | What a builder gets | Evidence needed before relying on it |
|---|---|---|
| V0 · Instruction | Inspect a step, charge or fault | Link accepted encodings, state transitions and failure ordering to a named version. [Current boundary](proofs/README.md) |
| V1 · Program | Explain a whole run and replay it locally | Bind admission, loader, memory, calls, metering, host effects and observable exit to the same bytes |
| V2 · Transaction | Inspect changes across programs | Compare complete account effects, CPI, fees and rollback under a fixed feature set |
| V3 · Block | Identify the first divergent transaction | Reconcile the bank hash with a serial reference and test parallel schedules against it |
| V4 · Ledger | Reconstruct a historical interval | Start from an identified snapshot, check every required slot and isolate the first discrepancy |
| V5 · Observer | Follow the network without voting | Compare independently obtained inputs, forks and recovery after interrupted observation |
| V6 · Controlled validator | Exercise an independent implementation in isolation | Demonstrate networking, consensus, fork choice, voting, block production and restart under controlled faults |
| V7 · Readiness | Inspect operational risk and dependencies | Independent review of safety, liveness, performance, recovery and remaining delegated components |
| V8 · Participation | Maintain a network under its actual rules | Separate owner authorization, bounded operating conditions and a tested exit plan |

An engine optimization must preserve the original guest's charge and failure boundaries. An application rewrite may change them only under a contract permitting that difference. [The three-unit example](ARCHITECTURE.md#what-may-an-optimization-change) distinguishes the two. A successful historical replay alone cannot establish consensus correctness.

## Beyond one machine

A first Opus Genesis application could simulate a route that trades compute for another service. Begin offline with two parties and a failing leg. Identify which side effects survive, what was promised and what remains unresolved. Require a replayable counterexample to any incorrect claim of atomicity. Scale to larger arrangements only when each interaction can be inspected.

For a second execution environment, reuse the questions and the evidence format where they fit. Give that machine its own semantics, admission, cost model, observers and independent checks. Demonstrate a correspondence before carrying any guarantee across a boundary. Keep Solana the first test. These are research directions, outside the active engineering scope.

## Proposed integration after the Phase 0 decision

Test whether a real application can reuse a machine proof. The [Percolator plan](research/PERCOLATOR.md) considers CancelWithdraw and a second consumer, RequestWithdraw. Distinguish a synthetic fragment, an emitted block and a complete handler with commit. The [accounting gap](research/ECOSYSTEM.md) needs a separate argument.

Bring a bounded proposal to the owner gate. Preserve all current phase targets and score definitions. Follow [the handoff](board/HANDOFF.md) for upstream observations and worker review. Monitoring by itself adds no application or compiler dependency.

## Parallel workstreams

| Workstream | First useful output | Expansion condition |
|---|---|---|
| Proof library | One checked arithmetic bridge and its second use | Promote the smallest shared lemma that removes measured duplication |
| Evidence | Immutable case, independent inputs, proof target, output digest and field comparison | Connect a clean referee only after failing controls catch stale and partial evidence |
| Agent tools | Capability discovery, deterministic replay and precise differences | Add reduction, assertions and a small SDK after a second consumer reproduces results |
| Development economics | Existing cost ledger plus comparable tasks and failed attempts | Automate retrieval or scheduling only when controlled trials show benefit |
| Infrastructure | One build rig and independent replay | Scale workers when check queues or task independence justify it and repository mode allows it |

## Gates across all phases

Every result belongs to the active Rattle commit. A change of that pin requires checking every proof again and rerunning all suites before landing. Every completed ticket records cost and leaves a reusable improvement. If cost per proved piece stalls or rises within a phase, invest in reuse before adding scope. Follow `docs/LOOP.md`. No tracked metric regresses and at least one improves. Follow the project's decision process when the score is undefined, the change is documentary, the work establishes a first baseline or the metrics conflict. Document the proposed improvement without inventing a positive score. Keep owner control over the ledger, pins, phase changes, scoreboard definitions, ratchet changes and exceptions. Keep testing on held-out fixtures and fresh mainnet data wherever applicable. A faster wrong answer fails.

Retain the longer-term possibility of a Rattle backend targeting sBPF, contingent on upstream progress and a separate engineering decision. The proposed agent-facing replay service can deliver value much earlier. Keep this horizon outside the funded critical path until there is evidence to change it.
