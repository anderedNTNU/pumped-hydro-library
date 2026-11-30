# Supervisor feedback on the draft of 27 November 2026 (theory to SDP, literature review)

Received by Anders on 2026-11-27 and pasted into the session. The draft is `ProjectReportPumpedHydro_TeoriTOM_SDP_3LR.pdf`; its source was merged into the Overleaf project the same day (thesis commit 544d461, see Q-012). Next meeting with the supervisor: Wednesday 2 December 2026. The points below are a summary in English; the wording is ours.

## Chapter 2, Theory

1. Generally good: the main concepts are covered without too much detail.
2. Section 2.2 cites the textbooks (Birge and Louveaux, Boyd and Vandenberghe) too often. State once at the start of 2.2 that the section is based on them and remove the in-text citations. Applies to 2.2 only.
3. The whole chapter must connect to the case study: every concept the case study needs is introduced here. If EVPI is computed, explain it precisely with mathematical expressions.
4. Too few mathematical expressions: only the LP form. The Bellman equation is only in Figure 2; the two-stage problem and the recourse function are only described in words. Introduce notation here that is reused in the SDDP part and the model chapter.
5. Remove theory that is not used. Keep only what (a) is relevant for the case study or the model, or (b) is needed to understand other theory that is used.
6. Wait-and-see: say that it connects to the deterministic problem introduced earlier.
7. "Stage" is used in both stochastic programming and dynamic programming. Explain in the DP part how a stage there differs.
8. Figure 2: must be explained in the text ("Figure 2 presents how a value function is determined by discretizing over system states ..."). Make it more general ("system state at the end of the stage" instead of "reservoir volume"). Beta is not explained in the text.
9. Duality: connect it explicitly to water values (the dual of the reservoir balance) and to Benders cuts.
10. Convexity, when the SDDP part is included: the literature review says several times that SDDP needs linear approximations, so the theory must explain why SDDP needs convex subproblems. This is also an argument for shortening the NLP/MIP part.

## Chapter 3, Literature review

11. Many good references, cited correctly, compared across studies.
12. Missing: a clearer story through the chapter. For each paragraph: which part of the story does it tell? Example: the opening sentence on long-term consequences and operational detail should lead to which model types achieve this, with the point that SDDP is a good framework for it.
13. Missing: the methods, especially early. Avoid "system models"; say which mathematical model each study uses. Example: "Helseth et al. (2013) show, with a case study of the Icelandic power system using an SDDP framework, that ...".
14. Table 1 is useful. Pumping (yes/no) and possibly reservoir sizes could be a column there instead of a separate section.
15. Section 3.4 has sentences explaining what stochastic optimisation is; covered in chapter 2, remove.
16. Replace "As this groups knowledge" with "To the best of our/the authors' knowledge".
17. Replace imprecise phrases such as "clearly impact" and "more realistic" with what the study shows, briefly and with numbers.

## Small things

18. URLs in the running text and a broken cross-reference ("section ??").
19. Table 1 has a placeholder ("Source 6"); Sauhats and Zisos are neither mentioned in the text nor in the reference list; "Helseth et al. (2018)" in the text appears as "Helseth, Mo et al. 2017" in the reference list.
20. Choose British or American spelling.
21. A loose unnumbered heading in chapter 2 ("Optimization Theory").
22. Typos: "lang term", "hydropwoer", "where needed", "sell reservoir capacity".

## What the library already answers (checked 2026-11-27)

- "Source 6" links to ScienceDirect PII S0196890425012749, an Energy Conversion and Management article; this is very probably `zhang2026unlocking` (same journal, volume 348, article 120750). Confirm by opening the link.
- The SIAM link (10.1137/23M1575093) is `fullnerRebennack2025`.
- The MDPI link (Energies 12(1), 189) is `hjelmeland2019energies`.
- "Helseth et al. (2018)" is `helseth2017` in `references.bib` (IET GTD 12(2), DOI 10.1049/iet-gtd.2017.0903): online 2017, printed in a 2018 issue. One year must be chosen and used in text and table.
- Sauhats and Zisos are in `references.bib` as `sauhats2016optimal` and `zisos2023mixing`; the table uses `\href` links instead of citations, which is why they are missing from the reference list.
- The IEEE link (document 9919382, feasibility cuts in SDDP) is not in `references.bib` or the library.

## Status (updated 2026-11-27)

