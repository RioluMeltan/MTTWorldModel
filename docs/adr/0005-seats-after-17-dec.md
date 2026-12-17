# 0005 · Seats: four owners, the integrator writes no code, OpenCode is the inference seat

**Status:** accepted — amends 0002 (ownership/seat list only)
**Date:** 2026-12-17
**Owner:** integrator · requested by: user (Q4)

## Context
The boot scaffold assumed three seats: DeepSeek integrator (who wrote code), codex-a inference,
codex-b physics. The user's actual team: **the user is the ML expert and the team's DeepSeek person** (the DeepSeek model runs both the Hermes seat and the OpenCode seat), and wants **Hermes to stop writing code**, running **OpenCode with DeepSeek** on their machine for coding instead; the two
Codex teammates are **a generalist** and a **physics** person. *(Hardware, corrected 17 Dec: user — RTX 5070 Laptop 8 GB; generalist — **RTX 4080** (not 'no GPU'); physics — weak laptop now, home desktop ~RTX 3070. No GPU is needed before tier 3; see docs/08 Q4.)*

## Decision
Four owners on the same seam (`docs/02-CONTRACTS.md`):

| seat | who | owns |
|---|---|---|
| **I** integrator | Hermes (this session, DeepSeek model), this machine | `docs/**`, `prompts/**`, `.agents/skills/**`, `knowledge/**`, the ladder, contract changes via ADR. **No code.** |
| **O** opencode | OpenCode with the DeepSeek model (`deepseek/deepseek-flash`) on the user's machine; the user (ML, the "DeepSeek person") directs it | `belief.py`, `selectors.py`, `identify.py`, `smc.py`, `surrogate.py`, `amortized.py` |
| **G** generalist | Codex teammate 1 | `loop.py`, `metrics.py`, `evals.py`, `cli.py`, `ui/**`, fixtures |
| **B** physics | Codex teammate 2 | `sim.py`, `family.py`, `changes.py`, `resistors.py` |

Old owner letters: `A` → `O`; the old code half of `I` → `G`. One prompt per module for OpenCode
(`prompts/opencode/`), one rung per prompt for Codex; the OpenCode seat **commits, does not push**
(the user reviews the diff and runs the tests).

## Alternatives rejected
| alternative | why not |
|---|---|
| user keeps writing inference code by hand | the user prefers OpenCode to drive it; OpenCode's one-module-per-prompt rule fits the rungs |
| integrator keeps the loop/evals/UI code | the user asked Hermes not to code; also the integrator would become the bottleneck over 10 days |
| rename the codex-a/b prompts to new letters everywhere | churn with no gain: seats are letters, the prompt files keep their names, only the roles changed |

## Consequences
- **Which earlier claims die:** the seat table in `docs/07-WORKFLOW.md` and the ownership map in
  `docs/02-CONTRACTS.md` (superseded by this ADR); the ownership paragraph of `AGENTS.md`;
  `prompts/01-start-codex-a.md` now starts the generalist on **R-08**, `prompts/opencode/p1…`
  starts the user on **R-03 + R-05**.
- The ladder's Owner column was remapped mechanically (`A`→`O`, `I`→`G` for code rungs, R-00 stays I).
- Contract edits: proposed as an ADR by anyone, landed by I (a text file — I still edits docs, not code).
- A possible 4th teammate (Q6) would need a new seat + ownership column before touching a file.
