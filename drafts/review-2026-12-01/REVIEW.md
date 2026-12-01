# Review of the model, the method and the case set-up (chapters 6 to 10), 2026-12-01, Claude with Anders

**Asked by Anders:** a thorough review from the model chapter and down, against what other papers do: the notation, the model, what is good, what is weak, what is unnecessary, and what should have been done differently.

**What was read.** Chapters 5 to 10 in Overleaf (thesis commit c88faed); the code and saved results in `ProsjektoppgaveRepositoryFinal-main.zip`; the library notes `model-precedents.md`, `sddp-model-comparison.md` (56 SDDP sources), `sddp-stopping-and-end-of-horizon.md`, `markov-states-method.md`, `sddp-setup-vs-bore.md`; the profiles of the closest reference theses. Nothing was run. Numbers from the results are read from the saved files: shares of hours from the last training path of each run (weeks 1 to 104), profits, storage and spillage from the 100 evaluation paths.

**State of the chapters.** Chapter 6 (model) is written. Chapter 7 holds the SDDP section and an empty skeleton. Chapter 8 holds the moved material and an empty skeleton. Chapters 9 and 10 are headings with planning notes only.

## 1. Verdict in short
1. The model itself is sound and close to the best sources. Every constraint has a precedent, the running rule and the water margin are those of Helseth et al. (2016), and the assumption tables say in which direction each assumption biases the result.
2. The weakest point is not in the model but in how the configurations are compared: the profit of the first 104 weeks leaves out the water that is left, and the configurations leave very different amounts.
3. The second weakest point is the representation of uncertainty. The three states are scaled copies of one weather-year sequence with assumed transition probabilities. No source in the library builds states this way.
4. The choice of SDDP is not argued, and for one reservoir it is not obvious. No measure of how good the trained policies are is reported.
5. A fair amount of the model text describes features that are never active in the results.

## 2. What is good
- **Structure:** weekly problem first, then the link between weeks, as the supervisor asked on 29 October. Notation tables for sets, parameters and variables. Variables lowercase, parameters uppercase, sets calligraphic.
- **The assumption tables** with an implication for each assumption, including the direction of the bias.
- **Linear model throughout**, which is what SDDP needs, with the non-linear parts named as assumptions (constant head, no start-up, no minimum output).
- **Reserve from the pump** with its own headroom and water-margin term. Among the SDDP sources no hydropower model sells reserve from the pump (`sddp-model-comparison.md`, Section 9). This is the part of the model that is new.
- **Paired evaluation:** every configuration is evaluated on the same state sequences, with a confidence interval on the paired difference. This is what the supervisor asked for on 18 November (the same scenarios and realisations in all cases).
- **Honest statement of what the stopping rule shows:** "It does not establish an optimality gap".
- **The dual check** of the water values by finite differences, and the perfect-information benchmark.

## 3. Substantive issues, most important first

### 3.1 The comparison leaves out the water that remains after week 104
The reported gain is the discounted profit of weeks 1 to 104. The configurations end those weeks with different storage:

| Configuration | Mean profit, weeks 1 to 104 | Mean storage after week 104 |
|---|---|---|
| Case A, no pump | – | 897 Mm3 |
| Case A, 163 MW pump | 20.4 M EUR more (95 % interval 19.9 to 21.0) | 1185 Mm3, that is 287 Mm3 more (interval 271 to 304) |
| Case B, 0 MW | 57.9 M EUR | 900 Mm3 |
| Case B, 50 MW | 61.7 M EUR | 1165 Mm3 |
| Case B, 100 MW | 71.0 M EUR | 1177 Mm3 |
| Case B, 150 MW | 77.3 M EUR | 1185 Mm3 |
| Case B, 200 MW | 82.8 M EUR | 1173 Mm3 |
| Case B, 250 MW | 87.6 M EUR | 1161 Mm3 |

