# INFORMATION-COST — the "what is knowledge worth paying for?" brainstorm (digest, 17 Dec)

Source: a teammate's brainstorm (message of 17 Dec 2026, ~886 lines, not in the repo). It deliberately
set aside BLACK BOX / World Model / the hackathon to ask: **what information is worth humans paying
millions for?** Kept here because the team adopted its framing (VOI) and parked its agenda (R-40…R-44).

## The question
Sometimes people pay millions only to learn the answer — and then may decide to do nothing. Human
beings pay four kinds of cost for knowledge: **money · time · risk · destruction**. If AI can cut any
one of these while keeping a reliable judgement, it creates value.

## The 12 problems (industry → what they want to know → what it costs)
| # | industry | what they want to know | cost (per the brainstorm) |
|---|---|---|---|
| 01 | geothermal | is there a heat source worth drilling | $6–10 M per full exploration well [K13] |
| 02 | deep-sea search (MH370) | where is the object | A$198 M to mid-2017 [K14] |
| 03 | battery R&D | how long will this cell last | hundreds of days (16 days vs 500+ with ML [K12]) |
| 04 | offshore wind | what is under the seabed | 12–20 weeks of survey vessels, $20–25 k/day |
| 05 | mineral exploration | ore body shape / grade | many drill holes |
| 06 | archaeology | is something under the site | excavation, irreversible loss |
| 07 | ecology | are the invasive rats really gone | ~2 years of confirmation survey [K15] |
| 08 | space | asteroid interior density | a space mission [K17] |
| 09 | urban infrastructure | are the service lines lead | $40.50 / $371.81 / $1,490 per pipe [K11] |
| 10 | fisheries | how many fish remain | survey ships + acoustic surveys + stats models |
| 11 | advertising | did the ad cause the sale | 25 field experiments, $2.8 M, CI width >100 pp [K16] |
| 12 | materials | how will it degrade in 30 years | decades of aging tests |
(numbers with a [K…] are in `SOURCES.md`; the rest are the brainstorm's own estimates and are labelled as such.)

## Six kinds of unknowability
| kind | why the information is unavailable | examples |
|---|---|---|
| Spatial | not reachable in space | geothermal, minerals, seabed |
| Temporal | the future has not happened | batteries, material ageing |
| Structural | the inside is invisible | asteroids, underground infrastructure |
| Existential | cannot confirm a thing is **absent** | rats, deep-sea search |
| Causal | cannot observe the counterfactual | advertising, policy |
| Destructive | observing changes or destroys the object | archaeology, precious materials |

## The value-of-information formula (adopted)
**Net value of information = E[decision improvement] − acquisition cost.**
If information cannot change any decision, a perfect prediction is still worth nothing to the customer.
This is the same quantity our selector optimises: expected information gain per unit cost (`eig_per_cost`,
R-19) plus the stop rule — *stop when the remaining uncertainty cannot change the recommended action*.

## The five questions the brainstorm left open (leader → team)
A. Seeing the inside — how do we know what is inside an object we cannot see?
B. Seeing the future — how do we know what will happen without waiting years?
C. Seeing the alternative — how do we know a world that did not happen?
D. Seeing the absent — how do we confirm a thing that is never found is really absent?
E. Seeing the whole — how does sparse local information explain a huge system?

## What the team decided (17 Dec, Q14 in docs/08)
- **Adopted:** the VOI sentence in `docs/00-BRIEF.md` §The economic frame; anchors K11–K13 for R-27;
  C1 marked as prior art (K12) not novelty.
- **Parked** as post-hackathon agenda (no rung, nothing before 28 Dec): R-40 absence, R-41 destructive
  probe, R-42 heterogeneous probe costs, R-43 passive experiments, R-44 this agenda.
- **Not reconsidered:** the domain, the ladder, the MVP date, the four claims.
