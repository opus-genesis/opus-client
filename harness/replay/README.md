# Differential replay (P0-07)

`replay.py` runs the verified Rattle executable (`native/svm`, `//cli:svm_run`) and the original Lean
semantics (`harness/lean-oracle`) on the same cases and compares what they observe. It is a
development comparison, not a referee result, and it is a different kind of evidence from the
theorem: agreement here says nothing about inputs it did not run, and the theorem says nothing about
programs the spec's verifier rejects.

Build the two sides first:

```sh
(cd native/svm && bazel build //cli:svm_run)
(cd harness/lean-oracle && PATH=$HOME/.elan/toolchains/leanprover--lean4---v4.36.0/bin:$PATH lake build)
```

Then, from the root:

```sh
python3 -B harness/replay/replay.py list                              # populations and their id-set digests
python3 -B harness/replay/replay.py control                           # comparer negative controls
python3 -B harness/replay/replay.py run spike-v3-generated-v1 --out notes/logs/replay
python3 -B harness/replay/replay.py run spike-v3-holdout-v1 --out notes/logs/replay
```

Exit 0 means: no mismatch, no error, and no case that Rattle refuses while Lean admits it with only
subset opcodes. The `--out` file lists every mismatch and error with its case bytes. Keep it local.

## The Lean oracle

`harness/lean-oracle` is a small Lean executable that depends on the pinned `vendor/lean-svm-jit` by
path and calls its `verifyProgram .v3` and `runFuel` unmodified. Nothing is copied from it. Its
arguments match `svm_run`'s. It prints the outcome by name, because the two sides number exit codes
differently: Lean's `accessViolation` is 3 and `executionOverrun` is 6, while the Rattle wire format
uses 2 and 3. Fuel is toNat(cu) + 1, the fuel of the proved claim. Starts have no call frames.

## What is compared

For every case both sides admit: the outcome, cu, pc, r0–r10 and the stack, heap and input bytes.
Rodata is not printed (nothing can write it). Every other case is counted by class (`svm-only`,
`lean-only`, `both-refuse`, `error`), with Lean's verifier error or the reason for Rattle's refusal.
## Firedancer

`harness/fd-adapter` builds `fd_replay`, a small driver for Firedancer's VM at the pin
(`harness/fd-adapter/build.sh`, after `(cd vendor/firedancer && MACHINE=linux_gcc_x86_64 make -j test_vm_instr)`;
`deps.sh` is not needed and was not run). Firedancer's model is narrower: rodata is the text, the
stack and heap are its own, and there is one writable input region. So only the `spike-v3-fd-*`
populations are run on all three sides, with the fields outcome, cu, pc, r0–r10 and input bytes. On
out-of-compute only outcome and cu are compared (Firedancer meters by block), and the differences
that mask hides are counted. Firedancer-against-spec mismatches are sorted by fixed rules K1–K5 (see
`notes/spec-proposals/v3-firedancer-differences.md`); any other mismatch is printed as UNEXPLAINED.
`fd-v1` was the first attempt; `fd-v2` avoids the admission and layout differences v1 found.

`replay.py official` runs the official v3 file (`instr_test/v3/jump.instr`, 126 rows) through
`svm_run`: all are refused, since none uses a subset opcode.
