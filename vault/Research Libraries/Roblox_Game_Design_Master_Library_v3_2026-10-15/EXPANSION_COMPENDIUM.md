# Game Design Growth, Marketing, Ads and LiveOps — Expansion Book (2026)
This supplement extends the earlier Tizzy/core-design library with verified platform documents, marketing and LiveOps research. Read the individual files in `07_Deep_Research/` for links, editing and source details.


---

> Source: [07_Deep_Research/01_DESIGN_FIRST_GROWTH_SYSTEM.md](07_Deep_Research/01_DESIGN_FIRST_GROWTH_SYSTEM.md)

# The game-success system: from a genuinely good loop to sustained growth
**Scope:** genre-independent, platform-specific examples labelled. **Evidence:** [Roblox design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Core Loops](https://create.roblox.com/docs/production/game-design/core-loops), [Prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Discovery](https://create.roblox.com/docs/discovery), [MDA original paper](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/), [Self-determination / PENS](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/).

## Is the loop more important than polish or marketing?
**Mostly yes, but the literal claim is too absolute.** A game that is attractive but boring to operate will usually lose people once the novelty wears off. Roblox itself explicitly says to ensure that the game is fun to play and that rapid first-time engagement matters; its prototyping guide emphasizes finding the fun before production. However, good *design* includes clarity, feel, accessibility, presentation, pacing, target-audience fit and feedback. Bad implementation can hide a good loop; terrible load times can prevent anyone reaching it; no distribution means nobody discovers it. Conversely, a simple repetitive loop can be the right design for a relaxed idle audience. There is no universally optimal complexity or mandatory combat/skill requirement.

A useful **multiplicative mental model**, not a measured law, is:
`Outcome ≈ audience demand × promise-to-game fit × first-session comprehension × repeat enjoyment × reliable execution × distribution × sustainable operations`.
If any factor is nearly zero, improving the others often has diminishing returns. This explains why beautiful graphics cannot compensate for a dull central activity, why great gameplay may remain unknown without distribution, and why ads to a broken beta buy churn instead of momentum.

## Five layers of fun
1. **Fantasy:** Player understands what they get to be/do. One sentence should produce a mental image. Examples: run a haunted hotel; steal magical ingredients; drive a collapsing train; raise dangerous fish.
2. **Verb:** A player's action itself has readable input, responsive movement, consequence and pleasing feedback. A generic click with no variation can be appropriate only when low-friction accumulation is the target fantasy.
3. **Repetition:** Players can repeat a small set of actions without instruction, and the interaction generates useful variation. Test 10 repeats *without* assuming every player needs deep strategy.
4. **Progression:** The world or player changes meaningfully: ability, scale, efficiency, reach, risk, mastery, expression, collection, or social reputation. Ask what new activity opens up, not only what multiplier grows.
5. **Social and long-term:** People gain reasons to return that are consistent with the fantasy, such as friends, collections, mastery, fresh challenges, new locations, new creations, or surprising interactions. Daily rewards can remind players, not manufacture this desire by themselves.

## The MDA method: design backward from the feeling
The academic Mechanics–Dynamics–Aesthetics framework separates what developers implement from what players experience. Write:
- **Desired experience (aesthetics):** 'I barely escaped with a valuable thing while a friend watched.'
- **Dynamics to induce it:** uncertain pursuit, visible value, a meaningful decision to risk more, recoverable failure.
- **Mechanics to implement:** pursuit AI, exit locations, carrying restrictions, risk/reward table, clear animation and feedback.
Then test whether real players feel what you intended. A mechanic list is not evidence of a successful dynamic.

## Competence / autonomy / relatedness, adapted from PENS
- **Competence:** Players can understand what happened and improve. Test: after failure they can explain why and what they'll try differently.
- **Autonomy:** Players can pursue different goals, strategies or self-expression. Test: observe whether choices exist and matter; don't force complexity into deliberately cozy games.
- **Relatedness:** Players feel connected through co-play, help, comparison, showing a creation, or familiar community. Test: is a second player helpful or meaningful rather than just another character in a server?
Research on PENS supports these as drivers of enjoyment, but it does not provide a recipe guaranteeing revenue, ranking or retention.

## Before production, run four gates
**Gate A: Audience and promise.** Who specifically wants it? What existing activity or fantasy demonstrates interest? What is new? Does the thumbnail honestly show the verb? Reject generic 'everyone can play' segmentation.

**Gate B: Greybox prototype.** One map, one action, one meaningful resolution, one repeat; no giant shop, rebirth, pet catalog or artwork requirement. Watch 5–10 unfamiliar people play with minimal coaching. This is a qualitative sample, not statistical proof.

**Gate C: Prototype with progression.** Add only one upgrade that changes the next attempt, plus one long-term goal. Check whether the second and fifth repetition are compelling. Add an economy only if it improves the loop.

**Gate D: Publishable vertical slice.** Functional start, save/load, device controls, basic telemetry, polished moment of payoff, restart path, moderation and failure handling. Only now consider meaningful paid traffic.

## Failure archetypes: diagnosis rather than random feature additions
| Symptom | Likely possibility | Cheapest discriminating test |
|---|---|---|
| Players leave immediately | Promise mismatch, load problem, controls, confusing action | Record first minute + track join/load/first-action steps |
| Players understand the loop, leave after 2 repeats | Verb lacks variation, payoff weak, too much downtime | Playtest 10 repeats with timer and observation |
| Session is long but D1 weak | No compelling next-session goal, friends absent, sessions artificially stretched | Exit interviews, next-day return cohort analysis |
| D1 okay but D7 weak | Content exhausted, progression too flat, repetitive event | Cohort-by-stage progression audit |
| Big thumbnail PTR but high bounce | Creative oversells or promises a different game | Ask players what they expected before joining |
| Revenue high, retention falling | Perceived unfairness or predatory pricing, difficulty paywalls | Payer/non-payer cohorts and player interviews |
| Update spike vanishes instantly | Update only attracted visits, didn't deepen loop | Compare returners 7/14 days after event vs prior matched cohorts |

## A reusable 'kill, iterate, scale' rule
At each gate state one *hypothesis*, one *observable disconfirmation*, and an affordable next test. Examples:
- Hypothesis: 'Players will voluntarily try a second route because the risk/reward difference is visible.' Disconfirm: fewer than a small meaningful number notice the routes in observed tests. Action: change signage/layout or remove fake choice.
- Hypothesis: 'Our video accurately conveys the core action.' Disconfirm: strangers describe a different game when shown 2 seconds. Action: rewrite visual promise.
- Hypothesis: 'New progression adds strategic depth.' Disconfirm: players use exactly one optimal path despite options. Action: rebalance trade-offs or reduce false complexity.

**Bottom line:** learn game design first because it determines *what players do and why they care*. But success is a chain, not a single magic ingredient. Marketing magnifies the quality of the product and the size of the mismatch alike.


---

> Source: [07_Deep_Research/02_MARKET_RESEARCH_AND_POSITIONING.md](07_Deep_Research/02_MARKET_RESEARCH_AND_POSITIONING.md)

# Market research, game concepts, genre positioning and demand validation
**References:** [Roblox design for audience](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Roblox Discovery](https://create.roblox.com/docs/discovery), [Chris Zukowski's How To Market A Game](https://howtomarketagame.com/), [How To Market A Game talks](https://howtomarketagame.com/talks-and-appearances/). Industry advice about Steam must be adapted, not treated as Roblox platform law.

## Make ideas with an actual customer hypothesis
An idea is not 'a simulator with 20 pets.' It is a promise to a specific kind of player: 'Run a tiny bakery where giant customers keep breaking everything.' Identify the *job* (relax, compete, collect, flex, create, roleplay, discover, master), emotional outcome, repeat verb, and familiar reference. A well-defined audience can be smaller than 'everyone' but more reachable and satisfied.

## Three kinds of opportunity
- **Existing demand, poor execution:** players clearly want a fantasy but existing games are frustrating, inaccessible, slow or cluttered. Risk: incumbents can fix it; improvement may not stand out in a thumbnail.
- **Existing mechanics, new fantasy:** combine a proven loop with an unusual setting or social relationship. Risk: shallow reskin; only meaningful if it changes choices/feel/target audience.
- **Novel action or social format:** weak direct precedent but strong observable interest in the action elsewhere. Risk: the fantasy may be difficult to explain; test the first action before building economy.

## Competitive study method: 12-column record
For a game, record: audience; promise as shown in tile; actual first 30 seconds; first complete loop; time to reward; repeated verb; decisions/variance; progression unlocks; social reasons to care; paid products/pressures; update rhythm; observed friction. Use timestamped, first-hand observation. Do not copy internal secrets or infer revenue from views. Repeat this across direct competitors and adjacent genres.

**Direct competitors** share the player fantasy or genre. **Adjacent competitors** satisfy the same emotional need with a different format. Example: a soccer trick-shot game competes directly with sports skills games, but also indirectly with timed obbies for players seeking mastery. Research both.

## Opportunity scoring, intentionally imperfect
Score 1–5 for: (a) evidence of demand, (b) thumbnail legibility, (c) differentiating mechanic, (d) intrinsic repeat fun, (e) achievable for your team, (f) device fit, (g) sustainable extension path, (h) social potential. Weight the first four more heavily for consumer appeal, *but* don't let an average hide a fatal flaw (e.g., can't be played solo yet requires a large CCU).

**Sample sheet columns:** `concept, audience, promise, proof_links, competitors, prototype_action, novel_decision, worst_risk, smallest_test, result, decision, owner`.

## Trend research done responsibly
Study platform charts, search autocomplete, recent uploads and actual gameplay clips rather than taking TikTok view counts as proof of demand. If a trend jumps suddenly, ask whether a small team can release before it saturates; whether the theme remains understandable after the meme dies; whether localization matters; and whether a core mechanic exists independent of trend names.

**Trend-watch routine, weekly:** save 5 rising experiences; play 2 for 15 minutes; watch 3 creator videos; write 1 recurring player complaint; identify 1 designable gap; prototype 1 variation. No forced quota if evidence is bad.

## Positioning map
Use two axes that matter to players, not creators: 'calm vs high-tension' and 'solo-friendly vs requires friends'; or 'hands-on skill vs idle'; or 'creative expression vs collection'. Place competitor experiences based on actual play, not thumbnail assumptions. Look for **underserved combinations** with evidence of desire; empty quadrants might be empty for a reason.

## Creative positioning test
Write 3 candidate one-line promises. Give each to 5 unbriefed people; ask 'what would you do?', 'would you try it?', 'what did you expect to see in the first minute?', 'what makes it different?'. Test a quick greybox or clip. Keep records of answers verbatim. A false-positive concept test is common when friends are polite.

## Why marketing begins in pre-production
The strongest promotion assets are often native consequences of the design: a clipable escape, ridiculous physical collision, stunning transformation, clever trade, chaotic co-op moment, or impressive construction. A game that cannot produce any easily intelligible moment is harder to promote organically. Do not invent a 'viral moment' disconnected from gameplay; build a genuinely fun interaction that can also be filmed.

## Red flags
- 'All Roblox players' as the audience; 'algorithm' as the only distribution strategy.
- Zero competitor research because the idea feels original.
- Claiming current CCU numbers without date/source.
- Copying thumbnails, title, experience source code, or trademarked branding from another creator.
- Treating Roblox and Steam conversion funnels as identical.

## Deliverable: opportunity one-pager
**Audience:** Who will enjoy this more than alternatives? **Promise:** What happens in one sentence? **First 30 seconds:** What does the user physically do? **One repeat:** Exact observable steps. **Difference:** Which decision/dynamic is unique? **Trade-off:** What must be removed to keep it simple? **Market evidence:** 3 links and observations. **Prototype:** Smallest playable implementation. **Kill criteria:** What result ends the idea? **Growth asset:** One real 7-second clip of its core verb.


---

> Source: [07_Deep_Research/03_DISCOVERY_ALGORITHM_AND_SEO.md](07_Deep_Research/03_DISCOVERY_ALGORITHM_AND_SEO.md)

# Roblox discovery, metadata, exposure and player acquisition
**Current primary:** [Roblox Discovery](https://create.roblox.com/docs/discovery), [Acquisition analytics](https://create.roblox.com/docs/production/analytics/acquisition), [Publish games / metadata](https://create.roblox.com/docs/production/publishing/publish-games-and-places), [Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Analytics overview](https://create.roblox.com/docs/production/analytics). Snapshot reviewed 2026-10-15. Treat older guru algorithm formulas as historical claims.

## Understand the platform funnel
**Impressions** (the game is surfaced) → **play-through** (someone enters) → **first-play survival** (player doesn't bounce) → **meaningful play** → **play days and return** → **co-play/spend** → **sustained distribution**. Acquisition sources are not interchangeable. The Home recommendation system uses retrieval (candidate selection) and ranking (personalized ordering). Roblox explicitly says external, sponsored and search signals can help an experience be considered in retrieval, **but the ranking stage uses users acquired through Recommended For You** rather than simply taking retention from any paid/user source. Don't claim that buying ads directly increases organic rank; ad campaigns may help discovery indirectly, and effects depend on the organically acquired audience's behavior.

## Read the live key signals correctly
Official current documentation prioritizes play-through rate, first-play bounce, play days per user and playtime per user; also considers intentional co-play, among other signals. Their definitions and weights can change. Highly localized audience mix, holidays, device distribution and competition may move traffic even if game quality has not changed. **Never promise a fixed CCU/retention threshold to 'trigger the algorithm.'** Use benchmarks visible for *similar games* inside your dashboard, not influencer claims.

## Metadata is a truthful sales pitch
**Name:** Short and distinct, signals verb + fantasy. Avoid keyword-spam strings, copied names, misleading 'FREE ROBUX' claims, gratuitous title changes. **Icon:** One clear subject, readable at tiny size, promise the action. **Thumbnail:** Communicate actual gameplay or update, not an attractive scene unrelated to the game. **Description:** First sentence identifies genre and actual interaction; subsequent sentences highlight social/replay features that exist. **Category/genre:** correct taxonomy. **Preview:** enough authentic in-game content to confirm the fantasy.

## The thumbnail-read experiment
1. Prepare three *genuinely distinct* concepts of the same true gameplay, not near-identical color swaps.
2. Show each at approximately its real mobile tile size for 1–2 seconds.
3. Ask unbriefed testers: 'What action would you perform?' Log precise verb.
4. Observe whether ad/organic traffic completes the promised first action and returns.
5. Do not maximize click/play-through while ignoring bounce. A lie is a bad growth strategy.

**Asset dimensions are platform-dependent.** Roblox's thumbnail documentation specifies 16:9 thumbnails and recommends high-resolution 1920×1080 for uploaded images. Icons use different image placement/cropping; inspect on supported devices and verify Creator Hub requirements as they evolve.

## Search relevance vs Home recommendations
Search responds to intent and relevance, including semantic understanding; titles/descriptions help people locate a game matching their query. Home is personalized recommendations, not a straightforward SEO keyword position. A unique game with a clear title can benefit from both; stuffing trending terms into metadata while promising unrelated content can reduce discovery.

## Weekly discovery diagnostic
- Acquisition mix: Home, Search, sponsored, external, friends, other sources; new vs returning, device/geo splits.
- Impression-to-play through by creative and source.
- First-play bounce buckets (not just overall session length).
- Funnel: initial load → first action → first success/failure → repeat action → return.
- Return metrics by first-play source (don't mix paid, organic and lapsed without labels).
- Intentional co-play and referral/share participation.
- Notes for calendar effects and major competitor launches.

## If the game is invisible
Check (a) public eligibility/metadata quality, (b) correct genre and search relevance, (c) whether there is even a small stream of users to generate observations, (d) whether arrivals bounce quickly, (e) poor thumbnail promise vs actual gameplay, and (f) crashes, loading, device incompatibility. Paid ads can buy a *diagnostic* sample if budget allows, but do not scale unresolved churn.

## If impressions jump but conversions fall
Traffic may have expanded to less-matched users. Audit the same creative by source and device, and compare date windows. Avoid overreacting to two-day noise. The platform explicitly notes that rates can dip during discovery expansion. A temporary top-funnel dip is not sufficient evidence to rewrite the game.

## Launch and update interactions
Experience events can appear in game details and event surfaces; update posts and eligible notification flows can reach opted-in players. Use a public event page and a meaningful change in the actual game so the advertised promise is fulfilled immediately.

## Anti-patterns
'New update' every day with no content; massive giveaway bait; ads pointed at an unavailable feature; incorrect genre tag; heavy UI blocking first playable action; hiding real first action behind a long tutorial; optimizing Robux spend instead of player satisfaction; relying on fake social proof or copied IP.


---

> Source: [07_Deep_Research/04_PAID_ADS_MANAGER_PLAYBOOK.md](07_Deep_Research/04_PAID_ADS_MANAGER_PLAYBOOK.md)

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


---

> Source: [07_Deep_Research/05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md](07_Deep_Research/05_CREATIVES_ICONS_THUMBNAILS_CLIPS.md)

# Game creative strategy: titles, thumbnails, trailers and short-form content
**Primary:** [Roblox thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails), [Roblox Ads Manager creatives](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox discovery metadata](https://create.roblox.com/docs/discovery), [Roblox publishing metadata](https://create.roblox.com/docs/production/publishing/publish-games-and-places).

## Marketing creative is product communication, not decoration
A picture must answer 'what game am I about to play?' at a glance. Good visuals sell a *particular fantasy*, not just polished lighting. Never use a scene that looks exciting but isn't part of playable content. Distinguish these assets:
- **Icon / small tile:** establishes identity, fantasy, principal verb, and dominant character/object at very small scale.
- **Sponsored thumbnail (16:9):** dramatizes a moment that actually happens; can test angle/emotion/action.
- **Experience detail thumbnails:** help players validate the promise and assess depth; show authentic features and updates.
- **Short-form clip:** demonstrates a complete exciting interaction and consequence quickly.
- **Update/event thumbnail:** answers 'what's new, and why should I return?'.

## A rigorous creative production workflow
1. Choose a factual hook: escape pursuer, surprise crafting outcome, player betrayal, multi-player chaos, decoration makeover, giant transformation.
2. Identify the **one action** that must be instantly readable. Action composition > clutter of 10 rare items.
3. Build 3 distinct compositions: close action/emotion, progress contrast, and social outcome. Avoid 3 tiny color variations.
4. Capture real gameplay references to prevent visual false promises.
5. Design for actual tile size and mobile readability: silhouettes, isolated contrast, intentional camera, minimal critical microtext.
6. Use a 2-second blind test: 'What is happening? What kind of game is it?'
7. Run measured distribution, inspect both play-through and downstream first-play bounce.
8. Archive assets and decisions; only then decide which concept to keep. Creative fatigue is a hypothesis to diagnose, not an excuse to change images daily.

## Useful creative structures (not universal rules)
- **Action + risk:** the avatar carrying a valuable object is almost caught.
- **Before/after:** small shabby room → spectacular customizable room, as long as customization exists.
- **Mystery → answer:** strange unopened object with legible consequence.
- **Power fantasy:** weak tool vs giant outcome when upgrades genuinely create that power.
- **Social spectacle:** two real players facing off over a steal, trade or racing moment.
- **Comedic physics:** credible absurd in-game collision, not AI-generated action the code cannot produce.

## Short video concepts: a clip is a tiny story
`First frame hook (result or danger) → action proof → reversal/reaction → payoff → optional clear invitation`. A 6–20 second clip can work well when the action is self-explanatory, but this is a creative heuristic, not a validated length requirement. Loop the final frame back to the first for aesthetic pleasure where appropriate, without deceiving viewers. Show genuine gameplay and use captions to clarify rather than falsify it.

**Example clip storyboard, any game:** 0–1s: 'Can I get away with this?' visually; 1–4s: risk and player decision; 4–8s: unexpected near-miss; 8–12s: payoff; 12–14s: title + authentic action. Production can require more or less time depending on genre.

## Diagnose creative by the *whole funnel*
| Outcome | Interpretation to test |
|---|---|
| Lots of clicks but high bounce | Untrue promise, wrong audience, poor first play |
| Low click rate, strong playtime | Game may be enjoyable but communicated poorly |
| Great first session, no return | Improve progression/social; creative changes alone unlikely |
| High video engagement, poor plays | Audience watched for entertainment, not interest in playing |
| Strong organic videos, weak paid ads | Paid audience/placement/creative mismatch; different context |

## Creative testing record
Maintain `asset_id, hypothesis, gameplay_reference, aspect_ratio, tested_platform, date, audience, exposure, click/plays, first-loop completion, early bounce, D1, decision, notes`. Avoid comparing creatives displayed to different audience cohorts as if it were a randomized experiment. Official Ads Manager can evenly distribute up to ten thumbnails within a campaign; still inspect differences and small samples.

## Distribution assets beyond Roblox
- TikTok / Reels / Shorts: film authentic hook with in-game footage; use platform-appropriate captions and disclose paid creators.
- YouTube: devlog with clear theme, '100 days building X' only if it genuinely documents the period, challenge videos with stakes, update showcases.
- Creator materials: stable game link, 10-second explanation, clipable moments, permission to capture/monetize gameplay, media kit.
- Roblox group or owned community: clear changelog, votes, screenshots and next update plan; no spam.

## Standards and copyright
Roblox authentic-style gameplay imagery is ideal when it represents real actions. Never copy another game's distinctive thumbnail, brand, artist work, assets or presentation wholesale. Do not promise cash, Robux or paid outcomes that aren't available. For paid posts, make sponsor disclosure unmistakable under relevant legal and platform rules.

## Pre-launch creative audit, six questions
1. Would a stranger correctly identify what they do in the first minute?
2. Is the hero action actually possible in the shipped experience?
3. Does the visual work on a small phone?
4. Is the asset meaningfully different from obvious competitor images?
5. Can the first 10 seconds of gameplay fulfill the implied fantasy?
6. Can we learn something from testing this distinct hypothesis against alternatives?

## October 2026: do not confuse Home thumbnail personalization with Ads Manager
[Roblox's thumbnail personalization documentation](https://create.roblox.com/docs/production/publishing/thumbnails) says **2–5 active Home Page thumbnails** engage algorithmic personalization by audience segment. It reports **qualified PTR**, not raw CTR, and in a Roblox-reported test drove an average +8.5% increase; your outcome is not guaranteed. Keep multiple genuinely different authentic thumbnails active and monitor segment performance, especially around updates. **Ads Manager** is separate and allows up to ten sponsored creatives per campaign with paid-impression reporting. Read [Chapter 16](16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md) to avoid mixing test methods.


---

> Source: [07_Deep_Research/06_CONTENT_AND_CREATOR_MARKETING.md](07_Deep_Research/06_CONTENT_AND_CREATOR_MARKETING.md)

# Organic content, influencers, YouTubers, TikTok and creator collaborations
**Sources:** [Roblox share links/attribution](https://create.roblox.com/docs/production/promotion/share-links), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [FTC endorsement disclosures](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers), [How To Market A Game](https://howtomarketagame.com/). The YouTube/TikTok tactics here are operating hypotheses, not verified platform algorithm formulas.

## Content cannot manufacture a fun gameplay loop
A game with demonstrable skill, drama, humor, discovery, customization or social friction offers repeatable *stories*. A marketing strategy should reveal those stories to the audience that wants them. If every clip needs fake reactions or shots of nonexistent gameplay, repair design before mass content production.

## The 4 content channels
**Developer channel:** transparent devlogs, design problems/solutions, behind-the-scenes, prototype polls, milestones. Strength: trust and warm early followers; weakness: fellow developers may not be customers.

**Gameplay short-form:** visually self-explanatory action, competitive highlights, satisfying loops, funny fails. Strength: can reach players rather than creators; weakness: views rarely convert automatically to active users.

**Creator coverage:** established Roblox creators play a real, clipable version for their audience. Strength: trusted recommendation and visible social proof; weakness: content can attract mismatched audience; paid coverage is not guaranteed growth.

**Player-made content:** users voluntarily share runs, builds, collections, records, trades or roleplay. Strength: scalable authentic word-of-mouth; weakness: requires a game that creates shareworthy moments and appropriate community rules.

## Creator outreach system (repeatable)
1. Select creators whose *audience plays games like yours*. Don't choose solely by follower count.
2. Study 3 recent relevant videos and note their formats: challenge, horror reactions, tutorials, building, friendly competition, roleplay. Don't pretend to have studied unexamined videos.
3. Create a small outreach list: `creator, platform, average relevant views, content fit, contact policy, idea, proposed reward/payment, status, link, tracking_source`.
4. Contact professionally and briefly, with playable link, 10-second hook, one unique challenge idea, clear disclosure of financial relationship, no guarantee of scripted praise.
5. Supply one-page creator kit: tested game link, what is fun, controls, where to find filming moments, asset rights, support contact, embargo if any, and a *unique Roblox share link* for attribution.
6. Avoid fake promises about views or pay-per-play; agree on deliverables and usage rights before payment. Use transparent invoices/contracts where appropriate.
7. After release, track views, share-link arrivals, actual plays, loop completion, D1 cohort and audience feedback. A million views with poor retained players is still weak user acquisition.

## Campaign formats creators can actually turn into stories
- **Challenge:** race to complete a meaningful in-game objective; success and failure both entertaining.
- **Social sabotage/cooperation:** a friend affects the outcome in a fair, legible way.
- **Discovery:** find a strange collectible, event or secret with a real reveal.
- **Skill improvement:** novice vs experienced player attempt or time trial.
- **Customization flex:** a creation, character or base transforms from plain to impressive.
- **Community event:** creator hosts a controlled competition or creative showcase with clear rules and no harmful pressure.

## Organic distribution planning, not spam
One good update can produce: short trailer, 2–3 separate interesting clips, creator challenge pitch, player clip contest, Roblox event listing, patch notes with visuals, community Q&A. Repurpose *different angles* rather than copy/paste captions to every community. Respect subreddit, Discord, TikTok and Roblox promotional rules.

## Attribution: track audience, not vanity metrics
Roblox share links support unique trackable campaigns and optional LaunchData; make a different link per creator, organic account, social platform or post series. Use them for actual visits and downstream cohort analysis. Do not assume all views click, all clicks start, or all starts retain. Optionally give a small, fair welcome cosmetic if legitimately supported and compliant; an in-game reward must never be fake or misrepresented.

## Influencer business risks
**Misaligned reach:** broad gaming audience not interested in your exact genre. **Bought/shallow engagement:** fake likes or off-platform giveaway participation. **Operational mismatch:** huge traffic arrives while server/save system fails. **Creative mismatch:** creator only films the rare endgame while new players experience 10 minutes of menus. **Legal/ethical:** undisclosed sponsorship or misleading endorsements. FTC guidance says material connections, including free valuable perks, should be clearly disclosed within the post/video, not only hidden in the description. Rules vary by jurisdiction; treat FTC as a key U.S. example rather than universal legal advice.

## Better than 'pay a giant YouTuber'
Start with a few smaller creators whose community enjoys the exact core fantasy. Use distinct tracked links. Compare **cost per retained/activated new player**, not cost per follower or CPM of raw video views. A smaller honest video can outperform a large irrelevant one. Treat creator outreach as a two-way editorial collaboration rather than forcing positive reviews.

## Example collaboration one-page brief
**Game:** 1 sentence. **Audience:** specific. **Unique hook:** a moment playable by a new user. **Creator's story:** title idea and challenge, not scripted opinion. **Access:** public link/test access, device support, known issues. **Deliverable:** format, duration window, number of posts. **Disclosure:** conspicuous sponsorship. **Tracking:** share link slug and schedule. **Payment:** negotiated fixed fee + rights and due date. **Success:** played/activated/returning cohorts. **Fallback:** contact when servers have issues. **Usage:** whether you may repost their footage with attribution.


---

> Source: [07_Deep_Research/07_LIVEOPS_OPERATING_SYSTEM.md](07_Deep_Research/07_LIVEOPS_OPERATING_SYSTEM.md)

# LiveOps operating system: running a game after launch
**Official references:** [LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials), [LiveOps planning](https://create.roblox.com/docs/production/game-design/liveops-planning), [Content updates](https://create.roblox.com/docs/production/game-design/content-updates), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [Configs](https://create.roblox.com/docs/production/configs), [Experiments](https://create.roblox.com/docs/production/experiments).

## What LiveOps actually is
Not just a weekly update with a new currency. Live operations includes reliably operating the live experience: observing player behavior, collecting feedback, shipping relevant content, handling bugs, supporting communities, balancing economies, communicating changes, evaluating outcomes, and repeating sustainably. Roblox describes four components: content cadence, major updates, QoL improvements and bug fixes. A great launch without a sustainable way to extend the fantasy eventually exhausts content; a bad launch with weekly cosmetics doesn't create fun retroactively.

## Three distinct update layers
**Maintenance:** saves, anti-cheat, mobile/controller controls, performance, exploit patch, data migrations, player reports, fairness issues. Mandatory before marketing scale; can beat flashy content in long-term value.

**Content cadence:** extend existing systems cheaply: new vehicles, maps, fish, quests, decorations, weapons, pets, missions, cosmetic sets. Ideally build a *content pipeline* rather than hand-author every feature. A 'new egg' that requires rewriting major modules is a production architecture problem.

**Major expansion:** changes what players can do or how they interact: new game mode, trading, guilds, cooperative bosses, complex skills, world expansion, creator tools. Expansions should earn development cost and help at least one target cohort. More features do not automatically mean higher quality.

Roblox notes many games release content cadence updates around **two weeks to one month**, and suggests keeping a cadence release under roughly three weeks' effort for sustainability. These are examples/recommendations, not an obligation for solo developers.

## The event design brief, mandatory fields
- **Player value:** What unusual play, spectacle, discovery or expression is new?
- **Audience:** first-time, midgame, endgame, returners or community; which users are underserved?
- **Behaviour:** What action should the event make enjoyable? How does it connect to the normal loop?
- **Duration:** long enough for normal schedules and devices, not predicated on staying online all day.
- **Reward:** fair and predictable value; special cosmetic or event-specific resource; transparent odds where random.
- **Economy:** resource influx, sinks, unexpected stockpiling/price inflation, permanent progress consequences.
- **Comms:** teaser, event page, opt-in notification, in-game display, reminder, follow-up.
- **Operations:** timezone, launch/stop controls, rollback plan, data migration and owner.
- **Measurement:** participation, drop-off, average loops, return rates, payer vs free cohort, complaints, post-event retention.

## The LiveOps pipeline: T-14 to T+14 example
**T-14:** choose measurable goal, draft event concept, compare economy sources/sinks; plan time/size and analytics. **T-10:** asset work, data/event design, technical tests, player feedback poll. **T-7:** publish eligible event page; give community a clear honest reason to RSVP; create teaser; if using Roblox off-platform featuring, check current submission timing/criteria. **T-3:** QA mobile/console, load, server performance, rollback, economy exploit tests; finalize assets and capture. **T-1:** announce exact timing and requirements; ensure all features togglable through configs. **T0:** roll out, monitor telemetry and community reports. **T+1:** review crashes, drop-off, economy inflation, direct complaints; hotfix. **T+7:** compare pre/during/post normalized cohorts. **T+14:** postmortem, preserve good reusable systems, archive event.

This example is adjustable. Don't create advance hype if the feature isn't ready. Never let an arbitrary content calendar force broken patches.

## Choose events with a design taxonomy
- **System remix:** familiar actions have altered rules for a few days; strong because it costs fewer new assets.
- **Collaborative milestone:** players cooperate toward a clear goal; risk is that late joiners feel irrelevant. Include individual progress and clear rules.
- **Competition:** fair time trial/tournament for mastery; risk is exploit/latency/unequal stats. Use divisions or normalization if needed.
- **Collection hunt:** unique items found through normal play; risk is misleading rarity/exhaustion and unfair offline-time pressure.
- **Creative contest:** players create and exhibit; risk is content moderation overhead, judging transparency.
- **World event:** a visible dramatic encounter or environment transformation; risk is server performance/load and timezone exclusion.
- **Narrative chapter:** advances story and introduces mechanics; risk is costly one-and-done content.
- **Community milestone:** celebrate gameplay achievements; avoid artificial purchased engagement.

## Economy risk controls
Roblox's economy guide emphasizes currency sources/sinks and expected-value modeling. Estimate resource creation per event attempt × attempts × eligible players, break out new and veteran players, and assess the effect of event multipliers. Consider an isolated event currency and capped rewards when appropriate so temporary rewards don't permanently collapse core prices. Check edge cases (parallel claims, rejoin, exploit scripts, server rollbacks).

## Re-engagement tools: precise limitations
**Events & Updates:** Roblox event listing on experience page, opt-in event reminders, public event detail link. The official docs currently describe up to 10 ongoing/upcoming events, update announcements at most once every three days, max 60 characters, and eligible event featuring submissions. Verify current eligibility/RSVP rules rather than assuming featuring.

**Experience notifications:** opted-in users **13+**, personalized moments (e.g. player's project finished), not generic deceptive ad spam. Roblox docs mention minimum 100 visits, opt-in and rate limits including one notification per user per day from a game; delivery is not guaranteed. Use them for actual user-relevant triggers rather than false time pressure.

**Configs:** server-side runtime feature flags/values can support event activation or safe rollback without new publication. Changes must be designed and tested; do not use client input as trusted reward grant.

**Experiments:** causal A/B tests for onboarding, progression, pricing and other controlled configs, generally 14–60 days under current docs. Small games often lack power for fine-grained treatment effects; rely on qualitative tests and simple cohorts when underpowered.

## Event postmortem that actually improves future work
Record predicted vs realized: signups/RSVPs, event start attendance, eligible participation, percent completing first event action, normal core-loop activity changes, economy resource creation vs sinks, complaints/bug count, game crash and latency, payer/non-payer experience, D1/D7 among visitors and pre-event matched cohorts. Distinguish an event-driven acquisition spike from sustained retention. Then make one concrete change to your process (e.g. start QA sooner, smaller reward pool, better first event task, fewer repeated notification pushes).

## Sustainable cadence for a tiny studio
Use two alternating lanes: **stability/quality** and **content/expansion**. Keep one small backlog of reusable templates (items/maps/cosmetic themes), plus one longer feature lane. Automate routine asset generation, release checklists and smoke tests. During exams, illness or burnout, release a truthful QoL patch rather than promising an enormous event. A sustainable four-week roadmap often beats frantic weekly crashes.

## Conditions where LiveOps is not the answer
If newcomers do not understand the first action, fix FTUE; if action itself is boring, redesign; if currency resets, fix saves; if players dislike a paywall, don't sell a bigger pass. LiveOps extends something worth doing. It cannot substitute for finding the fun.


---

> Source: [07_Deep_Research/08_COMMUNITY_SOCIAL_REFERRALS.md](07_Deep_Research/08_COMMUNITY_SOCIAL_REFERRALS.md)

# Community building, social game design, referrals, events and reactivation
**Primary sources:** [Player invite prompts](https://create.roblox.com/docs/production/promotion/invite-prompts), [Share links](https://create.roblox.com/docs/production/promotion/share-links), [Experience events](https://create.roblox.com/docs/production/promotion/experience-events), [Experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [Self-determination / relatedness research](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/).

## Social is not 'a Discord server and an Invite Friends button'
People invite friends for a **specific shared outcome**. Possible reasons: play together, compete on fair terms, trade, show off a build, help each other overcome an obstacle, stage a prank without abuse, participate in an event, or have a relaxing place to hang out. The game should still have a solo path unless meaningful simultaneous co-play is central to the product's promise.

## Social loop types
- **Cooperative production:** friends produce or transport more effectively by coordinating roles. Check that solo players aren't rendered helpless.
- **Friendly competition:** leaderboards/records/races; require rules, fair skill comparisons and anti-cheat.
- **Spectatorship/status:** rare item is visible and interesting, but not disruptive or humiliating to others.
- **Trade/negotiation:** user-generated exchanges; server-authoritative ownership and reversibility rules prevent duping/scamming.
- **Co-creation:** builders perform for each other; creates endless soft content but needs tools and moderation.
- **World events:** people see the same change and share the story; consider event scaling on low-population servers.

## Natural invitation timing
A person just achieved something worth sharing, found a challenge requiring a partner, or unlocked a mini-game with a friend option. Prompt only where the inviter understands the value. Roblox's official invite APIs support customized invite text, recipients and optional LaunchData, plus a Friend Invite Reward System. Check eligibility with SocialService; don't spam the prompt at spawn or at every interaction.

## Referral rewards without manipulation
Rewards can encourage exploration, but should not pressure users into coercing friends. Make both inviter/invitee value truthful, moderate, and not a condition for basic progression. Limit repeated farming with server-authoritative validation, not just client counters. Avoid hidden conditions or rewards that push players into buying items.

## Community content calendar
**Weekly:** one piece of useful progress communication (build peek, patch fix, interesting player spotlight) and a feedback question tied to a decision. **Monthly:** one show-and-tell event or playtest if the community likes them; not compulsory. **Major update:** advance communication, creator previews, patch notes, event page, postmortem recap. Match pace to what you can actually ship.

## Separate feedback types
- **Bug reports:** reproducible steps, device, timestamp, impact, frequency, server ID if available.
- **Feature request:** desired outcome/problem, not automatically the user's suggested implementation.
- **Sentiment:** frustration, delight, boredom, confusion; ask what prompted it.
- **Behavioral evidence:** actual funnel/retention/economy differences; not a replacement for interviews.
- **Safety:** abuse/scam/content complaints; handle quickly and privately, under platform rules.

## Lapsed-player experience
Returning after weeks can be intimidating if prices/quests/maps changed. Design a soft 'what's new' entry: one meaningful new goal, a quick reminder of current progress, optional reorientation, no mandatory shopping pop-up. Personalized notifications (opted-in and 13+) can point to real progress or content. Segment lapsed from genuinely new users in campaigns; the two groups have different friction.

## Social analytics that matter
Intentional co-play days, percent of sessions with a friend, invitation prompt shown → invite sent → invite accepted → player completed first loop, new vs returning referral cohorts, trade satisfaction and safety incidents, participant time with vs without friends. Be cautious about causation: engaged users may be more likely to invite friends even if invites themselves did not cause their engagement.

## Manage without burnout
Set communication expectations, moderation roles, escalation paths and response windows. Community tools should respect user privacy and age rules. Publishing personal profiles, private messages, direct personal identifiers, or offering off-platform age-restricted services can create serious safety issues. For younger audiences, prefer platform-supported social tools and human moderation practices.


---

> Source: [07_Deep_Research/09_ANALYTICS_GROWTH_DIAGNOSTICS.md](07_Deep_Research/09_ANALYTICS_GROWTH_DIAGNOSTICS.md)

# Growth analytics and experimentation: detecting what is wrong and what to fix
**Primary:** [Analytics overview](https://create.roblox.com/docs/production/analytics), [Analytics dashboard](https://create.roblox.com/docs/production/analytics/analytics-dashboard), [Funnels](https://create.roblox.com/docs/production/analytics/funnel-events), [Acquisition](https://create.roblox.com/docs/production/analytics/acquisition), [Retention](https://create.roblox.com/docs/production/analytics/retention), [Experiments](https://create.roblox.com/docs/production/experiments), [Performance analytics](https://create.roblox.com/docs/production/analytics/performance).

## A metric is a question, not the goal of game design
**DAU** tells you how many distinct people play per day, not whether they're happy. **Session time** can be satisfying engagement or merely waiting/AFK. **Retention** shows return behavior, not the exact cause. **Revenue** can be positive without the economy being fair or sustainable. Combine metrics with observation and player explanations.

## Instrument a generic experience
Every game should have a clearly named first-session funnel that matches *its actual core loop*: `join_started → world_loaded → first_input → first_meaningful_action → first_outcome → first_reward_or_progress → loop_repeated → session_exit`.
For non-reward games, rename `reward_or_progress` to `first_storybeat` or `first_creation`. Add progression: `starter_goal_set → first_upgrade → next_area → first_advanced_action → midgame_milestone`. Add shop: `opened_shop → viewed_offer → attempted_purchase → receipt_confirmed` but avoid logging purchase outcomes incorrectly. Roblox's official funnel system uses AnalyticsService funnel APIs and user-friendly steps.

**Every event** should have: event_name, player identifier handled securely inside platform, timestamp, stage/zone, platform/device, version/build number, variant where applicable. Use standardized fields and avoid personally identifying/sensitive freeform data. Debounce duplicate transitions; test in a real published environment before believing reports.

## Key retention cohorts
D0 first play; D1 second-day return; D7 seventh-day return; D30 thirtieth-day return. Roblox reports cohort-based views and rolling windows; always check the dashboard's actual definition, denominator and timezone. D1 low often points toward weak introduction/promise or first engagement; D7 low may reflect progression depletion; D30 low may reflect long-term goal exhaustion, but these are hypotheses, not guaranteed diagnoses.

## Acquisition splits you need
Home recommendation vs Search vs Sponsored vs off-platform share links vs friends/social vs events; new vs recently active vs resurrected; mobile vs PC vs console; key language/region; first gameplay version; payer vs non-payer (for relevant outcomes). Never use blended average as proof a specific campaign worked when traffic composition changed.

## Core diagnostic trees
**Low acquisition:** check metadata relevance and creative play-through, source mix, eligibility and search. **High early exits:** instrument join/load/controls/action; observe novice recording; audit performance. **Low repeat:** check action variety, wait time, payoff pacing, perceived agency. **Low D1 despite good FTUE:** show visible next-session goal and returner experience; test two versions. **Low D7:** inspect progression stage distribution, mastery opportunities and freshness. **Monetization issues:** shop view-to-purchase funnel, willingness-to-pay interviews, offer trust, economy sinks, payer vs free retention. **Event failure:** compare actual participant cohorts, not just total DAU spike.

## A/B testing: distinguish causal evidence
Roblox Experiments currently supports in-game and matchmaking tests and requires active config keys; docs specify experiments lasting 14–60 days and minimum detectable effect estimates. **Small samples produce high uncertainty.** One weekend with 200 players may be enough for qualitative insight, not a reliable 1-point D1 uplift test. Predeclare primary metric and a harm guardrail. Avoid trying 20 changes simultaneously; seasonality and acquisition mix can confound before/after comparisons.

**Example test:** New tutorial A vs B. Primary: first meaningful loop completion rate. Secondary: early bounce, D1, mean session time. Guardrails: mobile performance, error and stuck-player rate. Mechanism: A invites immediate action; B starts with text screens. Interpretation: if A improves completion but lowers D1, examine longer-term player expectations instead of shipping unconditionally.

## Beware of survivorship and selection bias
A player who bought a pass may play more *because they were already more engaged*, not because the pass created engagement. Co-play correlates with retention but self-selection can matter. Paid traffic might appear low quality because targeting differs. An update DAU spike may be just extra ads. When assigning a cause, use randomized experiments when possible or compare carefully matched cohorts, alongside interviews.

## Practical seven-metric weekly scorecard
1. New unique players by acquisition source.
2. First-play bounce, split by device/source.
3. First-loop completion and median time-to-first-outcome.
4. Second-loop attempt and voluntary restart.
5. D1/D7 cohorts by version and source.
6. Social/co-play or feature engagement aligned with the actual fantasy.
7. Error/crash and payer trust indicators (purchase success, complaints) alongside contribution revenue.

Run a short written review: 'What moved?', 'Was it a cohort mix change?', 'What behavior explains the move?', 'Which test is smallest?', 'What is the stop condition?' Avoid building a giant dashboard with no decisions attached.

## Funnel mathematics, with a caveat
Suppose 1,000 entrants; 700 load; 420 act; 210 complete the first loop; 120 try a second; 40 return D1. Then step-wise conversion rates are 70%, 60%, 50%, ~57%, ~33% (return rate denominator matters). Total first-loop activation = 21% of entrants. These are **illustrative values only**. Distinguish conditional step rates from absolute rates. For an event that can be skipped or repeated, a simple linear funnel may misrepresent behavior.

## Data quality checklist
Versioned event schema; sample events checked by live session; no events duplicated on reconnect; single source of truth for currency/purchase outcomes; stage-specific funnel definitions; cohorts not mixing newly acquired with returners; timezone known; retention sample sizes visible; suppressed/small demographic groups not overinterpreted; platform outages and campaign dates annotated.


---

> Source: [07_Deep_Research/10_ECONOMICS_ROI_ADS_AND_FORECASTING.md](07_Deep_Research/10_ECONOMICS_ROI_ADS_AND_FORECASTING.md)

# Game business math: acquisition economics, paid campaigns and lifetime value
**Primary sources:** [Roblox Ads Manager metrics](https://create.roblox.com/docs/production/promotion/ads-manager), [Roblox monetization analytics](https://create.roblox.com/docs/production/analytics/monetization), [Roblox economy balancing](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Roblox analytics](https://create.roblox.com/docs/production/analytics).

## Define the units before doing math
**Impression:** sponsored tile shown. **Click:** user clicks tile. **Play:** Roblox campaign-reported start of a session; not necessarily a new unique player. **New user:** distinct account first joining. **Activation:** a design-specific meaningful event (first full loop, first creation), not a platform-wide universal definition. **Retained user:** from a specific cohort returns within the selected retention convention. **Gross Robux spend:** Robux users spent on purchases. **Developer proceeds:** what developer earns after platform mechanics and applicable accounting; not necessarily equal to gross spend. **Cash proceeds:** conversion/out-of-pocket values where allowed. Keep them separate.

## Acquisition funnel formulas
- `CTR = clicks / impressions`
- `click_to_play = attributed_plays / clicks` (note attribution windows may differ)
- `PTR = plays / impressions` for chosen channel and platform-defined variant.
- `CPP = ad_spend / ad_attributed_plays` (Roblox Ads Manager directly reports CPP).
- `CPNU = ad_spend / paid_new_unique_players`, if available.
- `activation_rate = activated_new_players / new_players_with_observable_eligibility`.
- `CPA_activated = ad_spend / activated_new_players`.
- `payer_conversion = paying_users / eligible_unique_users`.
- `ARPDAU = revenue / DAU` for the appropriately defined currency/time window.
- `ARPPU = revenue / paying_users`.
- `D1 = cohort_users_who_return_on_D1 / eligible_D0_cohort`.
- `D7 = cohort_users_who_return_on_D7 / eligible_D0_cohort`.
- `ROAS = campaign_attributed_earnings_USD / campaign_spend_USD` (only after valid conversion; Roblox campaign value and attribution rules apply).
- `blended_CAC = total_acquisition_spend / acquired_unique_players` with a clear spend/source policy.

## LTV without magical multipliers
`Cohort observed value through day 30 = total net attributable developer contribution from an acquired cohort during D0–D30 / unique acquired users in the cohort`.
One can estimate longer periods, but uncertainty rises sharply for young games. Use observed time windows and label any modelled 'day 90 LTV' as projection. Do not treat anecdotal D1 as proof that a campaign will recover ad spend. You need assumptions for revenue by age of cohort, active days, conversion, expenses and changes in game design.

### Cash-flow sanity example (all fictional)
Imagine ad spend of **$30 USD** and 600 *new unique* players = **$0.05 CAC**. If cohort contribution after 30 days is **$0.03 per acquired player**, then total contribution = $18 and day-30 ROAS = **0.6**, meaning not recouped within 30 days. A further $0.02 projected would reach $30 (ROAS 1.0), but only if supported by evidence, not wishful thinking. For Roblox, convert appropriately and *never* value every Robux earned at an unverified or arbitrary USD exchange rate. Campaign objectives/reporting may include Creator Rewards and in-game ads, as documented, and exclude some subscription revenue.

## How to budget when you have no data
Stage 1: spend nothing or a very small capped test, recruit friends and relevant testers, instrument. Stage 2: limited acquisition experiment to estimate early bounce and activation. Stage 3: if activation, cohorts and integrity look healthy, increase in controlled steps with a cap you can afford to lose. Stage 4: compare actual source/creative cohorts, and stop if marginal cost of quality players exceeds conservative observed value. Don't borrow money expecting a 'viral spike'.

## Opportunity cost matters
A developer hour spent adding a monetization frame could instead fix a broken movement input or spawn an event. Rank tasks by expected player value and confidence, not simply estimated Robux revenue. ROI for your own time can be estimated as `incremental net value / (development hours × realistic opportunity cost)` but such figures are usually speculative until tested.

## Forecasting error bars
Run three scenarios: conservative (weak return), base (observed trajectory), optimistic (good but evidence-based). For each: cohort size, activated %, D1/D7, revenue by cohort age, player-acquisition cost, content-maintenance cost, platform fees/conversion, downside. Record assumption owner and evidence link. Update the forecast monthly rather than claiming guaranteed profit.

## Example sensitivity table (hypothetical, not benchmark)
| Metric | Case A | Case B | Why it matters |
|---|---:|---:|---|
| 1,000 paid-new users | 1,000 | 1,000 | Same acquisition volume |
| Cost per new user | $0.04 | $0.04 | Same budget = $40 |
| First-loop activation | 20% | 45% | Better experience reaches more players |
| D1 cohort return | 6% | 15% | Better early satisfaction / next-session pull |
| Day-30 contribution per paid user | $0.02 | $0.06 | Net value hypothesis |
| Total day-30 value | $20 | $60 | B has ROAS 1.5 before additional overhead |

The table does **not** imply doubling retention automatically triples earnings; values are freely chosen to teach decision discipline.

## Source-of-truth monetary ledger
Keep accounting fields: `date, ad_account, game, campaign, objective, credit_spend, fiat_spend, conversion_assumption, attributable_plays, new_users, activated_users, D1, D7, attribution_window, observed_cohort_proceeds, net_operating_cost, confidence, notes`.

**Never do this:** convert a Roblox ad cost in credits to a fake '$0.003 per Robux' without validating rate/timing. The Ads Manager UI and DevEx rules change; account for current rates, taxes/fees and the fact paid Robux/ad credits and earned Robux are not identical.


---

> Source: [07_Deep_Research/11_BUILDING_A_GAME_PRODUCTION_QA.md](07_Deep_Research/11_BUILDING_A_GAME_PRODUCTION_QA.md)

# Building a game: production method, architecture, QA, publishing and release controls
**Primary:** [Roblox Prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Performance optimization](https://create.roblox.com/docs/performance-optimization), [Security tactics](https://create.roblox.com/docs/scripting/security/security-tactics), [Publishing games](https://create.roblox.com/docs/production/publishing/publish-games-and-places), [Rojo](https://github.com/rojo-rbx/rojo), [Wally](https://github.com/UpliftGames/wally), [ProfileStore](https://github.com/MadStudioRoblox/ProfileStore).

## End-to-end stages
**Discovery:** audience, fantasy, competitor research, core-loop hypotheses, vertical-slice risk list.

**Preproduction:** paper/studio prototype to find fun; choose scope; select art language and device plan; design first-action onboarding; write a one-page GDD and objective acceptance criteria. Don't spec 30 systems before proving one.

**Vertical slice:** one genuinely playable loop, one reward/goal, one example upgrade, readable UX, reliable save state, clear failure/retry. Show externally and learn.

**Production:** expand data-driven content, durable economy, quests, social features, monetization, cross-device controls, localization, quality. Add runtime configs, analytics and test coverage before complexity compounds.

**Release candidate:** two full clean-room device playtests; save/load across servers; receipt idempotence; performance budgets, moderation compliance, metadata screenshots, marketing tracking, incident procedure.

**Launch:** small observable audience, monitor error/retention/funnels, prioritized hotfixes, increment distribution only when healthy.

**LiveOps:** operating cadence, economic safety, events, community feedback and growth experiments.

## Scope-control principles
- **One mechanic at a time:** know which design question the implementation answers.
- **Vertical slice before content volume:** 1 good item/tool/map before 100 clones.
- **Reusable data-driven systems:** define content in tables and templates; costly to update every individual prefab manually.
- **Performance as a design constraint:** mobile-friendly interactions and geometry from day one.
- **Source/logic ownership:** clearly distinguish code that lives on the server vs client, authored UI/asset instances, and feature flags.
- **Definition of done:** playable, instrumented, tested on relevant devices, failure paths, no data corruption, rollback documented.

## Client-server trust
Roblox explicitly warns that exploiters can trigger remotes and proximity prompts, alter local state and network ownership. The server must validate prices, distances, cooldowns, eligible items, ownership, trade outcomes, reward RNG, currency deltas and progression. Client is for interaction visuals and prediction, not final truth. Anti-exploit decisions should be threat-modelled per new feature.

**Purchases:** grants must handle repeated receipts safely, check ownership where appropriate, and preserve progress across disconnect/rejoin. Use careful session locking and data migration; ProfileStore is an available community library, not a substitute for actual design and tests.

**Live updates:** don't migrate persistent data with an ad-hoc script and no rollback; keep versioned data schema, test copies, recovery route and a support log.

## Player experience is affected by performance
Roblox documents performance through client FPS, client/server memory and join time; low mobile performance makes control feel less responsive. Test weak devices, not only a fast desktop. Watch first-join time, 30-minute memory accumulation, 60-FPS smoothness when feasible, NPC/server simulation cost, streaming and replication budget. Avoid designing an environment so asset-heavy that users leave before core action.

## Cross-platform QA matrix
| System | Phone | PC | Controller | Multi-player | Rejoin |
|---|---|---|---|---|---|
| First action | Touch target, camera | Mouse/key | Focus/glyph | Multiple spawns | Skip replay appropriately |
| Core action | No text-size overflow | Response timing | Bind/selection | Authoritative sync | State consistency |
| Inventory | Reachable taps | Drag/click | Focus order | Replication | Ownership persists |
| Save/economy | Intermittent connection | Standard | Standard | No dupes | No losses |
| Purchases | Overlay safe | Receipts | UI focus | No double-grants | Idempotent |
| Event | Can see timer | Full VFX | Interact | Server consistency | Missed/replayed reward |

## Regression smoke test for every update
Start with fresh player; complete first action; complete one full loop; buy/test upgrade; exit/rejoin; check saved state; simulate double claim; test lack of currency; check UI and cutscene precedence; check phone/PC/controller; check social interactions with two clients; verify config rollback; confirm basic analytics events occurred; observe error/server metrics. Keep this in a reusable test document, not in someone's memory.

## Studio/source workflow and libraries
- **Roblox Studio:** scene authoring and multiplayer device testing.
- **Rojo:** maps filesystem source to Roblox experience, compatible with VS Code/Git; particularly useful for AI-assisted code review and versioning.
- **Wally:** third-party dependency/package manager; audit pinned versions and licenses.
- **ProfileStore:** third-party session-locked player profile persistence, not for global leaderboards.
- **Git:** commit small testable diffs, avoid two agents overwriting same scripts; use rollback tags before risky data schema changes.
- **Roblox analytics / Experiments / Configs:** operational instrumentation and controlled releases.

## AI-assisted development workflow
Give coding agents a precise brief: current experience architecture, expected files/instances, input behavior, server authority, supported devices, scope exclusions, test cases, rollout flag, definition of done. Require a *before-state inventory* before major restructures. Ask for a focused change log, exact instances modified, migration risk, test results and unresolved issues. Evaluate actual Studio result, not optimistic status updates.

## Production risk register, prioritize by blast radius
Save corruption, paid purchase bugs, broken onboarding, console lockout, impossible progress state, crashing/slow join, unfair exploits, economy inflation, duplicated rewards, confusing UI, content-moderation violations, assets with wrong rights, runtime network incidents. Assign risk owner and rollback plan for every critical category.

## Launch gate: ship only when...
A stranger can complete the intended first loop; returning users keep progress; all advertised features exist; principal purchases work correctly; no known high-frequency stuck-state; supported devices are usable; baseline analytics is validated; game maturity/compliance completed; community support path exists; emergency rollback is possible; the team can monitor initial sessions and fix critical issues.


---

> Source: [07_Deep_Research/12_AD_MONETIZATION_AND_FAIRNESS.md](07_Deep_Research/12_AD_MONETIZATION_AND_FAIRNESS.md)

# Monetization beyond Robux products: rewarded video, integrated ads and player trust
**Primary:** [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads), [Ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations), [Monetization foundations](https://create.roblox.com/docs/production/game-design/monetization-foundations), [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies), [Platform safety](https://create.roblox.com/docs/safety).

## Separate the models
**Gamepass:** one-time purchased benefit. **Developer product:** repeatable purchase; for rewarded video ads, Roblox explicitly requires the reward to be granted via an eligible developer product. **Subscription:** recurring benefit, requires sustained value. **Season pass:** timed, task-based free/premium progression. **Rewarded advertising:** player opts to watch a video to receive a clearly named reward. **Brand integration:** compensated brand placement/promotion, with specific platform disclosure and moderation rules.

## Rewarded video ad facts (2026 docs, eligibility changes possible)
- Ad duration roughly **6–30 seconds**, click-to-play opt-in; safe placement at natural pauses.
- Reward must be specific, meaningful, available via developer product, and **not randomized**; never promise Robux, never block required progression behind ad viewing.
- Official docs recommend benefits comparable in value to roughly **3–10 Robux**, not a revenue guarantee or mandatory price.
- Publisher: age 13+, ID verification, 2FA, good standing. Game: public/unrestricted, approved maturity questionnaire, and roughly **2,000 unique visitors per month**, among other eligibility rules.
- Ad serving varies by region/eligibility; client should check availability near the moment of showing an offer; server should grant valid receipt-based rewards.
- Metrics include ad opportunities, requested/filled, impressions, rewards, fill rate, EPM and opt-in; compare placements carefully.
- Show ads only to eligible users and observe PolicyService/Roblox restrictions; Roblox documentation says video ads only for 13+.

## Rewarded ad design that does not destroy retention
Good context: after finishing a level, a *voluntary* bonus supplies one additional attempt, cosmetic item or small resource grant. Bad context: surprise full-screen ad while being chased; character dies during video; random reward with hidden probabilities; gameplay locked behind ad view; broken completion grants. The player must know reward and conditions beforehand, and receive it after completion.

## Brand and immersive integrations
Custom sponsored content, brand portals and off-platform product placements can count as advertising even if they are creative in-world assets. Roblox's ad integrations page requires registration, labelling, review and standards compliance for applicable integrations. A brand asking you to add a billboard is not automatically exempt from disclosure. Check all platform policy and legal requirements before publishing.

## Monetization as economic design
The goal should be a voluntary value exchange. Monetizable benefits include cosmetics, capacity, personalization and convenience where appropriate. Avoid an early mandatory paywall that destroys the fantasy for free players; avoid presenting a price only after deliberately making the game unplayable. Measure post-purchase retention and complaints, not just conversion.

## Fair RNG
Random reward tables affect perceived fairness, session pacing, economy and monetization. Distinguish optional non-monetized random drops, directly bought random products and rewards from ads. Platform policy may restrict paid random items by age/location; verify current PolicyService and disclosure requirements. Rewarded video ad rewards **cannot be randomized** under Roblox's documented format.

## Economic impact of in-game ad rewards
Let `eligible_viewers × ads_per_viewer × reward_amount` approximate maximum generated currency. Compare this to normal earnings and intended price pacing; add sinks or smaller grants if the event drives inflation. If users are running videos instead of playing because rewards dominate, you're training people away from the actual core loop.

## A/B rollout and ethics
Test in small controlled groups where supported. Guardrails: D1/D7, negative feedback, average actual active engagement, payer conversion, reward errors, crashes. Monitor whether ads are offered equally appropriately; no misleading opt-in or false urgency. Test *value and placement* before scaling impression count.

## Rewards opportunity matrix
| Natural break | Possible ad reward | Why it might fit | Risk |
|---|---|---|---|
| Between levels | One replay token | Lets players retry skill game | Can trivialize challenge if overgranted |
| In crafting lobby | Fixed batch of materials | Clear value | Inflation, repeated farming |
| After building | Cosmetic paint | Encourages expression | Inappropriate as forced unlock |
| After a tough encounter | Small fixed booster | Eases frustration | Players feel pressured to watch |
| During fast combat | None | Avoid game disruption | Unexpected ad can create loss |

## Monetization health dashboard
Paying new users; payer conversion; spending per payer; free-player D1/D7; returning payer D1/D7; purchase funnel drop-off; refund/complaint sentiment; paid reward economy output; ad opt-in and completion; item sales by level; effective contribution (not raw gross spend). Correlations require interpretation. High spend by a tiny frustrated cohort is not a healthy long-term outcome.


---

> Source: [07_Deep_Research/13_PLAYER_MOTIVATION_AND_PLAYTESTING.md](07_Deep_Research/13_PLAYER_MOTIVATION_AND_PLAYTESTING.md)

# The science and practice of enjoyable gameplay: player needs, variation and playtests
**Evidence:** [MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/), [PENS](https://selfdeterminationtheory.org/player-experience-of-needs-satisfaction-pens/), [PENS/GEQ scale validation](https://doi.org/10.1016/j.ijhcs.2018.05.003), [Roblox prototyping](https://create.roblox.com/docs/production/game-design/prototyping), [Roblox core loops](https://create.roblox.com/docs/production/game-design/core-loops), [Sakurai game design channel](https://www.youtube.com/@sora_sakurai_en).

## One emotion, one action, one challenge
Define the primary emotion: triumph, suspense, absurdity, serenity, curiosity, pride, teamwork, creativity. For that experience list the observable player action, the changing world state, the tension point, and the feedback that confirms an outcome. MDA's insight is that code doesn't directly deliver emotion; it permits dynamics players experience as emotional outcomes. Example: a tight chase is not 'NPC follow()'; it requires fair pursuit, readability, meaningful escape paths and a clear near-miss.

## Player need test, not a fake 'dopamine' formula
**Competence:** controls responsive; objectives legible; failure causal; skill can improve. **Autonomy:** meaningful strategy/goals; multiple plausible routes or expressive decisions where genre calls for them. **Relatedness:** shared achievement and recognizable identity. Need satisfaction research is evidence of motivation and enjoyment, not proof that one exact reward schedule guarantees 'dopamine' or virality. Designers should not frame coercive engagement as a scientific necessity.

## Variable rewards vs meaningful uncertainty
Random rarity can create anticipation, but is only one form of variety. Alternatives: skill result, route outcome, social choice, opponent behavior, crafting combinatorics, creation showcase, procedurally rearranged obstacles, challenges to personal best. A game that is nothing but an expensive random reveal may sustain some collectors and bore players seeking agency. **Ask: if you remove the rare reward, can the player still enjoy the action?** This is a useful hypothesis test, not a law: incremental and pure-gacha audiences sometimes enjoy accumulation primarily.

## First-session affordances
The first affordance should read with little text: glowing interactable, obvious motion, a nearby safe first action, feedback after correct attempt. Stage additional teaching at points of need. A huge tutorial obscures the fantasy and hurts early play. Use progressively disclosed complexity for RPGs and creators, where 30-second comprehension of *all systems* is unrealistic.

## The 10-loop diary
With tester consent, record loops 1–10 and mark: time to beginning, action duration, involuntary waiting, meaningful choice, difficulty, clarity of consequence, visible reward/progression, emotional reaction, next voluntary attempt. Classify one of four failure causes: *never understood*, *understood but boring*, *had fun but exhausted novelty*, or *fun but blocked by bugs/performance*. These require different fixes.

## Playtest facilitation: do less talking
Tell players: 'Play as if I am not here. Please say what you expected and what surprised you. There are no right answers.' Avoid explaining objectives mid-test. Ask neutral questions: 'What do you think you can do here?', 'What happened?', 'Why did you choose that?', 'What would you try next?', 'Would you return tomorrow, and for what?' Don't ask 'Wasn't that cool?' or 'Should I add 100 new eggs?'. Observe actual behavior and record exact moments of uncertainty.

## Test across 3 cohorts
**Total novice:** doesn't know genre/UI conventions. **Genre player:** knows the loop but not the game. **Returning player:** has unlocked content and knows how to win. These players can disagree correctly. A veteran may crave speed while a beginner wants clarity; solve by paced disclosure or optional skip, not by treating one cohort as definitive.

## Playtest-to-decision worksheet
For every observed problem capture: user segment, reproducible timestamp, expected action, observed action, probable design cause, alternative hypotheses, smallest intervention, owner, test method, confidence. Prioritize **frequency × severity × confidence × expected cost**. A spectacular edge-case video bug may be less urgent than a silent common confusion affecting half of first-session testers.

## When simplicity wins
A cozy idle game may deliberately avoid high cognitive load; a pet collector may derive joy from anticipation and display; a roleplay sandbox may depend mostly on player-authored stories. Adding complex tactical choices because a designer read 'gameplay needs decisions' can hurt target audience. Evaluate an idea relative to its chosen emotional promise.

## Why polish still matters
Animations, camera, sound, UI, latency and physics are often *part of the action-to-feedback loop*. A tackle that should feel powerful but triggers 0.5 seconds late is design broken by execution. Distinguish decorative polish (shiny menus) from experiential polish (controls, readable threat, timely payoff). The latter is not optional even in a greybox.


---

> Source: [07_Deep_Research/14_LEGAL_SAFETY_POLICY_AND_TRUST.md](07_Deep_Research/14_LEGAL_SAFETY_POLICY_AND_TRUST.md)

# Trust, advertising disclosures, moderation, IP, age and platform policy
**Primary:** [Roblox ad integrations](https://create.roblox.com/docs/production/promotion/ad-integrations), [Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads), [Roblox safety](https://create.roblox.com/docs/safety), [Roblox experience notifications](https://create.roblox.com/docs/production/promotion/experience-notifications), [FTC influencer guide](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers), [Roblox discovery policy](https://create.roblox.com/docs/discovery). This is practical design guidance, not legal advice.

## Compliance is part of game design
A misleading ad, stolen title art, exploit-vulnerable currency, unmoderated user-generated text or inappropriate off-platform outreach can harm players, trigger moderation and destroy the business. Plan policy before launching ads, influencers, contests or random rewards.

## Key principles
- **Don't deceive:** never promise Robux, real cash or content that isn't in the game. A title/thumbnail must correspond to actual gameplay.
- **Disclose paid promotions:** compensated in-game brand assets must follow Roblox ad integration review/registration and labelling requirements. Paid creator posts must clearly state sponsorship under applicable platform/legal rules. In the U.S., FTC guidance covers free perks and non-cash compensation.
- **Age/geo eligibility:** Roblox provides PolicyService for region and age-specific restrictions, including ad eligibility, external links and paid random items. Use supported APIs and current policy for actual account-level rules.
- **Don't coerce:** rewarded videos are voluntary, may not block progression, and reward claims must be accurate and non-random.
- **Protect privacy:** avoid collecting children's off-platform contact details, birthdates, real addresses or messages as marketing leads. Follow Roblox community and age rules.
- **Respect IP:** copied competitor art/code/assets, unlicensed music, logos of real teams/players/brands or cloned thumbnails may expose you to takedowns. Use your own or properly licensed assets.
- **Secure the economy:** server-authoritative validation for currency, grants, premium entitlements, trading and progress. Don't expose exploit methods or prize-manipulation features.
- **Moderate communities:** contests and UGC need reporting/escalation policies; avoid encouraging harassment or targeted griefing.

## Giveaways and competitions
Write eligibility, rewards, exact dates, selection method, regional limitations and rules clearly. Do not imply an ordinary Robux or cash giveaway is endorsed by Roblox. Be especially careful with prizes tied to spending, random chance, sweepstakes or off-platform sharing because the legal and platform consequences vary. Safer alternatives: transparent skill events, cosmetic participation rewards, or in-game achievement recognition.

## Influencer campaign checklist
Material relationship disclosed in the video/post itself; deliverables and usage rights confirmed; truthful claims; trackable link; no fake view guarantees; no undisclosed pay-for-positive-review condition; creator audience appropriate; in-game reward not misleading; rules and creator agreements recorded.

## Crisis response
If a monetization grant fails, stop the offer, preserve receipts/logs, repair idempotency, make affected players whole where verified, post a clear message, and test before resuming. If a suspicious exploit corrupts economy, disable vulnerable feature via flag, preserve server evidence, hotfix validation and audit persistent profiles. If ad artwork violates policy, stop spend and replace with compliant creative, not a disguised duplicate.

## Review often
The Roblox policies, age-checking and advertising tools evolve. This is a snapshot from October 2026, not a permanent eligibility document. Before a paid launch, re-read the official linked policies rather than relying on saved numeric thresholds.


---

> Source: [07_Deep_Research/15_RESEARCH_AND_CASE_STUDY_ENGINE.md](07_Deep_Research/15_RESEARCH_AND_CASE_STUDY_ENGINE.md)

# The research engine: studying videos, competitors, marketing and LiveOps without being fooled
**Use:** repeatable process for any genre. Sources: [Roblox official design index](https://create.roblox.com/docs/production/game-design), [GDC talks index](https://gdconf.com/), [Game Maker's Toolkit](https://gamemakerstoolkit.com/), [How To Market A Game talks](https://howtomarketagame.com/talks-and-appearances/), [Tizzy channel](https://www.youtube.com/@TizzyRBLX12/videos), [MDA paper](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/).

## Tiered evidence
**A: platform primary** current Roblox Creator Hub or official policy, best for what functionality/rules exist. **B: peer-reviewed** game psychology/UX research, useful for mechanism but context-dependent. **C: direct practitioner talk** first-person account, valuable but biased and often hard to reproduce. **D: independently observed** timestamped gameplay, direct stats with date/source. **E: aggregator/commentary** secondary synthesis, useful lead but verify. **H: hypothesis** our idea awaiting experiments. Never label a speaker's public self-reported income as audited fact, and never label linked YouTube captions as personally watched if only summary/access exists.

## How to analyze a tutorial/video transcript deeply
1. Catalog URL, speaker, exact title, upload date, video duration, transcript access type (official captions / machine-generated / summarized / unavailable).
2. Extract each **claim** with its context (e.g. 'long tutorials reduce FTUE conversion').
3. Classify it: platform fact, psychological theory, observed case, creator anecdote, hypothesis, sales pitch, out-of-date.
4. Identify proposed **mechanism** (why it should cause the outcome).
5. Record **conditions/exceptions** (which genres, audience segments, devices, social settings).
6. Find corroboration/contradiction in Roblox docs, research papers, different creators and your own tests.
7. Translate to one actionable test: intervention, success metric, downside guardrail, falsification.
8. Do not redistribute full copyrighted transcripts without permission; store links plus original analytical notes.

## 10-question game case-study template
Who is it for? What fantasy is promised? What is the 0–30s experience? What verb is repeated? What makes repeated attempts different? What resources enter/exit? Why return tomorrow? Why invite friends? What monetization changes player decisions? How does its marketing promise connect to gameplay? Then list 3 strengths, 3 weaknesses and 3 hypotheses worth prototyping.

## 8-question LiveOps case study
What changed? Why was change needed? How much reusable content? What audience? How was event surfaced? What economy risks? What changed in player behavior? Did post-event retention persist beyond acquisition spike? If performance data isn't public, label 'unknown' rather than inventing improvements.

## 8-question marketing case study
Who was targeted? What creative promised? Which distribution channel? What source-qualified traffic arrived? What early bounce/activation occurred? Did players return? What did campaign cost (confirmed, not rumor)? Did it improve incremental developer contribution? Which result could be selection or seasonality bias?

## Library extension protocol
**Every new video/article/game** earns a record: stable source URL, accessed_at, publisher/creator, topic, evidence category, two-sentence original summary, claim(s), limitations, generalizable design rule, exception, experiment, relation to other indexed entries, freshness recheck date. Duplicate entries should point to the canonical record. Archive a quarterly changelog for Roblox changes to ad objectives, attribution, discovery, rewarded videos and notifications.

## A curriculum outside Tizzy
**Design theory:** Robin Hunicke / MDA; Raph Koster's *A Theory of Fun*; Mark Brown / GMTK; Masahiro Sakurai; design director talks at GDC. **Player psychology:** PENS research and validated surveys. **Practical Roblox:** official Core Loops / Prototyping / Onboarding / Analytics. **User acquisition:** Creator Hub Ads Manager and Discovery; Chris Zukowski for broad marketing methodology (do not blindly transpose Steam tactics). **Live services:** Roblox LiveOps planning / content updates / economy design. **Production:** official performance, security, publishing; Rojo, Wally, ProfileStore. **Feedback:** qualitative playtests, funnel cohort analytics and controlled experiments.

## Research anti-patterns
Never confuse confident speaking with evidence; selectively quote successful creators; assume a '7 secrets' video is an algorithm specification; treat a screenshot of estimated Robux as audited earnings; generalize a teen audience's playtime to all games; apply 2023 ads tutorials to 2026 without checking current tools; copy full scripts/asset IDs without permission; or use a single game to prove causality.

## Monthly knowledge review
Choose two high-stakes claims from the library. Check current Roblox docs for policy/product changes. Play two current games yourself and record what they *actually* do. Compare one pair of opposing design views. Run one new design or creative hypothesis test. Update source ledger with result, date, confidence and what would change your mind.


---

> Source: [07_Deep_Research/16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md](07_Deep_Research/16_2026_PLATFORM_UPDATES_THAT_CHANGE_STRATEGY.md)

# 2026 platform details that materially change strategy: check these first
**Verified as documented October 15, 2026; platform may change.** This file resolves frequently confused claims from older Roblox guru videos.

## 1. Home thumbnail personalization is a separate system from ad creatives
[Official Roblox Thumbnails](https://create.roblox.com/docs/production/publishing/thumbnails) says activating **2–5 Home Page thumbnails** triggers thumbnail personalization, which learns which image is strongest for different recommendation audiences on the Home page. It does not simply choose one globally. Dashboard reports Home impressions, qualified plays, qualified play-through rate and winning segment. Roblox reports that in a test the feature produced an average +8.5% improvement in qualified PTR; this is **Roblox's aggregate test claim, not a forecast for your game**. They recommend retaining multiple active thumbnails and testing new ideas at major updates.

In contrast [Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) allows up to **10 distinct sponsored creative thumbnails per campaign**. The two mechanisms should not be described as one A/B test or configured the same way. **Research action:** compare *Home thumbnail personalized QPTR* separately from *Sponsored campaign CTR / CPP / downstream activation*. Neither alone proves retention.

## 2. Creator Rewards replaced old Engagement-Based Payouts
[Creator Rewards](https://create.roblox.com/docs/creator-rewards) describes Daily Engagement and Audience Expansion reward types, including detailed eligibility and a 60-day holding period. [Deprecated Engagement-Based Payouts](https://create.roblox.com/docs/production/monetization/engagement-based-payouts) says the old program was replaced effective **July 24, 2025**. Do not advise 'Premium Payout farming' based on old tutorials. Current program rules may depend on active spenders, minimum time and audience definition; review latest framework before forecasting revenue. [Monetize Your Games](https://create.roblox.com/docs/monetize-experiences) and the Monetization dashboard provide current alternatives.

## 3. Roblox explicitly separates paid and organic ranking signals
[Discovery FAQ](https://create.roblox.com/docs/discovery-faq): engagement/retention/monetization from ad-acquired users do **not** directly enter Recommended For You ranking signals. Paid sources can help retrieval/discovery, but organic Home recommendation cohort performance controls organic ranking. A high budget does not buy a pass on a weak first loop.

## 4. New-game recommendations can begin immediately
The same [Discovery FAQ](https://create.roblox.com/docs/discovery-faq) says new games don't wait 28 days before consideration. Signals start from first-session PTR and bounce, then gradually include later play days. Don't wait for a mythical '30-day unlock'; equally, don't promise instant wide distribution because a few friends enjoyed the beta.

## 5. Sponsored goals and reporting evolved
[Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) currently names **Plays**, **Earnings (limited)** and **Engagement** objectives, with automated bidding, tailored audiences and detailed attribution; plays/earnings data can lag up to 48 hours, with accrual windows reaching 30 days. Older guides discussing exclusively CPM-bidding or obsolete 'user ads' should be reverified.

## 6. Analytics supports configs and deliberate experiments
[Experiments](https://create.roblox.com/docs/production/experiments) supports controlled tests with declared metrics, typically lasting 14–60 days, and [Configs](https://create.roblox.com/docs/production/configs) supports staged changes, targeted variants and live value updates. Don't change prices, balance and tutorial independently during one uncontrolled ad test then attribute the outcome solely to the thumbnail.

## 7. Events can be a legitimate distribution surface
[Experience events](https://create.roblox.com/docs/production/promotion/experience-events) provides public detail pages, RSVP/notifications, update announcements, event attribution, and selected off-platform featuring. The doc lists specific event limit and featuring eligibility details that can change. Make events worth attending, not empty countdowns.

## 8. Rewarded videos have strict rules
[Rewarded video ads](https://create.roblox.com/docs/production/promotion/rewarded-video-ads) has creator/experience eligibility conditions, opt-in requirements, fixed rewards via developer products, no random rewarded item, no forced progression, 13+ ad eligibility and reporting by placement. These are not generic unrestricted ad popups.

## 9. Creator-earnings headlines are not a typical creator's income
[Roblox platform monetization page](https://create.roblox.com/docs/monetize) highlights success of top creators, but this is a highly selected group. Do not use top-1,000 means or viral YouTuber screenshots to forecast a new developer's income. Use your cohort proceeds and actual campaign costs.

## Practical implication
Prioritize truthful creative → meaningful first action → low bounce → repeat enjoyment → returning cohorts → social repeatability → sustainable content and monetization. Use Home personalization, paid ads, events, Creator Rewards and content creators as *multipliers*, not substitutions for gameplay.

## 10. August 2026: reported real-time alerts, conditional configs and a practical Uplift Games case
[Roblox official August 24, 2026 article](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform) describes real-time performance alerts, experiment early-warning guardrails, improved segmentation and conditional configs. In a first-party interview, Adopt Me! developers described testing trading-matchmaking variables, discovering that friend-currency incentives encouraged spam, and catching a technical error with fish rendering during an event using crash/frame-rate signals. **Transfer lesson:** all design incentives can be gamed; instrument guardrails and preserve rollback. This is a real first-party-reported studio case, not an independently audited experiment. See `19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md`.


---

> Source: [07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md](07_Deep_Research/17_BENCHMARKS_CAUSALITY_AND_GAME_SUCCESS_MYTHS.md)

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


---

> Source: [07_Deep_Research/18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md](07_Deep_Research/18_NON_TIZZY_VIDEO_RESEARCH_PROGRAM.md)

# Beyond Tizzy: a reusable video and research curriculum for game creators
**Status:** Curated source index and structured research exercises. These creators/videos are **not presented as comprehensively transcript-analyzed**. Confirm URLs/titles and use the original material when making a precise attribution. Sources: [Roblox Creator Hub game-design index](https://create.roblox.com/docs/production/game-design), [GMTK](https://gamemakerstoolkit.com/), [GDC](https://www.youtube.com/@Gdconf), [Masahiro Sakurai](https://www.youtube.com/@sora_sakurai_en), [How to Market a Game](https://howtomarketagame.com/).

## Why study more than one design guru
Tizzy excels at commercially simple Roblox loop observation and iteration. But a transferable skill set also needs formal systems thinking, pacing, tutorials, game feel, UX, economy balancing, qualitative research, marketing, attribution, production constraints and honest postmortems. These disciplines often disagree; the disagreement is useful when it generates a testable question instead of a copied formula.

## Curriculum A: The mechanics behind fun
1. [Roblox: Core loops (official video)](https://www.youtube.com/watch?v=gkFKF9A-snY) — map interaction, repeated loop and progression engine. Exercise: diagram one existing game with arrows and write its smallest repeated action.
2. [Game Maker's Toolkit: How Games Use Feedback Loops](https://www.youtube.com/watch?v=H4kbJObhcHw) — positive reinforcement and balancing forces. Exercise: identify one snowballing and one stabilizing system in your economy.
3. [GMTK: How to Keep Players Engaged (Without Being Evil)](https://www.youtube.com/watch?v=hbzGO_Qonu0) — motivation, clear goals, anticipation and avoiding manipulative overreliance on habit. Exercise: remove daily prizes and see if players still voluntarily repeat.
4. [MDA original paper](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/) — mechanics yield dynamics yield experiences. Exercise: design backwards from the emotion 'I pulled off a clever comeback'.
5. [The Art of Game Design: A Book of Lenses](https://www.schellgames.com/art-of-game-design) — question-driven design rather than following a formula. Exercise: ask what problem your mechanic actually solves.

## Curriculum B: Teaching, accessibility and first play
1. [Roblox: Onboarding techniques](https://www.youtube.com/watch?v=dXqZC4x2Vn8) and [official onboarding docs](https://create.roblox.com/docs/production/game-design/onboarding) — demonstrate, don't bury players in panels.
2. [GMTK: Super Mario 3D World's Four-Step Level Design](https://www.youtube.com/watch?v=dBmIkEvEBtA) — introduce, deepen, twist, test one mechanic. Exercise: draft three escalating challenges without introducing new controls.
3. [Razbuten: What Games Are Like for Someone Who Doesn't Play Games](https://www.youtube.com/watch?v=ax7f3JZJHSw) — observe hidden expertise assumptions.
4. [Roblox: Greyboxing](https://create.roblox.com/docs/tutorials/curriculums/environmental-art/greybox-your-environment) — verify navigation, scale and risk with temporary assets.
5. [Roblox: Prototyping](https://create.roblox.com/docs/production/game-design/prototyping) — paper vs Studio prototype and why early iteration saves months.

## Curriculum C: Systems, economies and progression
1. [GDC: Magic: The Gathering, 20 Years, 20 Lessons](https://www.youtube.com/watch?v=QHHg99hwQGY) — player psychology, complexity, lessons from iteration; transfer principles rather than borrowing trading-card specifics.
2. [Roblox: Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies) — sources, sinks, scarcity, pacing and historical cohorts.
3. [Roblox: Quest design](https://create.roblox.com/docs/production/game-design/introduction-to-quest-design) — meaningful objectives that channel people through existing loops, not endless chores.
4. [Roblox: Season pass design](https://create.roblox.com/docs/production/game-design/season-pass-design) — measure content affordability, accessibility and rewards.
5. [Masahiro Sakurai: Creating Games](https://www.youtube.com/@sora_sakurai_en) — short first-person lessons on controls, clarity, feedback, player comfort, design tradeoffs. Choose a relevant upload by its actual title and record the lesson; don't assume the channel's entire catalog was reviewed.

## Curriculum D: Marketing, creator partnerships and discovery
1. [Roblox: Discovery and RFY](https://create.roblox.com/docs/discovery) — separate retrieval from ranking and differentiate organic from paid user engagement.
2. [Roblox: Ads Manager](https://create.roblox.com/docs/production/promotion/ads-manager) — learn ad credits, campaign objectives, attribution, pause/scale.
3. [Roblox: Acquisition Analytics](https://create.roblox.com/docs/production/analytics/acquisition) — share links, cohorts, campaign source diagnosis.
4. [Roblox: Home thumbnail personalization](https://create.roblox.com/docs/production/publishing/thumbnails) — test 2–5 relevant truthful variants for qualified play-through.
5. [How To Market A Game](https://howtomarketagame.com/) — indie studio positioning, pitch clarity and launch sequencing. **Transfer principles, not Steam-specific wishlisting/conversion mechanics**, to Roblox.
6. [FTC: influencer disclosures](https://www.ftc.gov/business-guidance/resources/disclosures-101-social-media-influencers) — disclosure requirements where promotions are paid or otherwise materially incentivized; local rules may differ.

## Curriculum E: Running games, retaining players and managing production
1. [Roblox: LiveOps essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials) — updates, new systems, QoL, fixes, capability limits.
2. [Roblox: Content updates](https://www.youtube.com/watch?v=kQIyqMdh7Os) — plan sustainable cadence, don't chase weekly spectacle for its own sake.
3. [Roblox: RDC 2026 Social Play presentation](https://www.youtube.com/watch?v=LIKiUlkTqZc) — investigate co-play as a source of content. Treat specific claims as unverified until you read/watch the original.
4. [Roblox: Experiments](https://create.roblox.com/docs/production/experiments) — evaluate controlled improvements, guardrails and statistical caveats.
5. [Roblox: Performance optimization](https://create.roblox.com/docs/performance-optimization) — onboarding is impossible if the client cannot run the game.
6. [GDC channel](https://www.youtube.com/@Gdconf) — search for retrospective lessons, production failures, live-service postmortems and case studies. Record direct titles and dates when chosen.

## Channels and what each specializes in
| Source | Strongest contribution | Transfer warning |
|---|---|---|
| Game Maker's Toolkit | critical design, pacing, systems, feedback | examples skew premium/console/PC; translate to Roblox audience |
| GDC Festival of Gaming | developer testimony and postmortems | presenters selectively share; distinguish experience from controlled study |
| Masahiro Sakurai | moment-to-moment play, UX, affordances | Nintendo design priorities aren't Roblox discovery rules |
| Razbuten | novice perspective and game literacy | mostly qualitative; don't overgeneralize small observations |
| Design Doc / Adam Millard | conceptual analysis across genres | theory and critiques, not Roblox analytics |
| How To Market A Game | indie positioning and audience identification | heavily Steam-centric; no Roblox wishlist funnel |
| Roblox Creator Hub | platform-specific production, paid growth, analytics, compliance | changing product docs; date-stamp citations |
| Tizzy RBLX | Roblox-specific pattern recognition and growth hypotheses | creator self-reports and titles not scientific proof |

## Required note template after *every* video
`Title + URL + upload date + accessed date + status (watched full/captions reviewed/curated only) + 3 actual claims with timestamps + 1 counterexample + 1 transferable rule + 1 falsifiable prototype experiment + confidence + related chapter + quote provenance`.

Do **not** paste or reproduce entire copyrighted transcripts into the library. Write original analysis, link primary footage, include only brief quotations when needed and allowed.

## Topic-based search terms for continued study
Search on original creators' sites/channels for: `game design core loop prototyping`, `free to play economy sources sinks`, `game retention day 1 playtesting`, `game monetization ethics kids`, `GDC onboarding postmortem`, `game marketing creative testing`, `liveops event design`, `multiplayer social emergence`, `compulsion loops versus enjoyment`, `game analytics attribution incrementality`, `social video game clip marketing`, `Roblox rewarded video ads`.

## Mini-exams to test if the research is becoming usable knowledge
**Exam 1:** Given a visually polished game with 75% join-to-first-action but 10% first-to-second-loop progression, give three distinct root causes and a prototype for each.

**Exam 2:** Given two creatives where A has higher CTR and B has higher qualified-play conversion, choose a testing plan and defend it without presuming platform algorithm outcomes.

**Exam 3:** Propose a four-week LiveOps schedule for a solo creator that can survive one missed release without breaking saves or economy.

**Exam 4:** Create a monetization proposal where a non-payer can still enjoy the core fantasy. Explain how it protects balance and how it would be measured.

**Exam 5:** Interview a player who quit after 40 seconds; separate what they did, what they said, what you inferred, and what would falsify your inference.

**Aim:** graduates of this library should be able to independently diagnose a game, not just recite Tizzy's phrasing.


---

> Source: [07_Deep_Research/19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md](07_Deep_Research/19_EVIDENCE_BACKED_ROBLOX_CASE_STUDIES.md)

# Case studies grounded in Roblox primary sources: what we can actually learn
**Method:** Each case distinguishes a reported observation from a generalized principle and an unverified hypothesis. No fabricated retention, revenue or player-psychology figures. These are reusable examples for learning design, operations, economics and analytics across genres.

## 1. Adopt Me! — unexpected consequences of incentive design
**Primary August 24, 2026 interview:** [Roblox: Optimize Testing and Live Updates with Roblox's Analytics and Experimentation Platform](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform).

**Reported observation:** Uplift Games developed a way for players to earn special currency by playing with friends. Players began spamming friend requests to acquire the currency. The team noticed a rise in private servers as people tried to avoid the spam. This is the most instructive example of **Goodhart's law-like incentive failures**: reward a proxy (inviting/friending) and players optimize the proxy, which can damage the desired experience (enjoyable social interaction). The studio also tested its revamped pet-trading hub using metrics such as server size, matchmaking signals, trade frequency and engagement before full rollout.

**Transferable rule:** Never reward a social action based solely on a countable trigger if the player can farm that trigger without generating the social outcome. Design for **mutually enjoyable co-play** rather than spammy invites; measure whether the recipient *also* had a good experience. Put anti-abuse conditions in place and anticipate that incentives change player behavior.

**Hypothesis to test:** A 'complete one cooperative challenge together' reward could produce better high-quality co-play than a 'send 3 invites' reward. Counterexample: a coercive cooperative reward might annoy solo players. Measure opt-out, repeat co-play, invite complaints, and satisfaction; don't assume any single design will fix it.

## 2. Adopt Me! — a small technical classification produced large player-facing consequences
**Same primary interview:** During a summer fishing event, the developers observed crashes and frame-rate degradation. Their investigation found fish had been marked as scenery, triggering expensive backdrop repaints. They fixed the technical issue after reading crash and performance metrics.

**Transferable rule:** Quality and systems design cannot be separated from performance. A novel mechanic that causes FPS drops destroys the same retention you hope the update improves. Measure device-specific issues *by build version*, and always keep rollback procedures. Technical QA is player-experience design.

**Hypothesis:** For a content update, a rollback flag and a device-stratified smoke test may preserve more retained players than squeezing in one more cosmetic asset. Test through incident frequency and performance, not just creator intuition.

## 3. Jailbreak — cadence content versus system expansion
**Source:** [Roblox LiveOps Essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials) explicitly illustrates both *content cadence* and *major updates* with Jailbreak.

**Observed documentation:** Roblox distinguishes content additions that build on existing systems (vehicles, quests, items etc.) from costly expansions that change the mechanics available. The same game can use both lanes, avoiding a full-engineering project for every update.

**Transferable rule:** When designing the original game, choose at least one mechanic that makes content cheap to extend. If adding a collectible requires bespoke server logic and UI every time, you have an authoring-pipeline problem. Reserve substantial engineering for additions that meaningfully change what players can do.

**Hypothesis:** A data-driven catalog and event settings reduce release defects and content cost. Measure time-to-ship and regression bugs over several updates; don't claim that data-driven content alone guarantees retention.

## 4. Doors — quality-of-life and bug-fix releases are part of LiveOps
**Source:** [Roblox LiveOps Essentials](https://create.roblox.com/docs/production/game-design/liveops-essentials) uses Doors as an example for QoL and bug fixes.

**Observed documentation:** Roblox notes UX, accessibility, visual and performance changes can substantially improve the player experience even without flashy new content. Not all 'updates' are feature additions. Maintenance can prevent frustration, preserve trust and allow users to engage with the core mechanics.

**Transferable rule:** Log user-friction bugs in the same roadmap as shiny features. A freeze after a reward, lost progress, unfair death or impossible mobile button can be a bigger growth constraint than the lack of another zone.

**Hypothesis:** Improving input consistency and loading for low-end devices should reduce early-bounce rates for affected device cohorts. Measure by device; full-population averages may conceal it.

## 5. Adopt Me! — thematic content adds variety without replacing the fantasy
**Source:** [Roblox Content Updates](https://create.roblox.com/docs/production/game-design/content-updates) uses themed Adopt Me! releases to illustrate coordinated content across multiple existing game systems.

**Observed documentation:** Roblox recommends building new content around existing systems and a theme, rather than introducing a totally disconnected currency or minigame each week.

**Transferable rule:** A themed release can simultaneously refresh cosmetics, collections, tasks, environment art and social screenshots. This creates several kinds of reasons to return without needing five independently coded progression systems.

**Hypothesis:** Themed coordinated content can improve player comprehension and sharing over unrelated item drops. Validate against event completion, organic referral cohorts and technical stability.

## 6. Jailbreak — environmental hints can teach without a tutorial wall
**Source:** [Roblox Onboarding Techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques) describes visual cues in Jailbreak that imply escape routes, allowing players to infer possibilities for themselves.

**Observed documentation:** Visual hints communicate actions in context and support international audiences. The game can let players *discover* mechanics, gaining a sense of competence, while still providing enough guidance to avoid confusion.

**Transferable rule:** Prefer showing an affordance near the action rather than explaining it through long modal dialogue. If a player fails to notice, add a staged hint based on elapsed idle time or failed attempts. Don't confuse a lack of textual tutorials with good onboarding: the physical game world must communicate clearly.

**Hypothesis:** Environment-first instructions can shorten time-to-first-interaction and improve first-loop understanding, especially on mobile. Test with new players and disabled sound.

## 7. Roblox platform itself — discovery is a multi-stage system
**Sources:** [Discovery](https://create.roblox.com/docs/discovery) and [Discovery FAQ](https://create.roblox.com/docs/discovery-faq).

**Documented platform behavior:** Search, ads, friends and other sources can help a game be considered for recommendation retrieval, while *organic* Home Recommended for You ranking is driven by engagement signals from people originally discovered through that surface. Ads-acquired behavioral signals do not directly get counted into that ranking. This is a major reason marketing and design need separate analytics.

**Transferable rule:** Optimize **honest positioning** to attract the audience for whom the game works, and optimize **retention/fun** for their continuing engagement. Buying broad traffic and getting weak play quality is not a growth strategy. Sponsored placements do not permanently poison organic ranking either.

**Hypothesis:** A tightly targeted creative that communicates the actual first action may bring fewer raw clicks but more qualified players. Test creative by first-loop completion and subsequent D1, not CTR alone.

## 8. Interpreting public competitor success without inside access
You can inspect what a publicly playable game *does* and use its visible UI, pacing, updates, metadata, play session and map layout as design evidence. You cannot observe its internal ad spend, true source-mix, exact profitability, acquisition cohorts, D1, influencer contract, or experiment history. Treat an analysis of a popular game as **a design decomposition and candidate mechanism**, not a proof that the mechanic caused the game's public success.

**Structured cross-game study:** Study five experiences sharing one underlying fantasy but varying one dimension such as manual skill, risk, social interference, collection depth, time-to-reward or monetization. For each experience record the first action, first complete loop, first new goal, mobile UX, perceived repetition changes after 10 loops, what friends can meaningfully do, last visible update, and mismatches between title/icon and actual first play. Separate the facts you personally observed from assumptions you couldn't verify.

## Case-study log template
`Game/source/version/date/genre, primary source URL, observed behavior, reported metric [if verified], creator claim [if not verified], underlying mechanic, alternative explanation, potential applicability, cheap prototype, ethical/technical risks, confidence, test result`.

**Final principle:** Case studies generate good questions. Your own prototypes and player observations answer them for your own audience.

