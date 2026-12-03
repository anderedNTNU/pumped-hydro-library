# The implemented model against chapter 6

**Compared 2026-11-17 (Claude with Anders).** Anders sent the group's description of the Python implementation: *MarkovSDDP4 Weekly operating model and solution algorithm*, dated 16 November 2026 (17 pages; notebook `Models/MarkovSDDP4/markov_sddp.ipynb` with `duge.yaml`, in the folder `PreKMeansModelAndResults5Years`). It was compared with `../pumped-hydro-thesis/Sections/06_mathematical_model.tex` and `08_case_study.tex` as pulled from Overleaf the same day (chapter 6 last changed 2026-11-10, commit b767ad1). The equation numbers of the implementation document, (2)–(26), follow the order of the equations in chapter 6 one to one, so both describe the same model text. Only the document was read, not the code.

## 1. Result in short
- **The weekly operating model is the same**, equation for equation. The implementation is the special case with one reserve product (FCR-N, symmetric, downward price zero).
- **The recursion, the cuts and the starting bounds are the same**, apart from where the discount factor is placed.
- **Five things differ:** the end of the horizon, the training loop and stopping rule, how the Markov states are made, the length of the horizon, and the evaluation of the finished policy.

## 2. The same
| Element | Chapter 6 | Implementation |
|---|---|---|
| Energy constant κ = 2.725 H | `eq:energy_constant` | (2) |
| Weekly profit: net day-ahead revenue plus capacity payments | `eq:objective_energy`, `eq:weekly_objective` | (3), (4) |
| Unit limits with reserve headroom, four inequalities | `eq:unit` | (5a)–(5d) |
| Reserve limit per unit and direction | `eq:unit_reserve_limits` | (6a)–(6b) |
| Reservoir limits; upward water margin for one full period, with the pump term | `eq:reservoir` | (7a)–(7b) |
| Initial volume; water balance; uniform inflow shares | `eq:initial_state`, `eq:water_balance`, `eq:uniform_inflow` | (8), (9), (10) |
| Reserve allocation between the units; product limits; symmetry | `eq:commitment`, `eq:product_limits` | (11a)–(12c) |
| Reservoir volume as the only state between weeks | `eq:weekly_link` | (14) |
| Recursion and conditional expectation over the next state | `eq:bellman`, `eq:expected_future` | (15), (16) |
| One cut set per week and current state; one cut per state and trial volume holding the expectation; dual of the initial-volume constraint as slope | `eq:cuts`, `eq:cut_coefficients` | (19c), (21) |
| Weekly bound B_s and bound on future profit | `eq:weekly_bound`, `eq:initial_bound_value` | (23), (24a) |
| Capacity prices the same in all states; state observed before the week; hourly commitments; no activation; both units may run in the same hour | assumption tables | Section 7 |

The implementation reads an hourly inflow from the scenario file instead of spreading a weekly total, but the current data are uniform within the week, so the result is the same.

## 3. Different
| # | Element | Chapter 6 (Overleaf) | Implementation | Already recorded |
|---|---|---|---|---|
| 1 | End of the horizon | Last week maximises its own profit (`eq:final_week`); value after week N is zero (`eq:terminal_value`); no end-volume requirement; the assumption table says the same | Last week has a soft minimum end volume of 915.69 Mm³; the shortfall d is a new variable, penalised at 1,000,000 EUR/Mm³ in the objective, (17a)–(17b). Two new parameters, one new variable, one new constraint | Q-007 (1) |
| 2 | Training loop and stopping | K forward paths per iteration; mean and standard error of their profits (`eq:training_estimate`); stop when the upper bound lies inside the confidence interval (`eq:stopping_rule`, after `helseth2016`) or at N^max; then a final simulation on a larger set of paths | One forward path per iteration, started by one path with empty cuts; stop when the upper bound changes by less than 25,000 EUR three times in a row, or after 6 hours or 300 iterations; no standard error (set to 0 as a placeholder); one final path | Q-007 (2) |
| 3 | Markov states | K-means per calendar week on mean price, price standard deviation and inflow; the sample nearest the centre represents the state; transitions counted per week (`eq:transition`); 4, 8 or 12 states as candidates; a validation set and held-out test paths | Three prescribed states (low, medium, high): the 2011–2015 weather-year profiles with NVE 2030 NO2 prices, with the price multiplied by 0.8, 1.0 and 1.2 and the inflow by 1.1, 1.0 and 0.9 in the same order; one prescribed transition matrix used in every week; the first state is medium; no clustering and no estimation | Q-006 |
| 4 | Horizon | S = 104, S^ext = 52, N = 156 (`08_case_study.tex`) | S = 104, S^ext = 156, N = 260 | new |
| 5 | Evaluation of the policy | Evaluation on unseen paths; profit of the reported weeks plus the continuation value of the remaining water (`eq:oos_profit`–`eq:oos`); four benchmarks (perfect foresight, weekly cyclic, stagewise-independent, energy-only); configuration contrasts; five validation checks | Not in this notebook: one final path with its hourly schedule; undiscounted revenue for the first 104 weeks and for all 260, without a continuation value. The document says further evaluation is in separate notebooks, which it does not describe | new |

