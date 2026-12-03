# The mathematical model, element by element: who uses the same formulation, and what is ours alone

Written 2026-11-13 (Claude with Anders). Model checked: `../pumped-hydro-thesis/Sections/06_mathematical_model.tex` as of thesis commit b767ad1 (2026-11-10). Equation labels are the LaTeX labels in that file. Paper equations and pages were read in `paper.txt` on 2026-11-13 unless marked "note". This file replaces the old workspace file `weekly-model-from-literature.md` (2026-11-05, three papers only), which the header comment of ch. 6 still points to.

Verdicts: **Same** = a paper has the constraint in the same form. **Adapted** = the idea is in a paper, our form differs (how is stated). **Own** = no paper in the library has it.

Main sources: Bore et al. (2026), paper `bore2026assessing`, weekly LP eqs. (1)–(13), p. 4. `helseth2016`, weekly LP eqs. (2)–(13), pp. 938–939. `schindler2024`, model (C) p. 12 and the reduced trader LP with Prop. 4, pp. 15–18. `philpott2012` and `gjelsvik2010` for cuts per Markov state.

## 1. Weekly operating model
| Element (label) | Same formulation in | Difference from ours | Verdict |
|---|---|---|---|
| Energy revenue, generation minus pumping at the day-ahead price (`eq:objective_energy`) | Bore (1), Helseth (2) for generation; pumping bought at the hourly price in Schindler (C) (spot bid = generation − pumping), `ak2019quantifying` eq. (1), `alic2023optimal` eq. (10) | Bore also has intraday buy and sell | **Same** |
| Capacity payment per product, hour and direction (`eq:weekly_objective`) | Bore (1): hourly aFRR up/down, FCR-N, FCR-D; Helseth (2): weekly blocks | none against Bore. Setting the downward price to zero for symmetric products is our bookkeeping | **Same** (Bore) |
| Generator, upward headroom p^G + Σ r^{G+} ≤ P^{G,max} (`eq:gen_max`) | Helseth (7); Bore (11) | none | **Same** |
| Generator, downward Σ r^{G−} ≤ p^G (`eq:gen_min`) | Bore (10): Σ_down y ≤ p − C^min | ours is Bore with C^min = 0. Helseth instead has the spinning rule (6) with γ_h from (13) (the symbol is γ_h; β is the right-hand side of the cuts in (9)) | **Adapted** |
| Pump, headroom up and down (`eq:pump_max`, `eq:pump_min`) | Schindler Prop. 4 (PDF p. 17): a reserve-down call-off can be absorbed by pumping, up to output plus maximum pumping; `chazarra2018`: variable-speed units give up and down reserve in pumping mode; `dallinger2019socioeconomic` p. 491: with pump turbines the plant "needs not to generate electricity in order to be able to provide negative balancing energy" | Schindler writes it for the plant as a whole; Chazarra with binaries per unit and mode. Nobody writes one linear constraint per unit | **Adapted** |
| Four reserve variables r^{G+}, r^{G−}, r^{P+}, r^{P−} | `chazarra2018`: upward and downward reserve in generating mode and in pumping mode, four variables per unit, eqs. (30)–(37), pp. 106–108; in pumping mode the upward reserve is current minus minimum consumption and the downward reserve is maximum minus current consumption (p. 106) | ours has no on/off binaries and a minimum of zero, so it is linear (corrected 2026-11-13; first listed as Own) | **Adapted** |
| Generator reserve limit R^{G,max} (`eq:gen_reserve_limit`) | Helseth (12): 0 ≤ r ≤ R^max per station | none | **Same** |
| Pump reserve limit R^{P,max} (`eq:pump_reserve_limit`) | none | by analogy with Helseth (12) | **Own** |
| Volume limits (`eq:volume_limits`) | Helseth (10), Bore (5), Schindler (C) | none | **Same** |
| Water margin for upward reserve, generator term (`eq:energy_up`) | Helseth (8): "enough water in the reservoir to deliver up-regulation reserves" for the whole period | none; Helseth calls it conservative. Bore (5) uses fixed margins instead | **Same** (Helseth) |
| Water margin, pump term η^P r^{P−}/κ | none | follows Schindler's logic (the balance must hold under full activation), but the term itself is ours | **Own** |
| No margin for downward reserve | Helseth (no such constraint); Schindler (free spill) | Bore has a fixed downward margin | **Same** (Helseth) |
| Initial volume (`eq:initial_state`) | Bore (2) | none | **Same** |
| Water balance with pumping and both efficiencies (`eq:water_balance`) | `zhang2026unlocking` eq. (20): storage + pumping × η_p + inflow − outflow − spill − generation/η_g; Schindler (C); `lohndorf2013` (reservoir balance with pumps, "head effects can be ignored") | Bore (9) and Helseth (3) have no pump | **Same** |
| Weekly inflow spread evenly over the periods (`eq:uniform_inflow`) | Helseth (3): the week's inflow enters each time step by its share | Bore has an hourly inflow series | **Same** (Helseth) |
| One constant conversion factor per unit, κ = 2.725H (`eq:energy_constant`) | Schindler (constant efficiencies in MWh/m³); `lohndorf2013`; `gudbjerg2024exploring` (pump efficiency fixed) | Bore (8), Helseth (4) and Alic use piecewise-linear discharge curves for the turbine, so ours is simpler than the Norwegian studies. 2.725 is ρg/3.6·10⁶, a physical constant | **Same** (Schindler); simpler than Bore/Helseth |
| Unlimited spillage, no penalty | Schindler (PDF p. 11: "one can spill unlimited amounts of water"); Helseth (3) has a spill variable | none | **Same** |
| Commitment covered by the two units (`eq:alloc_up`, `eq:alloc_down`) | Helseth (5): the obligation for the watercourse is allocated to stations | ours allocates between two units of one plant | **Adapted** |
| Product limit R^max_f (`eq:commit_limit`) | Bore (12); Helseth (11) | none | **Same** |
| Symmetric products c↑ = c↓ (`eq:symmetric`) | Helseth: "allocated capacity should be spinning and symmetric" (one variable for both directions) | written as an equality for a subset of products | **Adapted** |
| Power continuous from zero, no minimum output, no start-up | Schindler (0 ≤ g ≤ ḡ, 0 ≤ p ≤ p̄, no integers) | Bore has C^min ≤ p (7); Helseth has γ_h (6). `helseth2013` shows start-up costs can be linearised for pumps (eqs. 14–19) | **Same** (Schindler) |
| Reserves from a unit at standstill | Helseth p. 939: the spinning requirement "is easily relaxed … e.g. omitting (6)" | no study actually sells FCR or aFRR from idle units with zero minimum output | **Own** (combination); stated as optimistic in the assumptions table |
| Pump and turbine may run at the same time | Schindler has no constraint (Lemma 2: no benefit without reserves); `chazarra2017` (hydraulic short-circuit raises reserve income) | `gudbjerg2024exploring` and `zhang2026unlocking` eq. (18) forbid it | **Same** (Schindler, Chazarra 2017) |
| One reservoir; the lower reservoir never limits | `abgottspon2014` p. 5 (aggregated plant with "an infinite lower basin for pumping"); `liu2025analytical` (lower reservoir "effectively unlimited"); `papavasiliou2018application` (one stored-energy variable per pumped-hydro unit); storage-valuation papers with a single store (`sioshansi2009estimating`, `bradbury2014economic`) | the models of a specific watercourse represent the lower reservoir (Alic, Schindler, Löhndorf 2013, Gudbjerg) | **Same** (corrected 2026-11-15; first listed as Own) |
| Always feasible by idling and spilling, no artificial water | Schindler | Helseth (2)–(3) and Bore (1), (5) buy artificial or emergency water at a penalty | **Same** (Schindler) |

