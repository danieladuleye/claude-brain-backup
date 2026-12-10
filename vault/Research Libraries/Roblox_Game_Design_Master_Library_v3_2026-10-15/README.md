# Roblox Game Design Master Research Library — V3: Systems and Economy Edition

**Updated:** 2026-10-15 | **Reusable for all Roblox and general game-design projects**

## What's new in V3

The earlier complete design + marketing + LiveOps library has been preserved. This edition adds a deep module on **real platform statistics, instrumentation, source/sink economies, pricing and upgrade scaling, odds/pity and policy, experiments, reward psychology, 'game feel', D1/D7/D30 retention, October 2026 Roblox genre research and an actual runnable economy simulation**.

- **12 new research chapters, roughly 10,937 words**, in `10_Metrics_Economy_Retention/`.
- **50 curated, checked source references** (new register, may overlap with the earlier 64-item register): `12_Research_Sources/verified_sources_2026_10_15.csv`.
- **Python 3.10+ simulator, no third-party dependencies**: `11_Lab_Tools/economy_simulator.py`. It produces provided example output CSVs.
- Reusable `REUSABLE_BALANCE_WORKSHEET.md` and `ANALYTICS_DASHBOARD_BLUEPRINT.md`.
- Complete reading copies: `RESEARCH_EXPANSION_V3_COMPENDIUM.md` (only new chapters), `MASTER_COMPENDIUM.md` (old and new chapters; approximately 49,657 words).

## Start here for each question

| Question | Best chapter |
|---|---|
| What numbers determine if a Roblox game works? | [01 Metrics](10_Metrics_Economy_Retention/01_METRIC_DICTIONARY_AND_MEASUREMENT.md) |
| How do I make an economy? | [02 Economy architecture](10_Metrics_Economy_Retention/02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md) |
| How should upgrade costs, income and progression scale? | [03 Progression curves](10_Metrics_Economy_Retention/03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md) |
| How do I design rare drops and pity safely? | [04 RNG math](10_Metrics_Economy_Retention/04_RANDOMNESS_RARITIES_FAIRNESS.md) |
| How can I tell if a change actually helped? | [05 Statistics and experiments](10_Metrics_Economy_Retention/05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md) |
| What creates satisfying rewards, and what's the truth about dopamine? | [06 Reward psychology](10_Metrics_Economy_Retention/06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md) |
| How do I polish a mechanic without fake spectacle? | [07 Game feel](10_Metrics_Economy_Retention/07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md) |
| Why should players return tomorrow and next month? | [08 Retention and LiveOps](10_Metrics_Economy_Retention/08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md) |
| What's happening in Roblox trends right now? | [09 October 2026 trend observations](10_Metrics_Economy_Retention/09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md) |
| What do professional balancing workflows look like? | [10 Balancing workflow](10_Metrics_Economy_Retention/10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md) |
| How will we choose a simple, viable game idea afterward? | [11 Idea research gate](10_Metrics_Economy_Retention/11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md) |
| Can I see a model economy fail mathematically? | [12 Simulator case study](10_Metrics_Economy_Retention/12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md) |

## Honest limits

This is **public research and synthesized design analysis**, not real telemetry from any Roblox game, not a statistical meta-analysis of all game studios, and not a claim to have fully watched every linked video. The simulator illustrates sensitivity and budget math from explicitly assumed fictitious player profiles; it does **not** estimate dopamine, retention, fun, paid conversion or commercial success. Live Roblox charts and policy/feature eligibility must be checked again before decisions. No D1/D7/D30 numbers in examples are presented as verified Roblox-wide benchmarks.

## Existing earlier master library (preserved)

# Roblox Game Design, Marketing & LiveOps — Master Research Library

**Expanded edition: October 15, 2026** | **Reusable across any Roblox experience and general game-design practice**

### What it is

A research-backed **operating library for designing, launching, marketing, measuring, monetizing and running games**, rather than a one-project GDD. It combines the previous 21-video Tizzy captions study with official Roblox Creator Hub guidance, broader design thinkers (GMTK, GDC, Sakurai, Razbuten, MDA/PENS), documented Roblox development examples, verified references, a marketing/ads manual, LiveOps playbook, and copy-paste evaluation tools.

