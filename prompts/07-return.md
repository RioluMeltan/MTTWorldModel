You were offline; the repo moved and work that needed you was covered (docs/07 §Cover, ADR-0007).
Read this before claiming anything.

1. Sync: `git fetch origin && git checkout main && git pull --rebase`, then `uv run pytest -q` and
   `uv run bbx verify`.
2. Read, in this order:
   - the STATE line and the COVERS block at the top of docs/03-LADDER.md;
   - every `covers/<RUNG>.md` that names you as owner — your handback (what was built, the acceptance
     output, what was decided, what is still open);
   - `git log --oneline -25 | grep -i "cover <YOUR LETTER>"` for the cover commits, then read one if
     the changes look unexpected;
   - the tail of your own progress/<you>.md.
3. For each covered row, run its acceptance command exactly as written in the row:
   - passes → append `ACK COVER R-xx (<coverer>, <sha>) — verified <command>` to your progress file
     and delete that rung's line from the COVERS block;
   - fails or partial → set the row's Status cell back to `[~]`, add `REOPEN R-xx <what is missing>` to
     the COVERS line, fix it (or tell the leader).
4. Never redo a covered rung from scratch; never revert another seat's tick. A row you remember
   claiming may be `[x]` now — read it, do not re-claim.
5. Re-read every row whose Owner is you: some may be `[x]`, `[!]`-cut or reassigned while you were
   gone. Then pick your next claimable rung in the open stage from the STATE line, or report
   `queue empty — awaiting gate`.
6. Reply in 5 lines: what you verified, what you reopened, what is next, any blocker.
