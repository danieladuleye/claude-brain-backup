# Benchmarks, causality and game-success myths: how to avoid fooling yourself
**Research as of 2026-10-15.** Sources: [Roblox Analytics](https://create.roblox.com/docs/production/analytics), [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Roblox Retention](https://create.roblox.com/docs/production/analytics/retention), [Roblox Discovery FAQ](https://create.roblox.com/docs/discovery-faq), [GameAnalytics 2026 gaming benchmarks](https://www.gameanalytics.com/reports/2026-mobile-pc-gaming-benchmarks), [Roblox Prototyping](https://create.roblox.com/docs/production/game-design/prototyping).

## Important distinction: benchmarks are not promises
In its 2026 report, GameAnalytics analyzed thousands of non-Roblox mobile games and gives an overall mobile median around 22% D1, slightly below 4% D7, and 0.7–0.8% D30. It describes a sample of more than 16,000 mobile games. This is **not** a Roblox genre benchmark, not a target for our projects, not a claim about a typical Roblox player's behavior, and not the same as the Roblox Creator Dashboard cohort methodology. A competitive multiplayer Roblox game's audience, device composition, session definitions, content cadence and social graph are different from hypercasual mobile games. A statistic is meaningless without the denominator, cohort, genre, geography, observation window, and acquisition source.

Better comparison order: **(1) your own previous cohort, (2) Roblox Creator Dashboard *similar games* benchmarks, (3) a matched competitor or genre case with documented sampling, (4) adjacent-platform reports for broad direction only**. Roblox says similar-games benchmark scorecards are available with at least 100 DAU and show 50th–90th percentile bands. Verify present eligibility. You cannot legitimately claim to know another specific Roblox game's D1 retention solely from its public CCU and like ratio.

## Cohorts and metrics commonly misinterpreted
**D1 ≠ first-day session length.** Roblox's retention report groups users by first-play date and measures if they return on subsequent days. If someone stays for 50 minutes once and never returns, they may improve initial engagement but are *not* retained D1. Always check the precise dashboard label/definition rather than assuming D1 means exactly 24 hours from join.

**DAU ≠ CCU.** Daily unique users versus concurrent users online at a moment. A flashy event can spike CCU briefly without meaningful daily retention. A game with long sessions can have higher CCU than another with equal DAU. Neither number alone establishes quality.

**Ad impressions ≠ game impressions ≠ plays ≠ unique users.** Each funnel step has its own denominator and attribution. A player can return several times, creating multiple sessions. Qualified play-through is not raw CTR, and thumbnail personalization optimizes qualified outcomes rather than mere curiosity clicks.

**ARPPU ≠ ARPDAU ≠ LTV.** Average revenue per payer, per daily active user, and cumulative user value across a defined horizon are different measures. Developer financial value is not identical to gross Robux spend or ad spend in credits.

**Payer conversion ≠ ethical quality.** A conversion lift that co-occurs with more buyer regret, complaints, or churn may be a long-term loss. Reputation and fair progression matter.

## Six common causal traps
### 1. Survivorship bias
You see a wildly successful tycoon with 10 rebirth tiers; you don't see hundreds of failures that used the same tiers. The evidence is that successful games *can* use that mechanic, not that the mechanic *caused* success. Better approach: look for contrasting games where the mechanic is present and absent, then test the mechanism itself.

### 2. Concurrent changes
A new thumbnail, new event, cheaper starter pack and huge ad campaign all launch on Friday. D1 rises. You cannot confidently say which change caused it. Use rollout stages, experiment assignments, comparable cohorts and a change log. If segmentation impossible, say 'associated with,' not 'caused.'

### 3. Wrong population
A video ad brings thrill-seeking viewers into a slow relaxing builder; the game appears to have terrible activation. This may be a mismatch between *the creative's promise* and *the intended audience*, not necessarily a universally bad game. Look at organic, paid, referrals and returning cohorts separately.

### 4. Novelty spike
A new collectible makes people return for 24 hours. The effect collapses by day 7. Evaluate matched cohorts and the baseline core loop after rewards have been claimed; short-term activity can mask underlying fatigue.

### 5. Volume illusion
One campaign spends ten times more and produces ten times more plays: not evidence that its creative is better. Compare per-impression conversion, cost per activated user, D1/D7 and incremental revenue in matching windows.

### 6. Dashboard definitions drift
Metric definitions, ad attribution, dashboard eligibility and Roblox discovery architecture change. Keep a dated source register and write the precise metric definition used at time of analysis. A video from 2023 might use the right words but the wrong system.

## Diagnose the shape, not just the level
| Symptom | Likely categories to inspect | Fastest next evidence |
|---|---|---|
| Low Home impressions | audience match, insufficient organic evidence, market competition | source mix, relevant cohorts, metadata consistency |
| High impressions, poor PTR | icon/title/thumbnail lack clarity or relevance | 2–5 truthful Home thumbnail variants and qPTR |
| Good PTR, awful first-play bounce | misleading promise, join/performance bug, first action unclear | first-session video + 0–30 second funnel |
| Good 1st loop, low second loop | no next goal, repetition fatigue, low reward value | replay interview and return-loop funnel |
| Decent D1, weak D7 | shallow progression, no social, no midterm goals, content exhaustion | D1 vs D7 cohorts; segment by progression reached |
| Revenue up, sentiment down | coercion/paywall/trust issue, economy imbalance | refund/complaint topics; non-payer usability |
| CCU spikes after update, then collapses | event novelty, notification-driven visit without durable value | event versus baseline cohorts, event completion and repeat |

## A sample field diagnosis, explicitly hypothetical
A game receives 100,000 Home impressions, 5,000 detail/play starts, 4,000 successful joins, 2,000 first actions, 1,100 complete the loop, 250 start a second run, and 180 return D1. The right questions differ by step: why did 1,000 starts fail to become successful joins (device joins, errors, loading)? Why did 2,000 joiners never do the first action (clarity, pacing, network)? What did 850 loop-completers dislike about repeating (depth, next goal, length)? Is D1=180/4,000, or does the dashboard define a different valid acquired-user denominator? The sample numbers *only* illustrate analysis, not realistic game performance.

## A/B testing isn't magic
Randomization creates the potential for causal inference, but only with sufficient sample, correct assignment, stable measurement and no systematic spillover. In social multiplayer experiences, teammates in different experiments can interact and contaminate treatments. Returning players may remember old UIs. Event timing can alter audience. Check concurrent players' treatment states and server assignment. For a small audience, do rapid qualitative studies and simple observational funnels rather than declaring a statistically significant win from 40 plays.

## Seven claims we should refuse without evidence
- 'Roblox pushes every new game for 28 days.' Official FAQ says there is no required 28-day wait.
- 'Spending Robux on ads directly improves RFY organic ranking.' Ads can help retrieval/discovery consideration, but ad-acquired behavior is excluded from organic RFY ranking signals.
- 'A bright icon guarantees clicks.' Contrast improves legibility; proposition/audience fit still decides quality and qualified play-through.
- 'A 30-minute average session is proof the game is fun.' AFK, social idle, and an unskippable grind may inflate time while frustrating players.
- 'Player count proves the design is good.' Distribution, influencer attention, budgets and temporary events are confounders.
- 'More updates always improve retention.' Buggy, irrelevant or economy-breaking updates can actively harm the experience.
- 'If my loop is good, marketing isn't needed.' Even high-quality games require an effective promise, audience matching and discovery.

## Research worksheet: make any claim falsifiable
`Claim → target audience → evidence source/date → measurement definition → alternative explanations → low-cost test → minimum useful improvement → safety/trust guardrail → interpretation → next action`.

**Rule:** Describe data as data, creator opinion as opinion, and a design hypothesis as a hypothesis. Never convert a correlation into guaranteed growth advice.
