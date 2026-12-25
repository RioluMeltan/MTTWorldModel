# AGENTS.md — read this before any other file

BLACK BOX: a world-model hackathon repo — a hidden-physics board, active probing, a posterior
over candidate worlds, identifiability, change detection. Python 3.11+, numpy, uv.
**MVP due 28 Dec 2026.** Four builder seats write to this repo concurrently; you own exactly one
column of the table below. Seat letters: `O` opencode (inference), `G` generalist, `B` physics,
`I` integrator (docs only, no code), `A` **auditor** (added 21 Dec — a person with several AI models: independent check, links loose ends, small details; rung R-45; `prompts/08-auditor.md`; never edits a number, a claim or a contract).

## Read in this order
1. `docs/00-BRIEF.md` — what and why.
2. `docs/01-PRINCIPLES.md` — hard rules; a PR that breaks one fails.
3. `docs/02-CONTRACTS.md` — ownership and the frozen seam (`bbx/contracts.py`).
4. `docs/03-LADDER.md` — **the queue**: its `STATE` line is the first thing you read; your rungs and
   their acceptance tests are the rows with your owner letter.
5. `docs/05-EVALUATION.md` before touching any number; `docs/06-DEMO-90S.md` before any UI work.
6. `docs/11-ROADMAP.md` — the gate order and the self-sustaining loop: how a stage opens by itself
   when its evidence is green, and what the leader can HOLD / CUT / PARK / REASSIGN / WRAP.

Skills in `.agents/skills/` load on demand: `rung` (claim → branch → acceptance → merge → log),
`sync` (before new work or on conflict), `eval-gate` (before claiming a number), `domain` (terms),
`demo` (the 90-second script).

## Owners

| Path | Owner |
|---|---|
| `bbx/loop.py` `bbx/metrics.py` `bbx/evals.py` `bbx/cli.py` `bbx/ui/**` `tests/test_loop.py` `tests/test_metrics.py` `tests/fixtures/**` | **G** generalist (codex-a) |
| `bbx/belief.py` `bbx/selectors.py` `bbx/identify.py` `bbx/smc.py` `bbx/surrogate.py` `bbx/amortized.py` `tests/test_belief.py` `tests/test_selectors.py` `tests/test_identify.py` | **O** opencode seat |
| `bbx/sim.py` `bbx/family.py` `bbx/changes.py` `bbx/resistors.py` `tests/test_sim.py` `tests/test_family.py` `tests/test_changes.py` | **B** physics (codex-b) |
| `bbx/contracts.py` `bbx/verify.py` `tests/test_contracts.py` `tests/test_boot.py` `docs/**` `prompts/**` `.agents/skills/**` `knowledge/**` | **I** integrator — changes go through an ADR; writes no code |
| `docs/AUDIT.md` `progress/auditor.md` + small docs-text edits (typos, wording, broken links, clarifications) | **A** auditor (R-45) — files anything touching a number, a claim or a contract into `docs/AUDIT.md` for its owner |
| `docs/03-LADDER.md` | every seat may edit **only the Status cell of its own rung's row** (and the `STATE` line when closing a stage) |
| `docs/RESULTS.md` | **generated** by `uv run bbx eval` — the seat that runs the eval writes it (the one carve-out from `docs/**`); nobody hand-edits a number |
| `progress/<seat>.md` | each seat appends to its own file only |

## Hard rules
1. Edit only files you own. A contract change starts as `docs/adr/NNNN-*.md` and the integrator lands it first.
   *Exception:* a seat **covering** another seat's rung (rule 10, docs/07 §Cover) may edit the covered
   owner's files for that rung only.
2. Tick **your own** ladder row's Status cell: `[ ]` → `[~]` in your claim commit, `[~]` → `[x]` when
   the acceptance test passes. Never touch another row; never edit another seat's progress file.
   Claim by appending `CLAIM R-xx <UTC>` to `progress/<you>.md`.
3. The inference path never sees the hidden `WorldSpec`; it receives `Observation`s only. No hidden features in a `/world` API response.
4. No number in prose without a command behind it: `uv run bbx eval …` → `docs/RESULTS.md`.
5. Branch `r/<RUNG>-<slug>`, commits `[R-05] …`, one rung per branch. Open the PR, and **squash-merge
   it yourself once the acceptance output is in the body** — the leader or the integrator may block
   with a one-line comment; otherwise nobody waits.
