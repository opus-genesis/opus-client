# How Opus Client fits into Solana research

Use pinned sources for technical claims. Track upstream developments as observations for review. Only the owner’s pin procedure changes the project’s dependencies.

| Research line | What it contributes | Question for Opus Client |
|---|---|---|
| [Rattle and AnTT](https://github.com/anthropics/rattle/tree/3237c1496bb7566637d2bacf51c67d8c984d4e56) | Contracts, checked proofs, compiler and x86/Linux model | Which concrete execution claims reach the executable under the [recorded assumptions](../ledger/TRUST.md)? |
| [lean-svm-jit](https://github.com/aeyakovenko/lean-svm-jit/tree/ec0f91e5554dedd1ac675e524960830e1af5ca2e) | Pinned sBPF semantics and separately executable observer | Where do decoded execution, verifier admission and final-state observations coincide? |
| [svm-antt](https://github.com/aeyakovenko/svm-antt/tree/90261624c620b1c05d3aac28af4a7453715ad86b) and [percolator-antt](https://github.com/aeyakovenko/percolator-antt/tree/e8d5462dca6f24ddbd15a26968f5ffb399ad368f) | Application properties, serialization, compiler and runtime models | Can we relate the same emitted program and initial state to an independently metered run? |
| [External references in PINS](../PINS) | Comparison populations and other implementations | Where do the admitted domains and observable fields actually overlap? |

The Asymmetric Research model remains an outside oracle only. Keep licensing, attribution and trust boundaries from [AGENTS.md](../AGENTS.md). External claims below are readings of pinned source statements. We have not independently checked those proof suites here.

## Application research after the owner decision

[Handler relationships](https://github.com/aeyakovenko/percolator-antt/blob/e8d5462dca6f24ddbd15a26968f5ffb399ad368f/src/Bin/Ins.antt#L10-L31) connect the Insurance handlers to compiler-side definitions. [The strict statement](https://github.com/aeyakovenko/svm-antt/blob/90261624c620b1c05d3aac28af4a7453715ad86b/src/sBPF/CorrectS.antt#L618-L630) concerns the specified compiled module, entry, Clock, well-formed state, op byte above 2 and modeled budget of at least 30,100. Its [documented accounting](https://github.com/aeyakovenko/svm-antt/blob/90261624c620b1c05d3aac28af4a7453715ad86b/docs/sBPF.md#L393-L420) covers syscall and CPI charges while leaving per-instruction metering open. This bound is sufficient under those premises. It establishes no minimum Solana transaction cost.

Our subset charges individual instructions and excludes the host needed for those handlers. First identify the same bytes, state, version, effects, fault precedence, meter and unsupported features. Keep instruction cost and host charges on one explicitly related budget before making any combined claim. Adding two published numbers would skip this obligation.

Use Insurance CancelWithdraw (op 5) as a possible first consumer and RequestWithdraw (op 4) as a reuse test. Keep the model, ordered byte writes, compiled program, VM effects and transaction commit in separate rows. See the [proposed bridge](PERCOLATOR.md). A portable independent reproduction or precisely scoped missing lemma would be a useful contribution. No upstream posting or dependency change is authorized.
