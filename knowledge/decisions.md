# Decisions

Append-only, newest at the bottom. If a decision is reversed, add a new entry that says "supersedes D-xxx".
Decisions from before the fresh start are in the old repo (`pumped-hydro-workspace/knowledge/decisions.md`); bring one over only if the group confirms it again.

Format:

```
## D-001 — YYYY-MM-DD — <short title>
**Decided:** ...
**Why:** ...
**Alternatives considered:** ...
**Source:** session log / supervisor meeting / paper
```

## D-001 — 2026-11-09 — Literature chapter v5 structure
**Decided:** The literature chapter draft v5 uses six parts: scope and search; valuation of pumped storage and its capacities; uncertainty and price dynamics; market participation; solution methods (plant detail woven in); research gap and positioning. Methods (SDP, SDDP, two-stage, rolling horizon) are first named in the methods part. The draft is kept as a separate file in `drafts/literature-review-v5/`, not in Overleaf.
**Why:** Four thematic parts as in Bore & Brensholm (their 4.2–4.6); v4 mixed what is asked (perspective, capacities) with how it is modelled, and had thin sections over the same studies.
**Alternatives considered:** keep v4's eight parts; a separate part on physical modelling (seven parts); replace or merge with the Overleaf v10 (ch. 4).
**Source:** session with Anders 2026-11-09 (handoff of v4).

## D-002 — 2026-11-10 — A new literature-review writing skill, built from the 14 reference theses
**Decided:** Build a new skill for writing the literature review (chapter 5), from scratch, from the 14 theses in `theses/`. It covers both *how* a review is written (chapter and subsection structure, paragraph blueprints, how studies and their limitations are reported, sentence and citation ranges) and *what* a review in our field covers (topics, from the closest theses). Rules rest on the consensus of all reviews; where the corpus splits, the closest four decide (Bore 2026, Bore & Brensholm 2025, EMPIRE 2024, Norland 2025); where they split, the two Bore theses decide. Every rule states which of the three it rests on. Literature review only to start; other chapter types later if it works. Scripts measure what can be counted; paragraphs are coded with a short codebook tested by a second independent pass first. Validation: two held-out reviews, the profiler must prefer Bore 2026 over our v7, then one subsection of chapter 5 rewritten and judged by Anders. Skill at `.claude/skills/literature-review/`; evidence under `theses/lit-review-skill/`.
**Why:** The v4–v7 drafts and today's rewrites of 5.2 were judged "way off" against Bore & Brensholm; the group wants text that matches the A-level theses in structure and density, with the rules visible and measurable.
**Alternatives considered:** reuse the thesis-writing skill built in the old workspace on 2026-11-08/09 (rejected by Anders: start fresh, do not consider it); all chapter types at once (rejected: too big to judge).
**Source:** session with Anders 2026-11-10.

