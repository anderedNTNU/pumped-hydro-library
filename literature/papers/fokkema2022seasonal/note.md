---
bibkey: fokkema2022seasonal
title: "Seasonal hydrogen storage decisions under constrained electricity distribution capacity"
authors: "Jan Eise Fokkema, Michiel A.J. uit het Broek, Albert H. Schrotenboer, Martin J. Land, Nicky D. Van Foreest"
year: 2022
venue: "Renewable Energy, 195, 76–91"
peer_reviewed: true
methods: [dynamic-programming, sdp, uncertainty-modelling]
review_sections: [ldes-seasonal-storage]
relevance: medium
read_by: []
added: 2026-12-04
takeaway: "Markov decision process for a solar park with hydrogen storage and a limited grid connection: daily decisions to store, buy or sell under seasonal and uncertain production, demand and prices; ignoring the seasonal patterns is suboptimal."
---

# Seasonal hydrogen storage decisions (Fokkema et al., 2022)

_Publisher's PDF from the TU/e research portal with one cover page: PDF page = journal page − 74 (journal p. 76 is PDF p. 2). Page numbers below are journal pages._

_Read on 2026-12-04 (Claude with Anders): abstract and introduction (pp. 76–77), the opening of Section 5 and Section 5.1 (p. 81), the first lines of Section 5.4 (p. 82) and the conclusion (pp. 89–90). The literature review, the model section and the numerical results were skimmed._

## Research question / purpose
How should the owner of a solar park with hydrogen storage, a local community to supply and a limited connection to the grid decide each day how much to store, buy and sell, and what does that do to congestion on the connection (abstract, p. 76; p. 77)?

## Setting
- **System:** a 5 MWp solar park in a rural area in the Netherlands with a 2.1 MW electrolyser, a 2.1 MW fuel cell stack and hydrogen stored in pressurised vessels; a grid connection of 1.25 MW in the base case (p. 81).
- **Markets:** buying from and selling to the grid at a stochastic electricity price; no reserve markets.
- **Horizon and resolution:** daily decisions over the year; a battery is assumed to handle the variation within the day (p. 77).

## Method
- **Model type:** Markov decision process that maximises expected yearly profit.
- **How uncertainty is represented:** stochastic and seasonal solar production, local demand and electricity price; the processes are fitted to data (Section 5.3).
- **Solution method:** backward dynamic programming (p. 82).
- **Key modelling choices and assumptions:** hydrogen is long-term, strategic storage; conversion losses in the electrolyser and the fuel cell; a limit on what can be bought and sold per day through the connection.

## Data / case
A planned project for a rural village in the Netherlands (p. 81).

## Key findings
- (p. 76) Hydrogen is a long-term storage option for seasonal mismatches between production and local demand. The model treats the seasonality and the uncertainty of production, demand and prices explicitly, and ignoring the seasonal patterns of demand and production is suboptimal. Hydrogen storage turns loss-making operation into profitable operation.
- (p. 77) The storage decision depends on the seasonality in supply and demand, the current production, demand and price, and the amount of hydrogen in storage. The optimal policies differ from those of short-term battery storage because of the seasonal effects and the yearly time scale.
- (pp. 89–90) Optimal policies are price thresholds that separate buying, selling and storing. With a larger grid connection, more storage capacity increases local congestion, because it allows more buying to prevent later shortages and to use price differences.

## Strengths
A stochastic model of seasonal storage with an explicit yearly cycle and a clear policy structure.

## Weaknesses / limitations
One small case; daily resolution; prices are exogenous.

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Background 2.1.3: hydrogen and seasonal variation | Seasonal patterns of supply and demand must be in the model of a hydrogen store; ignoring them is suboptimal | p. 76 (abstract), p. 77 |
| Literature review: other long-duration storage modelled with dynamic programming | A Markov decision process with seasonal, stochastic prices and a storage level as state | pp. 77, 82 |

## Useful quotes (with page numbers)
None recorded; see the passages above.

## Follow-up references to check (backward snowballing)
- Puterman (2014), Markov Decision Processes: Discrete Stochastic Dynamic Programming (their reference 39).