## 2. Long-term model and SDDP
| Element (label) | Same formulation in | Difference | Verdict |
|---|---|---|---|
| Weekly stages; the week's prices and inflow known at its start | Bore p. 3; Helseth p. 938; `gjelsvik2010` | none | **Same** |
| Joint price–inflow Markov states | Bore p. 3; `schaffer2022stochastic`; `alic2023optimal` | Helseth and ProdRisk keep inflow outside the chain | **Same** (Bore) |
| Recursion with expectation over next week's states (`eq:bellman`, `eq:expected_future`) | `philpott2012` Sec. 2.1; `gjelsvik2010` eq. (20); `lohndorf2019` | none | **Same** |
| One set of cuts per week and state, one expected cut per trial volume (`eq:cuts`, `eq:cut_coefficients`) | `philpott2012` p. 7 ("a set of cuts for each state in the Markov chain"); `gjelsvik2010` p. 42; Helseth (9) | Bore differs (corrected 2026-11-13): one cut per week, averaged over the current states with their probabilities (Algorithm 1; thesis eq. 12), so the future value does not depend on the current state | **Same** (Philpott, Gjelsvik, Helseth); not Bore |
| Cut slope from the dual of the incoming volume | `pereira1991`; all of the above | none | **Same** |
| Weekly discount factor β | `kleiven2023` p. 18 (2 % a year); `finnah2021`; `dowson2020` | Bore and Helseth 2016 do not discount | **Same** (Kleiven) |
| Zero terminal value after extra weeks (`eq:terminal_value`, S^ext) | `shapiro2020` p. 14: "to deal with the so-called end-of-horizon effect, 60 more stages are added"; `lohndorf2019` p. 655; `kleiven2023` (two years, first interpreted); Helseth p. 940 names a longer horizon as the alternative to end-value cuts | Bore forces end volume = start volume (4) | **Same** (Shapiro, Löhndorf) |
| Bound α ≤ M̄ before cuts exist (`eq:alpha_bound`) | `fullnerRebennack2025` Algorithm 1 and Remark 3.2 (cut approximations must be initialised with a valid bound) | the formula for B_s (`eq:weekly_bound`) is our derivation | device **Same**, formula **Own** |
| K forward paths sampled from the chain; all states in the backward pass | Helseth p. 940 (200 scenarios re-sampled per iteration); Bore Algorithm 1 (one path) | none | **Same** |
| Stop when the upper bound is inside the confidence interval of the lower bound (`eq:stopping_rule`) | Helseth pp. 939–940 | Bore runs a fixed number of iterations | **Same** (Helseth) |
| Capacity prices deterministic and equal in all states | `helseth2015cooptimizing` (FCR prices "as deterministic input"); Bore paper p. 5 (deterministic capacity prices, listed as a limitation) | Helseth 2016 makes them stochastic | **Same** |
| Water value per MWh, λ/(κη^G) (`eq:water_value_energy`) | unit conversion | | bookkeeping |

