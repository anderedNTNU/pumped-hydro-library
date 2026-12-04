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

_Read on 2026-12-04 (Claude with Anders): the first pages of the preface (pp. vii–ix) and Chapter III, §§ 3–4 (pp. 83–84). The rest of the book was not read._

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
- (p. 83) Principle of optimality: whatever the initial state and the first decision, the decisions that remain must be an optimal policy for the state the first decision leads to.
- (p. 84) Applying the principle gives the basic recurrence relation for the optimal N-stage return.

## Strengths
The original source for the principle of optimality and the term dynamic programming.

## Weaknesses / limitations
Old notation; a modern textbook is easier to read for the method itself.

## Use it for… (lookup guide)
| Use in our thesis | What the paper provides | Where in the paper (page/section) |
|---|---|---|
| Theory 3.3: dynamic programming | The principle of optimality and the recursion it gives | p. 83 (Ch. III § 3), p. 84 (§ 4) |
| Theory 3.3: why not evaluate all decision sequences | The enumerative approach and the curse of dimensionality | pp. viii–ix (preface) |

## Useful quotes (with page numbers)
None recorded; see the passages above.

## Follow-up references to check (backward snowballing)
- `bellman1954theory` (in the library) states the principle on p. 504 (unverified in this session).
