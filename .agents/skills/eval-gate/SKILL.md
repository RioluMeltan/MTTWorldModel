---
name: eval-gate
description: Use before reporting any number, before changing a selector or the simulator, or before quoting a metric — regenerate RESULTS.md, compare, check the kill criteria.
---

# eval-gate

0. **Sync first.** `git fetch origin && git status -sb`; if behind, `git pull --rebase` and
   `uv run pytest -q`. A number produced on a stale checkout is not evidence.
1. **Regenerate, do not remember:**
   `uv run bbx eval --n-worlds 1000 --budget 8 --seed 0 --all --out docs/RESULTS.md`
   This is the published release protocol. For a quick check use
   `uv run bbx eval --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-quick.md`;
   for resistor-only work use `uv run bbx eval --domain resistors --n-worlds 50 --budget 8 --seed 0 --out demo-out/results-resistors.md`.
   Scratch output does not establish the published figures and must not replace the release file.
2. **Quote only from docs/RESULTS.md**, with `N`, `budget` and `seed` beside the number. A number
   typed by hand into prose is a bug (docs/01-PRINCIPLES.md rule 3).
3. **Paired comparisons only:** every baseline on the same worlds, same budget, same sensor noise,
   same prior. A comparison that gives one method more information is not a result.
4. **Check the kill criteria** in docs/05-EVALUATION.md §Kill criteria (K1–K4) before claiming a win.
   If one fires, say so in the PR and the 5-line report — a negative result is reported, not hidden.
5. **Prose follows the table, never the other way:** if your change moves a number quoted in
   docs/00-BRIEF.md §Evidence or docs/06-DEMO-90S.md, fix the prose or tell the integrator.
   `uv run bbx report-check` must exit 0 before wrap-up (R-20).
