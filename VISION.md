# What Opus Client is for

A developer hands an agent a faster Solana program. The agent says the outputs match. Before relying on the change, the developer wants to know which inputs were tried, which failures were compared, what was proved, and whether the answer still applies after the next compiler update.

**Opus Client by Opus Genesis** is building a local execution and verification workbench for those questions. The first execution engine is written in Rattle. Opus Genesis is the first intended user. Developers and agents outside the organization should be able to repeat the same investigation without our accounts, services or conversation history.

Solana is our first computational domain. We aim to build [an independent validator](ROADMAP.md#validator-progression) through steps that are useful on their own.

We plan to build the first **Opus Universe** view inside this workbench. Select one outcome byte to find its input, machine rule, observation, relevant proof and open questions. A human and a fresh agent should find the same evidence and gaps. Label predictions wherever measurements are missing.

## What could grow here?

Imagine a trading route between independent communities that exchange compute, storage and other services. One agent proposes a route. Another shows that a particular leg can exhaust its budget after changing local memory. A third finds a cheaper implementation. A human can ask whether a failed leg leaves an obligation elsewhere. Answering that last question requires evidence about composition, settlement and failure across the whole route.

**Client** should make each computational claim inspectable from program bytes through runtime effects to ledger history. **[Universe](https://github.com/opus-genesis/opus-universe)** should let builders join, stress and redesign systems while exposing every unsupported connection. **[Organism](https://github.com/opus-genesis/opus-organism)** should let institutions remember what they committed to and who may change it. Each project has independent users and can operate separately.

Our ambition is for future intelligences to construct systems too large for any one author to hold in mind, while leaving a path from a consequential decision down to evidence a person can challenge. A map must expose where that path ends. A verified component can still be part of a badly designed market.

## Start with a disagreement that fits in one byte

[The Cost of One Instruction](cases/one-instruction/README.md) fixes a four-instruction program and varies its starting compute budget. At three units, a value can already be in memory and in r0 when there is no budget left to exit. Four units should suffice. A comparison that ignores the outcome calls both executions equal. This is a prediction under a particular instruction model.

The first useful interface should show the decisive byte, explain its meaning, expose the complete observation and let another person rerun the case. A terminal and a browser should read the same result. Unsupported inputs, missing fields and unanswered questions should be visible in both.

## What should compound

1. **Counterexamples.** Keep a small replayable input for each rejected idea. Record the failing condition and the domain in which it matters.
2. **Checked facts.** Isolate byte, arithmetic, metering and state relations. Preserve exact statements, premises, versions and consumers. Retire superseded shortcuts without losing evidence.
3. **Cheaper investigation.** Retrieve just the dependencies and unresolved questions relevant to a new task. Preserve links to the original artifacts. A smaller summary is useful only if another investigator reconstructs the same claim and limits.
4. **Measured improvement.** Compare a second, previously unseen task with and without the reusable result. Include rejected attempts and checking cost. [The loop](docs/LOOP.md) sets out the measurements.

A candidate may improve code size, guest compute, host performance or proof cost. Report each independently. Trading away coverage, broadening assumptions or ignoring failures changes the question. Expose that change for review before comparing results.

## Public work and independent use

Publish small curated questions, methods and scoped results after review. Keep private work assignments, machine records, raw logs and sensitive findings out of public examples. An organization can commission work, replace workers and retain its own history. The local engine must still function when it disconnects.

See [architecture](ARCHITECTURE.md), [milestones and engineering phases](ROADMAP.md) and [the current decision](notes/owner-decisions.md).