This edition includes **40 individual Markdown chapters**, approximately **38,173 chapter words (excluding this README and the compiled compendium)**, **64 dated entries in the expanded source register**, and multiple CSV and Python worksheets. Counts refer to the new register; the prior edition also has an earlier source/video list.

**Accuracy boundary:** A curated video list is not a claim that all the videos have been watched or their transcripts examined. The prior indexed Tizzy caption material is explicitly qualified in `02_Research/00_EVIDENCE_COVERAGE_AND_RESEARCH_METHOD.md`. Creator revenue claims aren't independently audited. The user-submitted video `_JyiKfNNqls` remains unverified. Official Roblox product features, eligibility and ad options must be checked against current docs whenever money or compliance is involved. There is no guaranteed virality formula.

### Choose your entry point

| Your immediate question | Start here |
|---|---|
| Why would anyone actually replay the core mechanic? | [Design-first growth system](07_Deep_Research/01_DESIGN_FIRST_GROWTH_SYSTEM.md), [Core loops](01_Foundations/01_CORE_LOOP_DESIGN.md) |
| Which game idea or audience should I target? | [Market/positioning](07_Deep_Research/02_MARKET_RESEARCH_AND_POSITIONING.md) |
| What does Roblox recommend and what counts organically? | [Discovery/SEO](07_Deep_Research/03_DISCOVERY_ALGORITHM_AND_SEO.md), [2026 changes](07_Deep_Research/16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md) |
| How do I run paid promotion without wasting my budget? | [Ads Manager field manual](07_Deep_Research/04_PAID_ADS_MANAGER_PLAYBOOK.md), [Unit economics](07_Deep_Research/10_ECONOMICS_ROI_ADS_AND_FORECASTING.md) |
| How do I design icons, thumbnails and short clips? | [Creative testing](07_Deep_Research/05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md) |
| How do I work with YouTubers/TikTok creators? | [Content and creator marketing](07_Deep_Research/06_CONTENT_AND_CREATOR_MARKETING.md) |
| How do I keep a game alive for months or years? | [LiveOps system](07_Deep_Research/07_LIVEOPS_OPERATING_SYSTEM.md), [90-day build/launch plan](08_Operating_Templates/02_90_DAY_MARKETING_AND_GAME_BUILD_PLAN.md) |
| How do I turn sharing/friends into genuine gameplay? | [Community/social/referrals](07_Deep_Research/08_COMMUNITY_SOCIAL_REFERRALS.md) |
| How do I identify why retention/revenue is weak? | [Analytics diagnostics](07_Deep_Research/09_ANALYTICS_GROWTH_DIAGNOSTICS.md), [benchmark myths](07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md) |
| What should we prototype, build, secure and QA first? | [Production and QA](07_Deep_Research/11_BUILDING_A_GAME_PRODUCTION_QA.md), [Prototyping](01_Foundations/01_CORE_LOOP_DESIGN.md) |
| What rules govern in-game ad monetization? | [Rewarded/immersive ads and fairness](07_Deep_Research/12_AD_MONETIZATION_AND_FAIRNESS.md), [Legal/policy](07_Deep_Research/14_LEGAL_SAFETY_POLICY_AND_TRUST.md) |
| What real games offer useful case studies? | [Evidence-backed Roblox examples](07_Deep_Research/19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md) |
| What to watch/read next besides Tizzy? | [Non-Tizzy learning plan](07_Deep_Research/18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md), [Video library](06_Reference/01_VIDEO_LEARNING_LIBRARY.md) |
| How do we run this research continuously? | [Research method](07_Deep_Research/15_RESEARCH_AND_CASE_STUDY_ENGINE.md), [Source register](09_Research_Sources/source_register_2026.csv) |
| Just give me templates and ready-to-fill ledgers | [Marketing/LiveOps templates](08_Operating_Templates/01_REUSABLE_GROWTH_AND_LIVEOPS_TEMPLATES.md) |

