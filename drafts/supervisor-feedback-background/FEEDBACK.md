# Supervisor feedback on the background chapter

Pasted into the session by Anders on 2026-12-01. He thinks it was given before November, on an earlier version of the chapter than the library has; the head of the chapter file says "justering etter tilbakemelding 11.11". The date is therefore not confirmed. The section numbers are those of the version the supervisor read. The points below are the supervisor's, shortened; the numbering B1 to B7 is ours.

## The points

- **B1.** 2.1.2 can come earlier, before the definitions of discharge duration: start general with terminology and concepts, then discuss definitions.
- **B2.** The technology description has a decent length and content. 2.1.3 is good, but 2.1.4 is better integrated under each technology in 2.1.3 than as a separate subsection.
- **B3.** Be careful with attributing features to a single technology. Example: "operating decisions must balance immediate market opportunities against the expected future value", does that only apply to hydropower? Is the CAES description in italic in 2.1.4 unique to CAES? Put more general statements in 2.1.
- **B4.** 2.1.5 is not needed when there is 2.3.
- **B5.** The hydropower part is good, but explain all technical terms, for example "hydraulic head" and "ramping constraints", before they are used in 2.2.3.
- **B6.** The market part is generally good. In figure captions use "adapted from <source>".
- **B7.** The example in 2.3.3 needs adjustment: if the plant produces 80 MW according to day-ahead, how much can it sell in down regulation?

## Status against the new chapter (Sections/02_background_version_3.tex, thesis commit 7d8438c, checked 2026-12-01)

| Point | Status | What the text has |
|---|---|---|
| B1 | Met | "Important technical characteristics when discussing LDES" now comes before "Defining LDES". |
| B2 | Met | Operation and modelling are described under each technology (hydrogen, CAES, lithium-ion batteries, pumped hydro); the separate subsection is commented out. |
| B3 | Met | The sentence on balancing immediate opportunities against future value is commented out; the opening of "Technologies suitable for LDES" has the general statement. The italic CAES text is inside a comment block. |
| B4 | Met | The LDES section has three parts and no part on markets. |
| B5 | Partly | Ramping is explained in the sentence after it is first used. "Elevation head" is used in "Relevant Technical Characteristics for Pumped hydropower" without being defined; the part on how hydropower works speaks of differences in elevation but does not use or define the word head. |
| B6 | Not met | The caption of the scheduling hierarchy figure says "Inspired from (Helseth and Geber de Melo, 2020)", typed by hand, instead of "Adapted from" with a citation command. |
| B7 | Met | The example now says that a plant committed to 80 MW can regulate down by up to 80 MW by producing less, or up to the pumping capacity by consuming more. It ignores a minimum output, which the group's own model has; the text says that other technical restrictions are ignored. |

## Found in the same check, not from the supervisor's list for this chapter

- **15 citation keys are not in references.bib** and will print as undefined. Ten are short keys of sources that are in the bib under their Zotero keys: albertus2020 (albertus2020longduration), ashfaq2024 (ashfaq2024comparing), blanchard2026 (blanchard2026battery), chen_2026 (chen2026technologies), fokkema2022 (fokkema2022seasonal), jankowski2024 (jankowski2024status), kordonis2023 (kordonis2023optimal), ma2024 (ma2024large), ngoy2025 (ngoy2025lithiumion), shan2022 (shan2022evaluating). The version before this one used the Zotero keys (thesis commit 329e999). Five are new sources that are not in Zotero: bazdar2022, li2019caes, moulicastillo2019, nojavan2019, schaeffer2023.
- **The last heading, "Relevant Markets for Pumped Hydro Energy Storage", has no text**: everything under it is in a comment block.
- Spelling is mixed (modeling, characterized, optimization, decarbonized against modelling, characteristics); the supervisor's point 20 of 27 November.
- 17 citations stand after the full stop; ten plain `\cite` commands.
- Typos in the opening paragraph ("plays an important roll when understand this concept"); "tells us" in "Defining LDES".
- No URLs in the running text, no undefined cross-references; the label `sec:Scheduling_Hierarchy` that the literature review refers to is present.

Nothing was changed in the chapter.

## 2026-12-01, later (Anders: "Ja, rett nøklene")
The ten short keys are replaced by the Zotero keys in the chapter in Overleaf (22 places, also in commented text; only the keys inside the citation commands were changed). Still undefined, because the sources are not in Zotero: bazdar2022, li2019caes, moulicastillo2019, nojavan2019, schaeffer2023. The links the group left as comments next to them: Nojavan, IET GTD 10.1049/iet-gtd.2018.7022; Mouli-Castillo, Nature Energy s41560-018-0311-0; Bazdar, ScienceDirect S1364032122005901; Li, IET GTD 10.1049/iet-gtd.2018.7081. For schaeffer2023 there is no link in the file.

## 2026-12-01, late (Anders added the five sources)
The five missing entries (nojavan2019, moulicastillo2019, bazdar2022, li2019caes, schaeffer2023) were typed into references.bib in Overleaf (thesis commit d9047bc), not added to Zotero. All citation keys in chapters 1 to 5 now resolve. **Risk:** references.bib is exported from Zotero by Better BibTeX; the next export will write the file without these five entries, and if that file is committed they disappear from Overleaf. They should be added to Zotero with the same keys pinned. Still typed by hand in the background text: Fosso et al. (1999) (not in the bib), Gjelsvik et al. (2010) (bib key gjelsvik2010), Helseth and Geber de Melo (2020) (bib key helseth2020scheduling).

## 2026-12-02 (Anders: add the references Markus typed in to Zotero; use the existing keys for duplicates)
Markus pushed the rest of the report (case study, results and discussion, appendix, figures) with 24 hand-typed bib entries. 25 hand-typed entries in all (the five background sources and 20 of Markus's) were added to Zotero ("Mitt bibliotek") through the local connector with their keys pinned, built from the group's own bib fields (no web lookup). Three of Markus's entries duplicated sources that Zotero already had, and the citations were changed to the existing keys (thesis commit 8e06b97): helseth_melo_2020 to helseth2020scheduling, schaffer_2022 to schaffer2022stochastic, birge_louveaux_information_2011 to birgeLouveaux2011 with pp. 163-177. references.bib is again a pure Zotero export (thesis commit e6e5876): 176 entries, no duplicate keys (helseth2016 stood twice), every key cited in the imported chapters is present. Not checked: the content of Markus's entries against the sources. Web pages keep keys such as nve_duge, which do not follow the Better BibTeX pattern but are pinned.

## 2026-12-02, afternoon: the bibliography cleaned a second time
Markus's commit 1359ce2 pasted his block of 29 hand-typed entries on top of the Zotero export, which gave 21 duplicate keys and two sources under two keys each. Done (thesis commits 0c32c94 and 4a8632c): the further work chapter cites schaffer2022stochastic, kleiven2023 and schindler2024 (existing keys, same DOIs as the pasted entries); three new sources were added to Zotero with pinned keys (statnett_reserve_products, nordpool_product_specifications_2026, wang_pumped_storage_2021); references.bib is a pure Zotero export again, 180 entries, no duplicate keys, every cited key present.
**Mistake to clean up in Zotero by hand:** Schindler et al. (2024) was already in Zotero as `schindler2024`, and the item was added a second time as `schindler_2024` before the check had been read. The duplicate item `schindler_2024` should be deleted in Zotero. The older item lacks volume, issue and pages (Operations Research 72(1), 185-202); these should be filled in.
**For the group:** entries pasted into references.bib in Overleaf are overwritten by the next Zotero export. New sources must go into Zotero.
