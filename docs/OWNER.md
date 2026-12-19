# The owner's jobs

The [local replay assignment](../tickets/local-replay.md) returns to the founder privately. Independent reconstruction and disposition of the Phase 0 report are separate decisions.

The things only the repository owner can do or decide. Agents: read this to know what to leave alone and what to ask for.

## Running the contract board

Control phase transitions, assumptions, acceptance criteria, spending, schedules and releases. The [handoff](../board/HANDOFF.md) is on request during this transition. The feasibility worker stopped after the [report](../notes/phase0-report.md). The [independent baseline](../proofs/REFEREES.md) still needs an appointed evaluator. No worker can accept their own submission.

## Repository identity

The transfer is complete. Work from [opus-genesis/opus-client](https://github.com/opus-genesis/opus-client) on `main`. GitHub ID `1502409004` is unchanged. The [handoff](../board/HANDOFF.md#repository-identity-after-transfer) records what was checked at transfer. Historical paths in the research record describe that time.

### Migration checklist retained for reference

- Preserve a verified Git backup, public collaboration records and a separate private copy of untracked research results. Record refs, active PRs, the handoff and any running jobs. Review effective branch rules, collaborators, organization defaults, Apps, workflows, hooks, keys, secret scope, packages and Pages before moving. Resolve any unexpected access change with the founder.
- Transfer the original repository to `opus-genesis/opus-client`. Keep the previous path unused. Confirm repository ID `1502409004`, public visibility, default branch, refs, issue #2 and any open PRs against the preflight record. Do not rewrite history to adjust old citations.
- Recheck the eight original card contexts and P0-09 stop. Coordinate local remotes, updated live links and any installed relay at a safe checkpoint. Verify effective access without changing it. On a discrepancy, pause writes and preserve the evidence. Do not infer a right to reverse a move or alter permissions.
- Confirm any new assignment in the [decision record](../notes/owner-decisions.md) before implementation. The project’s mode and protected paths remain unchanged. A scheduling decision is independent of transfer and merge.

The board does not enforce permissions. Check the submission, review and applicable policy diffs against the last trusted revision. In particular, inspect changes to the board definitions, review records, agent rules and evidence checking scripts. Keep holdouts separate. A shared GitHub identity does not prove which person or agent made a change.

## Access

The agent on the build machine pushes with a deploy key that works for this repository only. To remove its access, delete the key under the repository's Settings, then Deploy keys.

Never paste a token, password or private key into a chat with an agent.

## Merge modes

`AGENTS.md` carries a line saying which mode is in force. Change that line when you change the settings below. The setting names are GitHub's as of late 2026: Settings, then Rules, then Rulesets.

### Solo (the starting mode)

One active implementation writer pushes to `main`. Independent planning and review work uses a separate branch. Have the owner direct its integration. Reconcile current state with the build rig after integration. Use open mode if you want several concurrent contributors behind enforced reviews.

Recommended ruleset on the default branch: **Block force pushes** and **Restrict deletions**. Nothing else. This keeps the history safe without getting in the agent's way.

In this mode the protected paths are protected by convention. The agent puts any change to them in a separate commit whose message starts `protected:` and lists it in `notes/STATE.md`. Review those when you check in.

### Open (when other people, or several agents, contribute)

Add to the ruleset: **Require a pull request before merging**, and **Require review from Code Owners**. `.github/CODEOWNERS` then makes your review necessary for the protected paths, the ledger, `AGENTS.md` and the licence files.

Do not require approvals in general while you are the only maintainer: nobody can approve their own pull request, so you would lock yourself out of your own.

Outside contributors send pull requests from forks. For your own agents, choose one:

- Add **Deploy keys** to the ruleset's bypass list. The agent keeps pushing to `main`. Simple, but its work is no longer held at a pull request.
- Have agents push branches and open the pull requests yourself on GitHub. Slower, and every change passes your eyes.
- Sign the GitHub CLI in on the build machine yourself, with a fine-grained token limited to this repository, so agents can open pull requests. Type the token into the machine, never into a chat.

## What waits for you

- **`protected:` commits**, listed in `notes/STATE.md`.
- **New `P` entries in the ledger.** Each is an assumption the results would rest on.
- **Lowering the ratchet.** `referee/score.sh --update-ratchet` only ever raises the floor. Lowering it takes `--lower-ratchet`, and that is your call.
- **Releasing stale ticket claims.** `tools/tickets.sh` flags them.
- **The go-ahead between phases**, and the go or no-go after Phase 0.
- **A Rattle version change that made something worse.** The agent stops and brings you the evidence.
- **The specification for the later phases**, due before Phase 3 ends.
- **Anything that looks like a real fault in a production Solana client.** It reaches you privately. Take it to that project's security contact before anything is public.

## Accepting a contribution

You can ask an agent to do the reading and the run for you: "Reviewing someone else's contribution" in `AGENTS.md` is the procedure. It ends with a recommendation to you. The merge is yours.

If you do it yourself:

1. Read the pull request description. It lists the statements that changed.
2. Read those statements in the diff. You are checking what is claimed, and whether anything now claims less. You do not need to read proofs.
3. Check the diff touches no protected path, adds no ledger entry and changes no build file or script without a stated reason.
4. Have the referee run it from clean on the build machine. Treat a stranger's branch as untrusted code: Rattle's checker does not defend against hostile build files, so anything that changes them runs in a virtual machine or not at all.
5. Merge only if every proof checks under the active Rattle commit and the ratchet holds.
6. Afterwards, have the agent re-check `main` from clean and raise the ratchet.

A contribution that passes all of this is still research output. Rattle's checker has known holes and is not meant for adversarial input.
