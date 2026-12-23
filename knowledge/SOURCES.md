# Sources

What the prior conversation established, and what it means for us. IDs are cited in docs and PRs as `[K1]` etc.
Every entry: what it already does → what we may claim. Read before writing a "novel" sentence.

| ID | Source | Already does | What we may say |
|---|---|---|---|
| K1 | Black Box puzzle — Eric Solomon, 1977 (chiark.greenend.org.uk/~sgtatham/puzzles/doc/blackbox.html) | players infer hidden objects from rays in a sealed rectangle | the *interaction form* is 50 years old — our contribution is not the box, it is the inference + experiment design + identifiability |
| K2 | Neural Relational Inference — Kipf et al., ICML 2018 (proceedings.mlr.press/v80/kipf18a.html) | learn a latent interaction graph + dynamics from trajectories | we do **not** claim to invent latent-structure learning; we study it under a tiny probe budget and with an honest "cannot distinguish" |
| K3 | Intuitive Experimentation in the Physical World — Bramley et al., Cognitive Psychology 2018 | humans actively probe to learn hidden physical properties | motivation for active experimentation (a scientist in the loop), not a novel algorithm |
| K4 | Online Bayesian Experimental Design for Partially Observed Dynamical Systems — Pérez-Vieites et al., 2026 (proceedings.mlr.press/v306/perez-vieites26a.html) | online EIG selection under partial observability | "we invented Bayesian experimental design" is false; our delta is the identifiability-aware stop/advice + the discrete bounded family + the demo |
| K5 | Bayesian Online Changepoint Detection — Adams & MacKay, 2007 (arxiv.org/abs/0710.3742) | detect distribution change online | we apply a changepoint idea to a hidden world model; it is a standard tool, not a claim |
| K6 | Active Valve Probing for Sparse-Sensor Leak Localization — IEEE 11670453 | active probes + sparse sensors localize hidden leaks | the real-world anchor is genuine (inspection, sparse sensing); we are not doing leak localization |
| K7 | EPANET (epa.gov/water-research/epanet) · K8 WNTR (pypi.org/project/wntr, github.com/USEPA/WNTR) | open hydraulic simulation of water networks | the second-domain option if we go water (R-21 uses the resistor analogue instead) |
| K9 | Coupled modeling framework for proactive design of debris-flow barrier placements — Scientific Reports 2025 (nature.com/articles/s41598-025-15290-4) | the old RUNOUT idea is already taken | RUNOUT is not our project |
| K10 | neXus × Hackbridge 2027 — nexushk.tech/university + World Model track page (screenshots, 17 Dec 2026) | track page: "worlds you can step into, that change and respond"; covers 3D scenes/video, physics & environment simulation, agents in virtual worlds, games/digital twins; tools 3D generative models, video generation, Unreal/Unity/three.js, physics engines, RL; ideas: text→playable multiplayer 3D scene, robot simulation playground, game world that reacts to players | the judge's three questions (interactive & consistent world; complete, live pipeline; real use) — restated in docs/00-BRIEF.md §"The track in its own words" |

| K11 | EPA — *Economic Analysis for the Final Lead and Copper Rule Improvements* (2024), Exhibit 4-77, printed p. 427 / PDF p. 428 (epa.gov/system/files/documents/2024-10/508_lcri_final_ea_10-21-2024.pdf#page=428) | unit survey costs: visual $40.50, vacuum excavation $371.81 ($307.60 + $64.21), mechanical excavation $1,490 **pre-adjustment survey average** per service line | the **underground service-line anchor** (R-27): heterogeneous probe costs on a fixed prior, a decision per pipe; 100 000 pipes × ~$300 ≈ $30 M is a *hypothetical scale calculation*, not a field result |
| K12 | Severson et al. — *Closed-loop optimization of fast-charging protocols for batteries*, Nature Energy 2020 (Stanford summary: storagex.stanford.edu/publications/battery-lifetime-extension) | 224 protocols, ML-guided closed loop: **16 days vs 500+ days** | the precedent for "AI cuts experiment count" — cite it; do **not** claim C1 as novelty |
| K13 | US DOE — *Geothermal Exploration Policy Mechanisms* (2014), p. 15 (energy.gov/sites/prod/files/2014/07/f17/geothermal_exploration_policy_mechanisms_0.pdf) | full-size exploration well activity: **$6–10 M** (historical estimate) | the "most probable spot ≠ most informative next hole" line; an anchor for R-19 |
| K14 | ATSB — *The Operational Search for MH370* (2017), p. 17 (atsb.gov.au/sites/default/files/investigation-reports/operational-search-for-mh370_final_3oct2017.pdf) | A$198 M: the operational search to mid-2017 | scale of the search problem; also the "what does a negative result tell you?" question |
| K15 | UK Rodent Eradication Best Practice Toolkit (confirmatory survey ~2 years after treatment) | absence cannot be proven by sampling alone | the absence/existence question (R-40) |
| K16 | Lewis & Rao — *The Unfavorable Economics of Measuring the Returns to Advertising*, QJE 2015 (academic.oup.com/qje/article-abstract/130/4/1941/1914592) | 25 large ad field experiments, ~$2.8 M digital spend; median ROI CI width > 100 pp | the counterfactual ("there is no box — it is a world that did not happen") — the causal-uncertainty case; not our core |
| K17 | NASA — *OSIRIS-REx Unlocks More Secrets from Asteroid Bennu* (nasa.gov) | inferring interior density from trajectory and ejecta motion | "a natural black box"; passive experiments (R-43) |

## The three judge questions, restated as repo rules
1. *Is the world model interactive and consistent?* → R-09 (judge builds + seals), R-10 (unseen probe
   predicted before it runs), I2 in docs/04 (deterministic grid).
2. *Is the pipeline complete and demoable live?* → R-15, the S2 gate, the fallback recording.
3. *Is there a real use?* → R-27 anchor slide (inspection / digital-twin calibration, labelled
   synthetic), and C3: "which sensor should I install?" is a decision an operator actually makes.
