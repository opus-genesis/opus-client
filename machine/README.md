# Machine map

**Why can the same program leave the same register and stack value but fail?** In this subset the machine checks its signed compute balance before it executes the next slot. An exit costs one unit. The [four-slot case](../cases/one-instruction/README.md) reaches its exit with nothing left at budget three and one unit left at budget four. These are model predictions.

[Source index for agents](map.json) · [Conditional claims](../proofs/README.md) · [Observer design](../product/README.md) · [Original design](../docs/DESIGN.md)

## Follow the bytes

The offsets are relative to the start of the 32-byte program. The state changes below assume admission and enough compute for that slot.

| Offset | Eight input bytes | Intended effect | Interpreter | Relevant relation |
|---|---|---|---|---|
| 0 | `b702000034120000` | Write `0x1234` into r2 | [Move](../native/svm/src/lib.rt#L245) | [movi-ok](../native/binding/src/StepRel.antt#L121) |
| 8 | `7b21080000000000` | Store r2 in stack bytes 8–15 | [Store](../native/svm/src/lib.rt#L196) | [stx-ok](../native/binding/src/MemStep.antt) |
| 16 | `7910080000000000` | Read that word into r0 | [Load](../native/svm/src/lib.rt#L172) | [ldx-ok](../native/binding/src/MemStep.antt) |
| 24 | `9500000000000000` | Halt successfully if the exit can execute | [Charge before execution](../native/svm/src/lib.rt#L318-L334) | [exit-ok](../native/binding/src/OneStep.antt#L28) |

The two paths meet at PC 3. The [outcome encoder](../native/svm/src/lib.rt#L462-L479) writes the decisive byte first. At budget three the code should be `01` for exhaustion. At four it should be `00` for success. The last 120 decoded bytes should agree. The [observer](../harness/lean-oracle/Oracle/Main.lean#L72) uses a different wire format. Compare named outcomes and the agreed state projection. A final state cannot reconstruct a measured trace.

## Explore the rest of the subset

The [index](map.json) connects all **15 opcode bytes to 14 instruction forms** in the [decoder](../native/svm/src/lib.rt#L356-L380). Both `0x95` and `0x9d` select `Exit`. Lookup by byte first. Each row points to the decoding arm, execution arm, decoder lemma, step shape and relation. Follow `lookups` for the cross-cutting rules and `obligations` before relying on the link. The [coverage notes](../native/binding/COVERAGE.md) describe the premises, failures and exclusions.

Use paths relative to the repository root at the source revision in the index. Strip the line fragment before checking the Git blob. The case and review documents live alongside the index in the planning revision. The case carries its own source identity. If a dependency changes, use the archived source for the old question and review the affected relationships for the new one. A missing entry means the index has no answer.

The index records where arguments live. It supplies no new proof, authorization or conformance verdict. [PINS](../PINS) fixes the tools and [the trust ledger](../ledger/TRUST.md) records assumptions. Run nothing from a record.
