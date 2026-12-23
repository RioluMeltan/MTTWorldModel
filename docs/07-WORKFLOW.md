# 07 · Workflow — four seats, one repo, one clock (MVP due 28 Dec)

Repo: `https://github.com/RioluMeltan/MTTWorldModel` · branch `main` is always green.

## Seats
| seat | who | owns | the job in one line |
|---|---|---|---|
| **I** integrator | **Hermes, this session — DeepSeek** (this machine) | `docs/**`, `prompts/**`, `.agents/skills/**`, `knowledge/**`, `docs/03-LADDER.md`, contracts via ADR | writes **no code**: keeps the seam frozen, the ladder honest, the numbers generated, the evaluation written |
| **O** opencode | **OpenCode with the DeepSeek model** on the user's machine; the user (ML expert, the DeepSeek person) directs it | `belief.py`, `selectors.py`, `identify.py`, `smc.py`, `surrogate.py`, `amortized.py` | inference: posterior, experiment choice, identifiability; the user owns the maths and the claims |
| **G** generalist | Codex teammate 1 (`codex-a`) | `loop.py`, `metrics.py`, `evals.py`, `cli.py`, `ui/**`, fixtures | the product surface: loop, evaluation harness, UI, demo wiring |
| **B** physics | Codex teammate 2 (`codex-b`) | `sim.py`, `family.py`, `changes.py`, `resistors.py` | ground truth: physics, world grammar, hidden changes, second domain |

Seat letters `O`/`G`/`B`/`I` are the Owner column of `docs/03-LADDER.md`.

Ownership is a column in `docs/02-CONTRACTS.md`; edits outside it fail review.

**Machines (17 Dec; generalist GPU corrected 17 Dec).** Physics laptop = the slowest machine → perf
gate (R-04 `< 10 s`), and the physics home PC (~3070) is only reachable from 27 Dec → nothing may
depend on it. Generalist = **RTX 4080** (strongest GPU on the team) and a slightly faster CPU
laptop → runs the eval harness (`bbx eval --n-worlds 50` < 5 min); the 4080 is the natural home for
the tier-3 learned rungs (R-17/R-18). User's RTX 5070 laptop = the demo machine (plays the
team-recorded `demo-out/90s.mp4` backup, runs the live demo) — everything through the MVP is CPU-only numpy, so no torch/CUDA
installs before 28 Dec.

## Why the work is split this way (the evidence, read 17 Dec 2026)
Artificial Analysis, Coding Agent Index comparison Codex vs DSH
(`artificialanalysis.ai/agents/coding-agents/comparisons/codex-vs-deepseek-harness`), and the
harness × model field guide (`blog.niradler.com/harness-x-model-field-guide-coding-agents`, 10 Nov 2026):

| | Codex — GPT-6.3 Astra (Max) | DSH — DeepSeek V4.1 Flash 1214 (Max) |
|---|---|---|
| Coding Agent Index | 55 | 49 |
| FrontierCode-AA 2.0 | 45 | 29 |
| Terminal-Bench 4.1 | 66 | 54 |
| SWE-Atlas-QnA-AA (repo Q&A) | 55 | **63** |
| cost per task | $6.20 | **$0.43** (14× cheaper) |
| time per task | 22.7 min | 19.4 min |
| token cache hit rate | 22 % | **97 %** |

The same field guide's harness table says DeepSeek V4.1 Flash shows best in its own CLI (DSH) or Pi
and is an "edge" case inside Codex CLI, while GPT-6.x shows best in Codex. Practical reading:

1. **The two Codex seats (G, B) are the scarce, correct-most-often ones.** Give them rungs where
   being right has leverage: simulator edge cases (tunnelling, grazing bounces, friction
   degeneracy), the UI/loop wiring, a failing test. One rung per prompt; a prompt names one rung.
2. **The DeepSeek seats are I (docs/PM, no code) and O (coding via OpenCode, driven by the user).**
   At 1/14 the cost it can afford many short reversible iterations, and its Q&A score is the one
   place it *beats* Codex (63 vs 55) — which is why the O seat reads the contracts before writing
   a line, and the I seat chases the cross-module "how does X actually work" questions. Keep
   DeepSeek out of Codex CLI (field guide: slow/edge there); use its own harness (OpenCode here).