## 3. States, evaluation and comparisons (sections 6.5–6.6)
| Element | Same in | Difference | Verdict |
|---|---|---|---|
| K-means per calendar week on paired price and inflow | Bore thesis p. 28; `schaffer2022stochastic` p. 575; `alic2023optimal` p. 12 | the text cites `lohndorf2019` p. 653, which builds its lattice by stochastic approximation, not K-means on data; cite Bore and Schäffer instead | **Same**, citation to fix |
| Features: mean price, **standard deviation of price**, inflow; standardised | none uses the price standard deviation; Bore does not say how features are scaled | | **Own** (the third feature and the scaling) |
| Representative = the actual sample closest to the centre | Bore: the median series of each cluster | close, not identical | **Adapted** |
| Transition probabilities by counting (`eq:transition`) | `mo2001` eq. (1); `gjelsvik2010`; Helseth p. 937; Schäffer; Bore | none | **Same** |
| Merging states with too little support | `mo2001` p. 3: a minimum number of scenarios per node | Mo widens intervals rather than merging | **Adapted** |
| Test paths "not used to fit the uncertainty model", a validation set for the number of states | none (see `markov-states-method.md` §5: no study holds years back) | | **Own**; conflicts with the recipe proposed under Q-006 |
| Observed week assigned to the nearest state in simulation | `gjelsvik2010` p. 44; `lohndorf2019` pp. 653–654 | none | **Same** |
| Profit plus the cut-based value of remaining water (`eq:oos_profit`–`eq:oos`) | Helseth p. 940: profits "adjusted for the deviations between final and initial reservoir levels" | ours reports the two parts separately | **Adapted** |
| Benchmarks: perfect foresight; energy-only; stagewise-independent states | Bore & Brensholm 2025 (deterministic model); Helseth case A and Bore "No CMP"; `kleiven2023` (independent chain) | | **Same** |
| Benchmark: weekly cyclic operation | none | | **Own** |
| Durations D^G, D^P and the interaction contrast (`eq:durations`, `eq:interaction`) | "hours of storage" in `sioshansi2009estimating`; the contrast is a standard factorial contrast | analysis design, not part of the optimisation model | **Own** (analysis) |

