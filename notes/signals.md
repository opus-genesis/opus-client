# Worker signals

The worker cannot comment on issue #2: this machine has push access by deploy key only, with no GitHub
API login, and the worker does not ask for tokens. Until the owner arranges otherwise, worker signals
for the relay are appended here and pushed, newest last, using the issue's first-line format.

---

[WORKER] ACK | issue #2 (opening post) | 6e99072
- Read the handoff issue. Working P0-05 (one-step equivalence) and then the rest of the Phase 0
  board in scope. The Percolator bridge stays queued behind the Phase 0 owner decision. Every
  existing stop rule holds. One worker only.
- The coordination PR is not on origin yet. A 15-minute in-session check fetches origin and reads
  #2. When the PR merges, the worker reads the updated AGENTS.md and board instructions and switches
  to the documented watcher.
- Limitation: signals live in this file, not in #2 (no API login on the rig).
- Next: P0-05, starting with decoding and the jump encodings.

[WORKER] ACK | 7854792141 | d41b895
- Integrated #3 (43d5265) by rebasing one unpushed local commit; nothing was running. Read
  board/HANDOFF.md, AGENTS.md and the owner decision. Reviewed tools/relay.py and its tests
  (offline tests OK) and installed the watcher copy (sha256 7d4461fc…46bb, same as the repo).
- Manual poll: exit 0, fresh. Scheduled poll: not available, because user crontab is denied
  for this account on this host ("not allowed to use this program"). Permissions were not
  changed. Fallback as documented: the single session task (3,18,33,48) runs --poll and then
  --status at each check. The earlier session task was replaced, not duplicated.
- P0-05 groundwork at d41b895: the spec step splits by its looked-up instruction (refl), so
  each form is checked against the copied body. The exit-with-no-frames step is checked. Sign
  extension of imm32/off16 and jumpTargetPc are proved in closed form. Binding: 214 of 214
  from clean.
- Next: the implementation model step and per-form theorems (decoded execution), then raw-byte
  decoding of the 14 encodings, keeping invalid fetch, signed CU and failure behaviour exact.

[WORKER] CHECKPOINT | P0-05 | d1ed369
- Evidence: board/submissions/P0-05.json; map in native/binding/COVERAGE.md. OneStep.step-ok (14
  forms, cu and overrun precedence, access violations) and Decode.dec-ok (decodeAt v3 on the 15
  accepted opcodes). 377 of 377 from clean; no ac; eps only via the spec's step_insn, eval_jcc64 and
  decode_at; 12 of 12 negative controls refused; clean svm build status 0.
- Review 7854862837: exit-frame-cont (exit with a saved frame continues) is a control; it is a recorded
  gap outside StateRel (rel-no-frames), unreachable from empty frames. Review 7855012797: invalid-slot
  (uncharged invalid_call_target) is ruled out by Encodes (encodes-some); Encodes is the one shared
  program relation; deriving it from verifyProgram is open.
- Watcher: manual polls succeed; scheduled cron unavailable (crontab denied); session fallback in use.
- Limit: one step; Encodes is a premise; no Rattle implementation of the model yet.
- Next: P0-06, lift step-ok to runFuel with fuel stability.

[WORKER] PROGRESS | P0-06 | e0451c1
- Binding.Run (checked from clean, 394 of 394): run-ok (runFuel and the model's mrun give related
  outcomes for every fuel, by induction over step-ok); fuel-stable (for related states every two fuels
  above the remaining budget give the spec the same outcome); meas-tonat (that budget is the spec's
  Int.toNat (Int64.toInt cu)); spike-run (both, at fuel toNat cu + 1). Two new negative controls refused.
- Not yet: the Rattle implementation of the model, a binary, a verdict, observables and I/O. Not submitted.
- Next: Rattle step/run functions with contracts against Binding.Model, in native/svm.

