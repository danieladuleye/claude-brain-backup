# Roblox Game Design Master Library — Workflow Index

Added to the vault on 2026-10-16. This is the retrieval guide for the imported research bundle, not a claim that every suggestion in it is proven.

## Imported source set

The ZIPs were compared by relative file path and SHA-256. The v3 edition contains every file in the Expanded and original editions, plus additional research, worksheets, data, and the simulator; three shared overview/compendium files differ between editions. I imported v3 as the canonical set and left the original ZIPs in Downloads untouched.

The 77-file library is in `Research Libraries/Roblox_Game_Design_Master_Library_v3_2026-10-15/`. Start with [[Research Libraries/Roblox_Game_Design_Master_Library_v3_2026-10-15/RESEARCH_EXPANSION_V3_COMPENDIUM|the v3 expansion compendium]] and the evidence-coverage chapter, then open only the chapter that matches the task. The source set includes its own CSV source register, example outputs, worksheets, and a Python economy simulator. The simulator has been inspected but **not run**.

## The good stuff to reuse

- **Design for a real player action.** Work from audience and promise to first action, repeatable core loop, meaningful progression, and a reason to return. Prototype the action cheaply before building a large feature stack.
- **Use pacing math, not impressive-looking prices.** For currencies, draw sources, wallets, transfers, and sinks. Estimate active time-to-afford and inspect P10/P50/P90 player paths instead of balancing only for the average or the grinder.
- **Stress-test systems against different players.** Model casual, typical, highly active, low-skill/low-performance, and unlucky cases. Then observe actual people; a simulation cannot tell us whether a mechanic is fun or whether a player quits.
- **Make randomness legible and survivable.** Translate probabilities into expected and worst-case time-to-reward, examine droughts and duplicate supply, and provide deterministic routes where fairness or trust calls for them. Recheck current Roblox policy before shipping paid random items.
- **Instrument questions, not clicks.** Define the exact cohort, funnel step, and metric before a change. Separate DAU from CCU, engagement from retention, and correlation from causality. Use experiments when the population and volume support them; use observed playtests when they do not.
- **Treat game feel as readable cause and effect.** Inputs, feedback, consequences, and reward should agree. Spectacle without understandable control or useful choice is not polish.
- **Don't copy a success story as a formula.** Public game observations, creator revenue claims, influencer advice, and genre snapshots can suggest hypotheses, but do not reveal another game's internal retention, acquisition spend, or causal mechanism.

## Evidence limits to carry forward

The bundle is unusually clear about its limits, and we should keep that honesty:

- Its author describes a mix of official platform documentation, creator-caption research, academic/design references, and hypotheses. The coverage note says supplementary videos were curated rather than fully analyzed, and creator revenue claims were not independently audited.
- The October 2026 trend chapter uses chart snapshots and official announcements as dated observations. Rankings move and are personalized; for a live idea decision we still check today's charts directly.
- The included simulator uses fabricated player profiles and assumptions (including rational automatic upgrading and assumed play frequency). It is a math/debugging tool only—not observed Roblox telemetry, a retention predictor, or a revenue forecast.
- Platform rules, analytics definitions, ad systems, charts, and tool versions drift. Current Creator Hub docs and evidence from our own build take precedence over stale examples.

## Where this fits our workflow

For a concept or teardown, read the library's `01_Foundations` chapters and its market/case-study chapters alongside [[Roblox Experience Teardown and Iteration Method]], [[Roblox Creator Talk Notes - Idea Validation and Business Growth]], and `success-formula`. For economy, progression, paid randomness, or monetization, use the matching `10_Metrics_Economy_Retention` chapter with current Creator Hub policy and server-authoritative implementation guidance. For a launch/update decision, use its analytics, experiments, growth, and LiveOps material as a hypothesis checklist, then define an observable metric and a rollback/guardrail.

When a future Roblox task produces a durable finding, add it to the relevant vault note with its evidence level and date. Do not copy the entire compendium into a new note or promote a hypothesis to a rule just because it appears in the library.

## Main entry points inside the import