- 287 Mm3 is about 155 GWh of generation. At the average price of the base data (55.5 EUR/MWh) that is in the order of 8 to 9 M EUR, against a reported gain of 20.4 M EUR. The value of the pump is therefore understated, by an amount that is not small. (The 8 to 9 M EUR is a rough figure; the right figure comes from the water values.)
- In Case B the first 50 MW appear to be worth less than the next 50 MW (3.8 against 9.3 M EUR). For a linear model the expected value is concave in the capacity, and the upper bounds of the six runs are (increments 29.3, 21.8, 15.5, 13.2, 11.4 M EUR). The odd pattern in the reported profits comes from the 265 Mm3 that the 50 MW plant stores and the 0 MW plant does not.
- **What the sources do:** Helseth et al. (2016, p. 940) adjust for the difference between final and initial reservoir levels. The version of chapter 6 of 10 November had a term for the value of the water left after week 104, read from the cuts (`eq:oos_tail`). The new version dropped it.
- **Recommendation:** add the value of the end storage to the profit of each path, read from the cuts of week 104 in the state the path ends in (the policy's own valuation), and report both with and without it. No new runs are needed; the saved cuts and path files are enough.

### 3.2 The states are assumed, not estimated
- **Ours:** each week has one base profile, taken from the weather years 2011 to 2015 in order. The high and low states multiply the price by 1.2 and 0.8 and the inflow by 0.9 and 1.1. The transition matrix is written down by hand and is the same every week.
- **The sources:** every study in the library that uses a Markov chain builds it from data: scenarios per weather year, clustering per week, transition probabilities by counting (Mo et al. 2001; Gjelsvik et al. 2010; Helseth et al. 2016; Schäffer et al. 2022; Alic et al. 2023; Bore and Brensholm 2026), or a fitted model that is discretised (Kleiven et al. 2023; Löhndorf et al. 2013). See `markov-states-method.md`, Section 2.
- **Consequences that should be stated:**
  1. The three states have the same hourly shape, so the uncertainty is in the level only. Nothing about price variability within the week is uncertain.
  2. The weather sequence is known. In week s the model knows which weather week it is in, and the inflow is known within plus or minus 10 per cent. The model is closer to a deterministic weather path with noise on the price level than to a stochastic inflow model.
  3. The factors and the probabilities have no source. One fact helps: with these probabilities the long-run shares are 31.25, 37.5 and 31.25 per cent, so the expected price and inflow equal the base profile. That is worth one sentence.
  4. The negative relation between price and inflow is imposed by the factors. Kleiven et al. (2023) is the source for the sign.
- **Recommendation:** present it as what it is, a simple sensitivity structure used before data-based states are built (the folder name in the code says "PreKMeans"), give the reasons for the numbers, and put the data-based recipe in the further-work section. The test on 2016 to 2020 is then the important result, as the supervisor said on 18 November.

### 3.3 Why SDDP, with one reservoir
- The method chapter has no motivation for the choice. The rules ask for it first ("motivate the choice of method first ... with references to its successful use elsewhere").
- With one state variable and three Markov states, stochastic dynamic programming on a grid of volumes is fully tractable, and it is what the two owner studies closest to ours use (Alic et al. 2023; Helseth et al. 2017). Roughly: 260 weeks times 3 states times 50 volumes is 39,000 weekly problems, solved once. SDDP used about 1,040 problems per iteration, so 30 iterations is about 31,000. The cost is the same, and SDP would give the value function over the whole reservoir range with no question of convergence.
- **What can be said for SDDP:** it carries over to several state variables (a lower reservoir, reserve commitments that last longer than a period, an inflow state), which is where the master thesis is going; and the cuts give the water values directly.
- **A cheap improvement:** every iteration adds cuts only at the volumes of one path, so after 12 to 30 iterations the value function is accurate only near those volumes. The water-value surfaces are drawn on 21 volumes from empty to full, and the chapter itself says that values far from the trial volumes rest on sparse cuts. Adding a handful of fixed trial volumes in each backward pass (say 10, 30, 50, 70 and 90 per cent) would make the surfaces reliable everywhere.
- **A strong check that is available here and rarely elsewhere:** because the state is one-dimensional, an SDP run on a fine grid gives the exact value function of the same model. Comparing it with the SDDP result would give the true gap, and would answer the supervisor's question about the number of iterations with evidence.

### 3.4 No measure of how good the policies are
- The upper bound comes from the first-week problem. The only lower estimate is the profit of one path per iteration, and the difference "can have either sign", as the text says.
- The evaluation simulates 104 weeks, while the bound covers 260 weeks and the end target, so the two cannot be compared.
- The reference run stopped on the limit of 100 iterations and four of the six Case B runs on the limit of 30.
- **The sources:** a final simulation of the whole horizon on many sampled paths, compared with the bound (Helseth et al. 2016, 1000 scenarios, p. 940; Löhndorf et al. 2013; Kleiven et al. 2023). The supervisor's note of 18 November also says 1000.
- **Recommendation:** for each trained policy, simulate all 260 weeks on the evaluation paths once and report the bound, the mean and its interval. Then the choice of 30 iterations can be defended with a number.

### 3.5 Half of the reserve capacity comes from the pump
- In the runs with a pump, FCR-N is sold in 56 to 63 per cent of the hours, always the full 20 MW. In about half of those hours only the pump is running.
- A fixed-speed pump has one operating point and cannot regulate continuously (`chazarra2017` p. 345; `chazarra2018` p. 106). Reserve from the pump therefore assumes a variable-speed pump or simultaneous pumping and generation. Chapters 6 and 8 do not say this. The plant the case is built on has fixed-speed reversible units.
- **Recommendation:** add the assumption to the table ("the pumping unit can vary its power continuously, as a variable-speed unit can") with Chazarra et al. as the source, and report the FCR-N income from the pump separately, so the reader can see what the assumption is worth. It is small: FCR-N is about 5 per cent of the income with a pump and 2 per cent without.

### 3.6 The end of the horizon
- The penalty of one million EUR per Mm3 is about 1,850 EUR per MWh of generation, thirty times the average price. The target is therefore a hard requirement in practice, and the saved runs end exactly on it (991.2 Mm3). "Soft" describes the formulation, not the behaviour, and the text should say so.
- **The name.** In the sources "artificial water" is a penalised slack in the water balance of every week that keeps the weekly problems feasible (Helseth et al. 2016). Ours is a shortfall at the end of the horizon that does not enter the balance. A penalised end-volume target is what Löhndorf et al. (2013) and Seifert et al. (2025) use, and Bore and Brensholm (2026) use a hard one. Calling it an end-volume target with a shortfall penalty, and citing those, is more accurate than "artificial water".
- Both an extension of 156 weeks and an end target are used. That combination has precedents (`sddp-stopping-and-end-of-horizon.md`, Section 6), and Case A2 shows what the target does. The reason for 156 weeks and for the two percentages (71.7 and 70.9) should be given.

### 3.7 The scope of chapters 5, 7 and 9 no longer matches what was run
- The problem description is about combinations of pumping power, generating power and reservoir capacity, and about price volatility and persistence. The skeletons of chapters 7 and 9 have sections for volatility and persistence cases.
- What was run: pump or no pump (A), with and without the end target (A2), pump size (B). No generating-power or reservoir cases, no volatility or persistence cases. D-003 narrowed the research questions to the pump on 11 November.
- The problem description is also twice the length the rules give (about 1,000 words; "usually 1 to 2 pages"; 520 to 570 words in the closest theses) and names things the model does not have (operating costs, water losses, the lower reservoir, response times, settlement rules).

## 4. What is in the text but never active in the results
| Feature | In the results | Suggestion |
|---|---|---|
| Spillage, and the discussion of unrestricted spillage | zero in all 600 evaluation paths and in the training paths read | keep the variable (it makes every weekly problem feasible), cut the discussion to one sentence. The supervisor's question about a cap on spillage is settled by this: a cap would change nothing |
| Pump and turbine running at the same time (the assumption on separate waterways) | 0.0 to 0.1 per cent of the hours | keep the assumption, add that it is almost never used |
| Power anywhere between zero and rated power | between 0 and 80 MW in 0.1 to 0.2 per cent of the hours; at exactly 80 MW in 4 to 10 per cent | say that the plant runs at the reference power to be able to sell reserve; that is the running rule at work and is worth showing |
| Negative prices (the pumping term in the starting bound, two sentences) | the data have no negative and no zero prices | keep the general bound, drop the sentence in the data section |
| Several reserve products (the sets F^C and F^C,sym, the downward price, two commitment variables with a symmetry constraint) | one symmetric product | either keep it as the general model and say that the case uses one product, or simplify to one commitment variable as Helseth et al. (2016) do |
| Period length Delta_t and inflow shares phi_t | always one hour and equal shares | could be written with hours directly; harmless |
| Three reserve limits (per unit, per unit, per product) | all 20 MW | say in the case study that they coincide |
| The water margin for upward reserve | 20 MW for one hour is 0.04 Mm3 of 1398; it can only bind when the reservoir is empty, which does happen | keep, with Helseth et al. (2016, eq. 8) as the source. The supervisor called it probably redundant |
| Exclusion of training sequences from the evaluation paths | a random sequence of 104 weeks with three states cannot in practice equal one of 201 others | drop the sentence |
| The storage-duration formulas | not computed anywhere | use them in the case study or drop them |
| "The trainer checks that all 260 stages contain the expected hourly profile ..." and similar | software checks | not for the report |

The model chapter is about 3,600 words; the model chapters of the two closest reference theses are 1,650 and 1,870 words. Most of the difference is the two assumption tables and the paragraphs around the starting bounds.

## 5. Notation
- **Follows the rules:** lowercase variables and indices, uppercase parameters, calligraphic sets, multi-letter names as superscripts, s for the stage and t = 1,...,T within it (D-005), G and P as labels (2026-12-01).
- **Open:** the theory chapter and the method chapter use the same symbols for different things (Q-013, proposal ready); in the case-study part d, D, Delta, W and p have two meanings each; N is the number of weeks and N^max the iteration limit; the unit in brackets after every equation repeats the tables.
- **Citations:** chapter 6 has one, chapter 8 none. The water margin, the uniform inflow, the product limit and the free spillage all have sources (`model-precedents.md`, Section 1). A short paragraph that says which parts of the formulation follow which study would cover it. The rules say "when in doubt, cite".

## 6. The main choices against the closest studies
| Choice | Ours | Helseth et al. 2016 | Bore and Brensholm 2026 | Alic et al. 2023 | Kleiven et al. 2023 |
|---|---|---|---|---|---|
| Plant | one reservoir, pump | watercourse, no pump | one plant, no pump | cascade with pump | one reservoir, no pump |
| Method | Markov-chain SDDP | SDP for price, SDDP for the rest | SDDP on a chain | SDP | Markov-chain SDDP |
| States | 3, scaled copies, assumed transitions | 9 price nodes from 80 scenarios, counted | 3 clusters of 44 weather years, counted | 5 clusters of sampled scenarios, counted | 5 nodes from a fitted model |
| Reserves | FCR-N capacity, also from the pump | weekly symmetric capacity from running units | several products | none | none |
| Running rule | Helseth's, both directions, both units | the original | minimum output | – | – |
| Horizon | 104 reported, 156 extra | 2 years, end-value cuts | not checked for this review | 1 year, repeated until stable | 2 years, 1 reported |
| End | penalised target | end-value cuts from initial runs | end equals start | water values of the start of the year | zero |
| Stopping | change in the upper bound, or a cap | confidence interval | 50 iterations, no bounds reported | – | – |
| Evaluation | 100 paths of 104 weeks | 1000 scenarios | the weather years | 1000 scenarios | simulation on the chain |

## 7. Recommendations, in order
**Before hand-in, no new training runs:**
1. Value the water left after week 104 in every comparison (3.1). This changes the main numbers.
2. State how the states are built and why, and what follows from it (3.2).
3. Write the motivation for the method (3.3) and the story of the iterations (3.4), with the facts on which runs stopped on the limit.
4. Add the assumption on the pump's regulation (3.5) and correct the description of the end target (3.6).
5. Bring the problem description and the skeletons of chapters 7 and 9 in line with the cases that were run (3.7).
6. Cut what is never active (Section 4) and cite the sources of the borrowed constraints (Section 5).

**If time allows, one run each:**
7. Simulate all 260 weeks for each trained policy and report bound, mean and interval (3.4).
8. An SDP solution of the same model on a fine grid as the exact benchmark (3.3).

**For the master thesis:**
9. States built from data (`markov-states-method.md`, Section 3), trial volumes spread over the reservoir range, reserve products that last longer than one period, the lower reservoir.
