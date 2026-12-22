---
name: demo
description: Use when preparing, changing, or rehearsing the 90-second demo, or when a rung touches the UI — run the scenario, check the beats, record the fallback.
---

# The 90-second demo

The script is docs/06-DEMO-90S.md: five beats, each mapped to rungs. A rung that is not in a beat
does not block S2.

## Run it
```
uv run bbx demo --scenario all --seed 0 --serve     # live path
```
The backup video `demo-out/90s.mp4` is **not recorded by an agent** (there is no `--record` flag): the
team screen-records one clean `--seed 0` run at the final pack (R-38, `docs/09`).
Scenarios: `mini` (R-06), `ambig` (R-11/R-12 — two worlds no probe separates), `change` (R-13),
`all` (R-09 … R-15).

## A beat is done when
- it runs from `--seed 0` with no manual fixups;
- every number on screen is read from the trace/meta (`EpisodeTrace`), not typed in the page;
- the "truth" of the hidden world appears only after `/reveal`;
- a person who has not read the docs watches once and can say what happened.

## Checklist before calling S2 done
- [ ] three consecutive runs, each ≤ 90 s
- [ ] `docs/06-DEMO-90S.md` must-say sentences are verbatim
- [ ] the backup video (team-recorded at R-38, `docs/09`) is linked from the README top and plays
      offline on the demo laptop
- [ ] the numbers shown match the current docs/RESULTS.md
- [ ] control episode (no change) shows zero false alarms
- [ ] the fallback is rehearsed: switching to the video takes < 10 s, no live debugging
