# Can the next investigation cost less?

A faster engine and a cheaper proof are different achievements. We want to measure both. The first test of accumulated knowledge is whether a new investigator can solve a previously unseen problem with less total effort and the same guarantees.

[Cost model](../docs/LOOP.md) · [Research contracts](../board/PROGRAM.md) · [Independent review](../proofs/REFEREES.md) · [Earlier lessons](../docs/PLAYBOOK.md)

## A proposed experiment

Start from the [eight-byte memory work](../native/binding/src/MemStep.antt). Identify a precise fact that two future consumers could share, such as a region bound or a little-endian observation. First check whether an existing lemma already does the job. A reviewer freezes the next comparable obligations, domains, resource limits, allowed premises and evaluation procedure before anyone sees the held-out tasks.

1. Give comparable workers matched tasks with and without the proposed reusable result. Keep the same model, tools and acceptance tests. Counterbalance assignment across several pairs to estimate task difficulty. Prevent solution leakage between arms.
2. Retain exact statements, provenance, failures and the smallest example that defeated each rejected approach. Separate timeouts and abandoned work from zero-cost successes.
3. Ask an independent evaluator to reconstruct the results, check the premises and replay the controls. Report coverage, completion rate and cost together. A cheaper arm that solves fewer or easier tasks has yet to establish a saving.
4. Count creation, maintenance, retrieval, failed searches, review and rechecking once each. For each resource separately, compare total baseline cost with total reuse cost over the same tasks. Report when cumulative savings first cover the investment, or that they never did. Do not add hours, tokens and compute units together.

The [historical ledger](../notes/costs.tsv) can suggest questions. Its trend alone cannot establish causation. The [machine index](../machine/map.json) is itself a candidate for this test. Can a new agent recover the right proof premises with less reading and no lost exclusions?

## Two optimization targets

| Change | Hold fixed | Reject the claim if |
|---|---|---|
| Faster execution of identical guest bytes | Version, inputs, fault order, metering and all required state effects | A host optimization lets the [original program](../cases/one-instruction/README.md) exit successfully at three units |
| Smaller or cheaper guest program | An explicit application contract including permitted failure changes | A comparison silently drops changed registers, charges or outcomes |

Only compare cost after the required behavior is established. Keep candidate generation separate from the evaluator and retain rejected cases for regression testing.

## Beyond a single program

[Upstream research](ECOSYSTEM.md) points to a possible [CancelWithdraw and RequestWithdraw study](PERCOLATOR.md). Trace the same artifact from an application promise through serialization, emitted bytes, instruction charges and runtime commit. A gap between the machines' metering rules is a research question. Evidence for a fragment cannot stand for a whole handler. This study remains deferred.
