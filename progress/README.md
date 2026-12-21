# progress/ — append-only claim ledger

One file per seat: `deepseek.md` (I) · `opencode.md` (O) · `codex-a.md` (G) · `codex-b.md` (B) ·
`auditor.md` (A — added 21 Dec, rung R-45).
**Append to your own file only.** Each seat ticks **its own** rung row in `docs/03-LADDER.md`
(`[ ]` → `[~]` → `[x]`) in the same commit; the progress lines are the audit trail the integrator
spot-checks (and the record of `GATE Sx` lines).

## Line grammar (one line per event, UTC time)
| first word | when | example |
|---|---|---|
| `JOIN` | first sync after reading the docs | `JOIN codex-a 2026-12-18T09:02Z reading done` |
| `CLAIM` | you start a rung — this is how another seat (whose clone still shows `[ ]`) knows it is taken | `CLAIM R-03 2026-12-18T09:05Z` |
| `DONE` | acceptance test passed | `DONE R-03 a1b2c3d pytest -q 24 passed` |
| `BLOCKED` | a dep is `[ ]` | `BLOCKED R-11 waiting on R-04 (codex-b)` |
| `SYNC` | every sync point | `SYNC 2026-12-18T12:00Z main=9f2c1aa tree=clean` |
| `NOTE` | an assumption, a doubt, a question (see also docs/08-OPEN-QUESTIONS.md) | `NOTE R-05: EIG costs 0.4 s per probe on 1320 worlds` |
| `FINAL` | on WRAP | see docs/09-WRAP-UP.md |

Never rewrite history here — append. The log is the audit trail: rung → claim → commit → acceptance.