3. **Escalate by task shape, not by preference.** Five small files stay on O; the moment a task is
   *one hard, load-bearing bug* it moves to a Codex seat and the next rung moves to whoever is free.

## Mechanics
**Branch** — `r/<RUNG>-<slug>`, e.g. `r/R-05-selectors`. Created from an up-to-date `main`.
**Commit** — `[R-05] <imperative summary>`; one rung per branch; merge within a day of opening.
**Claim** — append `CLAIM R-05 2026-12-18T09:10Z` to `progress/<you>.md`, and tick **your own** rung's
Status cell in `docs/03-LADDER.md` (`[ ]` → `[~]`, then `[x]` when the acceptance passes). Narrow-edit
that one cell; never touch another row. The owner of a stage's last rung also updates the STATE line
(docs/11 §loop).
**PR** — title `[R-05] selectors`; body = *what changed / acceptance output / known gaps*. If the
acceptance command did not run, the PR is a draft and says so.
**Merge** — the PR author squash-merges once the acceptance output is in the PR body (self-merge; the
leader or integrator may block with a one-line comment — nobody waits for the integrator). The owner
resolves conflicts in their own files. A branch older than 24 h without a PR is rebased or dropped.
**Blocked** — append `BLOCKED R-11 waiting on R-04 (<codex-b>)` and take the next unblocked rung.
Do not start a rung whose deps are `[ ]`; do not "temporarily stub" another owner's module.
**Contract change** — ADR first (`docs/adr/0000-template.md`), PR containing only the ADR +
`bbx/contracts.py` + `tests/test_contracts.py`, integrator lands it, everyone rebases.
**Tests** — nobody edits another owner's test file; nobody deletes or loosens a test.

## The opencode seat (this machine, `O`)
*One checkout, two writers:* OpenCode works in this folder on its branch, and the integrator writes
docs here too — so the integrator always `git checkout main` before committing docs, and never resets
a branch that has uncommitted work. If the tree is on a feature branch when you (the integrator)
start, switch to `main` first; after a PR merges, `git checkout main && git pull` and leave the tree
on `main`.
OpenCode v2.5.1, model `deepseek/deepseek-flash`, session `bbx-inference`, working dir this repo.
Run it from PowerShell (see `prompts/opencode/README.md` for the exact command). Rules:
one **module prompt** per run (R-03 + R-05 together = one module; OpenCode re-plans per prompt, so
micro-prompts waste tokens); prompt files in `prompts/opencode/`; **commit, do not push** — the user reviews `git diff`, runs `uv run pytest -q && uv run bbx verify`, ticks the two Status cells and pushes (the user is the merge on this machine). The user is the ML
expert: they read and own the posterior/selector maths, not just the diff.

## Sync cadence (three machines, no shared filesystem)
**MVP sprint (17–28 Dec, every calendar day incl. weekends): three points a day, 09:30, 14:00 and
21:00 HKT. After the MVP (29 Dec–21 Jan): 12:00 and 20:00.** The clock is the heartbeat, not the only
trigger — also sync before starting a new rung, before opening a PR, and whenever `main` has moved.
A slot nobody is awake for is simply skipped (say so in the next `SYNC` line). At each one, every
seat does exactly this
(`prompts/03-sync.md`, also as the `sync` skill):
1. `git fetch origin && git checkout main && git pull --rebase && git checkout -`
2. `uv sync && uv run pytest -q` — must be green; if not, stop and report, do not "fix" it.
3. Append `SYNC <UTC> main=<short sha> tree=clean|dirty` to `progress/<you>.md`.
4. On conflict in a file you do not own: `git checkout main -- <that file>` and tell the owner.
5. Post the 5-line report: current rung · what passed · what is unverified · next rung · blocker.

