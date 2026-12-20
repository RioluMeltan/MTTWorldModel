# 08 · Open questions (answers in; defaults where still open)

A doubt goes here, not into a redesign. **Answered 17 Dec** by the user unless marked open.
"The repo is built on" = the default the docs/code currently assume.

| # | Question | Answer / default | Status |
|---|---|---|---|
| Q1 | Deadline | **MVP due Mon 28 Dec 2026**; submission-ready Sun 27 Dec, freeze after. Semi-final 22–24 Jan 2027 (Guangzhou). Qualifier detail beyond the date is unknown. | **answered** — the ladder is re-paced (ADR-0004) |
| Q2 | Hidden-world domain | **Team decision pending** — options scored in `docs/10-DOMAIN-OPTIONS.md` (recommendation: B = 2D board + 3D presentation). Repo currently assumes A (ADR-0001). Decide by **19 Dec** if changing (after that, B's rungs are re-work). | **open — team** |
| Q3 | GitHub repo | `https://github.com/RioluMeltan/MTTWorldModel`, public, MIT (`LICENSE`) | **settled** |
| Q4 | People, expertise, hardware | **User = ML expert** (owns inference, `O` seat via OpenCode; **RTX 5070 Laptop, 8 GB VRAM, 32 GB RAM, torch not installed**) · **generalist** (Codex, `G`; **RTX 4080 — corrected 17 Dec; the strongest GPU on the team**) · **physics** (Codex, `B`; **weak laptop now — CPU-only work is fine — home desktop with a decent GPU, ~RTX 3070, unconfirmed, and only reachable from 27 Dec — the WRAP day — so no rung may depend on it**). **Generalist laptop is slightly better than the physics laptop** → the physics laptop is the slowest machine (R-04's performance gate), the generalist's laptop runs the eval harness, and the 90 s demo is recorded/played on the user's 5070 laptop. Nothing in tiers 1–2 needs a GPU: the simulator is analytic numpy, the EIG grid is 1 320 × 27 = 35 640 vectorised rollouts. Tier-3 learned rungs (R-17/R-18) run on the generalist's RTX 4080 or the user's 5070 (or the physics home PC); at our scale an MLP trains on CPU too, so the GPU is nice-to-have, not a gate. **No torch / CUDA installs before the MVP** — a classic time sink. Benchmarks are taken on the **slowest machine** (physics laptop): R-04's timing gate is measured there. **Expertise, not GPU, drives the pitch and the learning packs** — the ML person covers the AI + CS aspects. | **answered** (ADR-0005; corrected 17 Dec) |
| Q5 | Track | **World Model** | answered |
| Q6 | Team size | 3 confirmed; **a 4th is possible, not confirmed**. Nothing depends on it — a new person needs a new seat column first (docs/02-CONTRACTS.md). | open, non-blocking |
| Q7 | Name | **BLACK BOX** in the write-up/UI; repo is `MTTWorldModel` | settled |
| Q8 | Repo visibility + licence | **public**, **MIT** | settled (`LICENSE` added; flip visibility on GitHub — only the user can) |
| Q9 | Physical hardware box (R-22) | **No hardware — none can be obtained; the demo is software-only. R-22 is cut (leader, 18 Dec); the R-21 resistor domain is simulated, not a bench.** | settled (18 Dec) |
| Q10 | Probe space + sensor channels | frozen at **27 probes / 3 channels** — it defines identifiability (C3); change is an ADR + re-run eval | frozen |
| Q11 | What the qualifier wants | **all three** — repo link + video + short write-up (`docs/09-WRAP-UP.md` step 3 produces all three); the organiser is ambiguous | **answered** |
| Q12 | Who pushes to GitHub | the user (account owner). The integrator commits locally and prints the command; teammates push their own branches. | settled |
| Q13 | **Concepts / learning material** | every seat's technical concepts must be learnable without notes: list in `knowledge/CONCEPTS.md`, per-seat PDFs at each WRAP in `docs/learn/` — explained so a senior high school student can follow (docs/09 step 4). | **answered — required** |
| Q14 | The "information cost" brainstorm (17 Dec, teammate; digest `knowledge/INFORMATION-COST.md`) | **Framing adopted:** the VOI sentence in `docs/00-BRIEF.md` §The economic frame; anchors K11–K13 in R-27; C1 marked as prior art (K12) not novelty. **Agenda parked:** R-40…R-44 in Parking + `knowledge/INFORMATION-COST.md`. No rung, domain or date changes. | **answered — leader decision, 17 Dec** |
| Q15 | **Staffing — G on vacation from 18 Dec, laptop much weaker** | G keeps only light one-sitting rungs: **R-20** (stage 3), **R-24 · R-27** (stage 4); strong rungs reassigned **R-19 → O**, **R-23 → B**, **R-26 → O**; tier-5 QoL goes to whoever is free (O/B). Rule: if a rung cannot be finished in one sitting (S/M, no GPU, no long eval), G does not start it. **Today (17 Dec):** G finishes R-15 (already `[~]`); if gate S2 opens before the day ends, G may take R-20 (S, one sitting). If R-15 is not finished before G leaves, the leader sends `COVER R-15 → B` (a `[~]` rung needs the leader's line). | **answered — leader directive, 17 Dec** |

**Boot scaffold facts (17 Dec):** `.agents/skills/` for repo skills (Codex auto-loads); package name
`bbx`; `uv` for the environment; ADR-0001/0002/0003; licence MIT; GPU per person recorded above.
