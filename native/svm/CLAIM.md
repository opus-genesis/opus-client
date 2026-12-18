# What the svm_run executable is proved to do (P0-06)

Phase 0 research output on a research-preview checker. Nothing here is a referee result.

## The claim, in plain language

For the sBPF v3 subset (add64, sub64, mov64 in immediate and register forms, ja, jeq, jne, ldxdw,
stxdw, exit; opcodes 07 0f 17 1f b7 bf 05 15 1d 55 5d 79 7b 95 9d):

1. **The verified executable.** `bazel build //cli:svm_run` writes `bazel-bin/cli/svm_run.verdict`.
   Its verdict says the program is memory safe and free of undefined behaviour, using only the
   axioms ac, lem and eps (ledger T2–T4).
2. **The library functions the driver calls** are `#[total]` (they terminate and never panic), and
   their contracts say:
   - `unhex` and `hex` are exactly `specs/Wire.antt`'s `unhex` and `hexs`.
   - `machine_from` builds exactly `Wire.mk` of the header and region bytes, or refuses exactly
     when the header is not 140 bytes.
   - `interpret` refuses the text exactly when `Vm.Refused` holds (its length is not a multiple of 8,
     or some slot is not a well-formed instruction of the subset), leaving the machine untouched.
     Otherwise the text decodes to a program P (`Vm.Decodes`), and the model's run of P from the
     machine with fuel toNat(cu) + 1 halts with the returned code on the final machine.
   - `report` is exactly `Wire.render`: the exit code's byte, then `Binding.Obs.mobs` of the final
     machine (`render-mobs`).
3. **The link to the specification** (`Binding.End.end-to-end`). Take any v3 `VerifiedProgram` whose
   instruction table encodes P (`Binding.OneStep.Encodes`), and any machine the crate builds (all of
   them are in range: `fits_widths`). Start the spec from `Binding.Init.spec-of` of that machine:
   the same registers, pc, cu bits and regions, and no call frames (`spec-of-rel`).
   - Whenever the model's run halts with code c on M', the spec's `runFuel` with fuel
     toNat(cu) + 1 halts with the same code c on a state s'.
   - What s' shows (`Binding.Obs.sobs`: cu, pc, r0–r10, and the stack, heap and input bytes) equals
     what the executable prints after the code.
   - Every larger fuel gives the spec the same outcome (`fuel-stable`).
4. **Decoding** (`Binding.Decode.list-dec-ok`, `dec-ok`). Each slot the Rattle decoder accepts is
   what the spec's `decodeAt v3` returns on the same bytes as a `ByteArray`.

## Gaps through the executable

- **The driver's own wiring.** `cli/src/main.rt` is `#[unconfined]` and has no functional contract
  (as in Rattle's exprc CLI). The proofs do not show that it passes each library result to the next
  call, prints the report and exits with the stated status. That rests on reading its roughly 40
  lines and on `tools/svm-smoke.py`.
- **Admission.** `Encodes prog P` is a premise. It is not yet derived from `verifyProgram v3 text`.
  The pieces are there per slot (`list-dec-ok`), but not for the verifier's tables or its static
  checks. In particular, `step-ok` also covers programs that write r10, which the spec's verifier
  rejects. The executable runs them; whether the spec gives an answer for them depends on admission.
- **Inputs outside the subset.** The executable refuses opcodes outside the 15. The spec accepts
  some of them, such as 0x04.
- **Call frames.** Starts have no call frames (`spec-of`). Exit with a saved frame is never reached
  from such a start (P0-05 review), but that is not proved over a whole run.
- **The run's fuel.** `interpret`'s claim is at fuel toNat(cu) + 1. The spec's answer is the same for
  every larger fuel, so this is no restriction.
- **Trusted base.** T1 (the translation is faithful to the Lean) and T2–T4 (axioms), the Rattle
  compiler and checker (research preview), the linker, and Linux.
