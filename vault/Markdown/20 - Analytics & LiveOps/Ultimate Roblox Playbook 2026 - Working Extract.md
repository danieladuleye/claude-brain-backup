---
tags: [roblox, game-design, analytics, monetization, research]
aliases: [Ultimate Roblox Playbook, Ultimate Roblox Game Design and Market Research 2026]
status: unverified
reviewed: 2026-11-01
---

# Ultimate Roblox Playbook 2026 - Working Extract

Source: [[Ultimate_Roblox_Game_Design_and_Market_Research_2026.docx]] (43 chapters, 35 listed sources, dated 2026-10-27, written by ChatGPT). Added 2026-11-01. Use the source file for chapter detail; chart tables and the bibliography are not repeated here.

## Evidence status

- **No claim here was re-checked on import.** The cited links were not opened. Only the document's arithmetic was recalculated, and it held.
- Policy and payout figures are as of October 2026. Check Creator Hub before acting on them.
- CCU figures in the source are dated third-party samples, so they are not copied here as demand.
- **It is partly superseded.** The document leans toward neon signs as a live hypothesis, and that direction was later paused or rejected. Make a Viral App was also rejected. It predates the 2026-10-29 evergreen research, so read it with [[2026-10-29 - Evergreen Roblox Games - Replay Value and Solo Production]]. It does not approve any game.

## What it adds to the vault

### Selection and progression

- **Two kinds of success:** distribution (the promise gets clicked and survives early bounce) and product (the action is worthwhile, unlocks matter, players return).
- **Familiar-fantasy filter:** a known object is not an attractive activity. Ask whether someone would choose the activity or show the result to a friend, and whether it still reads as desirable on February 12.
- **Three-horizon test:** what does the player have at 5 minutes, 5 hours and 50 hours? Bigger numbers or a gold recolor means the progression is weak.
- **Distinctness rubric:** a major unlock changes at least one of silhouette, creation gesture, functional affordance, strategic choice or display identity.
- **Worker rule:** automate low-value repetition, and keep the best commissions hands-on. If workers remove the only interaction, the economy has replaced the game.
- **Combinations are not situations:** 120 technical combinations may feel identical. Sample them in play.

### Concept score and kills (a proposal, not a validated probability)

20 solo-first core loop, 20 visible progression, 15 familiar evergreen fantasy, 15 solo feasibility, 15 repeatability, 10 differentiation, 5 ethical monetization.

Hard kills regardless of score:
- The basic activity needs two or more humans.
- Launch requires expensive bespoke 3D assets.
- Outcomes are indistinguishable after hours.
- It relies mainly on a seasonal event.
- A near-identical frontrunner exists with no obvious improvement.
- The first action cannot be made satisfying in a small prototype.

Prototype gates, in order: sensory toy, desire for a new item, complete loop, repeat session, real cohort analytics.

### First 180 seconds (design hypotheses, not quotas)

| Time | Target |
|---|---|
| 0-10s | See the core action in the world |
| 10-30s | Start the verb |
| 30-60s | Feel its feedback |
| 60-120s | Finish a reward and understand its value |
| 120-180s | Meet the next attainable desire |

### Funnel events and diagnoses

Events: `join`, `world_loaded`, `first_action_attempt`, `first_action_success`, `first_reward`, `first_reward_used`, `second_loop_start`, `first_upgrade`, `session_end`, `friend_join`, `purchase`, `d1_return`, `d7_return`. Include source, device and version ID.

| Symptom | Likely cause |
|---|---|
| Drop before first attempt | Unclear fantasy or controls |
| Drop after first action | Unsatisfying result or weak next objective |
| Long sessions, low D1 | Weak return hooks or novelty exhaustion |
| High D1, no monetization | Poor product relevance or price |
| High CCU, low action rate | Possible AFK or bot distortion |

## Figures to verify before use

### Discovery (as reported from Creator Hub)

Signals listed: play-through after a Recommended impression, first-play bounce under 60s and at 61-180s, play days across D1, D2-7 and D8-28, and playtime per user capped at 60 minutes per user, game and day. Co-play days, qualified sessions, spend days and Robux per user are additional. There is no public "reach X CCU" boost, and ad-acquired users are not automatically an organic Recommended cohort.

### Benchmarks (GameAnalytics 2026)

The sample is 500+ games with 1M+ MAU, so it does not represent a new game.

| Metric | Median | p75 | p90 | p99 |
|---|---|---|---|---|
| Session minutes | 9.8 | 12.0 | 14.7 | 21.1 |
| Sessions per player per day | 1.56 | 2.07 | 3.22 | not given |
| D1 | 10.3% | not given | not given | 22.2% |
| D7 | 1.6% | not given | not given | 9.1% |
| D30 | 0.5% | not given | not given | 4.7% |

### Money

- DevEx: US$0.0038 per Earned Robux standard. US$0.0054 on certain eligible purchases by age-verified U.S. players 18+.
- A pass normally gives the creator 70%.
- `CAD = Earned Robux x USD rate x USD/CAD - fees and deductions`. At C$1.40 per US$1, 100,000 Earned Robux is about C$532 gross. A 100 Robux pass is about C$0.37.
- Managed regional pricing can go down to 30% of default and never above, so don't hard-code Robux amounts on buttons.
- Price optimization experiments generally need around 60,000 transactions in 30 days.
- Creator Rewards: 5 Robux when a qualifying Active Spender plays 10+ minutes and the experience is among their first three that day.
- Rewarded video: ID-verified creator, public unrestricted game, questionnaire, 2,000+ monthly unique visitors. Reported to bar free-form user creation, which could affect craft games.

### CCU arithmetic

`DAU = average CCU x 1,440 / average daily minutes per user`. 500 CCU at 20 minutes implies about 36,000 DAU, under an artificial steady state. The report's revenue scenarios use invented inputs: 10,000 DAU gives C$32 to C$103 a day gross depending on payer behavior. Never turn a competitor's CCU into earnings.

### Publishing gate

New all-ages games initially reach age-checked 16+ users and typically need 250 unique highly engaged plays from them within 60 days before broader evaluation. A concept must work for teens and adults at launch.

### Player-generated text

Displayed player text is user-generated content. Filter on the server with TextService using the broadcast method when all players can see it, and show nothing on filter failure. Player-supplied images are out of initial scope.

## Text sizing

The source says the user prefers `TextScaled` over size constraints. Confirmed by Daniel 2026-11-01 and recorded in [[Responsive Roblox UI]].

Related: [[Roblox Game Design and LiveOps Operating System]], [[Roblox Game Design Master Library - Workflow Index]], [[Hud's Guide to Roblox Success - Working Extract]], [[2026-11-01 - Concept vetting method from ChatGPT handoff]].