## 4. What is ours alone, in one list
1. (Corrected 2026-11-13: not ours alone.) The four reserve variables per unit and direction and the pump's headroom are in `chazarra2018` with binaries and a minimum consumption; ours is the linear version.
2. The pump's reserve limit R^{P,max}.
3. The pump term in the water margin.
4. Reserves from idle units combined with zero minimum output.
5. (Corrected 2026-11-15: not ours alone.) One reservoir with an unlimited lower reservoir is also assumed in `abgottspon2014` (p. 5), `liu2025analytical` and `papavasiliou2018application`.
6. The formula for the starting bound B_s.
7. The price standard deviation as a clustering feature, and the scaling of features.
8. Held-out test paths and a validation set.
9. The weekly cyclic benchmark and the interaction contrast.

Where ours is simpler than the two closest studies: one constant conversion factor instead of a piecewise-linear discharge curve (Bore, Helseth), no minimum output (Bore), no penalty water (both).

## 5. Things in ch. 6 that no longer match later decisions
- Sections 6.5–6.6 describe held-out data and a validation set; the recipe proposed on 2026-11-12 (Q-006) tests on the weather years the chain was built from. One of the two must change.
- "Long-term model" and "From Weekly Operation to Long-Term Planning" conflict with D-004 (medium-term).
- The header comment points to a file in the old workspace; point it here instead.

## 6. The elements that are ours alone, one by one (added 2026-11-13, Anders' question)
1. **Pump reserve limit R^{P,max}.** No paper has a separate cap. In `chazarra2018` the pump's reserve is bounded by its range between minimum and maximum consumption (p. 106). `entsoe2019psh` (slide 5): fixed-speed pumps cannot regulate active power; variable-speed pumps can "typically only within ~70–100 %" of power. Option with a source: set R^{P,max} = 0.3·P^{P,max} for a variable-speed pump and 0 for a fixed-speed one, and say so.
2. **Pump term in the water margin.** If the pump must reduce by r MW for a whole period, η^P·r·Δ/κ less water reaches the reservoir. The term extends Helseth (8) to the pump with the same worst-case logic (full activation for the whole period). `chazarra2018` handles reserve water differently: the water balance includes the expected real-time use of reserves as a percentage of the cleared capacity. Defensible as the direct analogue of Helseth (8); state it as such.
3. **Reserves from idle units with zero minimum output.** The most consequential one. `chazarra2018`: "When a unit is off in generating mode … there is no available secondary regulation reserve" (eq. 32, p. 108). Bore keeps C^min ≤ p (7); Helseth has the spinning rule (6). The response times in the market documents (FCR-D 86 % within 7.5 s; FCR-N 63 % within 60 s; aFRR full activation within 5 min, `ph24_statnett_reserve_overview`, `ph24_statnett_afrr`) cannot be met by a stopped unit for FCR. The model therefore sells FCR from units that are not running, mostly in hours where they would otherwise be off, and overstates reserve income. Options: keep it and report it as an upper bound (as the assumptions table does); or bring back a linear running rule for the FCR products in the form of Helseth (6), which keeps the model an LP; or run both and report the difference.
4. **One reservoir, unlimited lower reservoir.** Fine for a plant that pumps from a lake, fjord or reservoir much larger than a week of pumping; not for a small lower pond. Alic, Gudbjerg, Schindler and Löhndorf (2013) all model the lower reservoir. It removes one state variable, which keeps the cuts one-dimensional. Keep as an assumption and say which plants it covers. (Added 2026-11-15: the assumption has precedents, `abgottspon2014` p. 5, `liu2025analytical` and `papavasiliou2018application`; see `sddp-model-comparison.md` Section 8.)
5. **Formula for the starting bound B_s.** Harmless: any valid upper bound gives the same policy. One sentence is enough; a large constant would also do.

