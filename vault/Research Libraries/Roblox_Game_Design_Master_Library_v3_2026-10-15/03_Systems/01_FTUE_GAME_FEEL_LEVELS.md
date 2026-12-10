# First-time user experience (FTUE), game feel, readability and levels

**Read with:** [Roblox design for Roblox](https://create.roblox.com/docs/production/game-design/design-for-roblox), [Roblox onboarding](https://create.roblox.com/docs/production/game-design/onboarding), [GMTK: Super Mario 3D World's 4 Step Level Design](https://www.youtube.com/watch?v=dBmIkEvEBtA), [Razbuten's first-time gaming study](https://www.youtube.com/watch?v=ax7f3JZJHSw), [Level Design Book](https://book.leveldesignbook.com/).

## 1. First play is a product promise being tested

A player clicked something because a title, thumbnail, friend or description implied a fantasy. Their first two minutes should **confirm that promise through an action**. Polished menus, legal pages, intro cinematics or cosmetic selection may be necessary but should not dominate the early experience if they postpone what attracted the player.

The first player journey:

`game entered → loaded/control available → sees objective → attempts input → world responds → earns meaningful outcome → understands next goal → voluntarily repeats`.

Track **time between steps** and **percentage who reach each step**. A smooth-looking UI doesn't prove comprehension.

## 2. Teach by interaction: introduce → develop → twist → test

Adapt the four-step principle discussed in GMTK's Mario analysis:

1. **Introduce:** show the central mechanic in a safe, forgiving setting.
2. **Develop:** repeat the same skill with slightly more complexity.
3. **Twist:** combine it with a new condition that changes the judgment.
4. **Test:** offer a situation where the user can demonstrate understanding.

This is a portable level-teaching pattern, not a requirement for four literal rooms or a mandatory tutorial. In a management game, 'rooms' may be upgrade choices; in a race, turns; in a trading game, offers.

**Example:** A new grappling mechanic: first reachable ledge → longer gap with obvious target → moving anchor → short section using both grappling and jump. Never start with the moving anchor and three paragraphs of controls.

## 3. FTUE design checklist

| Question | Healthy sign | Problem sign |
|---|---|---|
| What do I do first? | Visible goal and one obvious interaction | Six competing highlighted buttons |
| Why does it matter? | Action produces visible consequence | Explanation without demonstration |
| Can I recover from mistakes? | Quick retry and clear loss | Hard reset and lost items |
| Do I see future aspiration? | Teaser of reachable next area/build | Entire map looks the same |
| Can I continue without reading? | Contextual label/arrow, spatial cues | Unskippable instructions |
| Can I skip instructions as an expert? | Non-destructive skip/replay | Tutorial must always be repeated |
| Does the first reward belong to me? | Visible handoff/inventory/display | Item silently becomes counter |
| Can I stop/rejoin? | Progress saved predictably | First reward or tutorial state is lost |

## 4. Game feel: readable, proportional response

A satisfying action often combines **anticipation**, **commitment**, **impact**, **after-effect**, **recovery**, and **persistent consequence**.

For a swing: mild anticipation → tool moves with useful timing → target reacts → particle/sound/camera cue → tool resets → material visibly breaks. For a purchase: click state → response → cash changes correctly → upgrade visibly manifests → follow-up affordance appears.

**Polish hierarchy:** (1) functional accuracy, (2) immediate visual feedback, (3) readable timing, (4) sound cues as supplement, (5) restrained particles/secondary motion. Effects should not mask a late or incorrect server response.

**Animation timing test:** Does the effect communicate actual successful interaction? A brilliant white flash for a rejected purchase feels confusing. A reveal effect before the reward exists server-side can feel dishonest. Separate client anticipation from server-confirmed outcome.

## 5. A 'dopamine' critique without vague adjectives

Instead of asking for 'more satisfying', diagnose:

- **Anticipation:** Is there an identifiable moment just before impact?
- **Contrast:** Does success look/sound distinct from background motion?
- **Legibility:** Can the player see the object, result and rarity without UI noise?
- **Rhythm:** Is the entire effect stretched too long? Is there dead air?
- **Control:** Can repeated animations be skipped/reduced after novelty wears off?
- **Ownership:** Does the object visibly move into the player's inventory/collection?
- **Consistency:** Does the same input have predictable response?

Test short vs long animation using both player preference and **second-loop starts**. Camera shakes and sound need accessibility controls.

## 6. Mobile, console and muted-play design

Roblox recommends designing for its mobile-heavy audience. Use context-aware input cues, large targets, minimal precise gestures, clear camera states and at least one usable path without sound. Controller focus should have deterministic navigation. Avoid putting primary actions inside tiny draggable UI. A game that works with a mouse may be broken when the player must move a thumbstick and tap a 12px label during pursuit.

**Functional device matrix:** starting tutorial, basic action, reward acquisition, item use/placement, opening all major panels, closing panels, cancellation, respawn/rejoin, purchase cancellation. Verify each with mouse/keyboard, touch, controller and poor network where supported.

**Silent gameplay test:** Mute all audio and ask a new player to discover (i) the core verb, (ii) when an interaction succeeded, (iii) how to progress. Restore sound only to add emotion and secondary signals.

## 7. Layouts create decisions

- **Landmark:** high-recognition object indicates goal or navigation.
- **Line of sight:** shows what a player might aspire to reach.
- **Chokepoint:** puts player into exposure or a meaningful collision.
- **Branch:** creates a choice only when paths differ in safety, speed, reward or knowledge.
- **Safe pocket:** produces tension and relief, and gives users a planning moment.
- **Verticality:** changes how users move/see and may enable creative juke opportunities.
- **Shortcut:** rewards expertise, but can destroy variety if dominant and riskless.
- **Social theater:** public area where achievements can be witnessed.

The [Level Design Book](https://book.leveldesignbook.com/) is a free, evolving reference for level design study. Use its ideas as hypotheses and analyze actual player path heatmaps or recordings when possible.

## 8. Failure should be informative

After any failure, answer:

**What happened?** Visible and brief reaction. **Why?** Specific readable signal. **Could I have avoided it?** Yes when mastery is intended. **What did I lose?** Proportional stake. **How quickly can I retry?** Fast enough to keep the motive alive.

Random mistakes, ragdoll bugs, unannounced skill thresholds and inconsistent inputs feel unfair because the user cannot improve through understanding. Never confuse 'hard' with 'unpredictable'.

## 9. Practical first-session evaluation

Recruit five unfamiliar players per significant iteration if feasible; don't instruct them beyond opening the game. Video-record with permission. Write down:

- first visual focus; first intended and unintended actions;
- time to playable control, first success, first full loop, first chosen repeat;
- where they asked for help; UI elements they never noticed;
- whether a failure appeared fair;
- whether they understood the next aspirational goal;
- whether the trailer/thumbnail promise was delivered.

Do not overinterpret sample sizes this small statistically; small tests are for finding obvious usability failures. Quantitative experiments need appropriately sized randomized cohorts.
