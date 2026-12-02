# Glossary and notation

**The single source of truth for symbols and terms.** Check here before introducing a new symbol in the thesis or in code.
Conventions (IØT): indices and variables in lowercase, parameters in uppercase, sets in uppercase `\mathcal{}`.

## Terms (always use exactly this word)
| Term | Meaning | Don't use instead |
|---|---|---|
| long-duration energy storage (LDES) | storage that shifts energy over days to seasons; pumped storage with a seasonal reservoir is the case here | seasonal storage (ambiguous), bulk storage |
| charging capacity | the pumping power of the plant (MW), i.e. how fast the storage can be refilled | pump size, pump rating |
| adding a pump | retrofitting pumping to an existing conventional reservoir plant (RQ1) | pumped-storage conversion |
| medium-term scheduling | the level of our model: weekly stages over one year or more, water values out, hourly decisions inside the week (D-004; `helseth2016` p. 936, `gjelsvik2010` p. 35) | long-term scheduling (that is EMPS-type system models, 3–5 years), seasonal scheduling |
| long-term | only for the storage duration (LDES, the title) and for system models; never for our model's level (D-004) | — |
| water value | the expected marginal value of water stored at the end of a week, read as the slope of the binding cut for that week and Markov state (EUR/Mm³; per MWh by `eq:water_value_energy`); it depends on the end-of-week volume (`helseth2016` p. 941; `knowledge/topics/water-values-and-nested-benders.md`) | marginal cost of water; a single threshold price |
| Markov-chain SDDP | our solution method: SDDP with one set of cuts per week and Markov state, where the state holds both price and inflow (`philpott2012`, `lohndorf2019`) | hybrid SDP/SDDP (the ProdRisk method, with only the price in the chain; `knowledge/topics/markov-states-method.md` §6) |

**Terms settled on 2026-12-02 (Anders asked for consistent terms; applied to the whole report in thesis commits 0254f34 and f5c0c8b):**
- **state** (Markov state; high, medium and low state): the weekly price and inflow state. Not *scenario* for one week's high, medium or low state. *Scenario* stays in four places where it stands for the price and inflow inputs and assumptions that the states are built from, and these are not to be changed: "prescribed scenario assumptions" (case study), "trained on scenarios based on data from 2023--2025" (results), "inflow scenarios" (concluding remarks) and "trained on scenarios based on observed NO2 prices" (appendix). Anders decided this on 2026-12-02: they were changed to *state* at his request (thesis commit 99d6b9e), and when he saw the result he asked for *scenario* back ("her føler jeg at det burde være scenarioer"). This use is close to the "price scenarios" of [helseth2016], the series its Markov chain is built from. Usage in the sources, read on 2026-12-02 when Anders asked whether "high scenario" is right: [helseth2016] models the prices as a Markov chain with discrete states that it calls price nodes (Section III-B) and uses "scenario" for a whole series through the horizon, both the price series the chain is built from and the sequences sampled in the forward iteration; [mo2001] has price nodes; [gjelsvik2010] has a price state; [schaffer2022stochastic] has nodes per stage and price and inflow states; [kleiven2023] writes high-inflow state and low-price state; [lohndorf2013] has the state of a Markov process. None of them calls one week's price level a scenario.
- **pump rating**: the installed size of the pump in MW. This replaces *charging capacity* in the row above, which the report no longer uses. Not *pump capacity*, *pump power*, *pumping power* or *pumping capacity* for the installed size. Chapter 6 (problem description) introduces it as "the rated pumping power, referred to as the pump rating". *Pumping capacity* is still used in the background and the literature review for the ability to pump at all.
- **turbine rating**: the installed size of the turbine in MW (case study and results); *generating power* remains as the general characteristic in the problem description.
- **reference policy**: the policy trained for the reference plant (163 MW pump, with the terminal target). Not *reference model* or *reference stochastic policy*. It still lacks a defining sentence in the case study.
- **expected future profit**: the function Q of the model and method chapters. *Continuation value* and *continuation cuts* are declared once, in the method chapter, as other names for it and are used in the case study and the results.
- **operating profit**: day-ahead sales and reserve payments minus pumping purchases. Not *market profit*. *Net profit* is used in the results and the appendix for operating profit minus the terminal shortfall penalty over the full horizon.
- **AW, terminal target, shortfall penalty**: the terminal target is the storage level asked for in the last week, the shortfall penalty is its cost, and AW (artificial water) names the formulation with both.
- **medium-term model**: the multi-week model of the model chapter (was *long-term model* there), in line with D-004.
- **program** (not *programme*); **this project report** (not *this thesis*).
- Not unified: pumped-storage hydropower, pumped storage, pumped hydro and pumped hydropower all occur in the background and the literature review; storage, reservoir volume and filling are used side by side in the case study and the results.
- **Run-in labels end with a colon** (Anders, 2026-12-02): a bold label that opens a paragraph is written `\textbf{Reservoir balance:}` or `\paragraph{Convexity:}`, not with a full stop or without punctuation. Applied to 19 labels in the theory, model and method chapters (thesis commit 19633ff). The bold headings that stand on their own line in the background (Discharge duration, Hydrogen and the others) have no colon. In the model chapter the label "Constraints:" stands on its own line above the labelled constraints, written `\paragraph{Constraints:}\mbox{}\par\nopagebreak` (Anders, 2026-12-02).

## Symbols
| Symbol | Type | Meaning | Unit |
|---|---|---|---|

**Units (2026-12-01):** the generating unit and the pumping unit are told apart by the labels G and P on the symbol (p^G, p^P, P^{G,max}, gamma_G, gamma_P). There is no set of units and no unit index u. Reason: the pumped-storage papers in the library do it this way (`topics/model-precedents.md`), and the code writes the constraints out per unit.