**Unit limits against the product limit (added 2026-12-02, Anders' question: why R^{G,max} and R^{P,max}, why is R^max per market not enough).** Read again in `helseth2016` pp. 938–939: the limit there is per station, eq. (12) 0 ≤ r ≤ R_h^max, set by the modeller from what the reserve type allows (for primary reserves the physical limit of the droop settings of the turbine governors); the sold capacity is bounded by the sum of the station limits, eq. (11), so there is no separate market limit; and the running factor is built from the same parameter, eq. (13) γ_h = max(P_h^min/R_h^max, 1), with the example 50 MW and 33 MW. The case allows 10 % of installed capacity per station. Our model has the unit limits (Helseth's (12) for the generating unit, our own for the pump) and in addition a product limit R^max_f. The row "Product limit ... Helseth (11) ... Same" in the table above is therefore loose: Helseth (11) is a sum of unit limits, and the independent product limit is Bore's. In the case study, with one product and all three limits at 20 MW, the unit-limit constraints never bind (c↑ = r^{G+} + r^{P−} ≤ 20 already keeps each term at or below 20, and likewise downward); the unit limits affect the results only through the running factor 80/20 = 4. They are needed in the general model for three reasons: several products share one machine, the pump and the turbine can differ (a fixed-speed pump has R^{P,max} = 0), and the running factor is defined from them.

**The reserve constraints of `helseth2016` written out (read from the PDF on 2026-12-03 with `pdftotext -enc UTF-8`, which keeps the Greek letters that `paper.txt` has lost; p. 938–939).** One reserve variable per station, r_kh (allocated capacity in time step k for station h, MW), for a reserve that is spinning and symmetric. (5) Σ_h r_kh = c_{b,t} for every block b and k in K_b. (6) γ_h r_kh − e_kh/τ_k ≤ 0, the spinning requirement: a station cannot offer more reserve than what is already spinning. (7) r_kh + e_kh/τ_k ≤ P_h^max: what is sold in the two markets does not exceed installed capacity. (8) v_kh − (τ_k/η_hS) r_kh ≥ V_kh^min: enough water to deliver upward reserve at the lowest efficiency for the whole time step. (11) 0 ≤ c_{b,t+1} ≤ Σ_h R_h^max. (12) 0 ≤ r_kh ≤ R_h^max. (13) γ_h = max(P_h^min/R_h^max, 1.0), with the example 50 MW and 33 MW. Nomenclature: e_kh generated electricity in MWh, τ_k duration of the time step in hours, P_h^max and P_h^min maximum and minimum capacity of the station, R_h^max maximum capacity reservation of the station, γ_h "factor limiting the use of spinning reserves". Because r is one symmetric variable, (6) covers both directions at once. Our six unit constraints are (7) for the two units and (6) for the two units in each direction; the case R^max = 0 with γ = 1 is our addition. Helseth says the requirement can be relaxed by adding separate variables for up and down and omitting (6); we keep the rule with separate variables.

