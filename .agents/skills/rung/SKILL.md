---
name: rung
description: Use when starting, working on, or finishing a rung in docs/03-LADDER.md — claim it, branch, implement to the acceptance test, merge, log it, and open the next stage if it was the stage's last rung.
---

# Working a rung

0. **Sync first.** `git fetch origin && git status -sb` — if `behind`, `git pull --rebase`. Re-read the
   STATE line and your rung's acceptance cell after the pull; the new text is the spec. Repeat
   (`git fetch` — never merge while behind) right before you open and before you merge the PR.
1. **Read the STATE line and the COVERS block** at the top of docs/03-LADDER.md — they name the open
   stage and any rung that another seat has covered. Then **pick**:
   the highest row in that stage with your owner letter, status `[ ]`, all deps `[x]`. If the top one
   is blocked, append `BLOCKED R-xx waiting on R-yy (<seat>)` to progress/<you>.md and take the next
   unblocked one. Do not claim from a closed or held stage.
2. **Claim** (only after `git fetch origin`): append `CLAIM R-05 <UTC time>` to progress/<you>.md, and
   tick **your own** row's Status cell `[ ]` → `[~]` in the claim commit. Touch no other row. The
   `CLAIM` line is what tells the other seats (whose clone may still show `[ ]`) that this rung is
   taken — so write it before you start, not after.
3. **Branch.** `git checkout main && git pull --rebase && git checkout -b r/R-05-<slug>`
4. **Read the acceptance cell as a spec, not a suggestion.** Read bbx/contracts.py for every type you
   touch. If the rung needs something the contract does not have: stop, write
   docs/adr/NNNN-<slug>.md from the template, and do not edit contracts.py yourself.
5. **Test, then code.** If the acceptance cell names a test file (tests/test_<module>.py), create it
   with the acceptance checks first. Replace the stub (`raise NotImplementedError("R-05 (codex-a): …")`).
6. **Definition of done:**
   - [ ] the acceptance command runs and its output is pasted in the PR body
   - [ ] `uv run pytest -q` green; no existing test deleted or weakened
   - [ ] `git diff --stat main...HEAD` touches only files you own (+ your ladder row's Status cell)
   - [ ] commit `[R-05] <imperative summary>`, one rung per branch
   - [ ] your ladder row ticked `[x]`
   - [ ] progress line `DONE R-05 <short sha> <one-line result>`
   - [ ] a number or claim in the rung → run the `eval-gate` skill first
7. **PR + merge.** Title `[R-05] <rung name>`; body: what changed / acceptance output / known gaps.
   Push, open, **squash-merge it yourself** (the leader or integrator may block with a comment).
   Reply in 5 lines: rung id · what passed · what is unverified · next rung · blocker.
8. **One rung at a time.** Do not open a second branch until the first is merged.
9. **Covered this rung for an absent owner?** Write `covers/<RUNG>.md` from covers/TEMPLATE.md before
   you close it; record the COVERS line (docs/07 §Cover).
10. **Was this the stage's last rung?** (every row of the stage is `[x]` or `[!]`): run the gate
   evidence from docs/11-ROADMAP.md, paste its output as a `GATE Sx …` line in progress/<you>.md,
   and rewrite the STATE line to the next stage — that opens it for everyone. If the evidence is not
   green, write `GATE Sx FAILED <what is missing>` and do not open. Skip if the leader posted `HOLD`.