## 4. Same content, different notation
- **Where the discount factor sits.** Chapter 6 writes the objective as Π + β·α with undiscounted cut coefficients and α ≤ M̄_{s+1}. The code writes Π + α, puts β inside the cut level and slope, (21a)–(21b), and uses α ≤ β·M̄_{s+1}. The two are equivalent: the code's α is β times that of chapter 6. A consequence: the cut slope stored by the code is the water value discounted by one week, so a water value read from the code is β times the λ_ℓ of chapter 6 (0.99941 with the current settings).
- **Path profit.** Chapter 6 defines J_k as the discounted weekly profits. The code subtracts the discounted end penalty as well, (25).
- **Reserve products.** Chapter 6 is written for a set of products; the code has FCR-N only. The literature table of the group's draft says "DA, mFRR, aFRR" (Q-011).
- **Values not yet in the thesis:** the annual discount factor 0.97 and the plant data stand only in the configuration (`implementation-parameters.md`).

## 5. What follows
Before results are reported, the text and the code must say the same on the five points of Section 3. The earlier recommendations stand (`implementation-parameters.md` Sections 3 and 5): keep an end target and describe it in chapter 6; choose one stopping rule and add a final simulation on many paths whichever is chosen. Points 3 and 5 depend on Q-006 and on what the other notebooks do. Chapter 6 is not changed until the group decides (Q-010).

## 6. Check of the new chapter 6 against the final repository (2026-11-30, Claude with Anders)
Sources: the chapter text Anders pasted (same headings as `Sections/06_mathematical_model.tex` in Overleaf) and `ProsjektoppgaveRepositoryFinal-main.zip`, folder `PreKMeansModelAndResults5Years`. The notebooks were read as text; nothing was run.

**Which model the cases use**
- `build_week_model`, `backward_pass`, `future_profit_bounds` and `prepare_model_config` are character for character the same in `Models/MarkovSDDP_with_AW` and in all ten case trainers (Case A two, Case A2 two, Case B six). `Case_A/analysis_common.py` and `Case_B/analysis_common.py` carry the same weekly model.
- Case A and Case B are trained with the soft end target on (`artificial_water_enabled: true`, target 991.182 Mm3, penalty 1e6 EUR/Mm3), confirmed in every saved `run.json`.
- Case A2 uses the same code with the target switched off. This is by design (it isolates the effect of the target), so "all cases use the AW logic" holds for A and B, not for A2.
- The case trainers differ from the reference trainer in one thing: they take the forward paths from a shared bank (seed 42, path 0 for the first pass, path n in iteration n) instead of drawing them during training.
- The evaluation notebooks under `Models/MarkovSDDP_with_AW/Evaluation` hold their own copy of the weekly model. The end-of-horizon part is written differently but is the same model.

**Chapter against code: the same**
Weekly objective; running factor and the three unit inequalities; unit reserve limits; volume limits and water margin; initial volume; water balance with uniform inflow; allocation, product limits and symmetry; the recursion; the final-week problem with shortfall; cut coefficients; starting bounds; the algorithm (777 backward and 260 forward solves per iteration); the stopping rule; all parameter values (205 MW, 163 MW, 80 MW, 20 MW, 220 m, 0.90, 0.96, 1002.366 and 991.182 Mm3, 104 + 156 weeks); state factors and transition matrix; seeds 42 and 1042; 200 training paths; the tolerances in the table; the unseen-data evaluation and the perfect-information benchmark; the dual check (25, 50, 75 %, 1 Mm3, weeks 15, 25, 260).

