# One notation for the theory chapter and the model and method chapters (proposal, 2026-11-30, Claude with Anders)

**Why:** the supervisor's written feedback of 27 November, point 4, asks for notation in the theory that is reused in the SDDP part and the model chapter. The check of 30 November found that the same symbols mean different things in the two places (`knowledge/topics/implementation-vs-chapter6.md`, section 7).
**Principle:** the model and method chapters follow the code, so the theory adapts where the two differ in substance (where the discount factor sits, how the Markov state is indexed). The method chapter adapts where the theory already has the better symbol (the value of a cut and the optimal value of a subproblem).
**Status:** proposal. `notation.diff` shows every changed line; `apply_notation.py` makes the 22 edits and refuses to run if a text has changed. Nothing is in Overleaf.

## The common notation
| Concept | Symbol | Theory before | Model and method before | Changed in |
|---|---|---|---|---|
| Stage, periods in the stage | s; t = 1,...,T | the same | the same | none (D-005) |
| State at the start of a stage | z_s; in the model the reservoir volume | z_s | V, V^in_s, v | model: one sentence says the volume is the state z_s |
| Immediate return | Pi_s; Pi_{s,m} with a Markov state | f_s | Pi_{s,m}(x); f is the product index | theory (5 places) |
| Value function with a Markov state | F_{s,m}(.) | F_s(z_s, m) | F_{s,m}(V) | theory (1 equation) |
| Transition probability | pi^s_{mm'} | pi_{mm'} in the text, pi^s_{mm'} in the figure | pi^s_{mm'} | theory text (4 places) |
| Discount factor | beta, inside the expected future value and the cuts | beta times alpha in the objective, cuts without beta | inside Q_{s,m} and the cuts | theory (stage problem, two cut formulas, two sentences) |
| Future-profit variable | alpha; alpha_{s,m} in the model | alpha | alpha_{s,m} | none |
| Value of cut l | Q-hat_l | Q-hat_l | z-hat_l | method (4 places) |
| Trial point of cut l | z-hat_l in general; v-hat_l for the volume | z-hat_l | v-hat_l | none |
| Slope of cut l | lambda_l | lambda_l | lambda_l | none |
| Optimal value of a stage problem | F-hat; F-hat_{s,m} | F-hat_j, F-hat_{m'} | z_{s,m} | method (4 places); theory indexes it F-hat_{s+1,m'} |
| Dual of the constraint that fixes the incoming state | lambda_{s,m} | lambda_j, lambda_{m'} | lambda_{s,m} | theory indexes it lambda_{s+1,m'} |
| Cut sets | L_{s,m} | L_s, L_{s,m} | L_{s,m} | none |
| Upper bound | U_n | z-bar in two figure legends | U_n | theory figures (2 places) |
| Hats | wide hat | narrow hat | wide hat | theory (18 places) |

After the edits the Markov recursion in the theory and the recursion in the model have the same form, and the cut formulas in the theory (`Q-hat_l = beta sum pi^s F-hat_{s+1,m'}`, `lambda_l = beta sum pi^s lambda_{s+1,m'}`) are identical to `eq:cut_coefficients` in the method chapter.

## The edits
**Theory, `03_theory.tex`**
- T1 The immediate return is `Pi_s` instead of `f_s` in the text, in the DP recursion, the SDP recursion, the Markov recursion and the SDDP stage problem.
- T2, T3 Transition probabilities carry the stage, and the Markov recursion is written `F_{s,m}(z_s) = max{Pi_{s,m}(z_s, x_s) + beta sum pi^s_{mm'} F_{s+1,m'}(z_{s+1})}`.
- T4, T5 The stage problem maximises `Pi_s + alpha`. The value and the slope of a cut include beta, and one new sentence says so: "The discount factor is included in the cut, so that alpha enters the objective function directly."
- T6 The Markov cut formulas are written with beta, the stage on pi and the indices `s+1, m'`.
- T7 The two figure legends say "the upper bound U_n" instead of z-bar (z is the state).
- T8 Wide hats throughout, as in the method chapter.

**Model, `06_mathematical_model.tex`**
- M3a One sentence after "The long-term problem is written as a dynamic programming recursion over the weeks.": "It is the recursion in Eq. (sdp_markov), with the reservoir volume as the state z_s and the weekly profit Pi_{s,m} as the immediate return."

**Method, `07_method.tex`**
- M1 `z_{s,m}` becomes `F-hat_{s,m}` (table, subproblem, text, cut coefficients, algorithm).
- M2 `z-hat_l` becomes `Q-hat_l` (table, cut constraint, cut approximation, cut coefficients).
- M3b "as in the stage problem in Eq. (sddp_stage)" added where the subproblem is introduced.

## Checked
- All 22 edits matched the stated number of times. No `f_s`, no `z_{s,m}`, no `z-hat` and no `pi_{mm'}` without the stage are left where they were replaced.
- The changed equations of the theory and the method were compiled in a short test document and looked at.
- The placement of beta in the cut formulas is ours. Pereira and Pinto (1991) give the cut construction on pp. 365-367 and have the discount factor in the recursion (28a) on p. 370; a comment in the theory file says so.

## Left as it is, on purpose
- The generic linear programme in the theory keeps the textbook symbols (x, c, b, a, v_i for the duals, m constraints, n variables). They overlap with the model (v volume, m Markov state, c commitment, n iteration), but that section is a general statement of LP and duality.
- T is the matrix in the two-stage problem and the last period of the week; K is the number of scenarios in the Benders section and the number of evaluation paths in the case study.
- Q is the recourse function in the two-stage section and the expected future profit in the model. The role is the same.
- Complete recourse: the method chapter argues that every weekly subproblem is feasible but does not use the term. Not part of this proposal.

## If the group wants it the other way
The alternative for the discount factor is to change the model and the method instead (objective `Pi + beta alpha`, cuts without beta). Then the cut coefficients in the text would no longer be the ones the code stores, and the reported cut slopes would differ from the code's by the factor beta.
