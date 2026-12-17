# 0007 · Cover — a temporarily offline seat's rung can be worked by another seat

**Status:** accepted — amends 0002 (file ownership) and 0006 (owner ticks own row) with one exception.
*Amended 17 Dec: cover is symmetric — the trigger includes "out of credits / unreachable", and either
Codex seat may be the coverer (G covers B as B covers G).*
**Date:** 2026-12-17
**Owner:** integrator · requested by: user (codex-a is offline for long stretches)

## Context
The generalist seat (G) is offline much of the day; its rung (e.g. R-14, R-15) then blocks the
critical path while other seats sit with an empty queue (after the R-13 merge, B's stage-2 queue is
empty). The ownership rule (0002) forbids another seat editing G's files, and 0006 made each owner
tick its own row. Without an exception the only alternatives are waiting or an ad-hoc takeover that
nobody records — and the real risk is **two seats building the same rung** when G returns.

## Decision
A seat whose own queue is empty may **cover** an absent seat's rung when the owner has not touched
the repo for two sync slots (or has not answered a BLOCKED that needs them):
- an unblocked `[ ]` rung of the open stage: always coverable; a `[~]` rung: only on the leader's
  one-line `COVER R-xx → <seat>`;
- recorded in three places in the same commit: `progress/<coverer>.md` (`COVER R-xx … owner=G
  covering=B scope=<files>`), the **`COVERS` block** under the `STATE` line in `docs/03-LADDER.md`
  (`R-14 · owner G · covered by B since <UTC> · scope <files> · back-to-owner: <cmd>`), and the
  covered row's Status cell ticked as `[x] (cover G)`; commit prefix `[R-14][cover G]`;
- the Owner column is not changed; the coverer edits only the covered owner's files, only for that
  rung, and never the covered seat's progress file;
- **on return** the owner runs docs/07 §Returning after an absence: sync, read COVERS + `git log`
  for `[cover <you>]`, run each covered acceptance; pass → `ACK COVER` + delete the COVERS line
  (ownership stays theirs); fail/partial → set the cell back to `[~]`, `REOPEN R-14`, fix. Never
  redo a covered rung from scratch; never revert another seat's tick.

## Alternatives rejected
| alternative | why not |
|---|---|
| wait for the owner | after R-13 the whole rest of stage 2 is G's — the MVP would wait on one laptop being awake |
| permanent reassignment (rewrite the Owner column) | churn and confusion when the owner returns; the rung stays theirs, the cover is a temporary exception |
| no recording, just ask in chat | two seats build the same rung; nothing in the repo says who did what |

## Consequences
- **Which earlier claims die:** 0002's "you own the files, no exception" and 0006's "only the owner
  ticks its row" now carry the cover exception (a coverer ticks the row with the `(cover G)` marker).
- The `COVERS` block is the one thing every seat reads before claiming — that is what stops the
  duplicate-work failure.
- `AGENTS.md` rule 1 (exception) + new rule 10; docs/07 §Cover + §Returning; docs/11 leader call
  `COVER R-xx → <seat>`; the `rung` and `sync` skills mention the COVERS block.
- Leader can always stop a cover with `CUT`/`REASSIGN`/`HOLD`.
