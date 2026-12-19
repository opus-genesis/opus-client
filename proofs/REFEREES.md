# Independent evaluation · OC-M0

**Proposed commission, awaiting a separate owner decision.** The [Phase 0 report](../notes/phase0-report.md) remains the stop. This procedure explains the evidence to request. It appoints no referee and changes no protected runner, score, floor or acceptance rule.

## Freeze the question

Evaluate the research snapshot, keeping four roles separate.

| Reference | Purpose |
|---|---|
| `89a39df3607163384039baca7c2ff38d49e9d187` | Candidate for a fresh reconstruction of the P0-07 experiment. The original final runs did not capture their source SHA. This is the attributed tree, committed shortly afterwards. |
| `c6b376d1ee25f5124b2eb5ac4a6645d877d8a588` | Commit containing the [P0-07 submission](../board/submissions/P0-07.json). |
| `0b07e7e84f7f49ce5972a1042fb59da52e9d77e7` | Worker exercise of the proof runner in [P0-08](../board/submissions/P0-08.json). |
| `1b860a08b2c2a7297627dbd92f9dc2e7f640207c` | Completed feasibility ticket and historical board snapshot. |

Before running, identify the approved evaluator revision and hash independently of the candidate. Review the diff of the runner, build definitions, inputs, trust ledger, masks and controls. The same account or a different host by itself establishes no independence. The candidate author must not choose the pass conditions after seeing results or accept the submission.

## Two separate receipts

1. **Proof rebuild.** Use an independently provisioned Linux environment qualified against [the host checks](../referee/check-host.sh). Verify all checkouts and toolchain artifacts against the approved pins. The [runner](../referee/run-proofs.sh) links an existing vendor tree even in a fresh worktree. Do not import the worker's build caches, result files or executables as the reference. Review the effective build flags and bootstrap evidence. Record source, runner, compiler, checker, theorem and executed binary identities, command statuses, reached assumptions, clean time and failures. Compare the executable to its verdict copy. Test empty, failed and stale results under the protected procedure.
2. **Replay.** Independently regenerate each of the six P0-07 populations under the reviewed recipe. Record generator revision, seeds, ordered input identifiers and complete digests. Report both admissions, one-sided refusals, dual refusals, errors and comparisons per population. Record outcome and available fields for every observer. Check the comparator controls. Separate the narrower Firedancer comparison. Recompute official eligibility on its own denominator. A proof rebuild cannot supply this receipt.

For a separately commissioned reconstruction the existing command forms, **after source review and preparation**, include

```sh
referee/run-proofs.sh 89a39df3607163384039baca7c2ff38d49e9d187
python3 -B harness/replay/replay.py list
python3 -B harness/replay/replay.py control
```

The proof runner resolves the supplied candidate. The replay commands use the **current** checkout and its local binaries. Run them in an independently prepared checkout of the intended source. Verify tool and binary identities before each receipt. Listing and controls alone do not run the populations. Follow the pinned [replay recipe](../harness/replay/README.md) for the populations and official comparison. Preserve raw evidence privately. Record failures without overwriting earlier runs.

## Return to the owner

- For each claim, give exact scope, inputs, unsupported cases, comparison fields, result, costs, artifacts and open obligations. A mismatch is a finding for review. Keep any potential client fault private.
- Preserve the reported 4,430 jointly admitted comparisons as a worker claim. The 126 official v3 rows had zero eligible cases. The target remains unmet. No replacement suite is approved.
- Do not label named holdouts blind without evidence of when they were frozen and inspected. Reconcile the two reported holdouts with three population names containing “holdout”. The state record dates the 12-row scoreboard before the three inherited permissions. Preserve that history and check the current 15 ledger rows independently.
- Missing per-case historical result digests, an incomplete historical test-binary identity and an unrecorded adapter link invocation remain unknown. A fresh receipt belongs to a new run.
- Report which premises still separate the machine theorem from the executable and the deployed runtime. Keep Agave adjudication, fixture substitutions, driver trust and ratchet initialization with the owner. A successful ratchet check without a floor proves no improvement.

The [protected referee documentation](../referee/README.md) remains authoritative for official scores. A planning review, a local checker and an agent's account of a successful build cannot promote one.