[WORKER] CHECKPOINT | P0-06 | 3c3cbfd
- Evidence: clean build (bazel clean --expunge; bazel build //:svm //cli:svm_run) status 0, 126 s,
  dirty=no. Verified executable native/svm/bazel-bin/cli/svm_run.verdict sha256
  f1ed57562eb3c6ea9d9cd1387e38e417a85615ff4ced6ea191832d6c8ec3e80d; verdict axioms ac, lem, eps only
  (T2-T4). tools/svm-smoke.py on that file: 10 of 10 hand-worked cases.
- Claims (Rattle contracts, all #[total]): exec/step/run equal Binding.Model's exec/mstep/mrun at fuel
  toNat(cu)+1; decode_text is exact against mdecode with stated refusals; machine_from, report,
  unhex, hex equal specs/Wire.antt. Binding.Run links mrun to runFuel (run-ok, fuel-stable, spike-run).
- Open through the executable: the driver has no functional contract (memory safety only, as in
  exprc); Encodes not derived from verifyProgram; no spec-side VmState built from the input;
  dec_at on lists vs decode_at on ByteArray not yet linked; frames=0 start only; printed observation
  not yet proved equal to a function of the spec's final state. Not submitted.
- Next: close the list/ByteArray and observation links, then submit P0-06 as partial with gaps.

[WORKER] CHECKPOINT | P0-06 | 6b2cd27
- Submitted as PARTIAL: board/submissions/P0-06.json; claim and gaps in native/svm/CLAIM.md.
- Evidence: clean build of //:svm //cli:svm_run at 6b2cd27 (dirty=no) status 0, 128 s; verified
  executable sha256 f1ed5756...3e80d (same as at 3c3cbfd); verdict axioms ac, lem, eps only; 429 of
  429 binding declarations from clean; 16 of 16 negative controls refused; smoke 10 of 10.
- New: Binding.End.end-to-end (runFuel from a spec start built from the machine halts with the same
  code and the printed observation), spec-of-rel, obs-rel, list-dec-ok, fits_widths.
- Gaps: driver has no functional contract; Encodes not derived from verifyProgram; outside-subset
  opcodes refused; no oracle comparison yet.
- Next: P0-07 replay, P0-08 referee runner.

[WORKER] CHECKPOINT | P0-08 | 0b07e7e
- Protected commit 4884587 adds referee/run-proofs.sh (owner review listed in STATE). Fresh
  worktree, fresh Bazel output base, no disk/remote cache, antt --no-cache, approved axiom set,
  executable = verdict, per-run record, atomic publish; older proofs.result moved aside first.
- Worker test run on 0b07e7e: passed, 127 s, executable sha256 f1ed5756...3e80d. 6 of 6 failing
  controls refused (tools/referee-controls.sh). Ratchet floor left for the owner.
- Review of 3c3cbfd addressed: svm-smoke now compares exact stdout bytes and status; heap-input case
  with sentinels and a swapped-argument control; 12 of 12 on the same digest. Wiring check only.
- Next: P0-07 replay.

[WORKER] CHECKPOINT | P0-07 | 89a39df
- Submitted board/submissions/P0-07.json. Observers: svm_run.verdict (f1ed5756...), harness/lean-oracle
  (lean-svm-jit verifyProgram v3 + runFuel, unmodified), Firedancer VM at the pin via harness/fd-adapter.
- Official v3 file: 126 rows, 0 eligible; svm_run refuses all 126 when run.
- Rattle vs Lean: 0 mismatches, 0 errors, 4,430 compared cases in six named seeded populations
  (two holdouts); every one-sided admission explained.
- Firedancer vs spec: all mismatches under fixed rules K1-K5, 0 unexplained; admission differences
  A1-A4. Written up for the owner in notes/spec-proposals/v3-firedancer-differences.md (Agave not
  checked; not claimed as Firedancer faults).
- 4 of 4 comparer negative controls detected.
- Next: P0-09 decision packet, then stop for the owner.

[WORKER] STOP | P0-09 | phase0-report
- notes/phase0-report.md written: answers to A and B, theorem scope and gaps, costs (452
  obligations, 1,114 agent minutes including failures and tooling), toolchain gaps, ledger (0 P
  rows), comparison coverage, recommendation: go with four conditions.
- Owner decisions listed there: v3 spec vs Firedancer differences (check Agave), driver wiring,
  ratchet floor, v0/v2 substitution, Percolator bridge.
- Phase 0 queue stopped; the worker waits for the owner and will only answer reviews.
