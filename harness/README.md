# Harness

The fixture-suite driver is planned. The first comparison tool exists: [replay/](replay/README.md) runs the verified Rattle executable against the original Lean semantics ([lean-oracle/](lean-oracle/Oracle/Main.lean)) on named generated populations (P0-07). Its job is to run the implementation over pinned inputs and return typed observations to the independent referee. See the [engineering guide](../docs/ENGINE.md) for the proposed case, build, run and comparison records. The [source census and offline checks](../tools/phase0/README.md) do not run an interpreter.

- One subcommand per suite in `referee/targets.tsv`.
- Observable results are defined by the fixture formats: what each fixture records as the expected effect.
- The same inputs can be given to the outside oracles for side-by-side runs. `targets.tsv` names the matching subcommand of the Asymmetric Research model's test program.

Fixture decoding is not part of the proved core at first. See `docs/DESIGN.md`, section 6.

A later goal is a C interface compatible with lean-svm-jit's, so its C integration test can be run against Opus Client.

Keep raw request bytes and admission outcomes separate from decoded execution. Track discovered, eligible, executed, matched and incomplete cases by identity. Record unavailable fields. A zero-case selection earns no agreement claim. Generated, official and held-out populations have different identities.