**Chapter against code: differences**
1. Case B evaluation paths: the chapter says 1000, the notebook sets 100 and the saved comparison (`comparison_2026-11-30_09-31-37`) has 100.
2. The storage-duration formulas (D^G, D^P) are not computed anywhere in the repository.
3. The unit inequalities in the chapter fix f = FCR-N instead of summing over the products, while the unit reserve limits and the water margin do sum. With one product this equals the code.
4. Stops: the reference run ended on the iteration limit (100 iterations, last changes 2,205 to 3,835 EUR against a tolerance of 2,000). Case B with 100, 150, 200 and 250 MW ended on the limit of 30 iterations (last changes up to 54,711 EUR against 10,000). The chapter describes the limits but not which runs hit them.
5. `duge.yaml` at the top of the repository is an old file (236.6 m, 200 and 170 MW, 0.85, 0.97). No model in the 5-year folder reads it.

**Chapter against the IØT rules (guidelines/WRITING_RULES.md)**
- The rules say no data in the model chapter and only 0 and 1 as numbers in the formulation. The chapter holds case data throughout (80 MW, 20 MW, 0.96, 991.182, 104, 156, 260, 1002.366, the state factors, the transition matrix, seeds, path counts, plant data, tolerances, 7.4935, 2.725).
- The file has seven top-level headings, and the report class makes each a chapter. Solution method, input data, evaluation design and validation are in this file, while `07_method.tex` and `08_case_study.tex` exist for those.
- Symbols used but not declared: unit index u, lambda with stage and state index, U_n, J_n, D_n, epsilon, N^max, K, theta. Symbols with two meanings: d (shortfall and paired difference), D (penalty and duration), N (weeks and N^max), Delta (period length and gain).
- The running rule comes from helseth2016 (eqs. 6, 7, 12, 13, p. 938) and is not cited in the chapter.
- The text refers to notebooks and software ("the current case notebooks request", "the generator specifies", "the trainer checks").

**Follow-up (2026-11-30):** a proposal for the model chapter without numbers is in `drafts/model-chapter-2026-11-30/` (three files and CHANGES.md). Not in Overleaf.
**In Overleaf (2026-11-30, thesis commit 1088c85):** chapter 6 replaced by the model without numbers; the method part appended to `07_method.tex` and the case-study parts to `08_case_study.tex`, both marked "MOVED FROM CHAPTER 6". Decision D-006. The reference check finds no undefined reference, citation key or duplicate label; the report was not compiled locally.

## 7. Chapters 6 to 8 against the supervisor's comments on notation and spelling (2026-11-30)
Sources: the group's notes from the meetings of 2026-10-29 and 2026-11-18 (`supervisor-meetings.md`) and the written feedback of 2026-11-27 (`drafts/supervisor-feedback-2026-11-27/FEEDBACK.md`).

**Followed:** weekly problem first, then the whole problem; s for the stage and t = 1,...,T for the periods, no K for the last period (D-005); no separate g or density, one energy constant and no bare 3600; no on/off variables; the incoming volume is a parameter of the weekly problem; fixed seeds for training (42) and evaluation (1042) and the same paths in all cases; two reported years; British spelling throughout chapters 6 to 8.

