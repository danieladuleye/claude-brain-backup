# Official docs, GitHub repositories, industry research, simulators

Every item includes **why it belongs in a reusable design library**. Official Roblox links may change; check current revisions before relying on specific platform rules. Repositories vary in maintenance and license. A listing is not a security or quality endorsement.

## A. Roblox first-party design reference (highest-priority platform source)

| Source | URL | Use it for |
|---|---|---|
| Game design hub | https://create.roblox.com/docs/production/game-design | Index for design, onboarding, retention and LiveOps. |
| Design for Roblox | https://create.roblox.com/docs/production/game-design/design-for-roblox | Audience, device/behavior expectations, mobile-first decisions. |
| Core loops | https://create.roblox.com/docs/production/game-design/core-loops | Minute-to-minute, repeated action, progression engine. |
| Prototyping | https://create.roblox.com/docs/production/game-design/prototyping | Validate mechanics cheaply before production art. |
| Onboarding | https://create.roblox.com/docs/production/game-design/onboarding | First-time user experience principles. |
| Introduction to quest design | https://create.roblox.com/docs/production/game-design/introduction-to-quest-design | Short/medium/long objectives. |
| Content updates | https://create.roblox.com/docs/production/game-design/content-updates | Sustain content cadence without overwhelming team. |
| Balance virtual economies | https://create.roblox.com/docs/production/game-design/balance-virtual-economies | Sinks, faucets, expected value and event design. |
| Monetization foundations | https://create.roblox.com/docs/production/game-design/monetization-foundations | Building useful offers and shop design. |
| Monetization documentation | https://create.roblox.com/docs/production/monetization | Current policy, honesty and product design. |
| Paid random items | https://create.roblox.com/docs/production/monetization/paid-random-items | Numerical odds and per-player restrictions. |
| Discovery | https://create.roblox.com/docs/discovery | Home recommendations signals, ranking/retrieval distinctions. |
| Discovery FAQ | https://create.roblox.com/docs/discovery-faq | Moving windows, genre considerations, paid vs organic traffic. |
| Analytics overview | https://create.roblox.com/docs/production/analytics | Dashboard capabilities and broader metrics. |
| Funnel events | https://create.roblox.com/docs/production/analytics/funnel-events | Instrument onboarding, progression and shop stages. |
| Economy events | https://create.roblox.com/docs/production/analytics/economy-events | Cash flows by source/sink/player stage. |
| Engagement analytics | https://create.roblox.com/docs/production/analytics/engagement | Time, retention, behavior segments. |
| Retention analytics | https://create.roblox.com/docs/production/analytics/retention | D1, D7, D30 and cohorts. |
| Monetization analytics | https://create.roblox.com/docs/production/analytics/monetization | Conversion and product outcomes. |