## Your plan ✎ what changed and why
| your plan | what we do instead | why |
|---|---|---|
| one repo all three push to | one repo, **path ownership** + one branch per rung | three agents on one branch overwrite each other with no error — the damage is silent |
| one progress doc everyone ticks in | per-agent append-only logs; each seat ticks only the Status cell of its own ladder row | a shared checklist conflicts on every commit; a single-cell tick is a one-line diff in a row nobody else touches |
| "ladder never stops" | ladder keeps growing, but it has **ship lines S1–S3** and a rule that nothing from tier 3 opens before S2 | an open-ended ladder lets a team climb to QoL while the five demo beats are unbuilt |
| one prompt per teammate at the start | start prompt **plus** a sync prompt **plus** an end prompt | without a sync prompt three agents drift and re-do each other's work; without an end protocol an agent mid-rung does not stop cleanly |
| "end is not stringent" | a written freeze protocol (`docs/09-WRAP-UP.md`) and a fixed submission-ready date | "we'll wrap up when it feels done" is how hackathons submit at 04:00 with a broken demo |
| prompt installs and starts | start prompt ends with ONE named rung and its acceptance test | a prompt that says "start developing" produces a plan document; a prompt that names R-03 produces a belief module |
| docs "detailing everything" | one doc per question, the seam in one file, the numbers in one generated file | the more prose, the less of it anyone reads; a doc set that does not fit in a context window is an archive |
| DeepSeek = cheap seat | two DeepSeek seats: **I** = docs, ladder, eval design, no code; **O** = code via OpenCode (user drives) | the user asked that Hermes stop coding; splitting review/PM from coding keeps one writer per file and puts the ML expert on the inference diff |

## Asynchronous working — branches land out of order
The three seats are on three machines with different working hours; **nothing is simultaneous**.
A clone is a snapshot: a rung may be claimed, half-built on a branch, or merged while you still see
`[ ]`. Treat the sync slots as heartbeats (fetch, rebase, verify, pick), never as barriers, and never
wait for another seat to be at a keyboard.
- **Sync-first, every time.** `git fetch origin && git status -sb` before each of: ① claiming a rung
  ② the first edit of a file ③ opening a PR ④ merging (it must not show `behind`) ⑤ after any long
  agent run (> ~10 min) ⑥ before an eval/demo that writes `docs/RESULTS.md` or `demo-out/` ⑦ before
  ticking a ladder row. If it says `behind N` → `git pull --rebase` → `uv run pytest -q` → re-read the
  STATE line and your rung's acceptance cell (a changed acceptance cell is the new spec; a changed
  contract invalidates your local design until you rebase).
- **Fetch before you decide.** `git fetch origin`, then read the ladder from `origin/main` — not
  from your working copy.
- **A claim is not a merge.** `[ ]` in your clone + a `CLAIM R-xx` line in
  `origin/main:progress/<seat>.md` = someone is building it. Log
  `BLOCKED R-xx waiting on R-yy (claimed by <seat>)` and take the next unblocked rung. Do not build
  it yourself; do not "temporarily stub" it.
- **Build against `main`, never against a branch.** The frozen `contracts.py` on `main` is enough
  for any module whose dep is a stub; you can read a branch with `git show origin/r/…` to see where
  it is going, but you may not merge, cherry-pick or copy from it.
- **Late landings.** `git pull --rebase`. Ladder conflicts mean two seats edited two rows' Status
  cells at once — keep both edits; never revert another seat's tick. Then rerun `uv run pytest -q`.
- **Gate evidence counts merged work only** — rows `[x]` on `origin/main`, not "done on my branch".
- **There is always something to do.** If every unblocked rung is taken: review an open PR, reread
  your `knowledge/CONCEPTS.md` rows, re-read `docs/06-DEMO-90S.md` against what exists. Report
  `queue empty — awaiting gate` in your 5-line report and pick up again at the next slot.

## Cover — when a seat is offline (either direction)
A seat that has not touched the repo across **two sync slots**, has not answered a `BLOCKED` that
needs it, or is **out of credits / unreachable** (the leader says so), can have its work covered by a
seat whose own queue is empty. **Cover is symmetric**: whichever Codex seat is online covers the
other's rung — **G covers B's rungs** while B is out of credits, **B covers G's rungs** while G is
offline; the `O` seat may be asked too. No seat is "the cover seat"; the same three-step record works
in both directions (`owner=B covering=G`). A cover is temporary, recorded in one place, and reversible.

**Eligible to cover** — a rung in the **open stage** whose owner is the absent/out-of-credit seat and which is
- `[ ]` and unblocked (deps `[x]`): always coverable; or
- `[~]` with no commit in the last two sync slots: only when the leader says `COVER R-xx → <seat>`.

