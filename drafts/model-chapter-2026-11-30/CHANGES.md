# Model chapter without numbers: what was changed (2026-11-30, Claude with Anders)

**Starting point:** the chapter text Anders pasted on 30 November (`group_text_2026-11-30.tex`), which is newer than `Sections/06_mathematical_model.tex` in Overleaf (that file has no running rule and no end target).
**Why:** the IØT rules say "No data (numbers) in the model or problem description" and "The only numbers allowed in the formulation are logical ones (0 and 1)" (`guidelines/WRITING_RULES.md`). The check against the code is in `knowledge/topics/implementation-vs-chapter6.md`, section 6.
**How:** a script made 47 exact replacements; each had to match once, so every other sentence is the group's. Nothing is in Overleaf.

## The three files
| File | Content | Goes to |
|---|---|---|
| `06_mathematical_model.tex` | assumptions, weekly model, long-term model; one chapter heading "Mathematical Model" | replaces `Sections/06_mathematical_model.tex` |
| `07_solution_method_part.tex` | the section on Markov-chain SDDP with its own notation table | `Sections/07_method.tex` |
| `08_case_study_parts.tex` | a block "Model Instance" with the numbers taken out, then the group's sections on prices and inflow, evaluation and validation | `Sections/08_case_study.tex` |

The headings are one level lower than in the group's text, because the report class makes every `\section` a chapter.

## Changes in the model chapter
| # | Was | Is | Reason |
|---|---|---|---|
| A1 | seven top-level headings | one chapter "Mathematical Model" with sections | one chapter per file, as chapters 5, 7 and 8 |
| A2 | "day-ahead market and ... FCR-N" in the opening | "day-ahead market and capacity in a set of reserve-capacity products" | general model |
| A3 | "The remaining sections present ..." | pointers to the method section and the case study | those parts moved |
| A4 | "to supply FCR-N" in the assumption table | "to supply reserve" | general model |
| A6 | κ = 2.725H as an equation; H in the parameter table | κ is an input parameter; the equation is in the case study | 2.725 is a number in the formulation |
| A7 | F^C = {FCR-N}; unit index u not declared | F^C general; set U = {G, P} declared | declare every symbol |
| A8 | two equation numbers for the objective | one | one objective, one number |
| A8b | "For FCR-N, C-up is the quoted price and C-down = 0" | the same said for a symmetric product | general model |
| A9 | running rule without source | "follows the running rule of Helseth et al. (2016, p. 938), applied here to each direction and to both units" | the rule is theirs (eqs. 6, 7, 12, 13) |
| A9c-e | f fixed to FCR-N in the three unit constraints | summed over the products, with "for all u, t" | every index summed over or covered by "for all"; equal to the code with one product |
| A9f | example with 80, 20, 4, 10 and 40 MW | one sentence in words; the example is in the case study | numbers |
| A10, A14e | "hourly", "every hour" | "one period at a time", "every period" | the model has periods of length Delta_t |
| A11 | "In the artificial-water (AW) variant ..." | the soft end target is part of the model, and AW is explained in one sentence | the group wants the model with the end target to be the general model |
| A12 | "week 104", "week 260" in the assumption table | "the reported period", "the last week" | numbers |
| A13 | cut set and nine solution symbols in the model's notation tables | moved to the notation table of the method | declare symbols where they are used |
| A14 | beta = 0.96^(1/52); 991.182 Mm3, 70.9 %, one million EUR; S = 104, S_ext = 156, N = 260; 1002.366 Mm3, 71.7 %, 1398 Mm3 | symbols only; the values are in the case study | numbers |
| A14f | "Case A2 omits d ..." | "Without the target and its penalty, the final-week problem reduces to ..." | no case names in the model chapter |

## Changes in the method part
| # | Was | Is |
|---|---|---|
| B2 | no notation table | table with the cut set, the cut symbols and the symbols that were not declared (dual value, n, N_max, epsilon, U_n, Pi_n,s, d_n, J_n) |
| B3 | "with the terminal treatment appropriate to the case" | removed |
| B4 | "The case water-value plots use ..." | "The water values reported in the case study are ..." |
| B5 | "three states and 260 stages ... 777 backward solves" | the same in symbols: M(N-1) backward and N forward solves |
| B6 | D_n defined per case | the penalty written out as C_short times d_n; D no longer has two meanings |
| B7 | "three consecutive changes" | "a given number of consecutive changes" |
| B8 | table of tolerances and the six-hour limit | one sentence; the table is in the case study |

## Changes in the case-study part
- New block "Model Instance" that holds, in the group's own sentences, everything taken out above: FCR-N as the one product, κ = 2.725H, the running-rule example, the discount factor, the target, the horizon and initial volume, the number of solves, the stopping settings.
- "100 paths in Case A and 1000 in Case B" is now "100 paths in both Case A and Case B", because the notebook and the saved comparison of Case B use 100. **If the group reruns Case B with 1000, change it back.**
- Nothing else is changed there.

## Checked
- No number is left in the model or the method file apart from 0, 1, index limits and exponents of units (script scan).
- Every label is defined once; every reference resolves within the three files or in chapter 8 (`sec:case`). `08_case_study.tex` refers to `sec:long_term_model` and `sec:uncertainty`, and both still exist.
- A test document with the three files compiles without errors (TikZ figure and the algorithm replaced by placeholders, since those packages are not installed locally). The changed equations were looked at.

## Left for the group
1. **κ = 2.725H.** It is a physical constant, so it can be argued that it may stay in the model chapter. The rule is strict, so the proposal moves it.
2. **Where the pieces go in chapters 7 and 8.** `07_method.tex` and `08_case_study.tex` already have sections on scenario construction, the algorithm, the horizon and the plant data. The moved parts overlap with them and must be merged by the group.
3. **Symbols with two meanings in the case-study part:** d_k (paired difference) against d (shortfall); D^G, D^P (durations); Delta V (gain) against Delta_t; W (water value) against w (spillage); p (pump rating) against p (power).
4. **N^max** uses N, which is also the number of weeks.
5. **The storage-duration formulas** are not computed anywhere in the code.
6. **Runs that stopped on the iteration limit** (the reference run; Case B with 100 to 250 MW) should be named where the results are presented.
7. **"turbine" and "generating unit", "pump" and "pumping unit"** are both used; the rules ask for one term each.
8. **The assumption "risk-neutral price taker"** is a problem assumption and may belong in the problem description.

## Update 2026-12-01: the unit set removed again
Anders asked whether the set U = {G, P} is worth having. Nine pumped-storage papers were checked (`knowledge/topics/model-precedents.md`): none has such a set; they tell generation and pumping apart by separate symbols or superscripts. In Overleaf (thesis commit c88faed) the set and the index u are removed, the running factors are gamma_G and gamma_P, the unit limits and the running rule are written out as six inequalities (as in the code), P^{G,min} and P^{P,min} are listed separately, and one sentence says that the labels G and P refer to the generating unit and the pumping unit. Change A7 above (the unit set) is thereby reversed; `06_mathematical_model.tex` in this folder still shows the version with the set.
