# 01 — Roblox statistics: definitions, instrumentation, and how to read them

**Scope:** Any Roblox game, from a two-minute obby to a persistent MMO. **Evidence:** Roblox official Creator Hub analytics, retention, engagement, monetization, discovery, and event-type documentation (see Source Register). **Updated:** 2026-10-15. **Non-goal:** invented platform-wide benchmark thresholds.

## The measurable player journey

`Impression → Play-through → Join/load → First meaningful action → First success → First upgrade/reward → Second loop → First session ends → Return D1 → Return D7 → Return D30 → Become advocate/payer`.

Instrument the *behaviors*, not just the surfaces (a player opening the shop does not mean buying; clicking a goal is not completing it). The useful question is: *Which stage most strongly separates players who return from those who don't?* Correlation is not causal proof, but it directs experiments.

## A working metric dictionary

| Metric | Practical definition | Common interpretation trap | Diagnostic action |
|---|---|---|---|
| DAU | Distinct accounts active within a calendar day as counted by Roblox | Distinct users are not session count; day/timezone rules matter | Segment new vs returning |
| WAU/MAU | Distinct active users in seven/roughly 30-day windows | DAU/MAU varies with growth spikes | Show numerator/denominator and dates |
| D1 retention | Share of D0 first-play cohort active next day | Not same as 'returned sometime this week' | Compare identical acquisition cohorts |
| D7, D30 | D0 first-play cohort active on day 7/day 30 | Day 7 is NOT cumulative all users who returned any time in days 1–7 | Use fully matured cohorts only |
| First-session survival S(t) | Share of first sessions still running t minutes after join | AFK users can inflate | Inspect 1m/3m/5m/10m/20m; pair with action events |
| Bounce | Short first sessions, using Roblox's current breakdown | Treating any short play as dissatisfaction can mislead | Inspect device performance, loading, expectation match |
| Sessions per DAU | Number of valid sessions divided by daily active unique users | Sessions differ from users | Determine whether repeats are intentional |
| Average session time | Total session duration / sessions | AFK artificially extends duration; medians and percentiles matter | Examine activity markers and distribution |
| Engagement/play days | Distinct active days per user over a window | Big launch cohort with one session can conceal a sticky small core | Cohort and source segment |
| Loop completion rate | Users completing a defined loop / eligible users who begin it | Count only eligible population | Funnel by repeat number and device |
| Time to first fun (TTFF) | Seconds from control granted to first satisfying meaningful action/outcome | Arbitrary benchmark like '30 seconds' may not suit genre | Observe sessions; measure P50/P75/P90 |
| First-upgrade latency | Elapsed active minutes until first upgrade | Time online ≠ effort; passive income biases | Split by player archetype |
| Payer conversion | Daily payers / DAU on Roblox daily monetization view | Lifetime conversion has different denominator | Don't mix daily and cohort stats |
| ARPDAU | Daily revenue / DAU | Don't confuse with ARPPU | Plot over time alongside retention |
| ARPPU | Revenue / paying players in *same* measurement period | Can rise as the number of payers falls | Pair with payer rate and revenue distribution |
| Revenue per new user (7/30-day) | Revenue accrued by a new-user cohort / new users in that cohort | Not equal to lifetime value | Use cohort revenue; watch censoring |
| PTR / first-play bounce / play-days | Roblox Recommended For You signals per documentation | Signals apply to eligible organic Home recommendation traffic, not every external visitor | Use official Home-recommendation reporting |
| CCU | Concurrent players at instant/interval | Doesn't imply retention by itself | Calculate distribution by daypart and peak |

Roblox's game benchmark comparisons are useful **within the platform's comparable-games groups**, not universal 'D1 must be X%' rules. Creator Hub states 100+ DAU can unlock comparison scorecards; qualifications can change. Source: https://create.roblox.com/docs/production/analytics

## Correct cohort calculations

For players whose FIRST join is calendar day D0:

`D1 = distinct cohort members active on D0+1 / distinct first-day cohort members`

`D7 = distinct cohort members active on D0+7 / D0 cohort size`

`D30 = distinct cohort members active on D0+30 / D0 cohort size`

Example (invented numbers to illustrate definitions): 1,000 new players on October 1; 320 return October 2 → D1=32%; 100 active October 8 → D7=10%; 35 active October 31 → D30=3.5%. The numbers are NOT Roblox benchmark recommendations. Do not use Oct 1 D30 data before Oct 31 arrives; partial cohort windows create downward bias. Document platform timezone and cohort conventions. Roblox's official 'day 7' definition is exactly that day, not everyone active *by* day 7.

## Revenue unit math

`ARPDAU = daily Robux revenue ÷ DAU` and `ARPPU = daily Robux revenue ÷ daily payers` therefore `ARPDAU = daily payer fraction × ARPPU`, assuming matched scope/currency/time.

Example: 5,000 DAU, 100 unique daily payers, 10,000 Robux earned: conversion 2%, ARPPU 100 Robux, ARPDAU 2 Robux. **Do not confuse Robux spent in the game with cash received after fees and cash-out rules; use the correct net basis for business forecasts.**