**Note:** Some nested paths may redirect as docs evolve; the [game design hub](https://create.roblox.com/docs/production/game-design) and [analytics hub](https://create.roblox.com/docs/production/analytics) are robust entrypoints. Specific dated statements in influencer videos yield to current official documentation.

## B. GitHub: first-party source and high-value independent collections

| Repository | Direct link | Best use | Reliability caveat |
|---|---|---|---|
| Roblox Creator Docs | https://github.com/Roblox/creator-docs | Read original Markdown source and history of platform docs. | First-party docs; verify latest branch/content. |
| Roblox core loops Markdown | https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/core-loops.md | Study detailed core-loop examples. | First-party. |
| Roblox design for Roblox Markdown | https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/game-design/design-for-roblox.md | Audience behavior and FTUE constraints. | First-party. |
| Roblox funnel events Markdown | https://github.com/Roblox/creator-docs/blob/main/content/en-us/production/analytics/funnel-events.md | Reproducible instrumentation reference. | First-party. |
| Roobyx / awesome-game-design | https://github.com/Roobyx/awesome-game-design | Broad literature, conferences, video education, community resources. | Independent curated list. |
| kjaylee / awesome-game-design | https://github.com/kjaylee/awesome-game-design | GDDs, postmortems, balancing, LiveOps, production/QA checklists. | Independent; cross-check specifics. |
| FronkonGames / Awesome-Gamedev | https://github.com/FronkonGames/Awesome-Gamedev | Very broad design, programming, narrative, tools. | Large resource dump; source quality varies. |
| jmyoon1 / awesome-incremental-games-analysis | https://github.com/jmyoon1/awesome-incremental-games-analysis | Examines open-source incremental economies and documented patterns. | Repo authors report AI-assisted analysis; check cited code before treating numbers as genre laws. |
| TabooHarmony / roblox-brain | https://github.com/TabooHarmony/roblox-brain/blob/main/skills/design/roblox-game-design/references/full.md | Community-origin design reference and loop audit. | Not Roblox official. |
| brockmartin / roblox-game-skill | https://github.com/brockmartin/roblox-game-skill | Community Roblox-specific checklists. | Inspect repo and underlying rationale. |
| GlorisMoon / game-econ-sim | https://github.com/GlorisMoon/game-econ-sim | Experimental sources/sinks and upgrade simulations. | Verify code/test coverage and license; not battle-tested. |
| Rytsia1 / Game-Economy-Simulator | https://github.com/Rytsia1/Game-Economy-Simulator | Monte Carlo-style balancing exploration. | General project; inspect accuracy. |

**A repository being public does not mean its assets or branded game are free to reuse.** Check licensing, dependency safety and game IP separately.

## C. Design systems and economy modeling

| Resource | URL | Best use |
|---|---|---|
| Machinations framework basics | https://machinations.io/docs/framework-basics | Model resource flows and feedback loops in visual form. |
| Machinations level progression | https://machinations.io/docs/level-progression | Simulate unlock progression and resource ramps. |
| The Level Design Book | https://book.leveldesignbook.com/ | Space, circulation, encounters, visual language and level process. |
| Game Developer economy spreadsheet essay | https://www.gamedeveloper.com/design/my-approach-to-economy-balancing-using-spreadsheets | Balance with inspectable formulas rather than guessed upgrade costs. |
| GameAnalytics retention guide (2026) | https://www.gameanalytics.com/blog/how-to-think-about-retention-in-games | Cohort-based reading and non-universal benchmarks. |
| GameAnalytics funnel reporting | https://www.gameanalytics.com/blog/exploring-gaming-funnels | Where people exit sequential flows. |
| GameAnalytics engagement tracing | https://www.gameanalytics.com/blog/engagement-tracing-retention | Compare cohorts by meaningful prior actions. |
| GameAnalytics mid-core retention | https://www.gameanalytics.com/blog/mid-core-success-part-2-retention | Relationship between core loop, economy, events and returns. |
| Game Maker's Toolkit | https://gamemakerstoolkit.com/ | Reusable game design concepts with case examples. |
| Roblox Dev Academy (independent) | https://www.robloxdev.academy/ | Tizzy-derived organized lesson map; corroborate with captions and docs. |

## D. Why curated references beat blindly collecting 1,000 links

For each resource added to this library, record the *problem it solves*, confidence tier, last-check date, and a concrete experiment or design pattern. Prefer a smaller set of inspectable sources over an impressive but unverified directory. Remove dead links, misleading claims, and broken repos when discovered.

## E. Research questions still worth studying

- What changed in Roblox recommendation/documentation **after** the videos cited here?
- For each hit game archetype, what happens after **50 repeated loops**, not just the first one?
- Which social mechanics improve co-play *without* increasing griefing or social pressure?
- Which upgrades change player behavior, not only number growth?
- Which monetization products are valued without weakening nonpayers' access to fun?
- How often do title/thumbnail concepts attract the **wrong** cohort?
- Which economy formulas are stable under highly uneven player skill and AFK behavior?
- How does silent mobile usability differ from the desktop videos most reviewers capture?

Use the templates to turn these broad questions into small, testable studies.
