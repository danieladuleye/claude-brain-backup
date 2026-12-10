# New research expansion — Statistics, Economy, Progression, Reward Psychology, Trends

**Date:** October 15, 2026. **Scope:** universal Roblox game design, not one project.

This expansion contains 12 source-grounded deep research chapters, a simulated game-economy laboratory, and a 50-item checked source register. The financial and retention formulas are general design tools; the model's synthetic inputs are not measured Roblox player behavior. **No blanket claims that all cited videos were fully viewed or transcribed.** Official Roblox documentation and GDC session abstracts were checked; academic sources have named evidence limitations.

## Deep research contents

- [01_METRIC_DICTIONARY_AND_MEASUREMENT.md](10_Metrics_Economy_Retention/01_METRIC_DICTIONARY_AND_MEASUREMENT.md)
- [02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md](10_Metrics_Economy_Retention/02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md)
- [03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md](10_Metrics_Economy_Retention/03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md)
- [04_RANDOMNESS_RARITIES_FAIRNESS.md](10_Metrics_Economy_Retention/04_RANDOMNESS_RARITIES_FAIRNESS.md)
- [05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md](10_Metrics_Economy_Retention/05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md)
- [06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md](10_Metrics_Economy_Retention/06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md)
- [07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md](10_Metrics_Economy_Retention/07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md)
- [08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md](10_Metrics_Economy_Retention/08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md)
- [09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md](10_Metrics_Economy_Retention/09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md)
- [10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md](10_Metrics_Economy_Retention/10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md)
- [11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md](10_Metrics_Economy_Retention/11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md)
- [12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md](10_Metrics_Economy_Retention/12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md)

---


---

<!-- Source chapter: 10_Metrics_Economy_Retention/01_METRIC_DICTIONARY_AND_MEASUREMENT.md -->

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



---

<!-- Source chapter: 10_Metrics_Economy_Retention/02_ECONOMY_ARCHITECTURE_AND_RESOURCE_FLOWS.md -->

# 02 — Build a virtual game economy from the ground up

**Rule 1:** An economy is a *pacing and decision system*, not simply a cash counter. **Rule 2:** Price an upgrade by the time and engagement required to earn it, not by whether its digits look impressive. **Rule 3:** Every rewarded unit must have a source, an intended use, and a consequence for other systems.

