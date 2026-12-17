Goal: R-39 — the UI design pass. Review every judge-facing screen (posterior main · judge-builder ·
reveal · change warning) against a written checklist and fix what fails, using your installed design
skills. After this module the judge demo looks deliberate rather than assembled.

Claimable only when the STATE line of docs/03-LADDER.md says STAGE 3 open (stage 3 opens after gate
S2 + the submission). Check first; if it is not open yet, report "R-39 not yet claimable".

Read: AGENTS.md · docs/06-DEMO-90S.md (what the judge actually sees, and in what order) ·
docs/03-LADDER.md row R-39 (its acceptance cell is the spec) · bbx/ui/** (the app) ·
docs/ui/INDEX.md if it exists · the design skills in your OpenCode config — `design`,
`design-system`, `ui-styling`, `ui-ux-pro-max` — read the relevant ones before you review.

Do:
0. Sync: `git fetch origin && git checkout main && git pull --rebase`; `uv run pytest -q`; `uv run bbx verify`.
1. Run `uv run bbx demo --scenario all --seed 0 --serve`, capture the four screens at 1280 and 375 wide
   → `docs/ui/before-<screen>-<width>.png`.
2. Audit against the R-39 checklist (write the issue list in the report): hierarchy / primary action per
   screen; type scale; spacing scale; contrast (≥ 4.5:1 text, ≥ 3:1 at ≥ 24 px); nothing clipped or
   overflowing at 375; state not carried by colour alone (icon or word too); `prefers-reduced-motion`
   honoured; first load < 2 s locally; console errors [].
3. Fix in `bbx/ui/**` only (+ `tests/test_ui.py`): put the tokens (colour, spacing, type) in ONE place;
   the page keeps reading only the EpisodeTrace JSON and never invents a number.
4. Re-capture: `docs/ui/after-<screen>-<width>.png`; write `docs/ui/INDEX.md` (screen · widths · before ·
   after · one line on what changed).
5. Verify: `uv run pytest -q`; `uv run bbx demo --scenario all --seed 0` still ≤ 90 s and 60 fps on the
   demo laptop; browser console errors `[]` (desktop 1280 and mobile 375).
6. progress/opencode.md: CLAIM R-39 … / DONE R-39 <sha> …; tick the R-39 row; branch
   r/R-39-ui-design-pass; commit "[R-39] UI design pass: …"; merge.

Constraints
- Edit only `bbx/ui/**`, `tests/test_ui.py`, `docs/ui/**`, `progress/opencode.md`, and the R-39 Status cell.
- Do not change the demo script's beats (docs/06), the trace schema (bbx/contracts.py) or any number.
  Do not remove a feature to make a screen look tidier — the 90 s script must still run end to end.
- If a fix needs a change outside `bbx/ui/**`, stop and report it instead of editing another seat's file.

Acceptance: the R-39 acceptance cell, in full. Report: screenshots kept, checklist with pass/fail per
line, what changed, the two commands with output, anything unverified.
