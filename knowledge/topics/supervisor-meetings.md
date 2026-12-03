# Supervisor meetings: the group's own notes

Notes the group took in meetings with the supervisor, supplied by Anders on 2026-11-29 (the first as a screenshot, the second as text). They are the group's notes, not the supervisor's words, and are kept in Norwegian as written. An English reading follows each. Written feedback from the supervisor on drafts is in `drafts/supervisor-feedback-2026-11-16/` and `drafts/supervisor-feedback-2026-11-27/`.

## Meeting 2026-10-29 (on an early version of the model chapter)

### Notes as written
- separere weekly og totalt problem
  - kanskje forklare subproblemene først også mer overordnet til slutt.
  - Starte med weekly også gå ut og opp
- T istedenfor K, and S/P for stage istedenfor T
- Parameterne er good
- g og density er unødvendig
- pi(omega)
- V_t er en parameter når vi snakker om weekly problem
- spillage **in the upper reservoir** in the period, når vi snakker om decision variables
- bruke c = 3600/(rho*g*H)
  - kan evt ha H per uke.
- use something else than 3600
- maks cap på spillage
- fjerne delta her >> (next to the constraints "Pump-turbine operating limits and reserve capability", (5a)-(5f), which had on/off variables delta for generating and pumping)
- starte med en base også forsikre seg om at modellen fungerer, også når man vet at det man har riktig kan man adde på
- Trenger en link mellom hva man (the note ends here)
- reserve energy deliverability
  - dette er ikke feil, men mest sannsynlig redundant og ikke binding

### Reading
- **Structure of the model chapter:** present the weekly problem first, then the whole problem.
- **Indices:** T instead of K for the periods within the week, and S or P for the stage instead of T. Recorded as D-005.
- **Weekly problem:** the incoming volume is a parameter of the weekly problem. Spill is described as spill from the upper reservoir in the period.
- **Energy conversion:** gravity and density need not be separate parameters; use one conversion constant, possibly with the head per week; avoid the bare number 3600.
- **Other points:** a maximum on spill; remove the on/off variables from the unit limits; start from a base model that is known to work and add to it; the constraint on deliverability of reserve energy is not wrong but probably redundant and not binding.
- Chapter 6 as it stands in Overleaf follows the index instruction (weeks s = 1,...,N, periods t = 1,...,T), has no on/off variables and uses one energy equivalent. The spill cap and the status of the water-margin constraint have not been checked against this note.

## Meeting 2026-11-18

### Notes as written
- vi burde også se på mer strategisk, tolkning av vannverdi,
  - litt mer på modell, hvordan påvirkes det operasjonelle av metoden og av vannet, av usikkerheten kanskje
- Vi har nok resultater, så nå handler det om å skrive
- Viktig å bruke akkuratt samme scenarioene og realiseringser i de ulike casene
- ift. antall iterasjoner
  - det vi har gjort er helt greit, men bare husk å forklare det godt, gjerne som en storytelling. Hvordan skal vi velge antall iterasjoner? I disse artiklene har de gjort det og det. Dette er et fagfelt i seg selv. Vi har testet dette og fikk dette resultatet, derfor har vi valgt å fortsette med 20 fordi 80 ikke er nødvendig
- Må ha et fast seed i treningen og test, slik at sammenligningsgrunnlaget er likt og at samplingen er lik.
  - Definer en funksjon som har et fast seed for treningsdata slik at dersom vi trekker X antall scenarioer, så blir de like for de samme X hver gang.
  - Lag en ny med et nytt fast seed for test data.
- Trene. Også bruke samme data som i treningen og kjøre 1000 ganger
- Også ikke trening-data
  - out of sample
  - dette er en viktig konklusjon, at den ekstra dataen ikke fungere
  - men når vi bruker mer "vanlig" data, funger det ikke så godt.
  - Dette er et bra resultat, skriv om det.
- Så i casen burde man bruke treningsdataen
- Både med og uten antagelser om hvordan vi har representert data osv.
- Må få med både gode og dårlige caser
  - At man trener på eget kraftverk og egne antakelser, betyr ikke at den nødvendigvis vil fungere på alle fremtidige scenarioer.
  - VIKTIG: Umulig å lage en modell som kan fange opp alle mulige fremtider
- Koble på teori om dette, med feasibility osv. Complete recourse (alle verdier tidligere sted gir frasible verdier for senere steg). Vi har complete recourse fordi spillage tillater at for inflow ikke kan gi infeasible løsninger, og artificial water gjør at det ikke kan bli infeasible sluttilstand.
- Må skrive om alt sånn: Dersom det er en parameter eller et valg som påvirker modellen på en spesiellt måte (eks. at det gir compleate recourse eller ikke). Vanlig efficiency er…. Vanlig pumpestørrelser er… Dersom man bruker disse valgene får man ikke complete recourse
- På test casene, så trenger vi bare å bruke 2 år. Kan da kommentere på at artificial water da ikke blir et like stort problem, som hvis vi hadde.
- Skrive case study

### Reading
- **Results:** there are enough results; the work now is writing. Look more at the strategic side and the interpretation of water values.
- **Comparability:** exactly the same scenarios and realisations in all cases. Fixed seeds, one for training and another for test data.
- **Iterations:** what was done is fine, but explain the choice as a story: what the literature does, what was tested, why 20 iterations and not 80. Material: `sddp-stopping-and-end-of-horizon.md`.
- **Evaluation:** evaluate on the training data (1000 runs) and on data outside it. That the policy works less well out of sample is a result to report, with good and bad cases.
- **Theory to add:** complete recourse (every earlier decision leaves the later stages feasible). The group's argument: spill keeps the water balance feasible for any inflow, and artificial water keeps the end condition feasible. Parameter choices that decide whether the model has complete recourse should be stated as such.
- **Horizon in the test cases:** two years is enough, and the role of artificial water can then be commented on.

### Open after this note
- Complete recourse is not in the theory chapter. Birge and Louveaux (2011) define relatively complete recourse and complete recourse in Section 3.1 (around pp. 112-113; page to confirm); `helseth2016` p. 938 says the artificial water variable is needed for complete recourse.
- The theory chapter uses t for the stage in its text and figures; D-005 says s. See Q-011.

## Supervisor on the running factor (reported by Anders on 2026-12-03)

### As Anders reported it
- When the model assumes that the pump and the generator can operate anywhere between zero and maximum, it is a bad idea to put a restriction on the reserve market that really comes from a relaxation on the day-ahead side. The supervisor thinks the report should not have it.

### Reading
- This is about the running factor, gamma = max(P^min/R^max, 1) from helseth2016 eq. (13), which the model applies to each unit and direction. The model has no minimum power for scheduled operation; P^min only sets the slope of the reserve rule (the chapter calls it reference running power, 80 MW in the case, with no source).
- Without the factor (gamma = 1) the constraints read reserve <= scheduled power, the plain spinning requirement of helseth2015cooptimizing eq. (4) and helseth2018optimal eq. (10d). Whether the supervisor means this, or no running requirement at all, is not known (Q-016).
- All results in the report were computed with gamma = 4 (P_G_min_MW and P_P_min_MW 80, R 20 in duge.yaml). Setting the two minimum powers to 0 gives gamma = 1 without a code change, but every policy must then be retrained and every table and figure of the results redone. This conflicts with D-007 (no further runs).
- Claude had advised on 2026-12-03, before this was reported, to keep the factor as the stricter linear variant. The consistency argument of the supervisor was not weighed in that advice.