## D-003 — 2026-11-11 — Research questions narrowed to the pump
**Decided:** The research questions are (1) how a conventional reservoir hydropower plant can gain from adding a pump; (2) how the charging capacity (pumping power) affects the value of a long-duration energy storage such as pumped storage; (3) how these values change with the volatility and persistence of electricity prices. Working wording in `knowledge/chapter5-brief.md`; chapter 1 fixes the final text.
**Why:** Anders' decision of 2026-11-11. The earlier wording varied pumping power, generating power and reservoir capacity jointly; the group narrows it to the pump, which is the decision a reservoir owner actually faces, and frames the plant as long-duration storage.
**Alternatives considered:** keep the three-capacity question (rejected: too wide for the project report); drop the price-behaviour question (rejected: it is the group's distinct contribution).
**Source:** session with Anders 2026-11-11.

## D-004 — 2026-11-11 — The model is called a medium-term scheduling model
**Decided:** The thesis calls our model a medium-term hydropower scheduling model (weekly stages, one year or more, water values or cuts as output, hourly decisions inside the week). "Long-term" is used only for the storage (long-duration energy storage, the title's "Long-Term Storage") and for system models such as EMPS. Cite `helseth2016` (p. 936) or `gjelsvik2010` (p. 35) for the level.
**Why:** Anders' decision of 2026-11-11 after the horizon check in `knowledge/topics/scheduling-hierarchy-horizons.md`: the Norwegian producer papers we build on (Helseth, Hjelmeland, Kleiven, Mo, Gjelsvik, Schüller, Hagenvik, Gudbjerg, Alic, Schäffer) all call this level medium-term and reserve long-term for 3–5-year system models and price forecasting; "long-term model" in ch. 4 and ch. 6 mixed the storage duration with the scheduling level.
**Alternatives considered:** keep "long-term model" as in the TET4565 lecture's slide 6 (long-term from 1 year) (rejected: the papers disagree with those numbers, and the title already uses long-term for the storage); "seasonal scheduling" (rejected: only Braaten 2016 and the compendium use it).
**Consequences:** the brief's first sentence and the glossary are updated; ch. 4 v10 (heading "Long-Term Pumped-Hydropower Scheduling Under Uncertainty" and six "long-term studies/models"), ch. 6 (section "From Weekly Operation to Long-Term Planning" and eight "long-term model") and ch. 8 ("long-term model of") in Overleaf still use the old word and need a pass when those chapters are next edited.
**Source:** session with Anders 2026-11-11.

## D-005 — 2026-11-29 — Indices: s for the stage, t = 1,...,T for the periods within the week
**Decided:** The stage (week) has the index s, and the periods within the week have the index t = 1,...,T. K is not used for the last period of the week, and t and T are not used for the stage. This holds for the model chapter and, so that the notation carries from theory to model, for the theory chapter from dynamic programming onwards.
**Why:** The supervisor's instruction in the meeting of 2026-10-29, in the group's notes: "T istedenfor K, and S/P for stage istedenfor T". The note allows S or P for the stage; chapter 6 uses s (weeks s = 1,...,N) and t = 1,...,T, so s is kept. Confirmed by Anders on 2026-11-29, when he supplied the notes.
**Alternatives considered:** p for the stage (allowed by the note, not used anywhere in the report); keeping t for the stage in the theory because the textbooks use it (rejected: the supervisor asked on 2026-11-27 for notation in the theory that can be used in the model chapter).
**Consequences:** chapter 6 already follows this. The theory chapter does not yet: the sections on dynamic programming, stochastic dynamic programming and SDDP and the two SDDP figures use t for the stage, and the Markov figure uses K for the last period of the week. Whether the textbook part (multistage recursion) also changes from t to s is for the group to decide.
**Source:** supervisor meeting 2026-10-29, the group's notes (`knowledge/topics/supervisor-meetings.md`).
**Update 2026-11-29:** applied to the whole theory chapter in Overleaf, including the multistage recursion in the textbook part (Anders: better to have s everywhere). The theory chapter no longer uses t as an index. T remains with two meanings in the theory: the matrix T in the two-stage and multistage problems, and the last period of the week in the Markov figure.

## D-006 — 2026-11-30 — The model chapter holds a general model without numbers
**Decided:** Chapter 6 presents one general model in symbols only. The model with the soft end-of-horizon storage target and shortfall penalty (the code's `MarkovSDDP_with_AW`) is the model; the version without the target is a special case that is named only in the case study (Case A2). All parameter values, the single product FCR-N, the input data, the cases, the evaluation design and the validation belong in the case study, and the solution method in the method chapter.
**Why:** Anders on 2026-11-30: the model chapter should be a general model that others can adapt, and the model to describe is the one with artificial water. The IØT rules say "No data (numbers) in the model or problem description" and "The only numbers allowed in the formulation are logical ones (0 and 1)" (`guidelines/WRITING_RULES.md`).
**Alternatives considered:** keeping the numbers as illustrations in the model chapter (rejected: against the rules); keeping kappa = 2.725 H in the model chapter as a physical constant (moved for now; the group may put it back).
**Consequences:** done in Overleaf on 2026-11-30 (thesis commit 1088c85). The parts appended to chapters 7 and 8 are marked "MOVED FROM CHAPTER 6" and overlap with the planned subsections there; the group merges them. Open points are listed in `drafts/model-chapter-2026-11-30/CHANGES.md`.
**Source:** session with Anders 2026-11-30; check of the chapter against the final code in `knowledge/topics/implementation-vs-chapter6.md`, section 6.

## D-007 — 2026-12-02 — Research question 3 is dropped, and no further model runs are made
**Decided:** The project report has two research questions: what a conventional reservoir hydropower plant gains from adding a pump, and how the pumping capacity affects the value of the plant. The third question, on how these values change with the volatility and persistence of electricity prices, is removed. The results stand as they are in Overleaf on 2026-12-02 (Cases A, A2 and B for the Duge plant); no new training or evaluation runs are made for the project report.
**Why:** Anders on 2026-12-02, after the review of chapters 7 to 11 (`drafts/review-2026-12-02/REVIEW-CH7-11.md`) pointed out that the third question has no runs. The question has had no results since it was set (Q-014).
**Alternatives considered:** one extra case with larger price multipliers and a heavier diagonal in the transition matrix (rejected: no more runs); evaluating every pump rating on the 2016-2020 test sequence, and valuing the water left at week 104 by new calculations (rejected for the same reason; both become limitations and further work).
**Consequences:** reverses the third question of D-003; the first two stand. Chapter 5 still promises the effect of volatility and persistence in three places in its running text (lines 13, 28 and 34 of `05_Problem_Description.tex`), together with generating power, reservoir capacity and several markets, and must be narrowed. Planning bullets on volatility and persistence in the introduction, the background and the method chapter are inside comment blocks and do not print. `knowledge/chapter5-brief.md` and `knowledge/STATUS.md` are updated.
**Source:** session with Anders 2026-12-02.

## D-008 — 2026-12-02 — Further Work comes after Concluding Remarks, and the report ends by widening out
**Decided:** The report is built as an hourglass. It opens with long-duration energy storage, narrows to the case study of one pumped-storage plant and widens again at the end. The last chapters come in the order Results and Discussion, Concluding Remarks, Further Work. Further Work ends with the subsection "Use Beyond the Case Study", which says what the results show for the modelling of pumped storage and that the approach is relevant for any long-duration energy storage in which seasonal variations affect the marginal value of the stored energy.
**Why:** Anders on 2026-12-02: "Oppgaven skal være som et timeglass. Vi starter med å snakke om LDES, gjør en case study på pumped hydro og går ut igjen på slutten". The IØT guidance has the same order, concluding remarks before future research (`guidelines/WRITING_RULES.md`).
**Alternatives considered:** keeping Further Work before Concluding Remarks, as the chapters were uploaded (rejected: the report would then end on the case results).
**Consequences:** done in Overleaf on 2026-12-02 (thesis commits 731b6e4 for the subsection and 6b57211 for the order and the outline in the introduction). In the PDF, Concluding Remarks is now chapter 11 and Further Work chapter 12. The file names `10_further_work.tex` and `11_concluding_remarks.tex` no longer match the order and are left as they are. The subsection is Claude's wording and must be reworked by the group. Compressed-air storage and batteries are not named in it, because the group's sources for them are not filed in the library and could not be read.
**Source:** session with Anders 2026-12-02; `drafts/review-2026-12-02/further-work-wider-use-proposal.tex`.
**Update 2026-12-03:** Markus's Overleaf update of 09:16 (thesis commit f6dcece) put Further Work before Concluding Remarks again in `main.tex`. Reported to Anders the same day and not undone by Claude. The outline sentence in the introduction still has the order of this decision, so the two must be brought into line once the group has agreed.

## D-009 — 2026-12-03 — Unit reserve limits per unit and product; pump and turbine assumed approved as one reserve-providing unit
**Decided:** The model chapter gives the reserve limit of each unit per product (R^{G,max}_f and R^{P,max}_f) instead of one limit per unit summed over the products. The plant's limit per product (R^max_f) and the symmetry constraint on the plant's commitment stay. The running factors keep their definition, with R^{G,max} and R^{P,max} there defined as the sums of the unit's limits over the products. A new row in the assumptions table says that the system operator approves the pump and the turbine as one reserve-providing unit, so that a symmetric commitment may be covered with different contributions from the two units in the two directions.
**Why:** Anders on 2026-12-03 ("bruk alternativ 3, og legg inn en assumption"), after his questions on why one limit per unit summed over products makes sense (a unit's ability depends on the response time of the product) and on whether a symmetric bid may be split between generator and pump. With one product, as in the case study, the model is identical to the one that was run, so no results change.
**Alternatives considered:** only the plant limit per product (alternative 1; the simplest, same results, but the model can then not say that the pump regulates less than the turbine); limits per unit and product without a plant limit (alternative 2, Helseth's structure with a product index; changes the results, since the plant could then sell 40 MW of FCR-N, and needs new runs); requiring each unit to supply a symmetric commitment on its own (not chosen; it changes the results only if the policies use the split, which is not checked, Q-015).
**Consequences:** done in Overleaf on 2026-12-03 (thesis commit 54be7e7). The code still has the unit limits summed over the products; with FCR-N as the only product this is the same. The assumption rests on `ph24_nordic_tsos_fcr_requirements_2025` Sec. 3.11 and `statnett2026c` Art. 7 no. 2 e; the second speaks against it for production and consumption, so the row says the approval cannot be taken for granted. The row is Claude's wording and must be reworked by the group. The reasoning is in `knowledge/topics/model-precedents.md`.
**Source:** session with Anders 2026-12-02 and 2026-12-03.

## D-010 — 2026-12-03 — Further Work stays before Concluding Remarks (reverses the order in D-008)
**Decided:** The last chapters come in the order Results and Discussion, Further Work, Concluding Remarks, as Markus set it in Overleaf on 2026-12-03 (thesis commit f6dcece). The subsection "Use Beyond the Case Study" of D-008 stays as the last part of Further Work.
**Why:** Anders on 2026-12-03, when told that Markus had moved the chapters back: "La det stå".
**Alternatives considered:** moving Further Work after Concluding Remarks again, as in D-008 and in the IØT guidance (not chosen).
**Consequences:** the outline sentence in the introduction is put back to this order (thesis commit d8cc8c4). The report now ends on the concluding remarks, so the widening of the hourglass comes in the second-to-last chapter.
**Source:** session with Anders 2026-12-03.
