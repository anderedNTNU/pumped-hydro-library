---
bibkey: castelletti2010
title: "Tree-based reinforcement learning for optimal water reservoir operation"
authors: "A. Castelletti, S. Galelli, M. Restelli, R. Soncini-Sessa"
year: 2010
venue: "Water Resources Research, 46(9), W09507"
peer_reviewed: true
methods: [sdp, dynamic-programming, adp-reinforcement-learning]
review_sections: [modelling-phs-plants]
relevance: background
read_by: []
added: 2026-11-29
takeaway: "Fitted Q-iteration (tree-based reinforcement learning) for daily reservoir operation, compared with SDP on Lake Como. Its Sections 1 and 2.3 give a compact statement of SDP: value functions, the Bellman equation, the assumptions on the disturbances, and the curse of dimensionality (SDP limited to 2-3 state variables)."
---

# Tree-based reinforcement learning for reservoir operation (Castelletti et al., 2010)

**Read from the publisher's free-access page on 2026-11-29 (abstract, Sections 1, 2, 2.2, 2.3 and 7). No `paper.pdf` or `paper.txt` in this folder yet: Wiley refuses automatic download.** Sections 3 to 6 (the algorithm and the case study) were not read. The article has paragraph numbers in brackets and an article number instead of page numbers, so references below are to paragraphs.

## Research question / purpose
Presents fitted Q-iteration, a reinforcement-learning method with tree-based regression, for designing daily operating policies for water reservoirs, and compares it with stochastic dynamic programming (abstract; par. 10-11).

## Setting
- **System:** Lake Como, a regulated multipurpose lake in Italy (flood control, irrigation, hydropower downstream). Not pumped storage, no power market.
- **Markets:** none.
- **Horizon and resolution:** daily decisions, policy periodic over one year, infinite horizon with a discount factor (par. 12, 20-22).

## Method
- **Model type:** discrete-time stochastic control problem; mass balance of the reservoir with a stochastic disturbance (par. 12-14).
- **How uncertainty is represented:** a stochastic disturbance in each time step, either independent in time or with its dependence on the past carried by the state (par. 25).
- **Solution method:** fitted Q-iteration with extremely randomised trees, against SDP on a discretised grid (par. 10, 27-28).
- **Key modelling choices and assumptions:** an infinite horizon is preferred because a finite horizon needs a state-dependent penalty function at the final instant (par. 20); a finite-horizon form with such a function is given (par. 22).

## Data / case
Lake Como (Section 4, not read).

## Key findings
- (par. 3) SDP formulates the design of an operating policy as a sequential decision process and uses value functions; a decision gives an immediate reward and affects the next state and, through it, all later rewards.
- (par. 5, 28) The computational effort of SDP grows exponentially with the number of state, decision and disturbance variables (curse of dimensionality), so that SDP is limited to systems with about 2-3 reservoirs.
- (par. 5, 23-26) SDP needs an explicit model of every component (curse of modelling). Information can enter only as a state variable with a dynamic model or as a disturbance that is independent in time; temporal correlation needs additional state variables.
- (par. 27) The solution is computed by recursively solving the Bellman equation, backwards in time; the paper relates its Q-function to the cost-to-go function of Bellman (1957).
- (par. 28) The state, decision and disturbance domains must be discretised and explored exhaustively at each step.
- (par. 71) Fitted Q-iteration on a coarse grid generally outperforms an SDP policy on a dense grid for Lake Como; the practical limit moves from 2-3 to 5-6 state variables when all are storages.
- (par. 8, 71) Cites Cervellera et al. (2006) for neural-network approximation of the value function and for efficient discretisation of the state space.

## Strengths
A short and clear statement of SDP and its two limitations, with the standard references.

## Weaknesses / limitations
A water-management paper: no electricity market, no pumping, daily resolution. Used by us only for the general description of SDP.

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Theory: stochastic dynamic programming | SDP as a sequential decision process with value functions; a decision gives an immediate reward and affects the next state | par. 3 |
| Theory: operating policy from SDP | The policy returns the decision for a given state at each time | par. 12 |
| Theory: the name "Bellman equation" | The recursion is called the Bellman equation | par. 27 |
| Theory: uncertainty and the state | Disturbances are independent in time, or their dependence on the past is carried by the state | par. 25 |
| Theory: curse of dimensionality in SDP | Exponential growth; limit of 2-3 reservoirs | par. 5, 28 |
| Theory: terminal value | A finite horizon needs a state-dependent penalty function at the final instant | par. 20, 22 |

## Useful quotes (with page numbers)
None recorded; paraphrases above.

## Follow-up references to check (backward snowballing)
- Cervellera, Chen and Wen (2006), EJOR 171(3), 1139-1151 (`cervellera2006`): cited in our theory chapter, closed access, not in the library.
- Soncini-Sessa, Castelletti and Weber (2007), *Integrated and participatory water resources management: Theory* (book): the authors' source for SDP.