**Not eligible** — a row that is `[x]`, a stage that is closed, a rung already being covered by
someone else, a `[!]` cut rung.

**How a cover is recorded (all in the same commit):**
1. `progress/<covering-seat>.md`: `COVER R-14 2026-12-17T19:00Z owner=G covering=B scope=<files> gate=<command>`,
   then `CLAIM R-14 …` as usual; `DONE R-14 …` when the acceptance passes. (The other direction is
   `owner=B covering=G` — the fields simply swap.)
2. `docs/03-LADDER.md` → the `COVERS` block under the `STATE` line: one line —
   `R-14 · owner G · covered by B since <UTC> · scope <files> · back-to-owner: <acceptance command>`.
3. The covered row's Status cell: tick as usual and add the marker — `[x] (cover G)`; the Owner
   column is not changed.
4. Commit prefix `[R-14][cover G] <summary>` (so `git log` shows the cover at a glance).
5. `covers/R-14.md` from `covers/TEMPLATE.md` — the handback the owner reads on return: what was
   built, the acceptance output, what was decided, what is unverified. It is part of the cover's
   definition of done and lives in the same commit.

**Ownership exception.** While a row is covered, the covering seat may edit the covered owner's files
**only** as far as that rung needs (`git diff --stat` shows only that); it never edits the covered
seat's `progress/<seat>.md` — its own log carries the notes. Everything else in docs/01 still holds:
same acceptance cell, same tests, no number without a command.

**Why one place matters.** The `COVERS` block is the single thing every seat checks before claiming —
that is what stops two seats building the same rung.

## Returning after an absence
A seat that was offline runs this **before** claiming anything:
1. `git fetch origin && git checkout main && git pull --rebase`; `uv run pytest -q`; `uv run bbx verify`.
2. Read the `STATE` line and the **`COVERS` block** in `docs/03-LADDER.md`, every `covers/<RUNG>.md`
   that names you as owner, and the tail of your own `progress/<you>.md` (notes about your rungs from
   other seats). The cover file is the handback: what was built, the acceptance output, what was
   decided, what is still open.
3. `git log --oneline | head -20` — every covered commit carries `[cover <you>]`.
4. For each covered row: run its acceptance command.
   - **passes** → append `ACK COVER R-14 (B, <sha>) — verified <command>` to `progress/<you>.md` and
     delete that line from `COVERS`. The row stays `[x]`; ownership stays yours.
   - **fails or partial** → set its Status cell back to `[~]` (it is yours again); keep the COVER
     line, add `REOPEN R-14` to it and write what is missing; fix it or tell the leader.
5. **Never redo a covered rung from scratch and never revert another seat's tick.** A row you
   remember claiming may be `[x]` now — read it, do not re-claim.
6. Re-read all rows you own: some may be `[!]`-cut, reassigned, or advanced. If your queue is empty,
   report `queue empty — awaiting gate` as usual.

**Repeatable prompts.** `prompts/06-cover.md` (what the leader sends the covering seat) and
`prompts/07-return.md` (what the leader sends the returning owner) — both are templates: fill the
`<RUNG>`, `<OWNER>`, `<YOU>` placeholders from the ladder. Nothing else is needed in chat.

## Failure modes we expect (and the antidote in this repo)
- **Agents re-litigate the design mid-build.** → `docs/08-OPEN-QUESTIONS.md` is the only place a
  doubt goes; the direction is closed until the integrator moves it.
- **Agents build more than they understand.** → every rung has an acceptance test; the owner of a
  demo beat must be able to answer "why this probe, why a world model?" without notes
  (`docs/06-DEMO-90S.md` must-say sentences).
- **Integrator becomes the bottleneck.** → nobody waits on the integrator to code: ownership is per
  file; G owns the loop/UI wiring; I maintains integration docs and merges; the ladder is shared — each seat ticks its own row (ADR-0006).
- **The contract drifts.** → ADR + one PR + rebase; `tests/test_contracts.py` is the executable copy.
- **Rung inflation.** → tier gates; an unplaced idea goes to Parking and is not work.
- **A silent number.** → `uv run bbx report-check` (R-20) fails when prose and RESULTS.md disagree.
