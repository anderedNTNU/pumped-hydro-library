---
bibkey: bellman1957
title: "Dynamic Programming"
authors: "Richard Bellman"
year: 1957
venue: "Princeton University Press, Princeton, NJ (A RAND Corporation Research Study)"
peer_reviewed: false        # monograph
methods: [dynamic-programming]
review_sections: []
relevance: background
read_by: []
added: 2026-12-04
takeaway: "The original monograph on dynamic programming: multi-stage decision processes, the principle of optimality (p. 83) and the recurrence relations (functional equations) that follow from it; our source for the principle in the theory chapter."
---

# Dynamic Programming (Bellman, 1957)

_The file is a scan of the sixth printing (1972) with recognised text, 365 PDF pages. The text copy has scanning errors (missing spaces, misread symbols in the formulas). In the body, PDF page = printed page + 23 (printed p. 83 is PDF p. 106). The preface has roman page numbers (printed p. viii is PDF p. 7)._

_Read on 2026-12-04 and 2026-12-05 (Claude with Anders): the preface (pp. vii–xi), Chapter I §§ 2–5 (pp. 5–9), § 19 (pp. 30–31) and § 23 (pp. 37–38), Chapter III §§ 1–9 (pp. 81–87) and Chapter V § 2 B (p. 156). The rest of the book was not read._

## Research question / purpose
An introduction to the mathematical theory of multi-stage decision processes, for which Bellman coins the term dynamic programming (preface, p. vii).

## Setting
- **System:** general; a system whose state is described by a vector and changed by a sequence of decisions. No power system.
- **Markets:** none.
- **Horizon and resolution:** processes with a finite or countably infinite number of stages (p. 83).

## Method
- **Model type:** dynamic programming for deterministic and stochastic multi-stage decision processes.
- **How uncertainty is represented:** in the stochastic case the outcome of a decision is a random variable (preface, p. ix).
- **Solution method:** the process is embedded in a family of similar processes with any initial state and any number of stages, and a recurrence relation links the optimal return with N stages to the optimal return with N − 1 stages (p. 84).
- **Key modelling choices and assumptions:** not applicable.

## Data / case
None (textbook examples).

## Key findings
- (p. viii) The conventional approach is called enumerative: all the choices are lumped together and the problem becomes one of maximising a function of many variables.
- (pp. viii–ix) With many variables this is not routine; Bellman calls it the curse of dimensionality, and it gets worse in the stochastic case.
- (p. 6) Trying every combination of decisions at lattice points is hopeless for many stages: ten values for each of ten decisions already gives 10^10 evaluations.
- (p. 9) The functions are computed one after the other, starting with the one-stage process, and the solution is a tabulation of these functions; one N-dimensional problem becomes a sequence of N one-dimensional problems.
- (p. 8) Basic functional equation (6) of the allocation process: the return of N stages is the largest sum of the return of the first stage and the optimal return of the remaining N − 1 stages from the amount that is left.
- (pp. 30–31) § 19, time-dependent processes: with a return g_k(x,y) and a remaining quantity a_k(x,y) that depend on the stage k, eq. (5) gives f_k(x) = max[g_k(x,y) + f_{k+1}(a_k(x,y))] for k = 1,…,N−1, with f_N(x) = max g_N(x,y) in the last stage. No discount factor and no separate terminal value function.
- (p. 156) Ch. V § 2 B: future costs are discounted with a fixed ratio a between 0 and 1 for each period; in eq. (7) the ratio multiplies the expected future cost (stochastic inventory problem, unbounded horizon).
- (pp. 37–38) When the functions are computed on a grid of values of the state, only the values near the optimal next state are needed, which saves memory.
- (pp. 81–82) Common features of the processes: a system described at each stage by state variables, a choice of decisions at each stage, a decision transforms the state, the past does not matter for future actions.
- (p. 83) Principle of optimality: whatever the initial state and the first decision, the decisions that remain must be an optimal policy for the state the first decision leads to.
- (p. 84) Applying the principle gives the basic recurrence relation for the optimal N-stage return.
- (p. 85) Ch. III § 5, a discrete stochastic process: a decision gives a distribution of next states instead of one next state; the value of a policy is measured by an expected value, and the recurrence relation takes the expected return of the remaining N − 1 stages (eq. 2). Bellman treats only the case where the outcome is known before the next decision is made.

- **Not found:** the word interpolation. The whole scan was searched on 2026-12-05 (366 PDF pages, about 111,000 recognised words; only the front matter and PDF p. 25 have no recognised text) for interpolation in tolerant spellings, extrapolation, intermediate or neighbouring values and polynomial fitting, with no hit. The book does describe computation on a grid: lattice points (p. 6), tabulation of the functions (pp. 9, 31, 189, 202, 204), an x-grid 0, Δ, 2Δ, … (p. 37) and a fixed grid (p. 203). Labadie (2004, p. 100) credits Bellman (1957) with first suggesting coarse grids with interpolation; this could not be confirmed in the scan. Do not cite Bellman (1957) for interpolation; use `labadie2004` p. 100 or `pereira1991` p. 360.

## Strengths
The original source for the principle of optimality and the term dynamic programming.

## Weaknesses / limitations
Old notation; a modern textbook is easier to read for the method itself.

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Theory 3.3: dynamic programming | The principle of optimality and the recursion it gives | p. 83 (Ch. III § 3), p. 84 (§ 4) |
| Theory 3.3: why not evaluate all decision sequences | The enumerative approach and the curse of dimensionality | pp. viii–ix (preface), p. 6 |
| Theory 3.3: stages, states, decisions and the recursion | The common features of the processes and the recurrence relation | pp. 81–82, 84–85; p. 9 |
| Theory 3.3: the recursion (eq:dp_recursion) | The same recursion with stage-dependent return and transition; the discount factor on the future value is in the inventory chapter; a terminal value function after the last stage is not in the pages read | pp. 30–31 (eq. 5), p. 8 (eq. 6), p. 156 (eq. 7) |
| Theory 3.3: value function on a grid | A grid of state values and tabulated functions; interpolation is **not** in the scan, use `pereira1991` pp. 360–361 or `labadie2004` p. 100 for that | pp. 9, 37–38 |
| Theory 3.4: stochastic dynamic programming | The recursion for a discrete stochastic process, with the expected value of the remaining stages | p. 85 (Ch. III § 5); stochastic versions also in Ch. I §§ 24–25 (pp. 38–40, not read) and Ch. II |

## Useful quotes (with page numbers)
None recorded; see the passages above.

## Follow-up references to check (backward snowballing)
- `bellman1954theory` (in the library) states the principle on p. 504 (unverified in this session).
