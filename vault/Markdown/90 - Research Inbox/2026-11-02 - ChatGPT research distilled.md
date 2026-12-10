---
tags: [roblox, research-inbox, game-design, economy, monetization, chatgpt-import]
status: unverified
---

# ChatGPT research distilled

Distilled 2026-11-02 from `Assets\05 Guides and Research\ChatGPT Recovered`. ChatGPT wrote these in Oct 2026. Nobody has rechecked them, and chart numbers are snapshots. Project details describe builds as they were then, so inspect the live place first.

## Judging a game idea

**Separate three things:** the discovery promise (why they click), the experience engine (what they do), the commitment engine (why they return). A game also has an attention mechanism and a renewal mechanism, and one doesn't supply the other.

**Three ways a cheap game makes 20 hours (Round 6):**
- **Content ladder:** new things unlocked over time. Desirable, but every tier costs production.
- **Combination engine:** a small set of pieces that interact. Only counts if players can tell the results apart.
- **Situation generator:** small rules that keep changing the circumstances (PlateUp, Wilmot's Warehouse).

Recolours and bigger numbers are weak variety unless numeric growth is the genre's whole appeal.

**Five longevity engines (Round 7 to 10 family):** other people, player-made goals, rule recombination, materially different rewards, a timeless routine. Common pattern: an old legible activity with one replaced component that changes decisions or rewards.

**Tests worth running on any pitch:**
- **Six boxes:** first 30 seconds, 10 minutes, session 2, hour 5, long term, solo economics.
- **Time ladder (Round 6):** at 10 seconds can they predict the next consequence, at 3 minutes does a second situation need a different decision, at 15 minutes is there a new capability, at 60 minutes can they state a goal, tomorrow is the session different, at 10 hours is there depth or ownership.
- **Transfer (Round 5), before adapting an outside game:** repeatable verb, variation producer, visible aspiration, why Roblox makes it better, who pays for what, what hour 1, hour 10 and the next update cost.
- **Copy the reason it's fun, not the nouns.** Too Many Toys doesn't mean a toy sorting game.
- **Variety yield:** distinct desirable situations per hour to build and maintain. Unvalidated, but a useful way to compare features.
- **Costs come in two kinds:** unique objects and unique rules. A game can be cheap on one and brutal on the other. Allow at most one hard technical pillar.
- **Cheapest honest test (Round 4):** three different verbs, one interaction each, plus one constraint that forces a different second attempt, no economy. Watch whether testers start again unprompted.

**Popular elsewhere isn't an opening.** Woodturning to Carve Wood! is the proven transfer, which makes a new carving game less attractive now.

**Survivorship traps:** chart rank isn't retention or revenue, a solo prototype isn't solo operation (Fisch and 99 Nights grew teams), and Make Rugs reportedly fell from about 10,973 to 5,101 CCU between Oct 24 and 28.

## Platform numbers to recheck

- Home ranking leans on play-through rate, bounce under 60s and at 61 to 180s, days played at D1, D2 to 7 and D8 to 28, and playtime capped at 60 minutes per user per day. Cohorts count only players who arrived organically through Recommended For You. A custom thumbnail is required. Impression and PTR measurement changed on Oct 12, 2026, so before-and-after comparisons across that date mislead.
- GameAnalytics (Sept 2026, games with 1M+ MAU, so a survivor sample): median session 9.8 minutes, D1 10.3%, D7 1.6%, D30 0.5%.
- Tizzy's 95% at 30s, 87% at 1m and 65% at 5m are his aspirational targets, not benchmarks.
- Funnels appear only for events the server logged, from published servers, up to 24 hours late, 10 funnels at most. Recurring funnels need a unique `funnelSessionId` per attempt.
- Five free badges per game per GMT day.

## Economy traps found in Daniel's games

- **Best-of-N choice inflates rarity.** With n visible packs and a pick-the-best choice, the chance of seeing a rare is `1 - (1 - p)^n`. A 12.974% pack is 42.6% across 4 and 50.1% across 5. Model what players select, not the raw roll.
- **Two tables, one number.** Tackle's catalog said Blood x25 and Aurora x40 while the server paid x3.5 and x8. Keep one source shared by server, UI and offline.
- **Config that nothing reads.** Tackle's config said 2.5% offline for 1 hour with a $1M cap; the code paid 30% for 2 hours capped at $60k.
- **Weights that don't sum to 1.** Tackle's mutation weights sum to 1.0015. Show normalised odds.
- **Offline income runs away.** 10% for 4 hours is 24 minutes of full income on every return. Cap newly accrued offline money across the whole collection, never per card, and keep pre-logout unclaimed cash separate.
- **Payback tables swing by orders of magnitude.** Sell Soccer Cards' simulated 60-minute wallet ranged from $51.6M to $5.9B depending only on the assumption about pack availability. A simulator is a sensitivity tool, not a forecast.
- **Bundle value spread.** The largest cash pack gave 250x the cash per Robux of the smallest, and $100M bought the top pack outright.

## Monetization

- **Robux cash can be indirect paid randomness.** If bought cash can buy random packs, ChatGPT's reading of the policy is that odds disclosure and `PolicyService` checks apply to the cash packs too. Confirm against `production/monetization/paid-random-items` before selling.
- Upgrade alternatives: two tier products with redeemable credits instead of one product per level. Unverified in play.
- Read prices live from `MarketplaceService` for regional pricing; don't hardcode them.
- Keep VIP distinct from 2x Cash, and watch for the two multiplying to x4.
- Keep shop prompts out of the tackle, escape and opening moments; offer them after a result.
- Fix pain you've observed, then test one product. Tizzy's base-lock product doesn't transfer to a game with no base raiding.

## Action game lessons (Tackle)

- Nine or more steps between action and permanent progress means one failing link ruins it. Polish the transitions, and measure the failure reason at each step.
- If the signature verb is a trigger touch, the game is a reskin. It needs visible skill that stays easy on touch, with skill paying a bonus instead of blocking the reward.
- Passive cash funds the next run and must not replace it.
- Tune Speed against guard speed as relative advantage, or high zones become a commute.

## LiveOps for one person

Weekly small content, biweekly micro-event on existing systems, a larger drop every 4 to 6 weeks, hotfixes as needed. Each update records observation, hypothesis, single change, expected direction, guardrails, rollback and 24-hour and 7-day results. See [[Ultimate Roblox Playbook 2026 - Working Extract]].

## How to read a result

- Clicks high, bounce high: metadata mismatch or a weak first action.
- D1 good, D7 poor: no long goal or deep economy.
- Long sessions, few returns: idling, not fun.
- Money high, retention poor: intrusive upsells or bad value.

Related: [[2026-11-02 - ChatGPT research recovered]], [[Roblox Design Bible - 2026-10-29]].
