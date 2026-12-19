# Opus Client architecture

The unit of work is an execution question with a fixed input, specified semantics and observable fields. Keep a question reusable across observers. Keep an observation bound to the exact program, observer and run that produced it.

## Where a change belongs

The four directories below organize the work around questions a contributor can answer. Keep one source of truth for every executable, statement and result.

| Area | Owns | Reuses in place |
|---|---|---|
| [Machine](machine/README.md) | Versioned instruction map, state and execution rules | `spec/`, `native/svm/`, `PINS` |
| [Proofs](proofs/README.md) | Relationships, premises, unresolved obligations and evaluation brief | `native/binding/`, `native/svm/proofs/`, `ledger/` and the separately controlled `referee/` |
| [Research](research/README.md) | Comparable experiments, proposed improvements and external model relationships | `harness/`, `fixtures/`, `notes/`, `tools/` |
| [Product](product/README.md) | Case interpretation, local readers and external handoff | `cases/`, typed observations and independent evidence when available |

Build roots, translated files, evaluator paths and historical references stay in place. Existing Bazel mounts, theorem imports and submissions depend on them. The [board](board/README.md) remains the sole engineering queue. The map contains no scheduler, authority or replacement score.

Follow a result in either direction. From `0x95` find the exit rule and its premises. From a disputed outcome trace back through the report encoder, charge and input. When a toolchain changes, recover the original claim at its own revision before asking whether it still holds.

## What exists

| Layer | Existing reference | Boundary |
|---|---|---|
| Specification | [Pinned revisions](PINS), [translation](spec/TRANSLATION.md) | The reference is the pinned lean-svm-jit sBPF semantics. Translation fidelity remains an assumption. |
| Formal model | [AnTT bindings](native/binding/README.md), [coverage](native/binding/COVERAGE.md) | The step argument relates a particular model and encoded program. Read the premises. |
| Execution | [Opus Client interpreter](native/svm/README.md), [functional claim](native/svm/CLAIM.md) | Selected v3 instructions on an x86-64 Linux implementation. Verifier admission and CLI wiring still have open obligations. |
| Observers | [Replay harness](harness/replay/README.md) | Rattle and original Lean compare a defined state projection. The Firedancer adapter has different admission and observation limits. |
| Evaluation | [Referee](referee/README.md), [trust ledger](ledger/TRUST.md) | A clean proof runner exists. Official fixture runners and independent results are incomplete. |
| Research history | [Board](board/README.md), [costs](notes/costs.tsv), [playbook](docs/PLAYBOOK.md) | Planning state, failures and lessons remain separate from technical verdicts. |

## Proposed local flow

```mermaid
flowchart TB
    Q["Case and semantics"] --> A["Admission by observer"]
    A --> R["Rattle execution"]
    A --> L["Original Lean execution"]
    A --> U["Refusal or missing support"]
    R --> C["Typed observations"]
    L --> C
    U --> C
    C --> D["Field comparison"]
    P["Theorem and premises"] --> E["Evidence for review"]
    D --> E
    E --> V["Independent reproduction"]
    E --> W["Local reader and workbench"]
    V --> W
```

The [case specimen](cases/one-instruction/README.md) is data. A future local runner takes reviewed, explicitly selected binaries. A received record cannot supply an executable or authorize an action. A comparison uses two independent axes. Change one budget within an observer, then compare observers at each fixed budget. Preserve both raw identities and normalized fields. Never interpret an absent field as zero.

The workbench reads this evidence offline. It must distinguish predictions, observations, scoped proofs and referee decisions. Showing a trace requires evidence for intermediate states. A final-state comparison supports only a final-state view.

## What may an optimization change?

Freeze the machine version, inputs, budgets, observations and permitted differences before search. Record program and engine identities separately.

| Target | What may change | What must hold |
|---|---|---|
| Application | Guest bytes, size and compute cost | The agreed application contract. Any change to when execution succeeds needs explicit permission |
| Execution engine | Host instructions, time and memory use | For identical guest bytes and inputs, preserve required outcomes, charges, fault ordering and state effects at every budget |

Consider [the four-instruction case](cases/one-instruction/README.md). Moving the constant directly into r0, storing from r0 and exiting would succeed at three units under this model. With four units, both programs would succeed with equal r0 and stack contents, yet r2, PC and remaining compute would differ. The shorter program would leave one unit unused. A narrower application contract could allow this. Full VM observations would disagree.

A faster host running the **original bytes** must still report exhaustion at three and success at four. These are predictions. Transaction commit and rollback require separate evidence.

## How tools fit

Rattle supplies executable code and contracts. AnTT checks translated definitions and the proof links we state. Lean remains a separately executed reference. The theorem and the Lean observer share a source specification, so their agreement cannot by itself establish Solana runtime fidelity. Additional implementations, including Rust, must identify their own inputs, admission rules, field mappings and evidence. No language or service becomes mandatory just by appearing in the roadmap.

## Invalidation and reuse

- Give cases a stable family name and immutable input identity. Supersede changes in new records. Never edit an old outcome to fit a new version.
- Track semantic version, toolchain, theorem dependencies, binary, comparison fields, corpus and evaluator separately. Changing an observer requires rechecking claims that use it. A new mask can change the meaning of agreement. A new policy can change permission without changing historical behavior.
- A repository move changes how to locate records. Verify Git identities and references. A path change alone establishes no new proof. Unknown dependencies require review.
- A proposed optimization chooses one target metric under fixed guarantees. Keep evaluation inputs separate from development, include failed attempts and test a second consumer. See [research contracts](board/PROGRAM.md).

## Organizational boundary

Opus Client defines technical tasks and produces local evidence. The independent referee checks technical validity. The owner controls trust, resources, phase changes and publication. An external coordinator can record assignments, permission, recovery and organizational acceptance. No coordinator is needed to run the local comparison. See [the integration trial](product/INTEGRATION.md).

[Engineering details](docs/ENGINE.md) · [Execution research](docs/DESIGN.md) · [Evidence](product/EVIDENCE.md) · [Referee procedure](proofs/REFEREES.md) · [Ecosystem](research/ECOSYSTEM.md)