**Not followed or open:**
1. Written feedback point 4 (notation in the theory that is reused in the model chapter). The two chapters still differ: the theory writes the cut as alpha <= Q-hat_l + lambda_l (z_{s+1} - z-hat_l), the method writes alpha <= z-hat_l + lambda_l (v - v-hat_l), so z-hat_l is the trial state in one and the cut value in the other; z is the state in the theory and the objective value of the subproblem in the method; the theory has the discount factor outside alpha, the model has it inside Q and the cuts; F_s(z_s, m) against F_{s,m}(V); pi_{mm'} against pi^s_{mm'}; f_s is the immediate return in the theory and f is the product index in the model; v_i is the dual variable in the theory and v_t the reservoir volume in the model.
2. Meeting 29.10: "spillage in the upper reservoir in the period" for the decision variable. The table says "Spillage during period t".
3. Meeting 29.10: a maximum on spill. The model has free spill, and the meeting of 18.11 uses free spill as the reason for complete recourse. To be settled with the supervisor.
4. Meeting 29.10: the constraint on deliverability of reserve energy (the water margin) is probably redundant. It is still in the model.
5. Meeting 18.11: evaluate 1000 times on the training data. The saved evaluations of Case A and Case B have 100 paths.
6. Meeting 18.11: complete recourse. The method part argues that every weekly subproblem is feasible but does not use the term or refer to the theory chapter.
7. Meeting 18.11: explain the choice of the number of iterations as a story. Not written; four Case B runs and the reference run stopped on the iteration limit.
8. "program" (chapters 3 and 6) against "programme" (two places in the literature review, written on 2026-11-30).
9. "hour" and "period", "turbine" and "generating unit" are both used in chapter 6.

## 8. Review of chapters 6 to 10 against the literature (2026-12-01)
The full review is in `drafts/review-2026-12-01/REVIEW.md`. Facts from the saved results that later sessions should not have to recompute:
- **End storage differs between configurations.** After week 104 the mean storage is 897 Mm3 without a pump and 1185 Mm3 with the 163 MW pump (287 Mm3 more, 95 % interval 271 to 304; Case A, 100 paths). Case B: 900, 1165, 1177, 1185, 1173, 1161 Mm3 for 0 to 250 MW. The reported profit of weeks 1 to 104 leaves this water out. 287 Mm3 is about 155 GWh.
- **Case B increments** in 104-week profit per 50 MW: 3.8, 9.3, 6.3, 5.5, 4.8 M EUR. Increments in the upper bounds: 29.3, 21.8, 15.5, 13.2, 11.4 M EUR.
- **No spillage** in any of the 600 Case B evaluation paths or the 200 Case A paths.
- **Hours (last training path, weeks 1 to 104, 163 MW pump):** generating 48 %, pumping 46 %, both 0.1 %, idle 5.5 %; between 0 and 80 MW 0.1 to 0.2 %; at exactly 80 MW 9 % (generation) and 4 % (pumping).
- **FCR-N:** sold in 56 % of the hours, always 20 MW, in half of them with only the pump running; 5 % of the income with a pump, 2 % without.
- **End target:** the penalty is about 1,850 EUR per MWh of generation; the runs end on the target (991.2 Mm3). Without the target (Case A2) the reservoir is empty after week 260.
- **Prices:** no negative and no zero hours in the base data; mean 55.5 EUR/MWh.
- **Long-run shares of the three states** with the given transition matrix: 31.25, 37.5 and 31.25 %, so the expected price and inflow equal the base profile.

**What the zip holds of results (inventory 2026-12-01).** Read from the notebooks' saved output and the result folders; "no saved output" means the zip has neither output cells nor a result folder, not that the notebook was never run on another machine.
- **Complete:** training of the reference model, Case A (2), Case A2 (2) and Case B (6, with three runs for 0 MW); the paired policy simulation of Case A (100 paths); the paired water-value analysis of Case A; the water-value comparison of Case A2; the comparison of Case B (100 paths); the deterministic year models; the deterministic SDDP models; the weekly model; data processing and state generation.
- **Started, not finished:** the water-value analysis of Case B (65 of 260 weeks, status "running"); a Case A simulation with 1000 paths (0 completed).
- **No saved output:** the evaluation of the reference model on its own chain (`Evaluation/SameData`, two notebooks); **the test on 2016-2020 data and the perfect-information benchmark** (`Evaluation/DiffData/markov_sddp4_test.ipynb`; its input files exist); `cut_generation_analysis.ipynb`; `Models/MarkovSDDP` (the reference model without the end target); the comparison of 2011-2015 with 2016-2020 prices and inflow.
- Chapter 8 describes the test on unseen data and the perfect-information benchmark, but the zip has no results for them.

**Unit reserve limits per product in the chapter (2026-12-03, D-009).** The model chapter now gives the unit reserve limits per unit and product, where the code has one limit per unit summed over the products (R_G_max_MW, R_P_max_MW). With FCR-N as the only product the two are the same. The running factors are unchanged, since the chapter defines the totals as the sums over the products.

