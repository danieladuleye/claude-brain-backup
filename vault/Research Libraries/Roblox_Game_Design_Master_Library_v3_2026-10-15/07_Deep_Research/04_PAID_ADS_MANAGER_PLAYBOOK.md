# Paid growth: Roblox Ads Manager field manual (October 2026)
**Primary:** [Roblox Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Roblox Discovery](https://create.roblox.com/docs/discovery). These are operational platform facts as documented when researched on 2026-10-15, not a guarantee of cost or performance.

## Two fundamentally different 'ads' activities
1. **Buying player acquisition:** paying Roblox Ads Manager to show *your experience* in Home/Search through sponsored tiles; goal is getting relevant new players and measuring their quality.
2. **Earning from advertising:** monetizing *inside your game* through rewarded video, immersive ad formats or compliant brand integrations. These are NOT the same revenue and attribution system. In-game advertising is covered in Chapter 12.

## How Ads Manager currently works
Creator eligibility: age 13+ with verified email to access; pay by card (18+ for card) or converted Robux ad credits (13+). Converting earned/purchased Robux to credits is irreversible. Minimum conversion is **1 credit**, **not** a universal minimum *campaign budget* claim. Campaigns can use **daily** or **lifetime** budgets; choose a cap and be cautious with auto-reload.

Objectives documented: **Plays** finds players likely to start playing; **Earnings** (limited availability) seeks players likely to spend; **Engagement** targets age-checked highly engaged players toward the Roblox Kids and Select threshold. Objectives and eligibility may evolve. For a new, unproven game, Plays is typically more diagnostically useful than optimizing prematurely for payers.

Ads support audience targeting: all/new/recent/lapsed players, with specific audience availability thresholds for retargeting, plus optional device/age/location/genre targeting. Campaigns use automated bidding. Sponsored placements appear on Home and Search. They accept up to ten **16:9 creatives per campaign**, distributed evenly, with per-creative reporting. The platform warns copied/unoriginal experiences can perform poorly and receive limited recommendations. Do not confuse daily ad credit availability with money available for operating expenses.

## The *only* rational reason to run early ads
Buy sufficient traffic to learn whether the experience fulfills a promise. Do **not** assume a sponsored influx purchases organic ranking; official discovery documentation distinguishes retrieval and ranking. Define the test before funding it: 'Players acquired from creative A finish the core loop at a higher rate than B, without worsening D1.' Otherwise, ad spend is just a purchase of sessions.

## Practical campaign preflight (10 gates)
- Game is public and can be joined reliably, with no major data-loss/softlock bugs.
- 1st meaningful action occurs without creator explanation.
- Core loop has been observed repeatedly by people unfamiliar with game.
- Metrics are instrumented: time-to-first-action, first complete loop, second loop, D1 cohort, crashes.
- Icon, name, description and campaign creative depict the *actual first experience*.
- Analytics access and attribution tracking are set up; check eligibility for full dashboard.
- Paid conversion is tracked separately from organically recommended users.
- Finite total loss limit set in affordable credits; no unattended auto-reload.
- Campaign time window avoids simultaneous major game changes, where possible.
- Predefined pause criteria: crash spike, bad first-play bounce, unexpected spend, poor completion.

## A/B testing ads, without pretending the cheapest click wins
Design 3 variants with genuinely different *promises*: A shows high-stakes action; B shows satisfying progression; C shows social spectacle. All are truthful. Keep target audience and time as comparable as feasible. Examine the chain:
`Impressions → clicks → plays → first-loop completion → meaningful engaged plays → second session → D1/D7 → 7/30-day attributable value`.
**CTR** = clicks/impressions; **click-to-play** = plays/clicks; **CPP** = spend/plays. Compare these with cohort-quality measures; a cheap creative that attracts the wrong audience is a false win.

Example (hypothetical): Creative A costs 50 credits for 500 plays (CPP 0.10 credits) and 10% finish the first loop = 50 completions; creative B costs 50 credits for 300 plays (0.167 credits) and 40% finish = 120 completions. B is *more expensive per play, cheaper per activated player*. Factor in D1 and revenue before scaling. Not a real Roblox benchmark.

## Attribution cautions
Roblox Ads Manager attributes plays and earnings differently for new/recent/resurrected users, including multi-day windows for some groups. Data may take up to 48 hours to arrive, and attributable events can accrue for up to 30 days. Therefore:
- Do not interpret campaign earnings or ROAS immediately after one day as final.
- Never merge campaign-attributed revenue with organic revenue as if they're completely separate people; official attribution can credit later organic sessions back to the original ad.
- Revenue, visits and impressions are not interchangeable. Report new users and resurrected users separately.
- View Robux and dollar conversions with the applicable earning and spending rates. 1 Robux spent on ads is not equal to 1 earned Robux of cash proceeds.

## Scale/pause/diagnose decision table
| Situation | Better next move |
|---|---|
| High impressions, low clicks | Rework truthful visual promise; audience mismatch |
| Good clicks, low starts | Inspect experience listing, eligibility, join errors and deceptive creative |
| Good starts, high 0–60s bounce | Stop scaling; repair first play, performance, or expectation mismatch |
| Good first-loop completion, poor repeat | Improve variation or next objective before buying more |
| Good initial D1 with modest paid cohort | Repeat comparable campaign with cautious budget increase, review D7 |
| High attributed revenue but poor payer sentiment | Audit monetization coercion, chargeback/complaints, and long retention |
| Paid cohort good, organic cohort weak | Check Home audience fit and creative expectations; paid users aren't organic users |

## Economic sanity model
Suppose spend = 100 credits and paid plays = 1,000; `CPP = 0.10 credits/play`. Suppose 200 players finish first loop: `CPA_activation = 100/200 = 0.50 credits/activated player`. If 60 return D1, `cost per D1 returner = 1.67 credits` (not equivalent to long-run LTV). These outputs are *sample arithmetic only*, not guidance on target prices. Before scaling estimate `contribution value per newly acquired player` in the same monetary units; do not equate gross Robux player spend with developer cash earnings.

## Campaign experiment card
`Name, creative hypothesis, audience, objective, target period, max cost, assets, preflight QA, baseline period, primary success metric, guardrails (bounce/crash), attribution window, pause conditions, result, next action`.

## Important official specifics to recheck before every major campaign
Current platform docs mention up to 10 creative variants, Home/Search placements, up to 48-hour report lag, up to 30-day attribution, Plays/Earnings/Engagement objectives, targeting groups and ad-credit conversion terms. Products are actively changing; prefer the official document over any older YouTube guide or tutorial screenshots.