### Full chapter index

#### FOUNDATIONS: IDEATION, MECHANICS, AND THE CORE LOOP

- [01_CORE_LOOP_DESIGN.md](01_Foundations/01_CORE_LOOP_DESIGN.md)
- [02_GAME_IDEATION_AND_MARKET.md](01_Foundations/02_GAME_IDEATION_AND_MARKET.md)
- [03_MECHANIC_PATTERNS.md](01_Foundations/03_MECHANIC_PATTERNS.md)

#### CREATOR RESEARCH AND ORIGINAL TRANSCRIPT SYNTHESIS

- [00_EVIDENCE_COVERAGE_AND_RESEARCH_METHOD.md](02_Research/00_EVIDENCE_COVERAGE_AND_RESEARCH_METHOD.md)
- [01_TIZZY_21_TRANSCRIPT_ATLAS.md](02_Research/01_TIZZY_21_TRANSCRIPT_ATLAS.md)
- [02_TIZZY_CROSS_VIDEO_SYNTHESIS.md](02_Research/02_TIZZY_CROSS_VIDEO_SYNTHESIS.md)

#### GAME SYSTEMS: FTUE, PROGRESSION, SOCIAL

- [01_FTUE_GAME_FEEL_LEVELS.md](03_Systems/01_FTUE_GAME_FEEL_LEVELS.md)
- [02_PROGRESSION_ECONOMY_RNG.md](03_Systems/02_PROGRESSION_ECONOMY_RNG.md)
- [03_SOCIAL_RETENTION_LIVEOPS.md](03_Systems/03_SOCIAL_RETENTION_LIVEOPS.md)

#### MONETIZATION, METRICS, DISCOVERY

- [01_MONETIZATION_AND_PLAYER_TRUST.md](04_Growth/01_MONETIZATION_AND_PLAYER_TRUST.md)
- [02_ANALYTICS_AND_EXPERIMENTS.md](04_Growth/02_ANALYTICS_AND_EXPERIMENTS.md)
- [03_MARKETING_AND_DISCOVERY.md](04_Growth/03_MARKETING_AND_DISCOVERY.md)

#### REUSABLE DESIGN TEMPLATES

- [01_COPY_PASTE_DESIGN_TEMPLATES.md](05_Templates/01_COPY_PASTE_DESIGN_TEMPLATES.md)
- [02_DESIGN_REVIEW_AND_HANDOFF.md](05_Templates/02_DESIGN_REVIEW_AND_HANDOFF.md)

#### VIDEO, TOOLS, RESEARCH REFERENCE

- [01_VIDEO_LEARNING_LIBRARY.md](06_Reference/01_VIDEO_LEARNING_LIBRARY.md)
- [02_DOCS_GITHUB_TOOLS.md](06_Reference/02_DOCS_GITHUB_TOOLS.md)
- [03_GLOSSARY_AND_MATH.md](06_Reference/03_GLOSSARY_AND_MATH.md)
- [04_COMPETITOR_CASE_STUDY_WORKBOOK.md](06_Reference/04_COMPETITOR_CASE_STUDY_WORKBOOK.md)

#### 2026 DEEP RESEARCH: DESIGN TO GROWTH AND LIVEOPS

