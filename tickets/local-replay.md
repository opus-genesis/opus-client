# local-replay

Status: claimed
Owner: designated-author
Claimed: 2026-12-19
Branch: local-only
Phase: 0

## What

Build one private, offline answer to a question. **Did this four-instruction program exit, and which evidence establishes the answer?** A fresh reader should be able to reproduce the comparison and name every missing observation. Deliver an author prototype for review.

This is a single, nonrenewable exception to P0-09 for the founder-designated author, with one writer and read-only reviewers. The [owner decision](../notes/owner-decisions.md) governs. A public checkout grants no authority. The assignment requires the founder's direct handoff naming this ticket and the exact integrated commit on `main`. The reservation here replaces the usual worker claim and push. There is no second queue. The report and the stopped board stay in place.

## Start here

1. Record the founder-supplied commit, session start and deadline in UTC in a private work log. Use **one 16-hour window** from the first authorized start. Resume with the original deadline. Never renew on restart. If start or authority cannot be established, stop and ask the founder.
2. Inspect a fresh, isolated copy of that commit. Verify the path and contents of [the case](../cases/one-instruction/case.json), [the evidence design](../product/EVIDENCE.md) and [the replacement control](../product/INTEGRATION.md#replacement-control). The case ID is `opus-client/store-load/v2`. Its five inputs and predictions are frozen. The design baseline is [b5883ce](https://github.com/opus-genesis/opus-client/tree/b5883ce289d25365c0dc314dbef066f3b5a67953). The historical source named in the case is [89a39df](https://github.com/opus-genesis/opus-client/tree/89a39df3607163384039baca7c2ff38d49e9d187). Record each role separately. The final historical run's exact revision remains unknown.
3. Keep the existing checkout, preservation snapshot and private original results read-only. One writer may create a **new private directory outside the checkout** for prototype source, tests, reviewed observer copies, scratch evidence, reports and reproduction instructions. Inspect existing local binaries before use. Record full digests and known build provenance. Never substitute candidate artifacts for independent evidence. An unknown build link stays unknown.
4. Use existing authorized capacity only. No new spend, live service, remote write, publication, scheduler, infrastructure change, dependency changes, system installs, credential changes or access to the independent evaluation environment. No change to tracked code, tickets, protected inputs, assumptions, referees, gates, results or scores. The normal sync, claim, checkpoint push and close procedures do not apply to this private assignment.

## Divide the work

Only the author writes files or runs the prototype. Reviewers inspect scoped inputs and return findings to the author. They do not issue independent verdicts. Use as many distinct reviews as the available pool supports without duplicating an assignment.

| Review | Question to answer | Return |
|---|---|---|
| Provenance | Which executable actually ran? | Identity chain and every unresolved edge between source, build, proof and replay |
| Machine | Where does execution stop under each budget? | Admission, fuel, signed compute, outcome and observable fields by observer |
| Recovery | Which observations survive interruption or replacement? | Failure cases, expected missing cells and deduplication rules |
| Admission | What connects byte decoding to the admitted program? | Smallest missing statement, premises, existing lemmas and a discriminating test |
| Driver | What connects the executable to the functional theorem? | Unproved wiring, exact source locations, candidate proof steps and costs |
| Developer experience | Can a new reader reconstruct the answer offline? | Confusing claims, missing inputs and a proposed minimal interaction |

## Work backwards from the deadline

| Elapsed | Writer's checkpoint |
|---|---|
| 0–2 h | Freeze inputs, identify observers and limits, design private attempt records. Confirm the report still blocks the ordinary queue. |
| 2–7 h | Produce a local CLI for capture, inspection and comparison. Use only the five pinned variants and the two reviewed local observers. Record each attempt durably before aggregation. |
| 7–11 h | Interrupt, resume and exercise negative controls. Keep synthetic data isolated and explicitly labelled. |
| 11–14 h | Produce a human report and machine-readable equivalent. Incorporate both proof investigations. |
| 14–16 h | Reproduce from a clean private directory. Audit the archive and return it privately to the founder. Stop early when complete. |

## Done when

- The package contains source, tests, exact offline commands, a manifest, costs including failed work, separate attempt records, a five-by-two comparison and two proof notes. Record actual elapsed time. Mark unavailable cost or provenance fields unknown.
- Each attempt binds the case, variant, exact inputs, semantics, observer, full executable digest **before execution**, immutable copy, post-run identity check, attempt ID, process status, admission, raw output, decoded guest outcome and state, plus proof applicability and evaluation status. Capture failures too. Persist by atomic publication of a completed record. An interrupted write cannot count. A digest change quarantines the affected attempt.
- Show Rattle and Lean at 2, 3, 4, 5 and 20 CU. Pass the six literal arguments including empty strings. Compare outcome and all 120 normalized state bytes. Test whether 3 and 4 CU differ only at byte zero of the 121-byte observation. Record disagreements. Missing, rejected and incomplete cells stay visible. A successful process cannot stand in for guest success.
- Tests cover process success with guest exhaustion, missing outcome, altered input, missing or changed binary identity, interrupted capture, repeat import and missing independent review. In the synthetic replacement test, nine matching cells plus a stale Rattle A record, even twice, leave **Rattle B at 3 CU missing**. Retain A. Only an eligible B record fills the gap.
- An unfamiliar reader can reconstruct the result without conversation history or a coordinator. Nothing in this package states that a referee accepted a result, the production network agrees or a milestone completed.

## Stops and return

If inputs or observers cannot be established, skip affected execution, identify the missing condition and continue only unaffected prototype, synthetic tests and read-only analysis. Preserve unexpected outcomes privately. Do not bootstrap, patch observers, reinterpret a mismatch or weaken a criterion. Stop on an authority conflict, resource exhaustion or deadline. Return the exact revision, manifest digest, counts, open issues and next decision privately. The founder decides any integration. OC-M0, acceptance, release, further implementation and Phase 1 remain separate decisions.
