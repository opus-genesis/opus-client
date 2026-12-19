# What reaches the executable?

[Machine](../machine/README.md) · [Worker claim](../native/svm/CLAIM.md) · [Trust ledger](../ledger/TRUST.md) · [Independent reconstruction](REFEREES.md)

Start with a concrete question. If the input bytes are accepted and the command returns a line of hex, what connects that line to the original Lean semantics? The following is a reading order for the submitted argument. Independent evaluation remains outstanding.

| Link | Source to inspect | Boundary |
|---|---|---|
| Bytes → instruction | [list-dec-ok](../native/binding/src/Decode.antt#L257) and [decode_at](../spec/translated/src/LeanSvmJit/Sbpf.antt#L853) | Per-slot decoding. The verifier also constructs a program table. |
| Program → machine step | [Encodes](../native/binding/src/OneStep.antt#L75), [spec-of-rel](../native/binding/src/Init.antt#L72) and [step-ok](../native/binding/src/OneStep.antt#L120) | Requires a v3 table encoding the model program and related states, including region permissions and empty call frames. |
| Steps → halt | [run-ok](../native/binding/src/Run.antt#L43) and [end-to-end](../native/binding/src/End.antt#L34) | The model halt and premises imply the corresponding translated outcome and projected state. Inspect the fuel bound separately from guest charges. |
| State → bytes | [mobs and sobs](../native/binding/src/Obs.antt#L31), [render-mobs](../native/svm/proofs/Vm.antt#L118), [report](../native/svm/src/lib.rt#L475) | The observed state includes CU, PC, registers, stack, heap and input. The outcome precedes those bytes. |
| Library → process | [Command driver](../native/svm/cli/src/main.rt#L38) and [submission](../board/submissions/P0-06.json) | Safety and totality of library functions leave an open question about how the driver connects the calls and stdout. |

## What would close the gaps?

1. **Admission.** Relate the actual [verifier result](../spec/translated/src/LeanSvmJit/Sbpf.antt#L1943) to the model table. State the domain where both accept. Keep one-sided refusals visible.
2. **Run invariant.** Account for the empty-frame premise through every reachable step. Keep saved-frame behavior outside this claim until separately covered.
3. **Driver.** Account for argument order, malformed input, refusals, byte encoding, output failures and process status. An independent reader must detect a swapped region or a lost outcome byte.
4. **Trust.** Report the exact [translation](../spec/TRANSLATION.md), assumptions and checker identities. Both a Lean run and the translated argument refer to the same source semantics. Agreement cannot establish production behavior by itself.

The [referee procedure](REFEREES.md) separates proof reconstruction from replay. The [protected referee](../referee/README.md) retains score authority. Only the owner can change the trust boundary. A green case cannot discharge a universal obligation.
