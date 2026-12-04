---
bibkey: schaeffer2023
title: "Implications of environmental constraints in hydropower scheduling for a power system with limited grid and reserve capacity"
authors: "Linn Emelie Schäffer, Magnus Korpås, Tor Haakon Bakken"
year: 2023
venue: "Energy Systems (online first)"
peer_reviewed: true
methods: [sdp, uncertainty-modelling]
review_sections: [phs-technology]
relevance: medium
read_by: []
added: 2026-12-04
takeaway: "SDP model (weekly stages, 3-hour steps, one year) of a wind- and hydropower region with reserve capacity requirements and three environmental constraints on discharge; ramping limits exist to reduce the environmental impact of rapid flow changes, cost little energy but limit the reserves a plant can offer."
---

# Environmental constraints and reserve capacity in hydropower scheduling (Schäffer et al., 2023)

_Open-access PDF from Springer, 43 pages, online first without journal page numbers. Page numbers below are PDF pages._

_Read on 2026-12-04 (Claude with Anders): abstract, introduction (pp. 4–6), the opening of Section 2 and Section 2.1 (pp. 7–8), Section 3.2 on ramping (p. 17), Section 4.1 and the opening of Section 4.2 (p. 21), the passages on the ramping case in Section 5, and the conclusion (p. 35). The rest was skimmed._

## Research question / purpose
How do environmental constraints on flexible hydropower plants interact with requirements for reserve capacity in a region dominated by wind and hydropower with a weak link to the rest of the grid (abstract, p. 1; pp. 5–6)?

## Setting
- **System:** two reservoir hydropower plants in a cascade, wind power, household and industry demand, and a transmission line of limited capacity to a larger system with a deterministic, exogenous price (pp. 7, 21). No pumping.
- **Markets:** no market participation; a cost-minimising system model with requirements for upward and downward spinning reserves and upward non-spinning reserves (pp. 5–7).
- **Horizon and resolution:** one year in weekly stages with 3-hour time steps (p. 7).

## Method
- **Model type:** cost-minimising long-term scheduling; the weekly decision problem is an LP (p. 14).
- **How uncertainty is represented:** weekly inflow, wind power and temperature-dependent household demand as a discrete Markov chain, built with a vector auto-regressive model and clustering from 58 weather years of the HydroCen Low Emission dataset for 2030 (pp. 8, 21).
- **Solution method:** stochastic dynamic programming (p. 7).
- **Key modelling choices and assumptions:** start-up costs and minimum output for spinning reserves; three environmental constraints on the lower plant: maximum discharge that depends on the reservoir level, ramping on discharge (within the week only, not between stages) and minimum release (pp. 6, 17, 23).

## Data / case
A representative Norwegian case set up to resemble a physical system; curtailed demand costs 4000 per MWh and curtailed reserve 2000 per MW (p. 21; the currency symbol is lost in the text copy).

## Key findings
- (p. 17) Maximum ramping constraints limit the rate of change in discharge. Their aim is to reduce the environmental impact of rapid and frequent changes in flow (hydropeaking): stranding of fish and other organisms when the flow is ramped down and flushing when it is ramped up.
- (p. 17) Ramping limits cause no direct energy loss but reduce flexibility by moving production between hours, and they limit the up- and down-regulating reserves the plant can supply.
- (p. 35) Operating costs rise with the level of reserve requirements and when environmental constraints are imposed. The ramping constraint had very small operational consequences apart from the slower change in discharge, but high reserve requirements could not be met with it. The minimum release constraint limits downward reserves.
- (p. 35) Including the state-dependent discharge constraint and the minimum release in the strategy (the expected future cost functions) has economic value, and more so with higher reserve requirements.

## Strengths
Reserve requirements and environmental constraints in one long-term stochastic model; the constraints are explained with their purpose before the formulation.

## Weaknesses / limitations
A small representative system with an exogenous deterministic price. Ramping is only handled within the week. The paper does not discuss wear on mechanical equipment.

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Background 2.2.2: ramping constraints | Purpose of ramping limits (environment, hydropeaking) and their effect on flexibility and reserves | p. 17, Sec. 3.2 |
| Model: reserves from running units | Spinning reserves require that the plants are running, which calls for unit commitment and minimum production levels in the scheduling model | p. 5 (introduction); the formulation is in Sec. 2.2, which was only skimmed |
| Method: Markov chain for several uncertain variables | VAR model and clustering from 58 weather years | p. 21, Sec. 4.2 |

## Useful quotes (with page numbers)
None recorded; see the passages above.

## Follow-up references to check (backward snowballing)
- Niu and Insley (2013), On the economics of ramping rate restrictions at hydro power plants, Energy Economics 39 (their reference 29).
- Guisández, Pérez-Díaz and Wilhelmi (their reference 30) on environmental constraints in medium-term scheduling.
