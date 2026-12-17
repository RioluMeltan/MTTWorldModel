COVER <RUNG> → <YOU>. <OWNER> is offline (or out of credits) and <RUNG> (<rung name>) is still `[ ]`
in the open stage, unblocked (deps `[x]`); your own queue is empty. Fill the placeholders yourself
from docs/03-LADDER.md. This template is symmetric: the same prompt covers G→B (`owner=B`, `YOU=G`)
and B→G — copy it as-is and fill the two letters.

1. Sync: `git fetch origin && git checkout main && git pull --rebase`, then `uv run pytest -q` and
   `uv run bbx verify`. Read the STATE line and the COVERS block at the top of docs/03-LADDER.md.
2. Read the `<RUNG>` row's acceptance cell — that is the spec — plus docs/07 §Cover, AGENTS.md rule 10
   and covers/TEMPLATE.md.
3. Claim and record, all in the same commit (three places + a cover file):
   - `progress/<you>.md`: `COVER <RUNG> <UTC> owner=<OWNER> covering=<YOU> scope=<files> gate=<command>`,
     then `CLAIM <RUNG> <UTC>` as usual;
   - the COVERS block in docs/03-LADDER.md: `R-xx · owner <OWNER> · covered by <YOU> since <UTC> ·
     scope <files> · back-to-owner: <acceptance command>`;
   - the row's Status cell: `[ ]` → `[~]` → `[x] (cover <OWNER>)` when the acceptance passes;
   - commit prefix `[<RUNG>][cover <OWNER>] <summary>`.
4. Build to the acceptance cell: same tests, same numbers. Edit ONLY the covered owner's files that
   this rung needs (plus your own progress file and covers/<RUNG>.md). Never edit the covered seat's
   `progress/<seat>.md`. Never touch an unrelated row in the ladder.
5. Before closing rung: write `covers/<RUNG>.md` from covers/TEMPLATE.md — acceptance output, what you
   decided that the owner would otherwise have to re-derive, what is unverified.
6. `DONE <RUNG> …` in progress; tick `[x] (cover <OWNER>)`; merge.
7. Stop. Do not take another <OWNER> rung unless the leader sends `COVER <RUNG2> → <YOU>`.
