# Reading an execution claim

The first question is “which observation establishes this statement?” A successful tool invocation is compatible with a failed guest program. A proof can check under premises that do not apply to this run. An organization may postpone acceptance even after technical review.

| Question | Minimum evidence | When evidence is missing |
|---|---|---|
| What was requested? | Stable case family, immutable variant, exact program, initial machine and budget, semantic revision | Keep the question unresolved |
| What was admitted? | Separate decoder, verifier, and environment decisions per observer | Record refusal, unsupported behavior or unknown explicitly |
| Did the wrapper work? | Process status, exact output bytes or digest, stderr identity and timeout | Record collection error or missing output |
| What did the guest do? | Decoded outcome, remaining compute, PC, registers and observable regions | Record incomplete observation if any required field is absent |
| What matched? | Named population, ordered identities, counts by admission, field mask and mismatches | Zero eligible cases means an undefined rate |
| What was proved? | Statement, dependencies, effective assumptions, checker and artifact, admitted domain | Keep the missing implication open |
| Who evaluated it? | Independent evaluator identity, recipe, exact artifacts, controls, scope and verdict | Keep the verdict absent |
| What was accepted? | Separate governing decision with scope and authority | No authority inferred from activity or silence |

## One case, several identities

Use the [four-instruction example](../cases/one-instruction/README.md) as a concrete specimen. For the existing replay convention, hash the six lowercase hex arguments in order, joined by one NUL byte between arguments. Empty arguments count. A stored digest of a raw input field covers its decoded bytes. These identities answer different questions.

Record the execution source separately from the commit submitting evidence, the revision observed by a reviewer, and the evaluator version. A claim about a binary needs its full digest and a build record connecting it to its inputs. The board context binds pins, card and direct parent evidence. It omits, among other things, actual executable bytes and the comparison implementation.

## One observation at a time

OC-M1 proposes a local folder of data, readable without the originating worker. Preserve the original case and its predictions. An experiment declares the case digest, semantics, comparison rules, the exact Rattle and Lean builds, and the ten expected input–observer pairs before capture. Give each attempt its own identity. A worker or a filename cannot redefine the experiment.

| Moment | Preserve locally |
|---|---|
| Before launch | Experiment and attempt IDs, input ID, exact ordered arguments, expected observer, approved source and build, semantic pins, decoder revision and immutable executable identity |
| On return | Actual executable identity, admission, process status or timeout, exact stdout and stderr artifacts with digests, cost and any missing outputs |
| After decoding | Raw artifact references, guest outcome, available state fields, unavailable fields, comparison mask and any decoding error |
| On review | Separate references to any proof, its applicability and assumptions, independent evaluator, technical scope and verdict. Leave absent evidence explicitly unknown. |

Write each attempt privately. Make the raw output durable and verify its digests before publishing a complete record atomically. Retain interrupted attempts as incomplete. A crash between writing bytes and publishing the record cannot create a complete observation. Readers verify the referenced bytes again on import. Data records contain no executable instructions.

Count distinct required pairs with eligible evidence. Retrying a pair never fills another slot. Preserve repeated identical observations without double counting. Conflicting eligible observations block a verdict until reconciled. A well-formed out-of-compute result counts as a guest observation. A refusal or timeout explains a missing comparison. Report attempts, captured outcomes, comparable pairs, agreement with predictions and independent evaluation separately.

Use the [receipt relationship](../proofs/REFEREES.md#can-the-two-receipts-be-joined) for each claimed proof link. Predictions remain readable even when no binaries are installed.

## Comparison discipline

Rattle’s observation uses a numeric code and a byte string. Lean prints a name and the encoded state. Preserve each wire format. Map to an agreed outcome before comparing the remaining fields. Keep process failure separate from a well-formed guest fault. The [development harness](../harness/replay/README.md) documents a narrower comparison for Firedancer including special handling of compute exhaustion.

Measure guest units, wall time, build time, agent effort, failed attempts and independent review separately. Timestamps and durations need not repeat. The deterministic observation must. A changed semantic pin, field projection, corpus, proof assumption or evaluator requires an applicability review. Preserve the historical claim and issue a new scoped observation.

## Minimal handoff

Send a case ID, content references, the precise scope, available evidence, missing facts and the next question. References can replace copied context only if the receiving agent can retrieve the same artifacts and reconstruct the limitations. Test recovery without the prior transcript. Approval records, funding, private logs and sensitive findings stay outside public examples. See [independent evaluation](../proofs/REFEREES.md).
