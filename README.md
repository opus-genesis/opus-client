# Opus Client

![Opus Genesis. A golden trace through an alien eye engraved with sBPF bytes.](docs/assets/rattle-svm-opus-genesis.png)

**An execution and verification engine for Solana, built by [Opus Genesis](https://github.com/opus-genesis).**

Our aim is to make Solana understandable from one instruction to a whole ledger. A developer or an agent should be able to replay a computation, trace a claim to the rule and evidence behind it, then improve the implementation under a contract that another party can check. An [independently implemented validator](ROADMAP.md#validator-progression) is the long-term test of that understanding.

[Opus Universe](https://github.com/opus-genesis/opus-universe) will let people explore these results and simulate alternatives. [Opus Organism](https://github.com/opus-genesis/opus-organism) studies how teams can resume the work across changes of people and agents. Opus Client must remain usable on its own.

## Start with one byte

Can two executions leave the same registers, memory, program counter and remaining compute, yet only one of them succeeds?

[**The Cost of One Instruction**](cases/one-instruction/README.md) is our first proposed replay. With three compute units a four-instruction program should run out just before exit. With four it should succeed. Its 121 decoded observation bytes should differ in exactly one place. Inspect the [five inputs and predictions](cases/one-instruction/case.json). Measurements and independent review are still outstanding.

[Vision](VISION.md) · [Architecture](ARCHITECTURE.md) · [Roadmap](ROADMAP.md) · [Research contracts](board/PROGRAM.md) · [Evidence](docs/EVIDENCE.md)

## What exists today

Rattle-SVM is the research engine behind Opus Client. It implements a small sBPF v3 subset in [Rattle](https://github.com/anthropics/rattle), connects contracts to [translated Lean semantics](spec/TRANSLATION.md) through AnTT, and includes a [local comparison harness](harness/replay/README.md). The long-term goal is a checked executable and cheaper investigation of the next program change.

| Evidence | What it supports |
|---|---|
| [Functional claim](native/svm/CLAIM.md) | Worker-submitted conditional argument over the subset. Program admission and driver wiring remain open. |
| [Generated replay](board/submissions/P0-07.json) | The worker reports 4,430 jointly admitted Rattle–Lean comparisons across six populations with zero reported mismatches or errors on the observed fields. |
| [Official v3 coverage](board/submissions/P0-02.json) | Zero of 126 rows eligible. Target unmet. |
| [Independent evaluation](docs/REFEREES.md) | Outstanding. No initial ratchet floor. |

**P0-09 is stopped for the owner.** The [feasibility report](notes/phase0-report.md) is in. The eight submissions await review. Product milestones do not authorize implementation. This is research on a limited machine model. It provides no production assurance, transaction signing or live execution service.

## Start here

- Developers can inspect the [example](cases/one-instruction/README.md) or the [interpreter](native/svm/README.md).
- Researchers can review the [proof boundary](native/binding/COVERAGE.md), [trust ledger](ledger/TRUST.md) and [measurement plan](docs/LOOP.md).
- Agents should read [AGENTS.md](AGENTS.md), [owner decisions](notes/owner-decisions.md), [state](notes/STATE.md) and [handoff](board/HANDOFF.md) before considering any task.

## Where it sits

[Upstream work](docs/ECOSYSTEM.md) connects application promises to serialized effects and compiled programs. Our [proposed Percolator investigation](docs/PERCOLATOR.md) asks which execution and compute claims carry across machine models.

Three Lean 4 projects already cover parts of this ground.

| Project | What it does | Licence |
|---|---|---|
| [aeyakovenko/lean-svm](https://github.com/aeyakovenko/lean-svm) | Compiles Lean 4 programs to sBPF, the bytecode Solana programs run as | Apache-2.0 |
| [aeyakovenko/lean-svm-jit](https://github.com/aeyakovenko/lean-svm-jit) | A formal sBPF semantics, a reference sBPF-to-x86-64 JIT with Lean proofs, and a fast Rust JIT whose output a Lean validator checks | Apache-2.0 |
| [asymmetric-research/lean-svm](https://github.com/asymmetric-research/lean-svm) | A Lean model of the whole runtime that replays mainnet blocks | AGPL-3.0 |

The [machine research design](docs/DESIGN.md) describes the target JIT, processor model, proof strategy and remaining assumptions. A proposed component should be judged by the guarantee it can demonstrate at a named revision.

## The specification

rattle-svm does not write its own definition of sBPF. It proves against the sBPF semantics in lean-svm-jit (`Sbpf.lean` and `SbpfSem.lean`). That project proves its semantics equivalent, instruction by instruction, to a reference model that mirrors the step function of the Asymmetric Research model, and a separate bridge package proves parts of it against the Asymmetric Research definitions themselves. That model in turn is tested against Firedancer and mainnet. So a result here connects, through proofs and tests made elsewhere, to a model that reproduces the live chain. `docs/DESIGN.md` says exactly how strong each link is.

The Asymmetric Research model is used here only as an outside oracle: built and run for comparison, never copied or translated into this repository.

## What is in this repository

| Path | Contents |
|---|---|
| `docs/DESIGN.md` | What rattle-svm is, the target theorem, the component map, open questions |
| `docs/LOOP.md` | The self-accelerating loop: what compounds and how it is measured |
| [Contract board](board/README.md) | Phase 0 checkpoints, evidence and the review queue |
| [Offline diagnostics](tools/phase0/README.md) | Coverage inventory and synthetic checks, separate from official scores |
| `docs/PLAYBOOK.md` | What agents have learned, written for the next agent |
| `ROADMAP.md` | Phases, targets and the signal that decides each one |
| `AGENTS.md` | Working instructions for coding agents |
| `PINS` | Upstream commits and the active Rattle version |
| `ledger/TRUST.md` | Every assumption the results will rest on |
| `tickets/` | One file per piece of work, with who has claimed it |
| `CONTRIBUTING.md` | What a contribution must contain and how it is judged |
| `docs/OWNER.md` | The owner's jobs: access, merge modes, what waits for a decision |
| `referee/` | Host check, scoreboard and ratchet. Protected |
| `spec/`, `fixtures/` | Translated specification, reproduction steps and test vector rules. Protected |
| `native/`, `harness/` | Rattle interpreter, AnTT bindings and development observers |
| `tools/` | Fetches pinned upstreams; reports upstream Rattle movement; reports whether the loop is speeding up |
| `patches/rattle/` | Local patches to the active Rattle commit, if any are ever needed |
| `notes/` | Current state, journal, cost log, Rattle version log, logs and spec proposals |

## How progress is measured

The [protected referee](referee/README.md) owns product scores. A missing floor can give a successful ratchet command without demonstrating improvement. Track proof progress, assumptions and real fixture coverage separately from wall time, guest compute and cost per comparable task. Include failed attempts.

## The active Rattle version

Rattle is new and may change quickly. Exactly one Rattle commit is active at a time: the `rattle` line in `PINS`. Every proof and score is a result for that commit, and the scoreboard ignores results produced with any other. Moving to a newer commit is a deliberate step with its own procedure (see `AGENTS.md`), logged in `notes/rattle-upgrades.md`.

## Local development references

The commands below describe separate operations for a reviewed, authorized environment. Fetching and building are outside the read-only example. A stopped worker does not run this sequence.

```
referee/check-host.sh              # does this machine meet Rattle's build requirements?
tools/fetch-upstreams.sh           # clone pinned upstreams into vendor/ (not committed)
tools/check-rattle-upstream.sh     # active Rattle commit, and whether upstream has moved
referee/score.sh                   # print the scoreboard (missing local results read "not run")
tools/loop-report.sh               # cost per proved piece over time (a descriptive measure, sensitive to task mix)
tools/tickets.sh                   # open and claimed work
tools/state-check.sh               # is notes/STATE.md behind the repository?
```

Rattle needs x86-64 Linux, AVX2, 32 GiB of RAM, about 100 GB of disk and several hours for its first bootstrap. See `AGENTS.md` for the Phase 0 plan.

## Warnings

- Rattle is a research preview. It is not security audited and its proof checker has known holes.
- The [trust ledger](ledger/TRUST.md) records inherited assumptions. Reproducing a translation and checking its declarations do not prove equivalence to the original Lean definitions.
- Every number quoted from another project is that project's own report.

## Artwork

[Opus Genesis](docs/assets/rattle-svm-opus-genesis.png) is a procedural print of the spike instruction set and the three-slot example. See the [generator and reproducibility notes](tools/art/README.md).

## Licence

Apache-2.0. See `LICENSE` and `NOTICE`.

This matches Rattle and lean-svm-jit, so their code and definitions can be used here with attribution. AGPL-licensed material, including the Asymmetric Research model and anything translated from it, is never brought into this repository.
