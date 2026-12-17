---
name: sync
description: Use before starting a new rung, before opening a PR, or when main has moved or a conflict appears — pull, verify green, log the sync, pick the next rung.
---

# Sync with main

Sync-first is a rule, not an occasion: run steps 1–3 before you claim, before you edit, before you
open a PR, before you merge, and after any long run — not only at the clock slots.

1. `git fetch origin`
2. On your feature branch: `git checkout main && git pull --rebase && git checkout -` then
   `git rebase main`.
   - conflict in a file you do **not** own → `git checkout main -- <file>` (take main's version), keep
     going, and tell the owner;
   - conflict in your own file → resolve it in the rebase.
3. `uv sync && uv run pytest -q` — must be green. If **main itself** is red, stop and report the
   failing test; do not patch another owner's module.
4. Append: `SYNC <UTC time> main=<short sha> tree=clean|dirty` to progress/<you>.md.
5. **Holding no claim?** Check `git fetch origin`: a dep that is `[ ]` locally may be claimed on
   `origin` (`git show origin/main:progress/<seat>.md`) — that is `BLOCKED … (claimed by <seat>)`,
   not yours to build. Re-read the STATE line in docs/03-LADDER.md. If the open stage changed (a
   gate opened), its rungs are now claimable. Pick the highest one for your letter (`[ ]`, deps `[x]`),
   tick your row `[~]`, append `CLAIM R-xx <UTC>`.
6. **Back after an absence?** Run the checklist in docs/07 §Returning after an absence first: read the
   COVERS block, `git log` for `[cover <you>]`, run the acceptance of each covered row, ACK or REOPEN.
7. Reply in 5 lines: current rung · what passed · what is unverified · next rung · blocker.

Sync points: 09:30, 14:00, 21:00 HKT every day of the MVP sprint; 12:00 and 20:00 after the MVP; and
any time main has moved, before a new rung, or before a PR. See docs/07-WORKFLOW.md.