**Research base:** Roblox [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Economy events](https://create.roblox.com/docs/production/analytics/economy-events), [Quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design), Oxford researcher Vili Lehdonvirta's [GDC sink-design talk](https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization), and [Machinations systems modeling](https://machinations.io/docs/framework-basics). Gameplay models and proposed defaults below are **our design synthesis**, not Roblox's official numerical rules.

## 1. Begin with player fantasy and economy actions

Decide what the player is trying to *become*: a more capable runner, wealthier shopkeeper, talented builder, elite fighter, legendary collector. Then write 3 tangible choices the player should face after 2, 15 and 90 minutes. If the only choice is 'buy the cheapest available multiplier', progression will be a spreadsheet disguised as a game.

For each resource, create a resource card: `Name / purpose / creation / consumption / earned rate / wallet cap (if any) / persistence / transferable? / can Robux buy it? / failure states / telemetry`. Typical currencies: soft cash, premium currency, event tokens, XP (non-spendable progression), unique items. Avoid multiple currencies without genuinely distinct jobs.

## 2. Draw source/pool/sink map

```text
Gameplay victory ──────────┐
Daily quest ────────────────┼──→ COINS WALLET ────→ Permanent upgrades
Offline generation ────────┤                  ├──→ Crafting/materials
Robux bundle (optional) ───┘                  ├──→ Consumables
                                            └──→ Cosmetics/collection
Permanent upgrades ──→ Improved action capability ──→ More/different gameplay opportunities
```

Specify units: Coins/active-minute, coins/loop, coins/day, coins per player. **Identity:** `Wallet(t+1) = Wallet(t) + ∑Sources - ∑Sinks`; if transfers exist, each trade increases one player's wallet and decreases another's, *not* global currency stock. Transaction tax destroys currency and is a sink; transfer alone is not.

## 3. Stocks vs flows vs prices (a common design confusion)

- **Stock**: total outstanding currency at a point in time; per-player wallet distribution matters.
- **Flow**: new currency minted and spent per active hour/day.
- **Sinks**: money permanently removed, *including upgrade spending*.
- **Price level**: how expensive goods are *relative to earning capacity*, not nominal digits.
- **Inflation**: properly refers to falling purchasing power or rising prices; endlessly growing wallets in a fixed-price non-tradable simulator is often **reward devaluation** or economic saturation, not a true market-price inflation process.
- **Velocity**: whether currency circulates or lies idle; with no player trading, it often means earning/spending frequency, not a conventional macroeconomics multiplier.

Roblox's economy documentation recommends monitoring sources minus sinks and average wallet balance. These are **diagnostic indicators, not requirements that every player's net accumulation be zero**. A healthy progression game deliberately lets players save for larger upgrades. Analyze by tier and by whether desired purchases remain available.

## 4. Decide your economy type first

**Closed, non-tradable upgrades:** Best for a small solo project. Every player has their own price curve; no speculation or exploits through transfers. Balance challenge is time-to-next-purchase and diminishing returns.

**Tradable collectibles:** Has scarcity, exchange ratios, liquidity, hoarding, item supply shocks, duplication exploits, arbitrage and insider economic risks. Requires separate item issuance, permanent sinks, trade logs, price distribution monitoring and anti-dupe server architecture.

**Passive-income or idle:** Income can grow without direct input. Model active, AFK and offline separately, then place practical caps if necessary. A 24-hour return should feel useful but should not trivialize 20 minutes of play unless that is the intended identity.

**Energy/timer economy:** Makes time a resource; risks coercive waiting. Use when anticipation is intrinsically meaningful, not to frustrate players into paying.

**Skill-based:** Cosmetic economy or skill-adjacent unlocks are often better than power that invalidates fairness. Economy should not erase mastery.

## 5. The player-resource budget method

Start with expected sessions and loops before tuning costs.

Illustrative *design exercise*:
- Target first meaningful win within 35 seconds after controls become available.
- Early player earns 100 coins per 40-second loop ≈ 150 coins per active minute, ignoring travel/menus.
- Desired first upgrade within 3 completed loops: price roughly 300 coins if no bonus currency exists.
- Desired second upgrade after ~5 additional base loops: price roughly 500 coins, or adjust for the first upgrade's improved earn rate.
- Quest payout of 200 coins creates the equivalent of two extra loops, *unless* quests also slow or alter gameplay.

The general calculation:

`Expected minutes to affordability ≈ max(0, price - current balance - guaranteed grants) / net coins per active minute`.

But the formula ignores discrete purchases, randomness, risk, AFK, and multi-stage earning rates; use a simulator for those. 'Time-to-afford' is often more important than 'price' as a balancing unit.

## 6. Model player archetypes, not an average human

At minimum simulate: 15-minute casual, 45-minute typical, multi-hour power user, free-to-play, optional purchaser, and new user facing failure. Model skill success chance and interruptions independently from time spent. If 90% of the audience can afford the first upgrades but 10% constantly fail a required action, simple economics won't fix it. Likewise, an economy tuned to grinders can make casual players feel the game is impossible.

Use percentiles P10/P50/P90 for wallet, active minutes to upgrade, time spent in early tier, items opened, and loops completed. **An average can hide a truly awful lower tail.**

## 7. Meaningful sinks that don't feel punitive

- Permanent upgrade costs: a sunk investment with a lasting benefit.
- Crafting conversions: controlled material destruction for predictable rewards.
- Cosmetic collections and decorations: optional status, expressive choice.
- Limited-use tools: meaningful situational utility, not mandatory replacement taxes.
- Optional quality-of-life: convenience with transparent value; preserve a fun base experience.
- Prestige/rebirth: deliberate exchange of short-term assets for a compelling new layer; needs actual play difference.

Bad sinks: arbitrary decay of purchased progress, unexplained account resets, repair taxes on basic actions, opaque gambling-like loops, made-up scarcity or false offer timers. A player should feel they *want* to spend, rather than feeling punished for having money.

## 8. Resource conservation under updates and events

Before releasing a 2× reward weekend, estimate `added currency = extra coins per loop × anticipated qualifying loops × active players`; account for changed playtime, likely higher activity, stacking boosts, quests, offline multiplier, VIP, new sources and current wallet stock. Test not only *this week* but post-event affordability and premium-currency displacement.

Separate event currency works well when an event has an isolated shop and no need to permanently inject general wealth. Roblox's official economy-balancing guide explicitly discusses event currency and sinks. If event rewards include permanent gear, their future power still interacts with the main economy even when the event coin is isolated.

## 9. Make the economy server-authoritative

Grant sources once per valid event; deduct cost atomically or ensure failure-safe transaction semantics. Write idempotent developer-product receipt handling and resilient save/rollback strategy. Never let a client declare its currency or item rewards. Analytics must record successful state changes, not failed attempts. Maintain balances if servers crash or a purchase finalizes after disconnect. Limit item-transfer exploits if trading is enabled.

## 10. An economy health diagnostic table

| Symptom | Instrument | Likely tests |
|---|---|---|
| Rich veteran wallets, no purchases | Wallet P50/P90 by age band, purchasing frequency | More expressive late sinks or new goals; don't just arbitrarily take funds |
| Newbies never buy upgrade 1 | First purchase rate and active time-to-afford | Reduce early cost, add initial earned reward, explain upgrade value |
| Reward boost collapses progression | Source/sink ratio and days-to-tier | Reduce stacking, cap offline boost, adjust output curve or event wallet |
| Cheap items ignored | SKU purchase share vs affordance | Item has no desirable function; visibility alone isn't always the issue |
| Everyone buys identical path | SKU choices by stage | Offer meaningful tradeoffs or make clear optimal progression intentionally |
| Frequent unexpected negative balances | Server ledger reconciliation | Likely duplicate deductions, race or save bug |
| Rare items saturate after new content | Supply per active player over time | Rarity, collection sinks, direct reward placement, price/value coherence |

## Bottom line

A balance change is not 'raise all prices 5×'. It is: identify a pacing problem, trace the resource flow causing it, predict impact for each archetype, test the smallest change, measure time to afford and repeat play, preserve trust.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/03_SCALING_CURVES_UPGRADES_AND_PRESTIGE.md -->

# 03 — Scaling, upgrades, pricing curves, prestige, and pacing

This chapter is a *math-backed design toolkit*, not a recommendation that all games use exponential costs.

## Before choosing a formula: name the experience you want

Three common economic pacing goals:

1. **Early generosity:** visible improvement nearly every few actions and no confusing waiting.
2. **Middle game:** alternating short wins and longer project goals; ideally 2+ viable spending choices.
3. **Late game:** prestige, mastery, expression, social value or novel strategy. Merely adding zeros to prices is not satisfying endgame.

The price curve is subordinate to these goals and to how reward rate scales with upgrades.

## Common formulas and their uses

| Type | Equation | Advantages | Risks |
|---|---|---|---|
| Linear cost | `C(n)=a+b*n` | Easily understood, simple | Affordability becomes trivial if earnings multiply |
| Geometric cost | `C(n)=C0 * r^n`, r>1 | Predictable increasing gaps, common in incrementals | Explosive numbers, bad with slow rewards |
| Power cost | `C(n)=C0*(n+1)^p` | Slower acceleration than exponential, adjustable | Can flatten when income grows exponentially |
| Piecewise tier | `C(n)=base[tier]*(growth)^step` | Control specific unlock pacing | Boundary discontinuities need care |
| Diminishing benefits | `B(n)=Bmax*(1-exp(-k*n))` | Prevents infinite power creep | Players may feel upgrades become pointless |
| Multiplicative output | `R(n)=R0*q^n` | Strong compounding fantasy | Can overpower world too quickly |
| Softcap | beyond cap `effective(x)=cap + alpha*(x-cap)` | Keeps outliers under control | Undisclosed hidden softcaps damage trust |

Beware treating `C0*r^n` as a complete economy. If reward production scales with `q^n`, the *effective effort* for upgrade n behaves roughly like `(r/q)^n` loops, excluding other rewards. If `r≈q`, upgrades can have constant effort; if `r>q`, grind rises exponentially; if `r<q`, upgrades become progressively easier. Tuning only price and ignoring reward growth produces terrible pacing.

## Affordability in loops, not currency digits

At upgrade level `n`:

`Expected loops to next purchase ≈ (C(n)-wallet) / expected reward per loop at level n`.

Example A: upgrade price doubles, reward per loop doubles: price rises but **effort per upgrade may stay flat**. Example B: price triples, reward doubles: relative effort grows 50% every tier (3/2). Example C: price doubles, reward grows 3×: purchases accelerate and can reach saturation rapidly.

### Worked example (hypothetical)

Start price = 100 coins, cost growth r=1.6, base earning 25/loop, reward growth q=1.35 after each upgrade.

| Upgrade n | Price C(n) | Coins earned per loop | Expected loops for price (ignores carryover) |
|---:|---:|---:|---:|
| 0 | 100.0 | 25.00 | 4.00 |
| 1 | 160.0 | 33.75 | 4.74 |
| 2 | 256.0 | 45.56 | 5.62 |
| 3 | 409.6 | 61.51 | 6.66 |
| 4 | 655.4 | 83.04 | 7.89 |
| 5 | 1048.6 | 112.10 | 9.35 |

This **very roughly** grows grind 1.185× per upgrade, because 1.6/1.35 ≈1.185. Whether that is enjoyable depends on action variation and reward feedback. Use carryover and random payouts in simulation.

## Return on investment (ROI) for an income upgrade

`Payback loops = upgrade price / (new average reward/loop - old average reward/loop)`.

Hypothetical 600-coin upgrade changes 50→75 coins per loop: +25 coins/loop; payback = 24 loops. If a casual user plays 8 loops per day, payback takes ~3 active days. If game has 20 meaningful loops total, that purchase is nearly useless. Utility isn't just ROI, though: faster movement or new capabilities can be intrinsically fun.

**Beware multiplicative buffs stacking:** 2× cash + VIP 1.5× + event 3× + rebirth 2× = 18× output, not 8.5×. Define mutually exclusive buffs, additive categories, caps, or deliberate scaling. Simulate the true maximum stack.

## Piecewise pacing design

Start by filling a **time budget sheet**:

| Milestone | Desired *active* time since start (illustrative only) | Required action diversity | Core feeling |
|---|---:|---|---|
| First satisfying reward | <1 min | 1 | 'I understand this' |
| First meaningful upgrade | 2–4 min | 1–2 | 'I became stronger' |
| First meaningful choice | 5–10 min | 2+ choices | 'I have agency' |
| New mechanic / tier | 12–25 min | 2–3 | 'The world changed' |
| First return-session goal | after natural stop | 1 persistent goal | 'I know what to do next' |
| Long-term aspirational goal | weeks | mastery/social/progression | 'There's a journey' |

These time windows are **prototyping hypotheses**, not industry benchmarks. Tune them to the actual game genre and measured session lengths. Do not treat 3-minute 'first upgrade' as universal.

If a progression tier takes 30 minutes but typical active session is 12 minutes, split it into meaningful sub-goals that persist across sessions; otherwise players leave thinking they achieved nothing.

## Rebirth and prestige: reset is a price, not an entire feature

A healthy prestige offers *new decisions, new feedback, or a changed power curve*. Formula option: lifetime earnings thresholds for prestige rank n: `T(n)=T0*g^n`. Prestige bonus `1 + b*n` can become less meaningful as n rises; consider access to new mechanics or specialization. Check resets don't delete favorite collectibles or make early chores tedious. A bad rebirth is 'lose everything to earn the same money slightly faster'.

## Time gates vs engagement gates

- **Time gate:** wait X real hours. Great when used as anticipation around a meaningful payoff; bad when blocking all gameplay.
- **Action gate:** complete Y interesting repetitions. Great if interactions remain varied; bad if an AFK macro suffices.
- **Skill gate:** demonstrate mastery. Great for motivated players; may need an accessible alternative.
- **Social gate:** rely on other players. Can add life but can be disastrous for solo-first experiences.
- **Collection gate:** acquire a set. Gives a visible target; rare drop bottlenecks may become punishing.

Test the gate as *experienced frustration*, not only objective elapsed time.

## Failure and loss tuning

Expected earned reward per attempt: `p_success*reward_success + (1-p_success)*reward_failure - expected_cost`. If reward_failure=0 and `p_success` differs sharply by device/skill, new players may face wildly different economies. Consider partial-progress rewards to preserve agency and reduce dead sessions. Never tune success probability against only top player skill.

## When to stop escalating digits

Signs: price readability problems, no new decisions, two-minute old-game chores per reset, zero variation in repeated action, earnings so large that pickup animations feel meaningless, new users demotivated by seeing unreachable figures. Introduce horizontal progression (styles, challenges, collections, skill) instead of extra numerical inflation.

## Spreadsheet/simulator knobs to expose

Base rewards, chance of failure, reward variance, cost curve, production multiplier, offline earnings, passive cap, event payouts, daily gifts, quest payouts, currency purchase, player hours, item set rarity, pity logic, prestige thresholds and caps. Pair every knob with user-experienced milestones and objective telemetry.

Cross-check with: https://create.roblox.com/docs/production/game-design/balance-virtual-economies and https://machinations.io/docs/framework-basics . See included simulation script in `11_Lab_Tools`.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/04_RANDOMNESS_RARITIES_FAIRNESS.md -->

# 04 — RNG, rarity, collection and probability without broken economies

Randomness can introduce surprise. It does NOT independently create good play. The player must enjoy acquiring, using, trading (if allowed), displaying, or deliberately pursuing the outcome. Good RNG produces varied stories; bad RNG becomes an opaque grind.

## Probability sanity check

For independent pulls with rare-item chance `p`:

- Probability of **no** rare in n pulls = `(1-p)^n`.
- Probability of **at least one** rare in n = `1-(1-p)^n`.
- Expected number of pulls until first rare = `1/p`.
- The **median** time to first rare is the smallest `n` with `1-(1-p)^n ≥ 0.5`, approximately `ln(0.5)/ln(1-p)`.

Example with `p=1%` (not a recommended drop rate): expected first rare = 100 pulls; after 100 pulls, chance of having received at least one = `1 - 0.99^100 ≈ 63.4%`; **36.6%** still have none. A displayed '1 in 100' is not a promise of one in 100 attempts.

If each roll costs 2 minutes, 100 pulls is ~200 active minutes. If runs are 10 seconds, only ~17 minutes. **Probability must be evaluated with time-to-pull** and how long a user actually plays.

## Expected value does not guarantee a good experience

A pack cost of 200 coins with nominal reward expectation 250 coins looks generous. But if 99% of outcomes are worth 10 and 1% worth 24,010, most players lose value. **Median, percentiles and worst-case drought** affect perceived fairness more than arithmetic mean. Distinguish value in actual gameplay, resale value and visual prestige.

## Pity and protection mechanisms

- **Hard pity:** guaranteed rare at a fixed threshold n. Simpler to explain, sets maximum drought.
- **Soft pity:** increasing probability after threshold; must calculate and disclose conditional outcomes where required.
- **Duplicate protection:** reroll or convert duplicates to materials; may alter rarity supply drastically.
- **Collection crafting:** every attempt creates progress toward a deterministic long-term reward, even with bad luck.
- **Direct goal route:** offer a nonrandom path to aspirational item, especially when random rewards are paid.

For pity with a capped n guarantee, expected attempts can be calculated as `E[N]=Σ_{k=0}^{n-1} P(N>k)`. If the chance changes with k, do not use simple `1/p` or an unchanged published base drop rate. For duplicate protection, outcomes become player-state dependent; odds must be recalculated if relevant policy requires it.

## Rarity is a stock-flow problem

`Expected new copies of item/day = eligible pulls/day × actual item probability`, plus event grants/trading changes. An item can be 1 in 10,000 yet common in a game with millions of daily pulls. Relative supply per *active collector* matters more than the headline odds.

Track: pulls per active user, outcomes by tier, per-user dry streak P50/P90/P99, duplicate share, items minted/destroyed, collection completion rate, rare item usage, and abandoned sessions after disappointments. For trading economies also monitor listing depth, realized sale price, gross transfers, transaction tax and suspicious duplications.

## Player trust and Roblox policy

**Roblox requires probability disclosures for paid randomized virtual items**, including indirect Robux-purchased currency and paid luck modifiers. Actual numeric probabilities of possible final outcomes must be clear and accurate. Restricted players must be handled with `PolicyService` (`ArePaidRandomItemsRestricted`) and relevant trading restrictions. The policy discusses specific alternative treatments. See: https://create.roblox.com/docs/production/monetization/paid-random-items . 

The presence of a free route does **not** automatically remove policy obligations from paid routes. A 1-in-N aesthetic label is not a substitute for the required actual disclosed odds where paid RNG applies.

## Responsible design

Don't manipulate players into escalating spending during disappointment. Avoid paid 'near miss' theatrics that imply a prize almost happened when it could not, fake odds, surprise purchase prompts, exploitative countdowns, and social shame for not buying. A transparent pity system, visible collection goals, useful commons, and deterministic progress can make RNG exciting without making frustration the monetization engine. Research links youth loot-box engagement to problematic gambling indicators; cross-sectional associations do not prove individual causation. Evidence: https://www.sciencedirect.com/science/article/pii/S0306460326001486 and https://pubmed.ncbi.nlm.nih.gov/31881408/ .

## Tests

1. Is the 90th-percentile first-rare time tolerable for the intended audience?
2. Does 100% duplicate conversion crash the value of crafting materials?
3. What happens with maximum purchase buffs during a 2× event?
4. Would a player still enjoy 10 attempts with only ordinary rewards?
5. Are commons satisfying to use or merely trash?
6. Are odds truthful for every permitted purchase path and user state?



---

<!-- Source chapter: 10_Metrics_Economy_Retention/05_STATISTICS_EXPERIMENTS_AND_CAUSALITY.md -->

# 05 — Actual statistical reasoning for live games

A/B tests are the right tool when a balance or UX change has ambiguous impact. Simple before/after comparisons are vulnerable to release hype, weekday mix, acquisition changes, seasonality, other experiments, external trends and platform changes. Roblox provides [Experiments](https://create.roblox.com/docs/production/experiments), [Configs](https://create.roblox.com/docs/production/game-design/analytics-essentials), and analytics to support iteration.

## The A/B test contract

Before launch write:

- **Hypothesis:** 'Lowering first-upgrade price from 400 to 250 improves first upgrade completion, thereby increasing D1, without reducing session depth.'
- **Population:** new users first joining after test start, consistent platform/source inclusion criteria.
- **Unit of randomization:** account-level persistent assignment; for shared-world mechanics, consider spillover and cluster assignment.
- **Primary success metric:** D1 for a fully matured new-user cohort (or first-loop completion for quick iteration).
- **Mechanism metric:** first-upgrade acquisition rate, active seconds to purchase.
- **Guardrails:** session survival, fail/save errors, earnings saturation, player complaints, payer behavior.
- **Stop plan:** minimum eligible cohort size, fixed analysis window, handling of multiple metrics, no repeated uncorrected peeking.
- **Decision threshold:** smallest improvement worth shipping, uncertainty interval, cost of a false positive.

## The most common statistics mistake

Testing 17 variants, checking every hour, and shipping the highest observed metric gives false confidence even if no variant truly helps. Multiple testing and peeking increase false-positive risk. If you can't preregister a properly powered test, label the result exploratory and replicate. Do not treat 'P < 0.05' as a magic game quality certificate.

## Understand sampling uncertainty

For a binary return metric, with n new users and observed proportion p, simple approximate standard error is `SE(p)=sqrt(p*(1-p)/n)`. For two independent cohorts A and B, `SE(pB-pA)≈sqrt(pA(1-pA)/nA + pB(1-pB)/nB)`. An illustrative 95% interval is estimated difference ±1.96 SE, under standard independence/large-sample assumptions. Prefer suitable experiment-platform methods when available.

**Worked purely fictional example:**

- A: 1,000 new users, 300 returned D1, 30%.
- B: 1,000 new users, 350 returned D1, 35%.
- Difference = +5 percentage points, relative uplift 16.7%.
- SE≈2.09pp; approximate 95% difference interval ≈ +0.9pp to +9.1pp.

That is more informative than shouting 'up 17%!'. Small cohorts may produce broad intervals that still include substantial harm; the decision must account for economic impact and guardrails. If user assignment is not random or retention days are immature, the confidence interval itself doesn't cure bias.

## Median versus mean and tails

Economy wallets are often long-tailed. Compute P10/P25/P50/P75/P90/P99, not just averages. `mean price-afford time=12 minutes` could conceal 25% of new players who never buy an upgrade; classify never-purchased separately instead of dropping them. For time-to-event, censor players who haven't yet progressed at observation end. Survival analysis (Kaplan-Meier-style) is often more appropriate than averaging only completers, because that creates survivorship bias.

## Cohort lifetime value and forecasting

30-day revenue per *original* new user cohort is observable after maturation; 'true LTV' is a prediction requiring retention/revenue decay assumptions. Forecast with a low/base/high scenario. Avoid assuming old viral cohorts behave like new paid cohorts. Measure acquisition spend/earned revenue with matching currency/cost basis and attribution model. A positive in-game Robux ratio does not imply positive real-world profit after creator compensation and platform policies.

**Example of estimated payback sensitivity (all fabricated):** If acquisition costs 8 Robux per new player; 30-day cohort revenue is 10 Robux/player *gross spent*; conversion to developer-earned net receipts may make payback negative. Need **net** realized income, not price tags. This is a warning against naive ROAS comparisons.

## Difference-in-differences / interrupted time series (observational fallback)

When randomization is impossible, compare a treated group and similar untreated group before and after a change: `(After_treated−Before_treated)−(After_control−Before_control)`. This only approximates causal impact under assumptions such as parallel trends, no other shocks, consistent event definitions, and limited spillovers. Never label an observational association 'proved'.

## Power before polish

If you have dozens of new users daily, an experiment on D30 requires long observation and will be noisy. Instead, detect huge problems with first-session action funnels and usability interviews; then check D1 as sample accumulates. Do not claim an invented global 'D1 of 30% guarantees success'. Official Roblox similar-game benchmarks are conditional, and discovery includes multiple personalized signals. See https://create.roblox.com/docs/production/analytics and https://create.roblox.com/docs/discovery .

## Robust diagnostic process

1. Check metric instrumentation and maturity.
2. Check client/server errors, save failures, performance regressions.
3. Look for cohort/source/device mix changes.
4. Identify a specific funnel stage, not merely D1.
5. Form several competing explanations.
6. Choose the smallest variable change that distinguishes them.
7. Preregister the metric and guardrails.
8. Run or replicate; then decide with uncertainty.

## What not to 'optimize' without context

Session duration can rise because of AFK; coin sinks can rise because of punitive mandatory fees; cash purchases can rise because a new update impoverished free players; a daily streak can inflate returns while making users resent the game. Qualitative interviews, player wellbeing and play quality are first-class guardrails.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/06_DOPAMINE_MOTIVATION_AND_NON_EXPLOITATIVE_ENGAGEMENT.md -->

# 06 — Reward psychology: designing delight instead of addiction

## The phrase 'induce dopamine' is an oversimplification

Dopamine isn't a single player-happiness meter that can be raised with particles, timers, or a rare-drop sound. Foundational reward-learning work by Wolfram Schultz describes dopaminergic responses to **deviations between predicted and observed rewards**; Kent Berridge and colleagues distinguish motivational *wanting*, hedonic *liking*, and learning. Reward uncertainty can influence anticipation, but more uncertainty is not automatically more fun, better for retention, or safe. References: [Schultz 1997](https://www.sciencedirect.com/science/article/pii/S0959438897800074); [Berridge et al. 2009](https://pmc.ncbi.nlm.nih.gov/articles/2756052/); [Robinson & Berridge 2025](https://www.annualreviews.org/content/journals/10.1146/annurev-psych-011624-024031).

The practical objective is **meaningful anticipation, satisfying execution, recognition of accomplishment, and genuine reasons to return**. These are design goals, not promises about specific neurochemical effects.

## Four ingredients of a satisfying reward moment

1. **Agency:** the player did something (chose, aimed, timed, risked, mastered).
2. **Legible consequence:** the world reacts immediately, clearly and proportionately.
3. **Value:** the outcome helps the game fantasy, not just an arbitrary larger number.
4. **Continuation:** the new state changes what the player wants to attempt next.

A dramatic 4-second chest animation without value or player choice can become tiring. A simple clean hit with clear physical impact and a tactical advantage may remain fun for much longer.

## Intrinsic motivation research

Self-determination theory (Ryan, Rigby, Przybylski, 2006) links game enjoyment and motivation to the experience of **competence** (I can get better), **autonomy** (I choose), and **relatedness** (I belong or interact meaningfully). The literature has limitations and debates; avoid treating these as a plug-and-play biological checklist. Source: https://selfdeterminationtheory.org/research/virtual-environments-and-video-games/ and research critique https://arxiv.org/abs/2405.12639 .

**Translate to mechanics:**
- Competence: visible skill growth, readable mistakes, better outcomes for mastery, reachable challenge.
- Autonomy: strategic routes, ways to spend, collectible targets, loadouts, optional side goals.
- Relatedness: observable player achievements, collaborative objectives, friend-play, fair competitions.

## Feedback hierarchy: communicate before decorating

Every successful action should answer, as quickly as practical:

**Did it register? → What happened? → Why does it matter? → What can I do next?**

Stack feedback layers from functional to expressive:

- Immediate input confirmation: character/tool response even with sound muted.
- Spatial consequence: hit reaction, recoil, bounce, displacement, contact animation.
- Value confirmation: +resource, target change, progress increment.
- Brief celebration: particles, trail, shader or screen-space accent aligned with reward magnitude.
- Closure: animation resolves promptly and returns control.

For small repeated actions, avoid long compulsory cutscenes or camera control theft. For rare high-impact achievements, a slightly longer celebration may be justified, ideally with skip/accessibility options.

## Anticipation without manipulation

**Good anticipation:** a clearly signposted upgrade that the player can work toward and see progress on; a boss whose attack telegraphs create suspense; a collection whose remaining targets are visible; an optional limited event whose time and rewards are genuinely accurate.

**Risky manipulation:** opaque randomized pricing, synthetic near-misses, aggressive streak penalties, deliberately underpowered free play to force a sale, guilt-based social pressure, rewards withholding until frustration, false scarcity. These can yield short-term metrics while harming experience and trust, especially on a platform used by minors. Roblox disallows misleading countdowns and recommends avoiding high-pressure monetization language with minors: https://create.roblox.com/docs/production/monetization .

## Reward rhythm and surprise design (hypotheses to test)

- **Micro feedback** with every major action, not every animation frame: contact, score, pickup, placement.
- **Small guaranteed successes** early: a first win helps learn the system.
- **Visible short goal**: one attainable next target, not a screen of 40 upgrades.
- **Occasional surprise**: alternate events, cosmetic variants or emergent social moments, not constant slot-machine behavior.
- **Earned mastery**: precision bonuses, route efficiency, combo skills, timing.
- **Rare celebration proportionate to rarity**: three layers can suffice (anticipation → reveal → settle).
- **Contrast**: common rewards fast and pleasant; unusual rewards distinct but not so loud that they become visual noise.

The actual intervals must come from test data, not a universal dopamine timing table. No credible peer-reviewed study gives a magic 'sparkle every X seconds' formula that ensures retention.

## Practical player interviews

Ask after a playtest: 'Which moment felt best? What were you trying to do then? When did you feel in control? When did you feel forced to wait? What would make you choose to return tomorrow?' Don't lead with 'Did our dopamine effects work?' Record observed behavior separately from self-report.

## Wellbeing guardrails

Let players stop at natural breakpoints; preserve progress; avoid streaks that punish reasonable absence; make notifications useful rather than incessant; don't disguise chance or paid offers; avoid manipulative pressure on children. A healthy return is **I want to play that again**, not **I fear losing something if I don't log in**.

## Related reading

- https://www.sciencedirect.com/science/article/pii/S0306460326001486 (2026 systematic review of loot boxes and adolescents; associations ≠ definitive causation)
- https://create.roblox.com/docs/production/game-design/onboarding
- https://create.roblox.com/docs/production/game-design/onboarding-techniques
- https://create.roblox.com/docs/production/game-design/introduction-to-quest-design



---

<!-- Source chapter: 10_Metrics_Economy_Retention/07_GAME_FEEL_FEEDBACK_AND_SATISFYING_SYSTEMS.md -->

# 07 — Game feel lab: designing a satisfying action

**Research base:** GDC's [Juice It or Lose It](https://www.gdcvault.com/play/1016487/juice-it-or-lose), [Game Maker's Toolkit: Why Does Celeste Feel So Good to Play?](https://www.youtube.com/watch?v=yorTG9at90g), Roblox [Onboarding Techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) and [UI/UX](https://create.roblox.com/docs/production/game-design/ui-ux-design). Game-feel patterns below are analysis and prototyping heuristics, not a fixed set of mandatory effects.

## Game feel isn't the count of VFX

A game feels satisfying when player intent, game response, and resulting world state connect reliably. **Input → action → contact → reaction → outcome** must be legible and responsive. Excessive screenshake, blocking reveals, poorly timed sounds, or overlapping UI can hide causality and make the interaction feel worse.

## The feedback pipeline

| Stage | Goal | Good signs | Failure modes |
|---|---|---|---|
| Input | Signal control immediately | Character/tool begins response | Unexplained input delay |
| Wind-up | Convey force & timing | Short anticipation, readable timing | Excessive animation lock |
| Contact | Make result decisive | Contact spark, pose change, sound transient | No spatial consequence |
| Recoil/impact | Emphasize strength | Local camera impulse, object bounce | Global camera shake overload |
| Reward | Confirm player value | Collection entry, currency fly-to-wallet | Unexplained UI number jump |
| Settle | Return to game loop | Quick spring-back, controls restored | Stuck overlay or lingering particles |

**Design order:** action responsiveness > readability > audiovisual layering > spectacle. A beautifully animated event that causes a softlock is not polished.

## Anatomy of a satisfying pickup

1. World object already shows that it is interactable.
2. Player input is confirmed immediately.
3. Item lifts toward the receiver along a curved or direct path (short and predictable).
4. Target HUD/inventory entry highlights at arrival, not at an unrelated random time.
5. Quantity increases exactly once; no ghost animation from duplicate server event.
6. Audio has a quick attack and distinct timbre. Muted-game users still understand via motion.
7. Input is available for the next action promptly.

Avoid simulating literal physics when a controlled tween is more reliable across low FPS, mobile and network delay. Physicalizing a digital reward should increase understanding, not create gameplay latency.

## Animation shaping (tool-independent)

**Anticipation:** small scale down/back or weight shift before strong action.
**Impact:** brief squash/stretch, flash, punch and displacement aligned to event origin.
**Overshoot:** let a reward card or upgrade number pass its final size then settle.
**Secondary motion:** lagging accessories, trailing particles, subtle aftershock.
**Contrast:** common actions use compact effects; rare events have more layers.
**Completion:** a readable rest state and a clear next affordance.

Hypothetical timings for playtesting (never universal laws): input recognition within one or two rendered frames if local controls permit; contact accent 0.06–0.15s; micro-impact reaction 0.1–0.3s; common reward settle under ~0.6s; rare animation can be longer if optional/skippable. Reduce durations if they repeat every few seconds and block play.

## 'Juice' with discipline

GDC's famous [Juice It or Lose It](https://www.gdcvault.com/play/1016487/juice-it-or-lose) demonstrates how modest effects can turn a simple action into an expressive experience. Its lesson is NOT 'add effects forever'; it's to make an action's feedback more powerful and communicative. Grade each effect by *functional clarity*, *fun at 100 repetitions*, *performance cost*, and *accessibility*.

## Playtest without sound first

Ask: Can a player tell they succeeded without any audio? Can they tell why they lost? Can they distinguish normal rewards from rare ones at phone resolution? Can they press the next button before the celebration overstays? Does the camera remain under control? Does the reaction originate where the player looked and acted?

## Celeste's insight: forgiveness beats raw spectacle

GMTK examines Celeste's player-friendly systems such as buffered inputs and coyote time (for jumping just after leaving a platform). For other genres, analogous forgiving systems include forgiving tackle ranges, small input buffers, fair collision and forgiving timing windows. They should preserve challenge while reducing frustration from imperfect inputs. This is a **transferable design analogy**, not evidence these exact solutions work in every Roblox game.

## Feedback for failure

A failure needs three pieces: what happened, why, and next chance to improve. An instant reset plus readable mistake is often better than a long ragdoll and five-second cooldown. If a guard catches the player, communicate detection direction and mistake; respawn promptly; avoid total progress loss unless explicitly central to risk fantasy.

## Accessibility and performance

Avoid flashing full-screen effects, use option to reduce shake and particles, respect lower-end hardware, scale readability across devices, and allow animation skip for repeated reveals. Performance regressions are part of game feel, not a separate QA concern. Roblox's onboarding documents emphasize legible feedback with visuals because many players play without relying on audio.

## A reusable 'feel scorecard' (0–5 each)

Responsiveness, spatial causality, clarity without sound, emotional peak, return-to-control, mobile readability, repetition tolerance, performance. Iterate on the lowest scores first. This is an internal playtest rubric, not an industry validated scale.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/08_RETURN_RETENTION_SOCIAL_AND_LIVEOPS.md -->

# 08 — Why players voluntarily return: a retention operating system

Players return because the experience offers something desirable **today** that it didn't fully deliver yesterday. That can be mastery, unfinished progress, new content, another player, experimentation, collection, status, or genuine social play. 'Forced daily rewards' are not a substitute for any of these.

## Three different retention problems

**First-session survival:** Can I understand the premise and perform the fun action without confusion, bugs, or friction? Focus on first meaningful success, controls, visual clarity and expectation match. Roblox specifically recommends accessible FTUE and compares new-user first-session survival by elapsed minutes.

**D1 and D7:** Was the first experience satisfying? Is there a clear next objective and progression? Are players empowered to try different approaches? Roblox discusses D1 in relation to onboarding and D7 in relation to progression; they're diagnostic associations, not proof of single causes.

**D30+:** Are there aspirational goals, social ties, expanding content, mastery, collection and meaningful variety? Late-game content and regular LiveOps matter, but can be outweighed by poor underlying loop.

Docs: https://create.roblox.com/docs/production/analytics/retention and https://create.roblox.com/docs/production/game-design/liveops-essentials .

## The four layers of repeat play

1. **Action pleasure:** I enjoy performing the repeated interaction.
2. **Growth:** Practice or investment changes my capabilities or options.
3. **Ownership/story:** I acquire identity, possessions, memories, rivalries, completion, stakes.
4. **Future possibility:** Tomorrow has a meaningful new goal, event or social encounter.

A design that relies on only the fourth layer (daily bonuses) is fragile. A robust core loop should survive removal of streaks, shops and limited-time urgency during prototype tests.

## A positive session arc

`Enter → Reorient to goal → Execute enjoyable action → Receive feedback → Make progress → Reach a natural stopping point → See a clear next goal`.

Player exits should not feel like defeat by a menu; allow progress auto-save and show what was achieved. Provide a *reason* to return without making today's session feel unfinished because the game artificially withheld rewards.

## Retention levers and evidence quality

| Mechanic | Why it might work | Main risk | How to measure |
|---|---|---|---|
| Next-upgrade preview | Concrete next target | Goal too far away | Goal click + upgrade latency + D1 |
| Visible collection | Completion and identity | Endless duplicates | Collection progress, frustration reports, D7 |
| Daily rotating challenges | Low-cost session variety | Chore fatigue | Participation and D7 uplift by cohort |
| Social co-play | Friends generate emergent content | Harassment, nuisance, unfairness | Intentional co-play, satisfaction, retention |
| Short event with new modifier | Novelty in familiar mechanics | Economy inflation | Participation, feature re-use, post-event D7 |
| Mastery goals | Competence and achievement | Excludes low-skill players | Practice attempts, success curve, segment retention |
| Lightweight season track | Medium-length goals | FOMO, high production burden | Tier completion distribution, later returns |
| Offline progress | Returning feels productive | Trivializes active play | Claim rates, active loops after login |
| New content cadence | Reasons to revisit | Endless treadmill for solo dev | New/returner cohorts, update ROI |

All mechanisms are hypotheses unless tested for a given game.

## Fair difficulty and fail recovery

A productive difficulty curve has clear failure and quick reattempts. The player should understand the next improvement path. Difficulty ramps should be based on demonstrated player skill or tier, not only currency. Examine failure per loop by level, time-to-retry, quit-on-failure, and win/loss by device. A high difficulty game can retain an audience when mastery is central; simplicity isn't an excuse for a trivial or automatic experience.

## Social retention without forced dependency

Give solo players a complete loop. Let other players create visibility, collaboration and emergent strategy, not block access. Good patterns: visible achievements, optional shared goals, trading only with strong safeguards, cooperative risk-reward tasks, races with fair entrants. Avoid spammy invite prompts and invented friend-pressure incentives. Roblox has described an Adopt Me! social reward experiment where friend-request spam led to negative behavior, illustrating incentive spillovers; see [Roblox experimentation case study](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform).

## LiveOps cadence: what exactly changes?

Split updates into **content cadence** (new variations within existing systems), **major feature** (new strategy/role), **quality-of-life**, and **bug/performance**. Roblox names all four as core to LiveOps. Choose a schedule the team can sustainably maintain; a single developer cannot promise weekly map rebuilds without sacrificing design quality. Build a repeatable update template so each cycle tests one question rather than shipping a pile of unrelated additions.

Recommended internal plan for a small developer (hypothesis, not Roblox guidance): weekly lightweight balancing/bugs, content variations every 2–4 weeks, and larger features only when baseline retention justifies them. Don't force the schedule if it damages production health.

## Seasonal design without economy shocks

Event proposal checklist:
- What returning-player fantasy is refreshed?
- Does it change gameplay or merely add a reward?
- What resources are minted and destroyed?
- Are cosmetics, skill goals, or event-only currency safer than permanent income multipliers?
- Which cohorts benefit, and will a late entrant still have fun?
- What happens to the game on the **day after** the event?
- Are event dates and scarcity claims truthful?

## Diagnosis guide

**Low D1?** Observe first joins, check first-loop clarity/technical issues; don't add daily rewards as the first solution.

**Good D1, low D7?** Explore progression pacing, unfinished goals, second-session value and repeatability.

**Good D7, low D30?** Survey veterans; test horizontal depth, social variety and content lifecycle rather than simply multiplying incomes.

**Players play longer only while events run?** Check whether event rewards compensate for an uninteresting baseline; compare post-event return and gameplay engagement.

**Higher daily visits but more complaints?** Check for coercive streaks and grinding; drop them if the experience becomes worse.

## A 7-day retention research protocol

Day 1: playtest with 5 new players on different devices; observe; do not coach.
Day 2: inspect first session survival and funnel steps; fix one high-volume friction.
Day 3: analyze source mix and D1 mature cohorts; prepare hypothesis.
Day 4: alter one progression or goal presentation via experiment/config.
Day 5: gather qualitative reports, active action rate and failure signals.
Day 6: review outcome with uncertainty, do not claim causality from tiny sample.
Day 7: write decision log and next hypothesis. D7 outcome needs *later* cohort maturity; this protocol only begins collecting it.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/09_OCT_2026_ROBLOX_TRENDS_AND_MARKET_METHOD.md -->

# 09 — Roblox trends in October 2026: observations vs opportunities

**Date checked:** October 15, 2026. **Caution:** Rankings and CCU move throughout the day and depend on device, geography, and personalization; the Roblox charts snapshots indexed by search can disagree even one day apart. This page records directional evidence, **not permanent genre popularity rankings**. Do not make a launch decision from one snapshot.

## Strongest confirmed platform trend: longer-lasting value in discovery

Roblox's June 15, 2026 announcement reports expanding Recommended For You beyond a 7-day focus to **28 days** of longer-term user value: https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox . September 11 RDC 2026 emphasizes **age-aware discovery** and long-term retention, noting that younger players may enjoy shorter-form play whereas older players can prefer deeper persistent experiences: https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play . This makes one-hour novelty tricks a risky sole strategy. A small game should aim for a *simple entry and a genuine reason to return*.

## Observed game categories and illustrative titles

Official Roblox public charts observed in web-indexed October 2026 snapshots include long-standing persistent worlds and RP (Brookhaven, Adopt Me!), collection/steal-and-return formats (Steal An Egg, Break and Steal an Egg, Steal a Brainrot), survival/horror (99 Nights in the Forest, Dandy's World), skill/PvP arenas (RIVALS, Murder Mystery 2, Jujutsu Shenanigans), speed/obby loops (+1 Speed Keyboard Escape), fishing/collection (Fisch, Fish It!), and tycoon/simulation variants. These are **examples from chart snapshots**, not proof of their underlying revenue, D1/D30, successful advertising or exact mechanics. See https://www.roblox.com/charts?SortFilter=1&TimeFilter=0 .

Roblox's **September 2, 2026 Fall Games Preview** also spotlights FPS, strategy, racing, sports/football, role-play, horror and multiplayer arena games. That preview reveals platform investment and creative diversity, not demand forecasts: https://about.roblox.com/newsroom/2026/09/roblox-fall-games-preview .

The **2025 official search replay** lists Brookhaven, Grow a Garden, and Steal a Brainrot as leading searches, plus wide interest in sports, horror, survival and shooters; this is 2025 search data, **not** current 2026 CCU: https://about.roblox.com/newsroom/2025/12/roblox-replay-decoded-search-style .

## Trend = demand × saturation × fit × durability

Before committing, build a competitor sheet of 10–20 games in a narrow subcategory:

1. Promise in title/icon; what a five-second clip demonstrates.
2. First input and reward time measured by playing the game.
3. Central action and secondary loop.
4. Currency and progression structure.
5. Sources of genuine variability, player choice and social stories.
6. Active player estimate from chart snapshot (date/time) and rating, where available.
7. Recency, frequency, and nature of updates.
8. Mobile/console friction and technical performance.
9. Common critical reviews and unmet needs; claims are not verified facts.
10. Solo-dev production cost and ability to build *a different fantasy*.

A sudden CCU spike can come from promotion, events, seasonality or platform promotion. Don't label it growth unless several timepoints corroborate. A strong mature game doesn't prove its genre is open to entrants: incumbency and network effects matter.

## A repeatable trend-watch protocol

**Weekly:** Capture Roblox official charts on the same weekday and region/device, including *Top Trending*, *Top Playing*, and *Most Popular*. Record source URL, observed date, timezone, chart section, position, title, rating and stated CCU (if visible). Track early new entrants in the top 100, not just old giants.

**Monthly:** Review Roblox newsroom, roadmap, official Discovery docs, Search/Creator Hub new analytics, notable platform experiments, creators' public postmortems, and video conversations. Map each theme to market hypotheses. Only prioritize concepts whose *core action is compelling in an unpolished prototype*.

**Before idea selection:** Test 3 candidate fantasies with 5–10 target players each, study the best-fitting 10 competitors, evaluate mobile readiness and development burden, and check if players naturally repeat the key act without bonus rewards. A visually trendy premise is insufficient.

## Opportunity matrix (hypotheses, NOT predictions)

| Theme | Demand evidence | Possible opportunity | Risk for small studio |
|---|---|---|---|
| Carry/escape/extract | Several high-CCU 'steal' loop games | New motion challenge or player-skill variation | Crowded category and clone fatigue |
| Survival/horror | Long-running chart and preview examples | Short cooperative emergent situations | More complex AI and netcode |
| Low-input 'increase a stat' | Speed/escape chart appearances | Make moment-to-moment controls feel unusually good | Empty auto-click/idle design |
| Collect and trade | Collection games popular across years | Visible collection + deterministic goals + social status | Trading exploits and rarity saturation |
| Skill arenas | Strong recurrent PvP presence | Focused one-button mastery with depth | Matchmaking, balance, network prediction |
| Football/sports | Sports appearances and fall preview | Accessible short-session sports mechanic | Competition with highly skilled incumbents |
| Social roleplay | Evergreen incumbents | Niche social tools or playful micro-roleplay | Social-density cold start |
| 2D/turn-based | RDC 2026 announced new engine and notification tools | Smaller prototypes leveraging fresh platform support | New feature maturity / device support |

### RDC platform shifts worth monitoring

As of September 11 Roblox announced orthographic/2D tooling, turn-based notification systems beta planned in October, browser play later in 2026, and longer-term standalone/offline initiatives. Some are *planned*, not necessarily generally available today. Verify before using a feature as a production dependency: https://about.roblox.com/newsroom/2026/09/rdc-2026-the-world-needs-more-play .

## Trend-to-game-design translation

Don't copy a theme wholesale. Extract its psychological and mechanical contract: 'I can read the risk quickly', 'I show off something rare', 'I can try again instantly', 'My friends make unexpected situations'. Then ask: Can a single developer express that with a different fantasy and one memorable action? The next idea exercise should explicitly score **first-10-second clarity, 100-repeat tolerance, solo-first completion, progression robustness, social hooks, asset burden and market distinctiveness**.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/10_ECONOMY_DESIGNER_WORKFLOW_AND_STRESS_TESTS.md -->

# 10 — Professional balancing workflow: from spreadsheet to release

**Research roots:** Vili Lehdonvirta GDC 2014 sink design; Dan Hart's GDC 2011 *Balancing Your Game Economy: Lessons Learned*; Roblox economy balance guidance; Machinations system diagrams and feedback loops; community open-source simulators. The specific workflow is a synthesized method, not a claim that every successful Roblox developer follows it.

## Phase 1: paper design

Deliverables: 1-page fantasy, 1-minute action loop, resource inventory, economy sources/sinks network, session budget, progression milestones. Identify how a new player, a typical returning player and a veteran use each currency. Avoid adding paid items until the free progression is intelligible.

### Economy sheet structure

| Tab/CSV | Required columns |
|---|---|
| resources | id, spendable, earn_sources, sinks, tradeable, Robux_path, persistence |
| items | id, tier, category, output, rarity, sink_value, resale, unlock_rule |
| upgrades | id, level, price, cost_growth, output_growth, requirement, unlocks |
| rewards | action, base_reward, probability, cooldown, failure_reward, event_modifier |
| quests | id, frequency, objectives, reward, completion_probability |
| player profiles | profile, session_minutes, sessions/week, win_rate, spend_behaviour |
| event budgets | new_rewards, player_count, participation_rate, spending_destinations |
| telemetry | event, stage, unit, success_condition, segmentation_dimensions |

## Phase 2: solve the target time-to-milestone

1. Pick desired first successful loop and upgrade moments.
2. Estimate successful loops per active minute, accounting for travel, UI and failure.
3. Derive initial reward and price from desired attempts per milestone.
4. Derive growth rates using the ratio `cost_growth/reward_growth`.
5. Validate passive/time-gated paths by actual elapsed play/calendar time.
6. Cap unavoidable drudgery; add skills, options and content to support longer gaps.
7. Repeat for every player type. If the design works only at the mean, it does not work.

## Phase 3: simulate many players and extremes

Run seeded scenarios before implementation. Example included in `11_Lab_Tools/economy_simulator.py` and `example_economy_config.json`. Model distributions rather than exact identical sessions. The simulation cannot infer enjoyment or D1, and fictional player distributions are never 'industry norms'.

**Baseline**: normal earnings, normal prices, normal success chances.

**Rich-source event**: 2× weekend bonuses, extra quests, offline rewards, stacked passes. Ask whether first-week users skip the content ladder entirely and how veteran wallets change.

**Poor-performance segment**: low-end mobile players take longer to complete a loop, and are more likely to fail. Ask whether their economy falls behind despite similar intent.

**High-grinder segment**: near-maximum sessions, exploit-prevention controls, max upgrade levels, high wallet stock.

**Top-outcome unlucky player**: rare reward drought at P90/P99; measure worst-case affordability of a key item.

**Post-event drop**: rewards return to baseline after an event; is the base game still rewarding and do stockpiled wallets make purchases trivial?

**New payer**: rewards from Robux sources; verify no paywall necessary to access base loop; check bought value not instantly obsoleted by the next tier.

**Data corruption**: reconnect/save conflict, duplicate grants, negative balances, idempotency in receipt handling, item duplication. Economy security is economy design.

## Phase 4: test actual human behavior

Simulators assume player strategy, skill, boredom tolerance and purchase logic. Humans often hoard, buy inefficiently, switch goals, quit on frustration, or discover shortcuts. Conduct 5–10 observational sessions before extensive polish. Ask what players *wanted to buy* versus what spreadsheet thought they should buy. Track actual purchase preference by tier.

## Phase 5: launch minimal observability

Emit economy source/sink events server-side and maintain internal authoritative ledger. Add onboarding/progression funnels. Monitor wallet percentiles, price-to-wallet ratio, first-purchase latency, biggest production source, first-loop attrition and active progress. When rewards are traded, record transfers separately and detect irregular minting.

## Phase 6: balance with a decision log

For each candidate change: state symptom, competing causes, proposed parameter, expected effect by player type, instrumentation, A/B plan if sufficient volume, rollback option, and observed result. Use feature flags/config rather than emergency ad-hoc constants. A permanent reward nerf may be justified, but if players already spent time gaining progress, the change needs transparent communication and fairness assessment.

## Example two-dimensional sensitivity table

Explore `r_cost/r_income` and initial price-to-reward ratio independently:

| Cost growth / income growth | First purchase 2 loops | First purchase 5 loops | First purchase 10 loops |
|---|---|---|---|
| 0.95 | Early generosity, late saturation risk | Moderately paced then easier | High initial friction then relief |
| 1.00 | Same repeats-per-upgrade long term | Consistent upgrade effort | Constant high effort; early churn risk |
| 1.15 | Repetitions gradually lengthen | Growing mid-game friction | Grind can become severe |
| 1.40 | Dramatic grind growth | Rapid pacing wall | Likely excessive without richer alternate loops |

This table describes mathematical direction, not experimentally proven engagement outcomes.

## Reconciliation test

At any period boundary: `sum(ending_wallets)−sum(starting_wallets) = total_minted − total_destroyed + external_migration_adjustments` (adjust for players entering/leaving the sampled universe, transfers between sampled and unsampled players, returns/refunds, and data errors). Reconciliation failures often point to duplicate rewards or unmatched analytics, not a need to change economy prices.

## Reference: direct readings

- https://create.roblox.com/docs/production/game-design/balance-virtual-economies
- https://create.roblox.com/docs/production/analytics/economy-events
- https://www.gdcvault.com/play/1020524/Economic-Balancing-and-Improved-Monetization
- https://www.gdcvault.com/play/1015150/Balancing-Your-Game-Economy-Lessons
- https://machinations.io/docs/framework-basics
- https://github.com/Rytsia1/Game-Economy-Simulator
- https://github.com/GlorisMoon/game-econ-sim

Third-party repos are examples for study, not endorsed audited systems. Run code only after review; validate their assumptions independently.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/11_GAME_IDEA_RESEARCH_GATE_AND_SCORECARD.md -->

# 11 — The next stage: invent a *simple, buildable, market-aware* game

**Do not jump straight into the next idea yet.** The research stage should supply a disciplined design brief. We can score several original ideas after this library is complete; each must be evaluated against current market evidence and realistic solo-development constraints.

## The seven gating questions

1. **Hook:** Does the title/visual communicate the player fantasy in one sentence? Can the player *perform* its main action within seconds?
2. **Moment-to-moment fun:** Is the core action satisfying with placeholder models, no monetization and no collection ladder?
3. **Repetition:** Does that action offer challenge, emergence, meaningful choice or variation at repetition 5 and repetition 100?
4. **Progression:** Can upgrades change possibilities without invalidating skill or rendering the challenge trivial? Model time-to-afford.
5. **Return value:** Is there a reason to return besides loss aversion, coercive streaks or paid RNG?
6. **Production:** Can the first complete experience be built by one developer using simple geometry/meshes, high reuse and readable mobile controls?
7. **Market:** Is there documented demand for the fantasy and an understandable point of differentiation from mature competitors?

## Weighted decision matrix (internally proposed; not science)

| Dimension | Weight | How to score 1–5 |
|---|---:|---|
| Core action fun, even without progression | 25 | Independent playtest wants 'one more' |
| Immediate clarity/first-session execution | 15 | Stranger performs goal without lengthy explanation |
| Replayability and controlled variation | 15 | Fifth-to-100th loop can meaningfully differ |
| Realistic solo implementation | 15 | Minimal unique AI, netcode, maps, modeling |
| Progression economy is tuneable | 10 | Clear resources, predictable milestones, no runaway buffs |
| Voluntary D7/D30 reasons to return | 10 | Mastery, variety, social, long-term goal |
| Market distinctiveness + demand evidence | 10 | Competitor comparison, audience appeal |

Total = weighted average out of 5. Require minimum **3/5** in core action fun *and* practical implementation independently; don't rescue a weak core by polishing its UI.

## Game design experiment brief (copy, fill, test)

```text
Concept name:
Fantasy in ≤12 words:
Player's single repeated action:
Feedback and consequence of that action:
First 10 seconds sequence:
One complete 60-second loop:
What player can choose (not just click):
First upgrade effect on gameplay:
Mid-game new possibility:
Long-term return goal:
Solo-first behavior and optional social visibility:
One structural difference from comparable top games:
Production constraints (models, art, scripting, controls):
Currency sources and sinks:
Planned 3m/10m/30m milestone experience:
Most likely retention failure:
Hypothesis to test with 5 strangers:
Metrics tracked during prototype:
Stop/go test after prototype:
```

## Prototype must pass an uncomfortable test

Remove its notifications, earnings numbers, shop and rare drops temporarily. **Is the action still enjoyable?** If not, distinguish whether the game is deliberately an idle/collection experience (which can be legitimate) versus an action game attempting to disguise a dull primary mechanic. Some successful genres are driven by social creativity, expression or collecting rather than kinetic challenge; the point is to identify the *real* core value.

## Future deliverable after research

A small portfolio of feasible game pitches (not one arbitrary idea), with mechanics, first 30 seconds, game loop, economy model, two-week prototype brief, asset checklist, market comparables, risks, and a clear recommendation grounded in the current source register. No code until the best concept survives the design gate.



---

<!-- Source chapter: 10_Metrics_Economy_Retention/12_SIMULATOR_CASE_STUDY_AND_INTERPRETATION.md -->

# 12 — Worked economy simulation: why increasing earnings can kill upgrade value

This is a **synthetic demonstration** generated from the included Python model. It is NOT a real Roblox-game data study, not an industry benchmark, and does not predict D1, D7, ARPDAU or fun.

## Inputs

360 imaginary players divided evenly into Casual (~10 minutes when active), Typical (~25 minutes) and Grinder (~70 minutes), each playing on *assumed* daily rates for 21 days. Everyone receives first victory reward 25 coins, 40-second action loops, upgrade price starts at 100 and rises 1.55× per level, and earning power rises 1.28× per level. The economy tops out at level 15. Each account auto-buys the next upgrade as soon as affordable.

## Simulated baseline result

| Model archetype | Median level after 21 days | Median wallet | Currency removed through upgrade sinks / currency minted |
|---|---:|---:|---:|
| Casual | 11 | ~4,239 | ~81% |
| Typical | 15 (MAX) | ~244,334 | ~35.5% |
| Grinder | 15 (MAX) | ~1,653,972 | ~7.4% |

See raw numbers in `11_Lab_Tools/demo_output/scenario_summary.csv`. The model has a **strong saturation problem**: typical and high-activity users run out of upgrades, earn compounding amounts, then cannot spend on meaningful progression. This is exactly why evaluating *only* first-session upgrade pacing is insufficient.

## How a real designer should interpret it

You might respond 'Add 50 more levels' or 'increase costs 10×'. Neither creates genuine enjoyment by itself. Better questions:

- Are 15 upgrades already enough **if** gameplay involves meaningful skill, collection and expression? Maybe the economy need not support infinite growth.
- Could a permanent unlock (new region, alternative ability, crafting) change the loop instead of adding another multiplier?
- Are high-end cosmetics, collections, construction or optional events valid non-punitive sinks?
- Should rewards plateau (while making other achievements aspirational) rather than compound permanently?
- Would a new game mode be a better long-term investment than bigger cash counters?

An economy design should be *complete enough for the game's desired lifetime*, not literally balanced to infinite time. This case is a math illustration of a content-exhaustion problem, not proof that sources and sinks must match every day.

## Test design: learning whether a change helped

After revising the config, compare the 10th/50th/90th percentile time to meaningful next unlock, percentage of players with no attainable/useful purchase, and time spent at cap. When measured in real Roblox, test **returning player engagement and negative feedback** too, not only sink ratio.