- Points 2, 4 (for this section), 6, 9 and the convexity part of 10: addressed in the section "Deterministic and Stochastic Optimisation", in Overleaf since thesis commit 655e03d. Source of the text: `theory-det-stoch-proposal.tex` in this folder.
- Decided with Anders: no sentences about the group's own work and no references to chapter 6 in that section (five of six reference theses have none in their theory chapters); the link between EVPI and the perfect-foresight benchmark goes in chapter 6; the tangent inequality and "the maximum of linear functions is convex" go in the SDDP section.
- Not yet checked against a source in that section: the dual problem as written, the sentence on shadow prices, "this property makes it possible to approximate the recourse function by linear cuts", and the page range for Pereira and Pinto. The earlier review note that strong duality is stated loosely still applies.
- Still open in the theory chapter: point 21 (loose heading) and the roadmap paragraph, point 7 (stage in DP), point 8 (Figure 2 and beta), the Bellman equation in the text, and the SDP section.
- 2026-11-28 (Anders): the links from duality and convexity to the cuts were moved out of "Deterministic and Stochastic Optimisation" and into the Benders and SDDP sections, so the text builds duality, then Benders, then SDDP without cross-references (thesis commit after e380db3). The section now refers forward to nothing. The link from the multistage recursion to dynamic programming is left for the dynamic programming section. No colons, semicolons or dashes inside sentences in drafted text.
- 2026-11-29 (Anders): the recourse matrix is written W(xi); fixed recourse has its own paragraph in the two-stage section (what it is, and that it gives a closed and convex feasible set and a piecewise linear and convex recourse function; Birge and Louveaux pp. 10, 104, 107, 111). Nothing that does not belong to two-stage stochastic programming is introduced there: concavity under maximisation and the link from convexity to cuts are taken up in the Benders section, which now ties the two-stage problem to the cuts. Pereira and Pinto pp. 361-362 were read for the cut slopes from the dual of the second-stage problem.
- 2026-11-29 (Anders): the dynamic programming section is in Overleaf (points 4, 7 and 8): the recursion with the discount factor and a terminal value function (Labadie 2004 pp. 95, 99), a stage in DP against a stage in stochastic programming with the link back to the multistage recursion, Figure 2 explained in the text and made general (state z, stages). The figure could not be rendered locally (no TikZ). Open: bellman1957 has no page and is not in the library (the principle is in bellman1954theory p. 504, not in Zotero); the symbol f_t collides with the product index in chapter 6; still left in the theory chapter are the SDP section, the loose heading, the roadmap paragraph and the American spellings in the SDDP figures.
- 2026-11-29 (Anders): the SDP section is in Overleaf (thesis commit b9fb252): one new paragraph with the recursion under uncertainty and its Markov-chain form in the notation of chapter 6; castelletti2010 (read from the publisher's free page) and cervellera2006 (PDF from Anders) checked and given pinpoints. Left in the theory chapter from the supervisor's list: the loose heading "Optimization Theory", the roadmap paragraph, American spellings in the SDDP figures, the notation in the SDDP section (omega, alpha against m in chapter 6), and the review of what can be cut. Not read: bellman1957 and lundgren2010 (books).
- 2026-11-29 (Anders): the Benders section is in Overleaf: the optimality cut, the master problem with the variable alpha and the two bounds (Birge and Louveaux pp. 183-184; Pereira and Pinto pp. 362-364). Dual variables are called lambda there, v_i in the section on the dual problem, and pi is kept for transition probabilities.
- 2026-11-29 (Anders): text additions to the SDDP section and the Markov subsection are in Overleaf (thesis commit bfa62d8): the stage problem with alpha and cuts written as maximisation, how a cut is built, single-cut against multicut, the single-cut formulas with transition probabilities. In the Benders section the slope is now lambda and the dual variables mu. Not done: the figures (the first caption says Markov-chain SDDP but shows stagewise independence; the Markov figure shows multicut and uses omega; American spellings), the time-series subsection (to be shortened; one claim to check against lohndorf2019 and fullnerRebennack2025), the loose heading and the roadmap paragraph.
- 2026-11-29 (Anders): texts in the two SDDP figures fixed in Overleaf: the first figure's caption now says stagewise-independent SDDP, the Markov figure shows one cut per week and current state with m for the state, British spelling, cut sets indexed as in chapter 6. Only texts were changed; the figures were not rendered locally and must be looked at in Overleaf. Still open: weeks and volumes in the SDDP figures against stages and states in the text; t and K in the figures against s and T in chapter 6; the time-series subsection; the loose heading and the roadmap paragraph.
- 2026-11-29 (Anders): D-005 applied to the theory chapter in Overleaf: the stage index is s from the dynamic programming section to the end of the SDDP sections (text, equations, the three figures), and the last period of the week is T in the Markov figure. One sentence at the start of the recursion says that s is the stage index from there on and t the periods within a stage. The multistage recursion in the textbook part keeps t. The library copies of the five revised sections are synced with Overleaf.
- 2026-11-29 (Anders): s is now the stage index in the whole theory chapter, including the multistage recursion; the sentence that announced a change of index is removed.
- 2026-11-29 (Anders): the Markov-chain SDDP figure now shows only the backward pass (the forward pass and the cut panel repeated the first SDDP figure), at half the text width, and the text refers to it. The removed panels are in the thesis history before commit "Markov-chain SDDP figure reduced to the backward pass". Not rendered locally.
- 2026-11-30 (Anders): the theory chapter keeps two unnumbered parts, "Optimisation Theory" and "Pumped-Storage Operation and Valuation"; the second heading was changed from a numbered to an unnumbered one so that it no longer starts its own chapter. Anders chose to keep the part on pumped-storage operation in the theory file although the same text is in the background chapter. Two sentences on complete recourse were added after fixed recourse (Birge and Louveaux Sec. 3.1d, p. 113). Still open in the theory chapter: the roadmap paragraph, the time-series subsection and its unchecked claim.
- 2026-11-30 (Anders): the subsection on the time-series representation is shortened to one paragraph (the reason for choosing a Markov chain). The claim that an extended state cannot handle uncertain prices in the objective was checked: lohndorf2019 pp. 650, 653 and fullnerRebennack2025 p. 498 support it; the page references in the text were corrected. Stale review comments in the theory file were brought up to date. Still open in the theory chapter: the roadmap paragraph; bellman1957 and lundgren2010 without pages.
- 2026-11-30 (Anders): point 9 completed. The subsection "Water Value and Opportunity Cost" in the theory file now ties the shadow price of the reservoir balance to the dual problem (eq:lp_dual) and to the slopes of the cuts (helseth2016 p. 941). The copy of that subsection in the background chapter does not have these sentences.
