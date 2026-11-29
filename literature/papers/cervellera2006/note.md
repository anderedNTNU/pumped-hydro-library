---
bibkey: cervellera2006
title: "Optimization of a large-scale water reservoir network by stochastic dynamic programming with efficient state space discretization"
authors: "Cristiano Cervellera, Victoria C. P. Chen, Aihong Wen"
year: 2006
venue: "European Journal of Operational Research, 171(3), 1139-1151"
peer_reviewed: true
methods: [sdp, dynamic-programming, adp-reinforcement-learning]
review_sections: [modelling-phs-plants]
relevance: background
read_by: []
added: 2026-11-29
takeaway: "SDP for a 10-reservoir network with a 30-dimensional state (storages plus two lags of inflow), made tractable by neural-network approximation of the value functions and efficient discretisation of the state space. Compact statement of the SDP value-function recursion and of the curse of dimensionality (pp. 1140, 1143-1144)."
---

# SDP for a large reservoir network with efficient discretisation (Cervellera et al., 2006)

PDF supplied by Anders on 2026-11-29. Read in full except the details of the discretisation designs in Section 4.2.

## Research question / purpose
Shows that a reservoir-network problem with a 30-dimensional state can be solved numerically by stochastic dynamic programming when the value functions are approximated by neural networks and the state space is discretised with efficient designs instead of a full grid (abstract, p. 1139; p. 1140).

## Setting
- **System:** a test network of 10 water reservoirs with stochastic inflows and releases between basins (Fig. 1, Section 2). Not a power-market model; the cost has a part for deviation from target levels and a benefit part for releases, for example power generation (Section 2.5).
- **Markets:** none.
- **Horizon and resolution:** a finite horizon of T periods, for example months over a year (pp. 1139-1140); three stages in the numerical test (Tables 2-6).

## Method
- **Model type:** finite-horizon stochastic optimal control with nonlinear cost and constraints; closed-loop control, the release is a function of the state (Section 2.6, p. 1143).
- **How uncertainty is represented:** inflows follow an autoregressive model of order 2. The two previous inflows are part of the state, which gives 10 storages + 2 x 10 inflow lags = 30 state variables (Sections 2.1-2.2, pp. 1141-1142).
- **Solution method:** backward recursion on the value functions at a set of points in the state space, with a feedforward neural network fitted to the values at each stage (Section 3, pp. 1143-1145; Section 4.1). Points are chosen by orthogonal arrays, Latin hypercube designs and low-discrepancy sequences (Section 4.2).
- **Key modelling choices and assumptions:** the value function after the last period is zero (p. 1144). The release is chosen before the inflow of the period is known, so the expectation is over the current inflow (recursion on p. 1144).

## Data / case
A synthetic 10-reservoir network; capacities and targets in Tables 1-2.

## Key findings
- (p. 1140) Classical approaches to the stochastic case suffer from the curse of dimensionality, an exponential growth of computation and memory with the dimension of the state vector, which is why only networks of limited size are treated in the literature; a recent paper had at most seven state variables.
- (p. 1140) An accurate model of the inflows, where the inflow depends on earlier periods, increases the state dimension.
- (pp. 1143-1144) The value function of a period is the optimal cost of operating the system from that period to the end of the horizon and is a function of the state. It is written recursively as the minimum over the release of the expected stage cost plus the value function of the next period, with the value after the last period equal to zero.
- (p. 1144) With continuous states the value function must be approximated numerically. A uniform grid grows exponentially with the dimension of the state.
- (p. 1144) The algorithm is suboptimal through the accuracy of the minimisation, of the estimate of the expectation and of the value-function approximation.
- (p. 1150) The discretisation schemes made it possible to solve a problem that could not be solved by classical dynamic programming.

## Strengths
A clear, short statement of the SDP recursion with continuous states and of why discretisation is the bottleneck.

## Weaknesses / limitations
Synthetic test case with three stages; no market, no pumping. Evaluated only against other solutions of the same method, since no reference solution exists (Section 4.4).

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Theory: stochastic dynamic programming, computational burden | Curse of dimensionality in SDP for reservoir networks; exponential growth with the state dimension | p. 1140; p. 1144 |
| Theory: SDP recursion | Value function defined and written recursively with an expectation; zero value after the last period | pp. 1143-1144 |
| Theory: dependent uncertainty enlarges the state | Past inflows of an AR(2) model are state variables | pp. 1141-1142 |
| Theory: approximation of value functions | Neural networks and efficient discretisation instead of a full grid | pp. 1144-1145; p. 1150 |

## Useful quotes (with page numbers)
None recorded; paraphrases above.

## Follow-up references to check (backward snowballing)
- Bertsekas (2000), *Dynamic Programming and Optimal Control*, vol. 1: the paper's reference for the value-function recursion.
- Yakowitz (1982), already in the library as `yakowitz1982`.