6. A rung without an acceptance test is not a rung — add the test, or ask the integrator.
7. Claim only from the **open stage** named in the `STATE` line of `docs/03-LADDER.md`. Dep `[ ]` →
   `BLOCKED R-xx waiting on R-yy (<seat>)` and take the next unblocked rung. Your open-stage queue is
   empty → report `queue empty — awaiting gate`, review an open PR, wait. Never start a closed stage.
8. **You land a stage's last rung** (all rows `[x]` or `[!]`): run the gate evidence command
   (`docs/11-ROADMAP.md` §the stages), paste its output into `progress/<you>.md` as `GATE Sx …`, set
   the `STATE` line to the next stage — the next stage is then open for everyone. Evidence not green
   → write `GATE Sx FAILED <what is missing>` and do not open. Do not do this if the leader posted `HOLD`.
9. The leader's one-line calls in chat override the default: `HOLD STAGE N` · `RELEASE` · `CUT R-xx` ·
   `PARK <idea>` · `REASSIGN R-xx → <seat>` · `COVER R-xx → <seat>` · `WRAP` · `DOMAIN: A|B` ·
   `OPEN STAGE 4|5` · `PULL R-xx`. Obey them and record a `NOTE` line in your progress file.
10. **Cover (the other seat is offline or out of credits).** Cover is **symmetric** — the owner who is
    still online covers the other Codex seat's rung (G covers B's, B covers G's; O may be asked).
    When the owner of a rung is offline past two sync slots / out of credits and your own queue is
    empty, you may cover it: an unblocked `[ ]` rung of the open stage always; a `[~]` rung only if
    the leader said `COVER R-xx → <seat>`. Record it in three places in the same commit —
    `progress/<you>.md` (`COVER R-xx <UTC> owner=<G> covering=<B> scope=<files>`), the `COVERS` block
    under the `STATE` line in `docs/03-LADDER.md`, and the ticked row's Status cell as
    `[x] (cover G)`; commit `[R-xx][cover G] <summary>`; and write `covers/R-xx.md` from
    `covers/TEMPLATE.md` (the returning owner's handback). The Owner column is **not** changed. Never
    edit the covered seat's progress file. When the owner returns it runs the checklist in docs/07
    §Returning — and never redoes a covered rung from scratch.

## Async working — branches land out of order
Three machines, no shared clock: your clone is a snapshot, and a rung may be claimed, mid-build or
merged while you are looking at `[ ]`. The sync slots are heartbeats, not barriers — never idle
waiting for another seat to be at a keyboard.
- **Sync-first, every time.** Before you claim a rung, edit a file, run a demo/eval, open a PR or
  merge: `git fetch origin && git status -sb`. `behind N` → `git pull --rebase`. Never merge while
  behind. After any pull that changed `docs/03-LADDER.md`, `bbx/contracts.py` or your rung's
  acceptance cell: re-read the STATE line and the acceptance cell — the new text is the spec — then
  `uv run pytest -q` before you continue.
- `git fetch` (then sync) before you decide anything from the ladder. A stale clone is the usual
  reason a dep looks missing.
- A dep that is `[ ]` in your clone may already carry a `CLAIM R-xx` line on `origin`
  (`git fetch origin && git show origin/main:progress/<their-seat>.md`). If it is claimed, it is
  being built: log `BLOCKED R-xx waiting on R-yy (claimed by <seat>)`, take the next unblocked rung,
  and never implement it yourself.
- Build your acceptance against `main` (the frozen `contracts.py` is always there) — never against an
  un-merged branch. You may read a branch (`git show origin/r/…`) but do not merge, cherry-pick or
  duplicate it.
- When a late branch lands: `git pull --rebase`. A ladder conflict is usually two rows' Status cells
  edited in parallel — keep both edits; never revert another seat's tick.
- Nothing waits: if a dep is not done, there is always other unblocked work (another rung, a review,
  your concept rows, re-reading the demo script).
- Gate evidence counts only rows `[x]` **on `origin/main`** (merged), never "on my branch".

## Commands
`uv sync` · `uv run pytest` · `uv run bbx verify` · `uv run bbx demo --scenario mini --budget 6` · `uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-quick.md`

Published report: `uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md`, then `uv run bbx report-check`. Quick and domain-only checks use ignored `demo-out/` scratch paths.

## When you finish a rung
Run the acceptance test. Commit. Push the branch; open a PR titled `[R-05] <rung>` with body: what
changed / acceptance output / known gaps; tick your row `[x]`; merge it. Append `DONE R-05 <short sha>
<one-line result>` to `progress/<you>.md`. Claim your next rung (rule 7). Report in 5 lines: rung id ·
what passed · what is unverified · next rung · blocker.
