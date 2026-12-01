---
bibkey: helseth2023hydropowera
title: "Hydropower Aggregation by Spatial Decomposition - An SDDP Approach"
authors: "Helseth, Arild; Mo, Birger"
year: 2023
venue: "IEEE Transactions on Sustainable Energy 14(1), 381-392"
peer_reviewed: true
methods: [sddp-time-series, benders-decomposition, hydro-production-function]
review_sections: [modelling-phs-plants]
relevance: medium
read_by: []
added: 2026-12-01
takeaway: "Long-term SDDP on aggregated hydropower (one equivalent energy reservoir per watercourse) that is constrained by feasibility cuts from the detailed watercourse; the cuts can be built during the SDDP run or before it. Both variants reach about the same bound, 5.9 % above the aggregated model, at a higher computation time; building the cuts before the run was the faster of the two."
---

# Hydropower aggregation by spatial decomposition (Helseth and Mo, 2023)

_Read on 2026-12-01 from the PDF supplied by Anders (the published IEEE version, pp. 381-392): abstract, introduction, problem description, Sections III-IV (method), Section V (experiments) and the conclusion. Table I (computation times) is an image and is not in `paper.txt`; its numbers are not recorded here._

## Research question / purpose
How can a long-term scheduling model keep the low dimension and fast convergence of an aggregated hydropower description and still respect the limits of the detailed watercourses? The paper links the two descriptions inside SDDP through feasibility cuts (pp. 382-383).

## Setting
- **System:** a test system with four price areas, about 70 % hydropower, the rest wind and 20 thermal units. Three areas hold one watercourse each, built on real Norwegian watercourses, with 33 power stations in total (p. 388). No pumping.
- **Markets:** a cost-minimising system model with thermal generation, price-elastic demand and curtailment; no reserve markets.
- **Horizon and resolution:** 3 years in weekly stages, each week in 56 time steps of 3 hours (p. 388).

## Method
- **Model type:** linear weekly decision problem on equivalent energy reservoirs (EER), one per watercourse and price area, with EER volume and normalised inflow as state variables (pp. 383-385). A separate linear problem for each detailed watercourse checks whether the EER's generation schedule and end volume can be delivered (p. 385).
- **How uncertainty is represented:** inflow to the EERs by a first-order vector autoregressive model; 200 scenarios re-sampled in each forward iteration and 12 noise terms per stage in the backward iteration (pp. 383, 388).
- **Solution method:** SDDP on the aggregated problem. If a trial EER decision is infeasible in the detailed problem, its dual values give a linear inequality, a feasibility cut, that is added to the aggregated problem (two-stage Benders decomposition between the two descriptions, p. 386). Two variants: dynamic cuts built in the forward iterations (p. 387) and static cuts computed before the SDDP run on sampled states, with identical cuts removed (p. 387; the numbers of cuts are on p. 388).
- **Key modelling choices and assumptions:** piecewise-linear concave generation per station; the aggregated EER overestimates flexibility because it uses best efficiencies and sums of capacities (p. 384); a maximum of 100 iterations, with stabilisation of the lower bound as the practical convergence criterion (p. 388).

## Data / case
Four cases (p. 388): REF (aggregated, no feasibility cuts), DYN-FC (cuts built during SDDP), STAT-FC (cuts built before SDDP; 100,000 cuts per stage created, 500 to 1000 left after removing equal ones), DET (the detailed hydropower written into the decision problem).

## Key findings
- (p. 389) DYN-FC and STAT-FC converge to approximately the same lower bound, 5.9 % above REF. DET is about 0.045 % above the two after 100 iterations.
- (p. 389) REF is faster to solve than DYN-FC and STAT-FC. DYN-FC is faster in the first iteration and slows down as cuts accumulate; STAT-FC has a fixed number of cuts and a modest increase over the iterations. DET is much slower.
- (p. 389) In a single-scenario test the order is the opposite: 38 s (DYN-FC), 213 s (STAT-FC), 1250 s (DET).
- (p. 390) Differences in simulation results between DYN-FC and STAT-FC are small, so only REF and STAT-FC are compared. With feasibility cuts the extreme generation levels are used less and prices are higher on average, with higher spikes.
- (p. 391, conclusion) Feasibility cuts significantly increase computation time, the state dimension is kept and convergence rates do not change notably; computing the cuts before the run proved faster than creating them within SDDP.
- (p. 383, contributions) A priori computation and removal of identical cuts reduce computation time significantly without compromising solution quality.

## Strengths
A formal link between the aggregated and the detailed description inside SDDP; tested on realistic watercourses; the trade-off between precision and computation time is stated openly.

## Weaknesses / limitations
- No comparison with an SDDP model of the detailed system without aggregation (p. 389).
- The static cuts cannot cover all states by sampling; in the single-scenario test they give a slightly lower objective value (p. 389).
- The authors note that the reference EER could have been constrained further by adjusting its parameters (p. 391).

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Literature review, modelling: detail against computation time in SDDP | feasibility cuts as a way to bring plant detail into an aggregated SDDP model, and what it costs | pp. 382-383, 389, 391 |
| Literature review: the group's three sentences on feasibility cuts | all three are supported: cuts before or during the run, similar results, the earlier variant faster, both slower than the aggregated model | pp. 383, 389-391 |
| Method: stopping SDDP | a maximum of 100 iterations with stabilisation of the lower bound as practical criterion | p. 388 |
| Model precedents: constant conversion against piecewise-linear generation | the aggregated model with best efficiencies overestimates flexibility | p. 384 |

## Useful quotes (with page numbers)
> "Computing feasibility cuts prior to an SDDP run proved to be faster" (p. 391)

## Follow-up references to check (backward snowballing)
- `helseth2024approximating` (in the library) continues this work with lower-dimensional feasibility cuts.
- Gjelsvik, Mo and Haugstad (2010), reference [13] of the paper, is `gjelsvik2010`.
