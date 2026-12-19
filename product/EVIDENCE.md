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

## Comparison discipline

Rattle’s observation uses a numeric code and a byte string. Lean prints a name and the encoded state. Preserve each wire format. Map to an agreed outcome before comparing the remaining fields. Keep process failure separate from a well-formed guest fault. The [development harness](../harness/replay/README.md) documents a narrower comparison for Firedancer including special handling of compute exhaustion.

Measure guest units, wall time, build time, agent effort, failed attempts and independent review separately. Timestamps and durations need not repeat. The deterministic observation must. A changed semantic pin, field projection, corpus, proof assumption or evaluator requires an applicability review. Preserve the historical claim and issue a new scoped observation.

## Minimal handoff

Send a case ID, content references, the precise scope, available evidence, missing facts and the next question. References can replace copied context only if the receiving agent can retrieve the same artifacts and reconstruct the limitations. Test recovery without the prior transcript. Approval records, funding, private logs and sensitive findings stay outside public examples. See [independent evaluation](../proofs/REFEREES.md).