**Assumptions in the chapter against the code (2026-12-03, Anders asked whether all assumptions the code rests on are stated).** Read: build_week_model, prepare_model_config and load_inputs in Models/MarkovSDDP_with_AW/markov_sddp.ipynb and its duge.yaml, against the two assumption tables of the model chapter (thesis commit d8cc8c4; 12 rows for the weekly model, 4 for the medium-term model). Every constraint and the objective of the code are covered by the chapter. Three things the code does without the report saying so: (1) pumping is paid at the day-ahead price only, the same price generation earns, with no grid tariff, fee or tax (objective term C_DA (p_G - p_P)); the last row of the table covers it only as other operating costs, and the problem description still says that relevant variable operating costs are subtracted; (2) nothing says that profit is before tax; (3) both units are available in every period, with no outages or maintenance. Smaller: power is constant within a period and discounting is between weeks only (annual factor to the power 1/52). The code calls the Markov states scenarios (high, medium, low).

**The model note the group once sent the supervisors against the chapter (2026-12-03).** Anders gave the file psh_mathematical_model v2.pdf (five pages, in his Downloads folder; when it was sent is not known) and asked what has changed, leaving the binary variables aside. Read in full with pdftotext. The same in both: the objective (day-ahead revenue minus pumping, capacity payments, discounted future profit; downward price zero for a symmetric product), the initial volume, the water balance (the note writes rho g H/3600 where the chapter has kappa), the volume limits, the split of each direction between the two units, the limit R^max_f per product (the note: zero if not qualified, the prequalified volume), symmetry, the Markov states with deterministic capacity prices, and extra weeks at the end of the horizon. Changed since the note: (1) the note has mode variables delta^G and delta^P, continuous in SDDP and binary in the policy evaluation, with (5a) p^G + sum r^{G+} <= P^{G,max} delta^G and (5b) p^G - sum r^{G-} >= P^{G,min} delta^G, and the same for the pump; a true minimum power while running, no running factor. The chapter has no modes and no minimum power, and Helseth's running factor instead. (2) The note forbids pumping and generating in the same period (delta^G + delta^P <= 1, one reversible unit); the chapter allows it. (3) The note sells capacity per delivery block of a product, to be supported in every period of the block; the chapter per period. (4) The note has a required delivery duration D_f per product in the water margin and a margin for downward reserve against V^max; the chapter uses the length of one period and has no downward margin. (5) The note has no reserve limit per unit; the chapter has R^{G,max}_f and R^{P,max}_f. (6) The note treats a fixed-speed pump with P^{P,min} = P^{P,max}; the chapter lets the pump vary from zero. (7) The note has one future-profit variable per successor state with the expectation in the objective; the method chapter has one variable with cuts that hold the expectation. (8) The note has zero value after the last week; the chapter adds the soft terminal target. (9) The note trains with several forward paths and stops on a confidence interval; the method chapter uses one path and a stable upper bound. Indices also differ (t, k, omega against s, t, m). Without the mode variables the note has no requirement that a unit runs to sell reserve, and (5b) must have P^min = 0, since it would otherwise force the unit to run in every period. The note without modes and with P^min = 0 is the chapter without the running factor and without the two constraints that require a unit to run for upward reserve.

**How the forward pass gets its states (read in the code on 2026-12-03, after Anders corrected a wording in Algorithm 1).** The ten case trainers (Case A, A2 and B, the runs behind the report) take the state sequence from a bank of paths drawn in advance: scenario_paths.py draws path zero for the initial forward pass and paths 1 to 200 for the iterations, from the transition matrix with the seed of the configuration, and train passes training_paths[iteration] to simulate_path. All plant configurations therefore follow the same training paths. The reference notebook Models/MarkovSDDP_with_AW/markov_sddp.ipynb instead draws the next state inside the weekly loop with rng.choice. Algorithm 1 in the method chapter now samples the path of states before the weeks are solved (thesis commit cac2ddd), which is what the case trainers do. In both versions the forward pass records the volume entering each week, and these volumes are the trial volumes of the next backward pass.
