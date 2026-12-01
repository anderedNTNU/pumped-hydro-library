# Quick read of chapters 1 to 5 before sending to the supervisor

Asked for by Anders on 2026-12-01: only obvious errors, things that are presented wrongly, and typos. Read from Overleaf at thesis commit 4d83584: `01_introduction`, `02_background_version_3`, `03_theory` (chapters 3 and 4), `04_literature_review_new` (chapter 5). The text a reader sees was extracted (comments and comment blocks removed) and read in full; figures were not rendered. Line numbers are those of the source files. Nothing was changed.

## Will be visible at once
1. **Chapter 1 is empty.** Four headings (Motivation, Aim and Research Questions, Approach and Contributions, Report Structure) and no text.
2. **Background, last heading has no text:** "Relevant Markets for Pumped Hydro Energy Storage" (line 774); everything under it is commented out.
3. **Background, five undefined citations:** `bazdar2022`, `li2019caes`, `moulicastillo2019`, `nojavan2019`, `schaeffer2023` are not in references.bib.
4. **Background, sources typed by hand:** "(Fosso et al., 1999)" (line 325; not in references.bib at all), "Gjelsvik et al. (2010)" (line 359; in the bib as `gjelsvik2010` but never cited with a command, so it will not be in the reference list), "(Helseth and Geber de Melo, 2020)" three times (lines 327, 355, 359; in the list only because the literature review cites it).
5. **Literature review, stray full stop** (lines 173-174): the sentence ends "investigated by Helseth et al. 2016 . The authors", with a space before the full stop, because the full stop stands on the next line after a comment.

## Content to look at
6. **Literature review, last sentence of "Uncertainty"** (line 68, added in Overleaf on 2026-12-01): "As we want to try to capture the correlational between inflow and prices in our model, we have chosen to model both as stochastic variables." Typo ("correlational"), first person, and the claim should be checked against the model: the Markov states combine assumed price and inflow factors with a fixed transition matrix (see REVIEW.md), which is not the same as capturing an estimated correlation.
7. **Background, inflow seasons** (line 305): "Inflow is typically at its highest during spring snowmelt and autumn rainfall, and lowest during summer and winter." No source; for Norwegian reservoirs the low-inflow season is the winter (unverified here).
8. **Background, storage capacity** (line 285): "Based on [EERA, EASE], it can range from 10 to 100 GWh." It is not clear what "it" is.
9. **Literature review, Abgottspon and Andersson (2013)** (line 171): "can significantly improve the total revenue"; the paper reports profit, about 20 % higher. Same kind of phrase as the supervisor's point 17. Also "significantly impact" for Alic et al. (line 127).
10. **Naming of the report:** "this thesis" (theory, three times), "this project" and "this specialization project" (background), "this study" (literature review).
11. **Literature review, modelling part** (line 150): "to investigate the long-term operation"; the model is called medium-term elsewhere (D-004).

## Typos and grammar
Background:
- line 6: "typical operating pattern also plays an important roll when understand this concept" (patterns also play an important role when understanding)
- line 20: "what literature classify", "tells us", "not always explicit addressed"
- line 22: "before discharged"
- line 29: "The article identify"
- line 34: "there are no universally definition", "8h - 10h"
- line 71: "when hydrogen don't need"; full stop both before and after the citation
- line 83: "Their potential scalability" (its)
- line 113: "PHS is characterized relatively high" (by is missing)
- line 285: "Reservoir size and elevation head are determined by geographical facilities and limits"
- line 290: "equipments"
- line 307: "Although, pumping"
- line 327: "figure \ref" (Figure)
- line 359: "a more detailed model of the operator's assets are used"
- line 386: "therfore"
- line 392: "On the other side"
- line 398: "mFRR) is the tertiary reserves"; full stop both before and after the citation
- line 679: "several intraday actions" (auctions)
- line 681: "a hourly"
- line 772: "A similar reasoning yields for down regulation", "80MW"
- American spellings: modeling (five places), characterized, decarbonized, optimization (two), maximize, emphasize, summarizes, Decentralized
- 17 citations stand after the full stop; ten plain `\cite`
- "Inspired from" in the caption of the scheduling figure (supervisor: "Adapted from")

