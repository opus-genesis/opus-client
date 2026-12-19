# The Cost of One Instruction

**OC-M1 · Proposed replay case · No new measurements.** Inspect the [input and prediction file](case.json). The control is taken from the [existing smoke case](../../tools/svm-smoke.py#L66-L70). The other budgets exercise the boundary around the final instruction.

[Walk the instruction bytes](../../machine/README.md) · [Inspect the premises](../../proofs/README.md) · [Explore the proposed view](../../product/README.md)

The program starts with r1 pointing at a 16-byte zeroed writable stack. Its four instructions are

```asm
mov64 r2, 0x1234
stxdw [r1 + 8], r2
ldxdw r0, [r1 + 8]
exit
```

Hold everything except the initial signed compute budget fixed. In this subset a positive budget is required before each instruction, including exit. The program counter starts at zero. The Lean observer gets one more unit of fuel than the nonnegative budget. There are no call frames.

| Initial CU | Last completed operation | PC | Stack word at +8 | r0 | Remaining CU | Predicted VM outcome |
|---:|---|---:|---|---|---:|---|
| 2 | Store | 2 | 0x1234 | 0 | 0 | Out of compute |
| 3 | Load | 3 | 0x1234 | 0x1234 | 0 | Out of compute |
| 4 | Exit | 3 | 0x1234 | 0x1234 | 0 | Success |
| 5 | Exit | 3 | 0x1234 | 0x1234 | 1 | Success |
| 20 | Exit | 3 | 0x1234 | 0x1234 | 16 | Success, historical control |

### The one-byte test

For three and four units, all **120 state bytes** should match. These are 8 bytes of remaining CU, 8 of PC, 88 of registers and 16 of stack. Heap and input are empty. The Rattle [driver](../../native/svm/cli/src/main.rt) returns a hex line. Decode it first. Byte 0 of the resulting 121 bytes should differ, from `01` to `00`. The host process can return status zero in both cases. The [Lean observer](../../harness/lean-oracle/Oracle/Main.lean) emits a name and hex state. Compare its normalized outcome plus all state bytes. Never interpret a successful wrapper as guest success.

This describes VM state before any transaction handling. There is no account commit, rollback, syscall, CPI, wallet or network. The program’s predicted steps are derived from the model. The interfaces expose final observations.

### Reproduction design for an authorized run

Use an independently prepared checkout of the revision in `case.json` and both locally reviewed executables from the [replay recipe](../../harness/replay/README.md). Bind the paths to complete digest and build identities. Record adapter and evaluator revisions separately. For each variant, supply the six entries of `argv` as separate literal strings, including the empty ones, in the listed order. No shell interpolation of data or external commands from evidence files.

For example, in a reviewed Bash session at that checkout, with `CASE` set to the absolute path of this separately reviewed case file, this is the proposed three-unit invocation. The case lives in the planning tree, not the historical test revision.

```bash
text=b7020000341200007b2108000000000079100800000000009500000000000000
header=$(python3 -I -B -c 'import json,sys; print(next(x["argv"][1] for x in json.load(open(sys.argv[1]))["variants"] if x["budget"]==3))' "$CASE") || exit 1
stack=00000000000000000000000000000000
native/svm/bazel-bin/cli/svm_run.verdict "$text" "$header" '' "$stack" '' ''
harness/lean-oracle/.lake/build/bin/lean-oracle "$text" "$header" '' "$stack" '' ''
```

In a measurement, capture each process status and exact stdout independently before running the next observer. Record any verifier refusal, decode refusal, timeout or missing output. Check the two observers at fixed budget and then the budgets within each observer. Compare every predicted field and raw output digest. Never replace the predictions with the measured values.

The JSON is a case specimen only. The content identity of each of the three earlier design inputs (3, 4, 20) stays unchanged. Budgets 2 and 5 expand the trial to ten observations. A fresh evaluation must reject an omitted outcome byte, changed stack byte, duplicate, missing row and stale binary. Track attempt cost and wall time separately from guest units.

**Return for review** with the [required evidence](../../product/EVIDENCE.md). A failure is a useful finding. A matched example grants no phase, proof or deployment verdict.
