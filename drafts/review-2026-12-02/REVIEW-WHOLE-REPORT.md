# Review of the whole report, 2 December 2026

Asked for by Anders after the terms were made consistent: what is good, what should change, which parts are weaker, does it hang together, is anything wrong. Read from Overleaf at thesis commit f5c0c8b. Every chapter was read in full in the text a reader sees (chapters 2 to 5 on 1 December with the typo pass, chapters 6 to 12 and the appendix on 2 December). Not done: the figures were not rendered, the report was not compiled here, and the numbers of the case study were not checked against code or result files. The arithmetic that can be checked from the text was checked (see the end).

Chapter numbers are those of the PDF: 1 Introduction, 2 Background, 3 Optimisation Theory, 4 Pumped-Storage Operation and Valuation, 5 Literature Review, 6 Problem Description, 7 Mathematical Model, 8 Method, 9 Case Study, 10 Results and Discussion, 11 Further Work, 12 Concluding Remarks, Appendix A.

## Verdict
The report hangs together from chapter 6 onward and its technical core is strong. The weak points are at the two ends: the front (background longer than the report needs, no summary or preface) and the back (the conclusion does not answer the research questions by name, and the discussion does not use the literature). One thing is wrong and must be fixed before anything is delivered: the bibliography.

## What is wrong
1. **references.bib has 21 keys entered twice.** Markus's commit 1359ce2 pasted his block of hand-typed entries on top of the Zotero export that already held them (helseth2016, mongird_2020, the NVE and Statnett pages and others). The reference list will warn or print doubles.
2. **Two sources appear under two keys each**, so they will be listed twice in the reference list: `kleiven_risanger_fleten_2023` (further work) is `kleiven2023` (literature review), and `schaffer_2022` (further work) is `schaffer2022stochastic` (case study).
3. **Four new sources are typed by hand and not in Zotero**: `statnett_reserve_products`, `nordpool_product_specifications_2026`, `schindler_2024`, `wang_pumped_storage_2021`. The next Zotero export removes them.
4. **The last sentence of "Uncertainty" in the literature review** says the model captures the correlation between inflow and prices. The case study says the multipliers and the transition probabilities are prescribed assumptions. Both cannot stand.
5. **"Relatively complete recourse"** is claimed in the case study, but the theory chapter only defines complete recourse.
6. **The cut notation differs between chapter 3 and chapter 8.** In the theory the hatted z is the trial state and the hatted Q the value of the cut; in the method the hatted z is the value and the hatted v the trial volume (open question Q-013).

## Strongest parts
- **Chapter 7, the model.** Every assumption stands in a table with what it means for the results; the model is general and without numbers; the weekly model and the multi-week model are built up in two steps; notation tables are complete.
- **Chapter 9, the case study.** Sources and preparation of every input can be repeated; the penalty and the discount rate are argued for; the choice of horizon is tied to the degree of regulation.
- **Chapter 10, verification and honesty.** A direct solve confirms the implementation, the water values are checked by finite differences, the policy is tested on other weather years and against perfect information, and the text says what the stopping rule does not show.
- **Chapter 11, further work.** Three well-argued directions with sources.
- **Chapter 3, theory.** Correct and consistent after the cuts; duality, Benders and SDDP build on each other.

## Weaker parts
- **Chapter 2, background.** About 4,100 words, most of them on technologies the report does not study and on reserve products the model does not use (aFRR, mFRR, FFR). It ends in an empty heading where the reader expects to be told which markets the report uses. Sources typed by hand (Fosso, Gjelsvik). The inflow claim ("lowest during summer and winter") has no source.
- **Chapter 12, concluding remarks.** Well written, but it is organised by case and never names the two research questions or the contribution. The guidance asks for both, and for what was learned.
- **Chapter 10, discussion.** It describes its own results carefully but compares them with no other study. The gain from the pump (about 35 % of operating profit) is far above the 2 to 10 % in the literature review and is not explained.
- **Chapter 8, method.** It starts in the subproblem. The guidance asks for the reason for the method choice first, and an overview before the details. How a policy is evaluated is method but stands in chapter 9.
- **Chapter 5, market part and gap.** Still `\cite`, Chazarra without method, Zisos only in the table.
- **Front matter.** No summary and no preface.

## Does it hang together
- **Yes, from problem to conclusion.** Chapter 6 (pump, two questions), chapter 7 (model), chapter 9 (Cases A and B) and chapter 12 now speak of the same thing with the same words.
- **The research questions are stated once, in the introduction, and never again.** Chapters 9, 10 and 12 should name them.
- **The background and the model do not meet.** The background describes five reserve products; the model has one. One paragraph under the empty heading would close this.
- **Theory to model.** Complete recourse, water values as dual values and the terminal value function are all introduced before they are used. EVPI is introduced and then, correctly, not claimed in the results.
- **Literature to results.** The gap paragraph and the introduction promise an assessment of how the pump rating affects value; chapter 10 delivers it. The findings are not carried back to the studies of the review.
- **Overlap.** Water values and scheduling are explained in chapter 2 (scheduling hierarchy), chapter 4 and chapter 5 (valuation perspective).

## Should change, in order
1. Clean the bibliography (points 1 to 3 above).
2. Write the summary and the preface.
3. Name the research questions in chapters 9, 10 and 12, and state the contribution in chapter 12.
4. Put the week-104 storage beside every profit in chapter 10 and say that the ranking of the 50 MW steps depends on it. Give standard errors if the paired differences are saved.
5. Compare the size of the gain with Ak et al. and Alic et al. and explain the difference.
6. Give a source or a reason for the 80 MW reference power, the 20 MW reserve limit, the 205 MW turbine and the 163 MW pump, and discuss FCR-N from the pump and the unlimited lower reservoir where the results are interpreted.
7. Add software, solver, machine and run times to chapter 9.
8. Open chapter 8 with the reason for Markov-chain SDDP and an overview.
9. Shorten chapter 2 and fill or remove its last heading.
10. Settle the sentence on correlation in chapter 5 and the notation of the cuts in chapters 3 and 8.
11. Add to chapter 11 what the earlier bullets had and the new text lost: valuing the water left at week 104, retraining the policies that stopped at the iteration limit, and the step to an investment appraisal.
12. Check the page count in Overleaf against the limit of about 80 pages. The text alone is about 27,000 words, with 21 tables and about 20 figures.

## Arithmetic checked from the text (all correct)
Energy per million m3 (539.55 MWh), the penalty example (EUR 954,000 and 1,768 EUR/MWh), the discount rate (4.17 %), the degree of regulation (2.86 years), the inflow scale factor (7.4935) and the first-week example, the initial volume and the target (1,002.366 and 991.182), the running rule example (40 to 195 MW), the rows of the transition matrix, the Case B steps (sum 29.76; gains per MW), the matched-storage gap (12.87), the 2,184 pairs, the 208 extra solves, and the illustrative value of the extra water (155.1 GWh and EUR 9.08 million).
