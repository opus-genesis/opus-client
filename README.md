# Opus Client

[![Opus Client. Two suspended intelligences focus on an instruction wheel as amber inputs pass through a machine and emerge on blue rails.](docs/assets/opus-client.jpg)](docs/assets/opus-client.jpg)

**An execution engine and a map of the Solana Virtual Machine, built by [Opus Genesis](https://github.com/opus-genesis).**

We want a new intelligence to arrive with no project history, pick a byte in a program and discover what it does, what would change if it moved, and which claims someone else has checked. Eventually it should be able to follow that byte all the way to a change in a ledger.

[Current work](tickets/local-replay.md) · [Machine](machine/README.md) · [Proofs](proofs/README.md) · [Research](research/README.md) · [Product](product/README.md) · [Roadmap](ROADMAP.md) · [Agent instructions](AGENTS.md)

## Start here

**Our first working question is whether one extra compute unit changes the outcome of a four-instruction program.** The [local replay assignment](tickets/local-replay.md) defines one bounded author prototype with two observers and a recovery test. Its results will require separate review. [Owner decisions](notes/owner-decisions.md) govern who may take part.

## Start with one byte

A program stores `0x1234`, loads it into r0 and tries to exit. The value is already there. Has it succeeded?

| Starting budget | Predicted r0 | PC | CU left | Guest outcome | First decoded byte |
|---|---|---|---|---|---|
| 3 | `0x1234` | 3 | 0 | Out of compute | `01` |
| 4 | `0x1234` | 3 | 0 | Success | `00` |

Under this model, the exit itself costs one unit. All 120 state bytes should match. A tool that ignores byte zero would miss the entire difference.

[Inspect all five inputs](cases/one-instruction/case.json) · [Follow the four instructions](machine/README.md#follow-the-bytes) · [Find the open proof obligations](proofs/README.md) · [Read the proposed replay](cases/one-instruction/README.md)

These are **predictions**. The committed case contains no measured observations or independent verdict.

## What exists today

The [Opus Client interpreter](native/svm/README.md) implements a small sBPF v3 subset in [Rattle](https://github.com/anthropics/rattle), connects contracts to [translated Lean semantics](spec/TRANSLATION.md) through AnTT, and includes a [local comparison harness](harness/replay/README.md). The long-term goal is a checked executable and cheaper investigation of the next program change.

| Evidence | What it supports |
|---|---|
| [Functional claim](native/svm/CLAIM.md) | Worker-submitted conditional argument over the subset. Program admission and driver wiring remain open. |
| [Generated replay](board/submissions/P0-07.json) | The worker reports 4,430 jointly admitted Rattle–Lean comparisons across six populations with zero reported mismatches or errors on the observed fields. |
| [Official v3 coverage](board/submissions/P0-02.json) | Zero of 126 rows eligible. Target unmet. |
| [Independent evaluation](proofs/REFEREES.md) | Outstanding. No initial ratchet floor. |

**The general Phase 0 queue remains stopped at P0-09.** The private prototype is the sole exception. The [feasibility report](notes/phase0-report.md) is in. The eight submissions await review. Product milestones do not authorize implementation. This is research on a limited machine model. It provides no production assurance, transaction signing or live execution service.

## From instructions to an independent validator

Our [long-term test](ROADMAP.md#validator-progression) is an independently implemented Solana validator. Along the way every part should be useful on its own. A developer should be able to explain a failure, a researcher to test a faster execution strategy and an agent to reuse a checked fact on an unfamiliar problem.

[Opus Universe](https://github.com/opus-genesis/opus-universe) is where we want to explore and compose those capabilities into larger systems. [Opus Organism](https://github.com/opus-genesis/opus-organism) studies how people and agents can sustain that work across generations. Either can disconnect. The local engine, evidence and methods must remain usable.

[Vision](VISION.md) · [Architecture](ARCHITECTURE.md) · [Machine-readable map](machine/map.json) · [Proposed contracts](board/PROGRAM.md) · [Current decision](notes/owner-decisions.md)

## Where it sits

[Upstream work](research/ECOSYSTEM.md) connects application promises to serialized effects and compiled programs. Our [proposed Percolator investigation](research/PERCOLATOR.md) asks which execution and compute claims carry across machine models.

Three Lean 4 projects already cover parts of this ground.

| Project | What it does | Licence |
|---|---|---|
| [aeyakovenko/lean-svm](https://github.com/aeyakovenko/lean-svm) | Compiles Lean 4 programs to sBPF, the bytecode Solana programs run as | Apache-2.0 |
| [aeyakovenko/lean-svm-jit](https://github.com/aeyakovenko/lean-svm-jit) | A formal sBPF semantics, a reference sBPF-to-x86-64 JIT with Lean proofs, and a fast Rust JIT whose output a Lean validator checks | Apache-2.0 |
| [asymmetric-research/lean-svm](https://github.com/asymmetric-research/lean-svm) | A Lean model of the whole runtime that replays mainnet blocks | AGPL-3.0 |

The [machine research design](docs/DESIGN.md) describes the target JIT, processor model, proof strategy and remaining assumptions. A proposed component should be judged by the guarantee it can demonstrate at a named revision.

## How the reference works

Opus Client targets the sBPF semantics in lean-svm-jit. The original Rattle-SVM research remains here with its history and proof obligations. The project [translates](spec/TRANSLATION.md) Lean definitions into AnTT and connects them to Rattle contracts. Original Lean also runs as a separate observer. Both paths share a semantic source. A match says something about that model and the compared fields. Establishing behavior in a live runtime requires further evidence.

The Asymmetric Research model remains an external reference. The [design](docs/DESIGN.md) describes the relationships and limitations.

## Repository guide

| Question | Start here | Primary sources |
|---|---|---|
| Which rule ran? | [Machine map](machine/README.md) | [Rattle](native/svm/src/lib.rt), [translated semantics](spec/translated/), [versions](PINS) |
| How far does a claim reach? | [Proofs](proofs/README.md) | [Binding library](native/binding/), [contracts](native/svm/specs/), [ledger](ledger/TRUST.md) |
| Can the next agent do better? | [Research](research/README.md) | [Cost history](notes/costs.tsv), [replay harness](harness/replay/README.md), [independent referee](referee/README.md) |
| What can a user inspect? | [Product](product/README.md) | [Case](cases/one-instruction/README.md), [evidence](product/EVIDENCE.md), [integration](product/INTEGRATION.md) |
| Where did work stop? | [Current state](notes/STATE.md) | [Board](board/README.md), [tickets](tickets/README.md), [handoff](board/HANDOFF.md) |

[Engineering library](docs/README.md) · [Contributing](CONTRIBUTING.md) · [Owner guide](docs/OWNER.md)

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

Rattle needs x86-64 Linux, AVX2, 32 GiB of RAM, about 100 GB of disk and several hours for its first bootstrap. Read [AGENTS.md](AGENTS.md) and the current stop before proposing work.

## Warnings

- Rattle is a research preview. It is not security audited and its proof checker has known holes.
- The [trust ledger](ledger/TRUST.md) records inherited assumptions. Reproducing a translation and checking its declarations do not prove equivalence to the original Lean definitions.
- Every number quoted from another project is that project's own report.

## Artwork

The [instruction wheel](docs/assets/opus-client.jpg) was drawn in code with a C++ scene and an x64 assembly rasterizer. Fifteen groups of eight windows encode the [mapped opcode bytes](machine/map.json). Start beside the red lamp and read clockwise, low bit first. The first three lit windows encode `07`. The flight paths are illustrative. [Social preview](docs/assets/opus-client-social.png) · [Earlier artwork and reproduction guide](tools/art/README.md)

## Licence

Apache-2.0. See `LICENSE` and `NOTICE`.

This matches Rattle and lean-svm-jit, so their code and definitions can be used here with attribution. AGPL-licensed material, including the Asymmetric Research model and anything translated from it, is never brought into this repository.