Literature review:
- line 68: "correlational"
- line 162: "The authors finds"
- line 168: "states that future work should include including other potential revenue streams as"
- line 174: "a modelling horizon of 2 year", "The results shows"
- line 175: "also shows", "hydro power plants"
- singular verbs after "et al." in the group's sentences (develops, solves, evaluates, uses, combines, investigates)
- the market part uses `\cite`, so years print without parentheses
- line 137: "This also comes with a computational burden." now follows two findings and has nothing to point to

Theory (chapters 3 and 4): no typos or wrong statements found. The primal and dual problems, the EVPI signs, the Benders cut and the SDDP stage problem are consistent with each other after the removal of the multistage and SDP equations.

## 2026-12-01, later (Anders: "Yes fix it")
Corrected in Overleaf (thesis commit after 4d83584): every item under "Typos and grammar" for the background and the literature review, the stray full stop (item 5), British spelling in the background (15 words; "align=center" in the figure code is untouched), and the 17 citations that stood after the full stop. Not changed, because they are not typos: items 1 to 4 (empty chapter 1, the empty last heading, the five undefined sources, the sources typed by hand), items 6 to 11 (content), "Inspired from" in the figure caption, `\cite` in the market part, "8h - 10h", and "This also comes with a computational burden".

## 2026-12-02: the downloaded zip against the git-connected project
Anders supplied `ProjectReportPumpedHydro (1).zip` (downloaded 00:03) and asked whether everything up to and including the literature review is the same as in the git-connected Overleaf project (thesis commit 5d574bb). It is not: the zip is the group's separate Overleaf copy (Q-012), with its own references.bib.

| File | Zip compared with the git-connected project |
|---|---|
| `03_theory.tex` | The same (one extra blank line), including the removed equations and the moved legend. |
| `04_literature_review_new.tex` | Equal to our version before the typo commit 778c142: the 15 typo and grammar corrections and the stray full stop are missing. |
| `02_background_version_3.tex` | Equal to our version before the key and typo commits (28ba09d, 778c142), except that its figure caption says "Adapted from" where ours says "Inspired from". |
| `01_introduction.tex` | Same four empty headings; the labels and comments of our file are missing. |
| `main.tex` | Imports `06_mathematical_model_new` and `07_method_new`, files that exist only in the zip. |
| `references.bib` | A different file: 146 entries against 157, short keys (ak2019, alic2023, albertus2020, ...), 13 keys entered twice or three times (abgottspon2014, decaix2021, dowson2020, elgersma2026, entsoe2019psh, gjelsvik1999, helseth2013, helseth2016, lohndorf2023, ote2025mtu, pereira1991, philpott2012, shapiro2011). |

Consequence in the zip project: ten citations are undefined, because the chapter texts use the Zotero keys and the zip's bib does not have them: `benders1962` (theory) and `abgottspon2013stochastic`, `baslis2011midterm`, `chazarra2016stochastic`, `helseth2023hydropowera`, `naval2025optimization`, `sauhats2016optimal`, `wohlin2014guidelines`, `zhang2026unlocking`, `zisos2023mixing` (literature review). In the git-connected project all keys of chapters 1 to 5 resolve.

## 2026-12-02: PDF of chapters 1 to 5
The report cannot be compiled on Anders' machine (19 of the 35 packages are not installed in TinyTeX, among them tikz, caption and import, and there is no biber). A second main file, `main_chapters_1-5.tex`, was added to the git-connected Overleaf project: main.tex without chapters 6 to 10. No reference in chapters 1 to 5 points to a later chapter. The PDF is made in Overleaf by choosing this file as main document; main.tex must be set back afterwards.