`Cohort 30-day revenue per acquired user = 30-day revenue from the same acquisition cohort / its original size`.

For ads, `Payback ratio = net revenue attributable to acquired cohort over chosen horizon / ads spend`. Evaluate acquisition sources separately, then check selection bias. 28-day algorithm signals are not the same as lifetime financial payback.

## Game metrics hierarchy

**North-star candidate:** engaged return days per acquired player (or meaningful completed loops per returning player). This avoids chasing superficial session duration. **Primary readout:** new-user first-session survival, D1, D7, D30, unique loops, time-to-first-success. **Drivers:** action success, difficulty, wallet health, value of upgrades, content exhaustion. **Guardrails:** crash rate, lag, failed saves, perceived unfairness, refund/complaint indicators, server errors, mobile accessibility, forced-purchase fatigue.

The developer's task is not to chase a single number. An update that raises session time while reducing next-day return or increasing complaints may be unhealthy. Metrics need each other.

## Segmentation strategy: compare like with like

Always split, where data volume allows: new/returning, device, source (recommendations vs paid vs social), experience maturity (D0–D2 / D3–D7 / D8–D30 / veteran), progression band, and first-session completion. **Do not create giant cross-products of filters:** sparse groups invite noisy conclusions and potential privacy issues.

**Example diagnostic:** D1 falls after an upgrade price increase. Is it mainly new mobile users? Is the first upgrade bought later? Did time-to-first-fun change? Did a client regression happen? Don't blame the economy until checking device and source mix. Simpson's paradox can make aggregate metrics fall even when each individual segment improves, or vice versa.

## Event taxonomy for a reusable Roblox game

The Roblox `AnalyticsService` supports economy, funnel, and custom events (official docs):

- Funnel `FTUE`: `Joined → ControlsReady → FirstAction → FirstSuccess → FirstReward → FirstUpgrade → SecondLoop`.
- Funnel `Progression`: `TierEntered → GoalReached → NextTierUnlocked → NewTierUsed`.
- Funnel `Monetization`: `ShopOpen → ProductDetail → PurchasePrompt → PurchaseGranted`; handle checkout failures separately and grant server-authoritatively.
- Economy source: gameplay, passive income, quests, onboarding, events, Robux currency bundles.
- Economy sink: upgrades, crafting, rerolls, consumables, cosmetics, optional prestige.
- Custom values: active seconds, fail reason, loop duration, missed input, sessions to tier, recent difficulty.

Roblox economy events must be emitted from the **server in a published experience**; source/sink amounts are positive and use post-transaction ending balances. Prefer server-side authoritative tracking and track grants after successful delivery. Roblox limits event rate and categorical cardinality, so batch noisy counters and read the *current* limitations page: https://create.roblox.com/docs/production/analytics/event-types . The official API and overview sometimes list different currency cardinality limits; use the current runtime documentation and dashboard, not a hard-coded assumption.

## Interpretation cheatsheet

| Observation | Plausible explanations | Check next |
|---|---|---|
| High CTR/PTR, massive <60s bounce | Promotional fantasy does not match gameplay, loading lag, confusing first act | Watch silent first-time playtests, device latency |
| Good 5m survival, weak D1 | Fun once, no visible future goal or social reason | Exit intent interviews, next-session goal comprehension |
| Good D1, poor D7 | Progression dead-end, upgrades too fast/slow, repetitive midgame | Time-to-tier distribution, cohort purchase delays |
| Healthy D7, weak D30 | Veterans exhaust content or have no meaningful long-term mastery | Endgame goals, player-generated variety |
| Session duration rises, retention falls | AFK/idle design, hostage timer, harder grind | Active actions per minute, qualitative sentiment |
| ARPPU rises, conversion drops | Reliance on few buyers, hard paywall | Payer distribution, non-payer experience |
| Wallet mean rises, median stable | Small rich tail drives mean | P10/P50/P90 wallet and new-veteran separation |
| New users increase, ratios fall | Broad discovery reached less aligned audience | Source and cohort-normalized comparisons |

## Review cadence

Daily after launch: critical faults, acquisition, 1m/3m/5m funnel, economy anomalies, sales receipt failures. Weekly: cohort curves, top sources/sinks, price-affordability times, monetization, mobile/console performance. Per release: before/after by **cohort**, same weekdays, same source/device, and launch anomalies. Monthly: long-term survival, spending concentration, late-game economy, difficulty drift, LiveOps opportunity.

## Sources

- https://create.roblox.com/docs/production/analytics
- https://create.roblox.com/docs/production/analytics/retention
- https://create.roblox.com/docs/production/analytics/engagement
- https://create.roblox.com/docs/production/analytics/monetization
- https://create.roblox.com/docs/production/analytics/funnel-events
- https://create.roblox.com/docs/production/analytics/economy-events
- https://create.roblox.com/docs/production/analytics/event-types
- https://create.roblox.com/docs/discovery
