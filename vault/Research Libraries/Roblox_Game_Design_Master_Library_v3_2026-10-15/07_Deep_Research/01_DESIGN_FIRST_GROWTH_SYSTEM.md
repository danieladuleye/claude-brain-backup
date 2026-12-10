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