**How the other sources with reserve capacity write the running requirement (read in the PDFs on 2026-12-03, Anders' question whether others have the same constraint).** All owner-side hydropower sources checked require the unit to be running to sell spinning reserve, in one of four ways. (1) Plain linear, reserve ≤ output: `helseth2015cooptimizing` eq. (4), r − p/τ ≤ 0, with eq. (5) r + p/τ ≤ P^max; `helseth2018optimal` eq. (10d), c − e/τ ≤ 0, with (10e), the water margin (10f) and the limit (10l), 10 % of installed capacity. Neither has a factor. (2) Linear with a factor from the minimum output: only `helseth2016` eqs. (6) and (13). (3) Binary variables for minimum generation and unit commitment: `hjelmeland2019tste` (SDDiP; the reserve is spinning and symmetric, and the constraints are written in matrix form, Cy − Dx ≥ 0 and Cy + Dx ≤ Cy^max, eqs. (2d)–(2e)); `hjelmeland2019energies` has the same two constraints, eqs. (4)–(5), with strengthened Benders cuts; `chazarra2018` (MILP, per unit and mode; from the earlier note, not re-read). (4) Output always at or above a minimum, with downward reserve ≤ output − minimum: Bore et al. (project report pages Anders showed, eqs. (4) and (10)). On the effect: `hjelmeland2018impact` p. 1 says that scheduling based on linear programming tends to overestimate the reserve capacity a producer can deliver, and `hjelmeland2019tste` says the nonconvex generation function must be included so as not to overestimate reserve sales. None of the sources has the requirement for a pump.

**The unit limit depends on the product (Anders' follow-up, 2026-12-02; for the master thesis if products are added).** Anders' point: a unit may manage 5 MW within the response time of FCR-N and 20 MW within that of mFRR, so one total limit per unit is too coarse. Two things limit reserve from a unit: its regulating range, which all products share and which the headroom constraints already cover, and its speed, which depends on the response time of the product (FCR-N 63 % within 60 s, aFRR 5 min, mFRR 12.5 min; background table `tab:ph24-response`). `helseth2016` p. 938–939 says the limit depends on the type of reserve and is the droop limit of the governor for primary reserves. With one product, as in the project report, one limit is exact. With several, a single limit must be set by the strictest product and is conservative. The consistent form is nested (own reasoning, not checked against a source; marked unverified): the reserves that must be delivered within a given time must together fit within what the unit can move in that time, so the fast products count towards the limits of the slower ones. The fixed-speed pump in `implementation-parameters.md` §7 is an example: 0 MW for a symmetric product that needs continuous regulation, but up to its pumping power as upward reserve for a slow product, by switching off.

**Symmetric commitment split between the units (Anders' question, 2026-12-03: is it allowed to bid +20 from the generator and −20 from the pump; open as Q-015).** In the model the symmetry constraint holds for the plant's commitment (c↑ = c↓), and each direction may come from either unit (c↑ = r^{G+} + r^{P−}, c↓ = r^{G−} + r^{P+}), so upward reserve from the turbine and downward reserve from the pump can make up one symmetric commitment. Read on 2026-12-03:
- `statnett2026c` (FCR terms valid from 28 April 2026): a bid is given per station group and bidding zone, and FCR-N is one bid, separate from FCR-D up and FCR-D down (Art. 12.1 b–c). Regulating objects from consumption and production shall not belong to the same station group (Art. 7.2 e). Energy storage goes in a station group of its own and may, after an assessment, join either production or consumption (Art. 7.2 g). Upward regulation is defined as more production and/or less consumption, downward as the opposite (Art. 1.1 n–o), so a consumption object can deliver both directions if it has free regulating capacity (Art. 12.5).
- `ph24_nordic_tsos_fcr_requirements_2025`: FCR-N is a symmetric product, activated in proportion to the frequency deviation between 49.9 and 50.1 Hz (Table 1; Sec. 3.x on limited energy reservoirs says "FCR-N is a symmetric product"). The requirements are the same for generating, load and storage entities. A providing unit may be an aggregation of generating modules, demand entities and storages at a common connection point, and for aggregated resources the entity as a whole must meet the requirements while the individual resources need not (Sec. 3.11).
- Reading (own, unverified for a real plant): if the pump is registered as consumption and the turbine as production, they are in different station groups, each FCR-N bid must be symmetric on its own, and the split across the units is not possible. If the plant is one energy storage object, only the response of the whole object is tested, and the split is an internal matter. How Statnett registers a pumped-storage plant is not in these documents.
- In the model a split across the units needs both to run at the same time, each at no less than its running factor times its contribution, which costs the round-trip loss; it is therefore expected to be rare in the solutions, but this has not been checked in the result files. `chazarra2017` and the notes in `sddp-model-comparison.md` Section 9 describe the hydraulic short-circuit, where the turbine regulates while the pump runs at fixed power.
- A stricter formulation would require r^{G+}_f = r^{G−}_f and r^{P+}_f = r^{P−}_f for the symmetric products. It changes the results only if the policies use the split.
6. **Price standard deviation as a third clustering feature, and the scaling.** Reason: two weeks with the same mean price but different spread are worth different amounts to a pump. No precedent; Bore and Schäffer cluster on price level and inflow only. With 30 years and three clusters a third feature spreads the clusters thinner. Option: base case as Bore (two features), the three-feature version as a sensitivity tied to RQ3. The scaling has to be stated in either case (Gjelsvik 2010 normalises inflow by weekly mean and standard deviation).
7. **Held-out test paths and a validation set.** No hydropower study does this, and with 30 weather years a split leaves too few years to estimate transitions. Replace with the two-part evaluation in `markov-states-method.md` §5 (new paths from the chain; the 30 weather years), or keep a leave-some-years-out run as a robustness check without a citation.
8. **Weekly cyclic benchmark.** Forces each week to end where it started, so the difference to the SDDP policy is the value of moving water between weeks. It isolates what the long-duration storage adds, which is why it is useful, but no paper has it; it needs one explaining sentence, not a citation.
9. **Interaction contrast between two parameters.** Written for the earlier research questions (pump, turbine and reservoir jointly). After D-003 only the pump is varied, so it is needed only if pump size is crossed with the price model year; otherwise it can go.

## 7. Linear constraints other models use that ours lacks (added 2026-11-13, Anders' question)
"Unproblematic" here means: linear, no new state variable between weeks, and the weekly problem stays feasible for every incoming volume (or a penalised slack makes it so). Sources read in `paper.txt` on 2026-11-13 unless marked "note".

### A. Can be added without changing the method
| Constraint | Source | What it fixes | What it needs |
|---|---|---|---|
| Running rule for reserves: reserve from a unit ≤ its output divided by γ_h, γ_h = max(P^min/R^max, 1) | `helseth2016` eqs. (6), (13), p. 938–939 | reserves sold from idle units (own item 3 in §6) | a minimum power per unit; applying it to the pump is our extension |
| Piecewise-linear discharge curve with falling efficiency per segment for the turbine; concave piecewise-linear curve for the pump | `helseth2016` eq. (4); Bore eq. (8); `alic2023optimal` eqs. (4)–(6), (15) (note) | the single constant conversion factor | efficiency data per segment; the water margin (`eq:energy_up`) must then use the lowest efficiency, as Helseth (8) does |
| Small penalty on spillage | `alic2023optimal` (penalty cost for spillage in the objective) | arbitrary pumping and spilling when the price is zero. The NVE NO2 series have no negative prices but 173–421 hours at exactly zero in model years 2035–2050 (none in 2030) | one parameter |
| Linearised start-up cost with a continuous operating state between 0 and 1, for generator and pump | `helseth2013` Sec. 2.4 ("a linearised representation of start-up costs for generating units and pumps") | free switching between pumping, generating and standstill from hour to hour | a start-up cost per unit; the relaxation understates the cost |
| Week-dependent reservoir limits, and a minimum release, each with a penalised slack | `helseth2022hydropower` (time-dependent auxiliary lower volume bound); `ak2019quantifying` (minimum release as environmental flow); `alic2023optimal` (minimum flow with a slack variable) | seasonal filling rules and environmental flow | only relevant if the case plant has such rules; the slack keeps the problem feasible, as artificial water does in Helseth (2)–(3) and Bore (1), (5) |
| Grid connection limit on net delivery | `naval2025optimization` (grid connection capacity) | export above the connection | only if relevant for the plant |
| Expected activation of reserves in the water balance, as a fixed share of the capacity sold | `chazarra2018` (percentage of real-time use of the reserves) | "activation is not simulated" | activation shares and activation prices; moves the model beyond capacity-only |

### B. Linear, but with a cost
| Constraint | Source | Why not unproblematic |
|---|---|---|
| Hard minimum output C^min ≤ p | Bore eq. (7) | the unit can never stop; wrong for a plant that pumps |
| Balance and limits for the lower reservoir | Alic, Schindler, Löhndorf 2013, Gudbjerg | a second state variable, so every cut gets two slopes and training takes longer |
| Ramp limits on power between hours | `zhang2026unlocking` eqs. (15)–(17); `finnah2022integrated` | hydro units ramp in minutes, so an hourly limit rarely binds |
| Pumped volume falling linearly with the pumping head | `hagenvik2022comprehensive` p. 5 (the medium-term model) | linear in the volume, but the model must then be written in water flow, not power |

### C. Not linear, leave out
State-dependent environmental rules (`alic2023optimal`, `helseth2022hydropower`), on/off binaries, minimum up and down times, head-dependent efficiency.

**Suggested order:** the running rule and the spill penalty first (both one line each and they remove known artefacts); the discharge curve and start-up cost if plant data exist; the rest only if the case plant calls for them.

### Sources on ramping and start-up times (added 2026-11-13, Anders' question)
Read in `paper.txt` / `source.txt` on 2026-11-13.
| Source | What it says | Where |
|---|---|---|
| `blakers2021` (review, peer-reviewed) | pumped hydro goes from idle to full output in 20 s to a few minutes; hydro generators ramp to full power in minutes | Sec. 5.2, pp. 7–8 |
| `eera_2016` (fact sheet, grey) | 50 % to full production in about 15 s; standstill to full production in under 2 min; standstill to full pumping in under 5 min, depending on the plant | p. 1 |
| `pitorac2020technical` (peer-reviewed, Norwegian plants) | pump start-up in the Norwegian pumped-storage plants takes from 6.5 min to a few hours in the old ones and 2.3 min in recently upgraded ones; five of the seven with known times are below 10 min; most were not designed for frequent start and stop of the pump | Table 4, p. 13; p. 16 |
| `solvang2014norwegian` (SINTEF/CEDREN report, grey) | modern pumped-storage systems can start pump or turbine operation in 30 s from standstill; ternary sets with a torque converter switch within seconds | ch. 5 |
| `finnah2022integrated` (model assumption) | ramping time 2 min for the pump and turbine | p. 735 |

Reading: generation ramps within seconds to a couple of minutes, so a ramp limit between hours does not bind at hourly resolution. Pump start-up in existing Norwegian plants is slower (minutes to a quarter of an hour, hours in old plants), still within an hour, but it supports a start-up cost for the pump and the running rule for fast reserves rather than an hourly ramp limit.

## 8. Update 2026-11-15: the same check restricted to SDDP sources
The full tables are in `sddp-model-comparison.md` (56 SDDP sources, eleven of them new). Three additions to the tables above:
- **Pumping inside SDDP has more precedents than Section 1 lists.** `helseth2013` models pumps with a minimum and maximum pumping capacity and a linearised start-up cost (Sec. 2.4, eqs. 14–19); `philpott2023using` models a seasonal pumped storage as a release arc and a pumping arc with a constant 77 % round trip (pp. 4–5); `papavasiliou2018application` has an aggregate pumped storage with both efficiencies.
- **The 10 % reserve limit** of `helseth2016` is repeated in `helseth2018optimal` (p. 7), with the same reserve constraints (eqs. 10d–10f, 10l).
- **Reserve from both directions of a storage, with an energy margin**, exists in one SDDP source, for a battery: `seifert2025` (p. 12, eq. 10b; reservation capped at half the rated power). It is the nearest SDDP precedent for our pump reserve variables, the pump term in the water margin and R^{P,max}.

Which sources let the pump provide reserves, and under which machine type, is listed in `sddp-model-comparison.md` Section 9 (2026-11-15).

New candidates for Section 7 (linear, used by others): a charge on electricity bought for pumping (`gjelsvik2010`, transmission charge on purchases and sales); pump capacity as a state variable chosen inside SDDP (`hole2025capacity` pp. 6–7) instead of re-solving for each capacity.

## How pumped-storage papers index pump and turbine (read 2026-12-01, Claude with Anders)
Question: is a set U = {G, P} for the generating unit and the pumping unit common? Notation sections read in `paper.txt` for nine papers.
| Paper | Sets | How generation and pumping are told apart |
|---|---|---|
| `alic2023optimal` | plants h, with separate segment sets for turbine (d) and pump (e) | separate symbols |
| `chazarra2016stochastic` | units g ("One hydropower plant can be made of several units") | separate symbols for the same unit |
| `chazarra2018` | units | superscripts d (generation) and p (pumping), explained under "Superscripts" |
| `naval2025optimization` | index i over the variable-speed pump-turbines | separately named variables for pumping and turbining |
| `lohndorf2013` | reservoirs j | plus and minus for the j-th turbine and the j-th pump; charge c and discharge d |
| `abgottspon2014` | none for units | u(t) generating, p(t) pumping |
| `helseth2013` | pumps j when several pumps have a start-up cost | pump described separately from the generating units |
| `schindler2024` | arcs of the reservoir network | generators and pumps as separate vectors over the arcs |
| `braaten2016linear` | **decision set D = {q, p, s}** (generation, pumping, spill) | index d on the decision variable |

Result: sets index real things (plants, reservoirs, machines, arcs). Generation and pumping are told apart by separate symbols or superscripts. Only Braaten et al. (2016) have a set over the type of decision, and theirs includes spill. A two-element set U = {G, P} is therefore not common. Not read for this: zhang2026unlocking, he2026crossseasonal, finnah2022integrated, papavasiliou2018application, helseth2017.
