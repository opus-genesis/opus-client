# One case, three readers

A developer asks why their program failed when the returned value looks correct. An agent needs a reproducible input. A reviewer wants to know what someone actually tested. All three should be able to start from [the same five budgets](../cases/one-instruction/case.json).

**Available today** · A [case to inspect](../cases/one-instruction/README.md), a [map of the source](../machine/map.json) and separate [development observers](../harness/replay/README.md). The unified local runner, independent receipts and browser view are proposed.

## The first screen in Opus Universe

Select 3 CU and 4 CU. Show the guest outcome first. Below it, compare the same 120 state bytes. Selecting the one different byte should take the reader to [the encoding](../native/svm/src/lib.rt#L462), [the budget check](../native/svm/src/lib.rt#L318), [the exit relation](../native/binding/src/OneStep.antt#L28) and [the unresolved obligations](../proofs/README.md). The first view can honestly show **predictions**. No moving instruction cursor until intermediate states have their own provenance.

| Question | A useful answer from the current case |
|---|---|
| Did the process finish? | Both process statuses are predicted to be zero. No new execution was recorded. |
| What happened to the guest? | Exhaustion before exit at three, success at four, subject to separate admission. |
| What was proved? | A conditional argument is submitted for the subset. Its applicability to an invocation needs checking. |
| Who checked the run? | Independent evaluation is outstanding. |
| May work proceed? | The owner stop is active. A result grants no authority. |

## Local product sequence

- **Replay.** Fix the case, version and binaries. Capture each attempt separately. Preserve missing runs, refusals, host errors and unsupported fields. A complete grid has five budgets × two observers.
- **Compare.** Change one axis at a time. Show raw identity, projection and differences. A replay at a different budget is a new input. Keep the initial question recoverable.
- **Explain.** Link every claim to a machine rule, observation or proof with its scope. Distinguish the first *observed* difference from an inference about the cause.
- **Explore.** Let a person branch an experiment in [Universe](https://github.com/opus-genesis/opus-universe). A fresh agent with the local records should reconstruct the same comparison and identify the same missing evidence.

[Evidence requirements](EVIDENCE.md) define what survives. The [Organism trial](INTEGRATION.md) tests interruption, replacement and disconnection. Client owns technical interpretation. The coordinator owns assignments and permissions. Neither reader needs a shared service or a live chain.
