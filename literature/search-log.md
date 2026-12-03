# Literature search log

The literature review must describe how papers were found (search strategy, databases, keywords, selection criteria and snowballing).
Log every search here, so section 5.1 can be written from facts rather than memory.

## Selection criteria
_Agree on these, e.g.: does the title and abstract fit our scope? Is it peer-reviewed in a recognised journal (Norwegian register level 1–2, ABS)? Is it relevant to at least one review section?_

## Searches

| Date | Who | Database | Search string | Hits | Kept (bibkeys) |
|---|---|---|---|---|---|
| 2026-11-15 | Anders (Claude) | arXiv API | "stochastic dual dynamic programming" AND (hydro OR hydropower OR hydrothermal OR reservoir); SDDP AND (hydropower OR hydrothermal OR pumped OR hydroelectric) | 16 | hole2025capacity, bueno2023impact, vanackooij2020conditional |
| 2026-11-15 | Anders (Claude) | OpenAlex (full-text search, open access, from 2017) | "stochastic dual dynamic programming" hydropower; "stochastic dual dynamic programming" "pumped"; "SDDP" hydropower reserve price; and four variants with reserve, integer programming, Markov chain, environmental constraints | 402; 252; about 200 each (first 40–50 screened by title) | helseth2026considering, li2022solving, hjelmeland2018impact, garcia2025longterm, helseth2018optimal, helseth2020nonconvex |
| 2026-11-15 | Anders (Claude) | OpenAlex (title and abstract, from 2017) | "dual dynamic programming" AND (pumped OR pumping OR pump); (SDDP OR SDDiP) AND (pumped OR pumping); "dual dynamic" AND hydropower AND (reserve OR ancillary OR balancing); "dual dynamic" AND (hydropower OR hydro) AND (price-taker OR "price uncertainty" OR "electricity price") | 7; 2; 13; 9 | none new (no owner's pumped-storage study among the hits) |
| 2026-11-15 | Anders (Claude) | Web search | SDDP pumped storage reserve markets; Downward Dowson Baucke objective uncertainty; Philpott Downward JADE pumped storage | – | downward2020stochastic, philpott2023using |

## Snowballing
| Date | Who | From paper | Direction (backward/forward) | Kept (bibkeys) |
|---|---|---|---|---|
| 2026-11-15 | Anders (Claude) | hole2025capacity | backward | philpott2023using |

## Selection applied on 2026-11-15
Asked for by Anders: SDDP (or its integer variant), hydropower or pumped hydro, published after 2016, relevant to an owner's scheduling model. Only open-access copies from the publisher or an institutional repository were downloaded (Springer, Frontiers, IOP via the Norwegian research archive NVA, arXiv, Optimization Online, EPOC). Papers whose open copy could not be fetched are listed in `WANTED.md`.

## The group's main search (recorded 2026-12-01, from Anders)
Most of the papers in the literature review were found by the group with Google Scholar and the NTNU University Library. The search strings, dates and hit counts were not logged. Not yet confirmed by the group: which search words were used, the inclusion criteria, and whether reference lists were followed systematically (backward snowballing).
Anders, 2026-12-01: the description in section 5.1 of the report (search words such as pumped storage, hydropower scheduling, stochastic dual dynamic programming and reserve markets; a study is included if it presents an optimisation model of hydropower or pumped storage and is relevant to one of the four dimensions of the review; reference lists used to find further studies) was accepted by him as what the group did. Markus and Karoline have not been asked.

## Search on 2026-12-03: pumped storage with separate pump and turbine in reserve markets
Asked for by Anders: studies that model a pumped-storage plant with a separate pump and turbine in reserve markets, any horizon, and whether a symmetric bid may take upward reserve from one machine and downward reserve from the other.

| Date | Who | Database | Search string | Hits | Kept (bibkeys) |
|---|---|---|---|---|---|
| 2026-12-03 | Claude (Anders) | OpenAlex, title and abstract | hydraulic short circuit pumped storage | 85 (first 25 read by title) | none filed; see WANTED.md |
| 2026-12-03 | Claude (Anders) | OpenAlex, title and abstract | ternary pumped storage reserve | 7 | none filed |
| 2026-12-03 | Claude (Anders) | OpenAlex, title and abstract | pumped storage simultaneous pumping generating reserve | 13 | none filed |
| 2026-12-03 | Claude (Anders) | OpenAlex, title and abstract | pumped storage frequency containment reserve bidding | 2 | none filed |
| 2026-12-03 | Claude (Anders) | OpenAlex, title and abstract | pumped storage hydraulic short circuit market participation ancillary services | 2 | none filed |
| 2026-12-03 | Claude (Anders) | OpenAlex, title and abstract | three more strings on symmetric primary reserve, secondary reserve in pumping mode, and balancing capacity bids with pump and turbine units | 0 to 1 each | none |

Selection: a study was looked at if it optimises or simulates the market participation of a pumped-storage plant in which pumping and generating can happen at the same time (ternary sets, hydraulic short-circuit) or in which pumping units provide reserve. Control and fluid-dynamics studies were left out. Read in the text on the reserve formulation: Gerini et al. (2024), Jukic et al. (2024), Bahner et al. (2019), from open copies fetched in the session and not filed; `chazarra2017` and `chazarra2018` were already in the library. Abstract only: Kwon et al. (2021), Tadayon et al. (2024), Garcia Gonzalez et al. (2026), Mollaahmadi and Rahbarimagham (2026). The finding is in `knowledge/topics/model-precedents.md`.