- `01_Foundations/01_CORE_LOOP_DESIGN.md` — player promise, verbs, repeatability, and core loop.
- `02_Research/00_EVIDENCE_COVERAGE_AND_RESEARCH_METHOD.md` — source coverage and how to qualify claims.
- `03_Systems/01_FTUE_GAME_FEEL_LEVELS.md` — onboarding, readability, and feel.
- `03_Systems/02_PROGRESSION_ECONOMY_RNG.md` — economy, progression, and random reward systems.
- `04_Growth/02_ANALYTICS_AND_EXPERIMENTS.md` — measurement and controlled iteration.
- `04_Growth/03_MARKETING_AND_DISCOVERY.md` — acquisition, creative, and platform discovery.
- `07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md` — benchmark and attribution traps.
- `10_Metrics_Economy_Retention/02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md` — sources, sinks, balances, and pacing.
- `10_Metrics_Economy_Retention/04_RANDOMNESS_RARITIES_FAIRNESS.md` — odds, droughts, pity, and supply.
- `10_Metrics_Economy_Retention/05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md` — experiment design and uncertainty.
- `10_Metrics_Economy_Retention/09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md` — explicitly dated trend snapshot and repeatable research method.
- `11_Lab_Tools/README.md` and `economy_simulator.py` — simulator instructions and limitations.

## October 29, 2026 research edition

Current retrieval focus: [[2026-10-29 - Evergreen Roblox Games - Replay Value and Solo Production]]. It compares lasting mastery, recombination, ownership and social patterns against the complete production and maintenance burden for one developer. Older placement dates and today's counts are kept separate from corroborated historical activity and private retention. The earlier three-idea shortlist remains withdrawn. The integrated follow-up adds fresh general charts and direct safe/banking neighbours. [[2026-10-29 - Bank or Fall - Prototype Hypothesis]] is a concrete experiment draft, with unresolved differentiation, return value and EARN; it is not a selected production project.

Use [[Roblox Design Bible - 2026-10-29]] as the Obsidian entry point. The follow-up [[2026-10-29 - Cross-Platform Mechanics for Roblox]] compares browser, mobile, Steam, and Epic references. Its [[2026-10-29 - Make Glass Art - Game Design Draft|glass-art draft]] was subsequently rejected over asset-production risk. Daniel also rejected the continued craft-heavy direction. [[2026-10-29 - Cross-Genre Mechanic Screening]] is the broader follow-up across action, movement, survival, strategy, puzzles, physics and horror; string art is a set-aside asset exercise. Sources and chart data are stored separately so the original edition's resource count stays auditable.

The subsequent [[2026-10-29 - Roblox Native Mechanics and Production Screening]] leads with Roblox evidence: 44 manually compared creator descriptions, native collision searches, solo-start evidence and total production costs. Its 551-experience chart index is automated coverage, not 551 deep studies. External game references remain supplementary.

The newer [[Research Libraries/Roblox_Design_Bible_2026-10-29/00-START-HERE|Roblox design bible]] adds 15,343 words of narrative, 36 testable patterns, a solo-production filter, and a playtest/economy workbook. Open `Research Libraries/Roblox_Design_Bible_2026-10-29/index.html` for its offline reader and searchable ledger. It records 918 distinct checked resources: 508 non-game resources and 410 game listings, with 81 limited-access/video leads excluded. This is breadth screening, with inspection depth recorded per source, not 918 equally deep studies.

Its October 29 chart snapshot preserves the first 25 entries from 19 public sorts, including 14 genre-trending surfaces. Education, Social, and Utility & Other do not have equivalent working genre sorts in this dataset. Three complete video transcripts were newly reviewed and analyzed with timestamps; no new game playthroughs or full audiovisual viewings were performed. Compare the current chart surface again before a production decision.

Durable design question: **what produces a different worthwhile situation on the next attempt, at a production cost we can sustain?** Progression can support competence, access, strategy, expression, ownership, or social play; no single progression form fits every genre. The three suggested prototype formats are unvalidated test options, not approved projects.

## Primary references

- [Roblox game design documentation](https://create.roblox.com/docs/production/game-design)
- [Roblox analytics documentation](https://create.roblox.com/docs/production/analytics)
- [Roblox discovery documentation](https://create.roblox.com/docs/discovery)
- [Roblox experiments](https://create.roblox.com/docs/production/experiments)
- [Roblox paid random items policy and implementation](https://create.roblox.com/docs/production/monetization/paid-random-items)

Related: [[Roblox Game Design and LiveOps Operating System]], [[Hud's Guide to Roblox Success - Working Extract]], [[Roblox Development Resource Field Map - October 2026]], [[RESEARCH BACKLOG]].