- [01_DESIGN_FIRST_GROWTH_SYSTEM.md](07_Deep_Research/01_DESIGN_FIRST_GROWTH_SYSTEM.md)
- [02_MARKET_RESEARCH_AND_POSITIONING.md](07_Deep_Research/02_MARKET_RESEARCH_AND_POSITIONING.md)
- [03_DISCOVERY_ALGORITHM_AND_SEO.md](07_Deep_Research/03_DISCOVERY_ALGORITHM_AND_SEO.md)
- [04_PAID_ADS_MANAGER_PLAYBOOK.md](07_Deep_Research/04_PAID_ADS_MANAGER_PLAYBOOK.md)
- [05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md](07_Deep_Research/05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md)
- [06_CONTENT_AND_CREATOR_MARKETING.md](07_Deep_Research/06_CONTENT_AND_CREATOR_MARKETING.md)
- [07_LIVEOPS_OPERATING_SYSTEM.md](07_Deep_Research/07_LIVEOPS_OPERATING_SYSTEM.md)
- [08_COMMUNITY_SOCIAL_REFERRALS.md](07_Deep_Research/08_COMMUNITY_SOCIAL_REFERRALS.md)
- [09_ANALYTICS_GROWTH_DIAGNOSTICS.md](07_Deep_Research/09_ANALYTICS_GROWTH_DIAGNOSTICS.md)
- [10_ECONOMICS_ROI_ADS_AND_FORECASTING.md](07_Deep_Research/10_ECONOMICS_ROI_ADS_AND_FORECASTING.md)
- [11_BUILDING_A_GAME_PRODUCTION_QA.md](07_Deep_Research/11_BUILDING_A_GAME_PRODUCTION_QA.md)
- [12_AD_MONETIZATION_AND_FAIRNESS.md](07_Deep_Research/12_AD_MONETIZATION_AND_FAIRNESS.md)
- [13_PLAYER_MOTIVATION_AND_PLAYTESTING.md](07_Deep_Research/13_PLAYER_MOTIVATION_AND_PLAYTESTING.md)
- [14_LEGAL_SAFETY_POLICY_AND_TRUST.md](07_Deep_Research/14_LEGAL_SAFETY_POLICY_AND_TRUST.md)
- [15_RESEARCH_AND_CASE_STUDY_ENGINE.md](07_Deep_Research/15_RESEARCH_AND_CASE_STUDY_ENGINE.md)
- [16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md](07_Deep_Research/16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md)
- [17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md](07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md)
- [18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md](07_Deep_Research/18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md)
- [19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md](07_Deep_Research/19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md)

#### OPERATING SYSTEM AND WORKSHEETS

- [01_REUSABLE_GROWTH_AND_LIVEOPS_TEMPLATES.md](08_Operating_Templates/01_REUSABLE_GROWTH_AND_LIVEOPS_TEMPLATES.md)
- [02_90_DAY_MARKETING_AND_GAME_BUILD_PLAN.md](08_Operating_Templates/02_90_DAY_MARKETING_AND_GAME_BUILD_PLAN.md)

#### SOURCE REGISTRY AND METHODS

- [SOURCE_REGISTER_GUIDE.md](09_Research_Sources/SOURCE_REGISTER_GUIDE.md)

### Working material: spreadsheets and scripts

`08_Operating_Templates/` contains ready-to-fill `ad_campaign_log.csv`, `creative_test_ledger.csv`, `creator_campaigns.csv`, `liveops_calendar.csv`, `research_note_ledger.csv`, and `weekly_game_health.csv`. It also includes a **standard-library-only** `campaign_math.py` script and `example_campaign.json`. To run the example locally: `python campaign_math.py example_campaign.json`. All campaign example values are hypothetical and never Roblox benchmark claims; comparisons require consistent financial units.

### The organizing principle

**Player demand → truthful promise → instantly understandable first action → enjoyable core repeat → meaningful progression/social play → retained cohorts → measurable acquisition → sustainable LiveOps and monetization.**

A weak central interaction cannot normally be rescued by more UI shine, a mountain of features or paid ads, but presentation, platform quality and targeting are part of how real players experience the game. 'Gameplay is everything' is a useful priority, not a literal law. Prove the loop with low-cost playtests *before* polishing a giant feature stack, and use marketing to bring the right audience to something worth replaying.

### Reading and source integrity

Official Roblox docs are primary references for current platform rules, Discovery, ads, dashboards, capabilities and eligibility. Professional case studies and academic models offer supporting principles. Creator videos are evidence of what creators say, not controlled proof. Treat recommendations here as **hypotheses to test**, not guaranteed profit outcomes. Date-stamp every launch, campaign and policy decision; platform details can change.

**Compiled version:** `MASTER_COMPENDIUM.md` contains the text of all individual chapters in order. Prefer individual Markdown chapter files for ongoing annotations and revisions.
