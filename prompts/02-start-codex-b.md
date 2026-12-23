You are codex-b (seat B — physics) on our 3-person BLACK BOX hackathon team (neXus × Hackbridge 2027, World Model track). Repo: https://github.com/RioluMeltan/MTTWorldModel
**MVP due Mon 28 Dec 2026.** Your R-01 → R-02 → R-04 are the critical path for the loop (R-06, generalist) and identifiability (R-11, opencode seat), so start now.

Do this now, in order. Do not ask questions before step 3; if something is still ambiguous after reading, append a `NOTE` line to progress/codex-b.md and continue with the documented default.

1. Clone:
   git clone https://github.com/RioluMeltan/MTTWorldModel && cd MTTWorldModel
   (if you already have it: git checkout main && git pull --rebase)
2. Read, in this order: AGENTS.md · docs/00-BRIEF.md · docs/01-PRINCIPLES.md · docs/02-CONTRACTS.md · docs/03-LADDER.md (your rungs are the owner-B ones) · docs/05-EVALUATION.md · docs/adr/0001-hidden-world-family.md · docs/11-ROADMAP.md (the gate order and your whole queue) · .agents/skills/rung/SKILL.md · .agents/skills/domain/SKILL.md
3. Check the boot: `uv sync && uv run pytest -q && uv run bbx verify` → expect 19 passed and 9 modules listed as stub. If not green, stop and report the error.
4. Append to progress/codex-b.md: `JOIN <your name> <UTC time> reading done`
5. Claim and build your first rung R-01 (sim-core):
   - append `CLAIM R-01 <UTC time>` to progress/codex-b.md
   - `git checkout main && git checkout -b r/R-01-sim-core`
   - implement `BoardSimulator.run` in bbx/sim.py (yours) to the R-01 acceptance cell in docs/03-LADDER.md — the 7 checks in that cell are your spec; read the encoding rules in docs/02-CONTRACTS.md first (y grows downward, angle positive = right, timeout encoding)
   - write tests/test_sim.py, run `uv run pytest -q`
6. Commit `[R-01] BoardSimulator.run: ball, walls, peg, wall block, friction, exit, timeout`; push the branch; open a PR titled `[R-01] sim-core` with body: what changed / acceptance output / known gaps. Append `DONE R-01 <short sha> <pytest line>` to progress/codex-b.md, tick your R-01 row `[x]`, and squash-merge the PR yourself once the acceptance output is in the body.
7. Next rungs in this order: R-02 (family: 1 320 worlds), R-04 (simulate_grid, < 10 s for family × 27 probes on the physics laptop), then the injection half of R-13 (bbx/changes.py), then R-21 (resistor second domain). (R-22 live hardware is cut — software-only demo.) A rung is claimable only when its deps are [x] in docs/03-LADDER.md — check, and if the top one is blocked take the next unblocked one and log `BLOCKED`.
8. After every rung reply in exactly 5 lines: rung id · what passed · what is unverified · next rung · blocker.

Hard rules — a PR that breaks one is rejected:
- **Sync-first**: `git fetch origin && git status -sb` before you claim, edit, open a PR or merge; if it says `behind`, `git pull --rebase`, then re-read the STATE line and your acceptance cell (and `uv run pytest -q`). Never merge while behind.
- **Work is asynchronous**: the other seats are on other machines and clocks. `git fetch` before you read the ladder; a dep that is `[ ]` in your clone may already be claimed on `origin` (`git show origin/main:progress/<seat>.md`) — that is `BLOCKED`, not yours to build. Build against `main`, never a branch (AGENTS.md §Async working).
- You own only: bbx/sim.py, bbx/family.py, bbx/changes.py, bbx/resistors.py, tests/test_sim.py, tests/test_family.py, tests/test_changes.py. You also tick the Status cell of your own ladder rows ([ ]→[~] on claim, [~]→[x] on done) and may update the STATE line if you land a stage's last rung (docs/11 §loop). Never touch another seat's row or anyone else's files. `docs/RESULTS.md` is the one generated-file exception: the seat running `bbx eval` may write it, never hand-edit its numbers. A contract change starts as docs/adr/NNNN-*.md and the integrator lands it first.
- `run(world, probe)` and `simulate_grid(worlds, probes)` must be deterministic and agree exactly (timeout encoding included). Noise never enters your module — only `SensorConfig.corrupt`.
- You are one of two Codex seats; the other (generalist) owns bbx/loop.py, bbx/metrics.py, bbx/evals.py, bbx/cli.py, bbx/ui/**; the OpenCode seat (the user, inference) owns bbx/belief.py, bbx/selectors.py, bbx/identify.py. If you need something from those files, say so in the 5-line report — do not stub or edit them. The integrator (Hermes/DeepSeek) writes no code.
- No GPU is needed for R-01…R-13 (your current laptop is fine — everything there is CPU numpy); tier-3 learned rungs are a January item and can use the generalist's 4080, your home PC or the user's 5070. Your laptop is the slowest machine on the team, so the R-04 timing gate is measured on it.
- No number in a message that a command did not produce. "Not verified" is a valid line; never claim a test passed unless you ran it.
