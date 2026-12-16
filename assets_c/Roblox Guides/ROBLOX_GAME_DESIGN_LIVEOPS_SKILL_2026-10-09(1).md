# Roblox Game Design + LiveOps Skill

**Version:** 1.0 | **Researched:** 2026-10-09 | **Companion to:** `SCS_MUTATION_VFX_COMPLETE_HANDOFF_2026-10-09.md`

> Purpose: a reusable, source-grounded review and operating method for designing, launching, measuring, and improving solo-developer Roblox games. Apply it to Soccer Card Shop (place 118444757719309), but do not treat unmeasured predictions as facts. This file is not a claim that SCS is ready for launch.

## 0. Operating rules

1. **Observe before proposing changes.** Inspect current Studio scripts, assets, camera screenshots, actual new-player and returning-player flows, and the console/mobile experience. Never substitute knowledge of old plans for what is in the current place.
2. **Separate evidence:** `Verified in Studio` (property/source), `Observed in runtime` (playtest), `Player-tested` (outside testers), `Platform documented` (Roblox guidance), `Hypothesis` (must test).
3. **One strong core loop before adding a dozen features.** Don't add complexity to disguise a repetitive or weak central action.
4. **Reward useful play, not mere exposure to lights and noises.** Use anticipation, contrast, selective reveals, legible numbers, meaningful decisions, and earned progress. Faster is not always better, but repeated filler is not tension.
5. **First minutes:** immediate action, clear reward, next upgrade, one instruction at a time. Design for mobile and muted sound first, preserve console default movement/jump, offer input glyphs as helpful supporting details rather than ugly floating controls.
6. **Honest marketing:** icon/title/description reflect the experience. No copycat branding, irrelevant keywords, fake scarcity or misleading luck claims.
7. **LiveOps must be survivable for a solo developer.** Prefer recurring events using existing configs over permanent feature sprawl. Schedule rest, hotfix buffers, and rollback paths.
8. **Do not publish or alter monetization without user approval.** All Robux-related random outcomes or paid luck mechanics require accurate, accessible odds and PolicyService compliance.
9. Before shipping: backup, playtest on at least PC + touch + controller, test two users, check DataStore saves and return sessions, verify no fatal logs, restore Studio camera to `Enum.CameraType.Fixed`.
10. Write a **decision log**: observation, hypothesis, change, expected movement, guardrail metric, observed result, rollback.

## 1. The success formula: twelve independently scored pillars

Use scores from 0 to 10. A feature existing only in source cannot earn 10. Mark `Unverified` when its effectiveness is unknown. Never call this a calculated probability of commercial success.

| Pillar | Full credit requires | Test |
|---|---|---|
| **A. Instant fantasy** | A child understands the game from the first icon, title and gameplay frame | Ask 5 uncoached players what they expect to do before they join |
| **B. Seconds to first action** | Movement -> purposeful first action immediately; no unnecessary modal | Record join-to-input, join-to-first-pack and join-to-reward |
| **C. Satisfying loop** | Buy/earn -> reveal -> meaningful reward -> reinvest; enjoyable after ten repeats | Ask testers to play 15 minutes with no extrinsic incentives |
| **D. Short + long progression** | First 3 minutes feel productive; next 30 minutes and next day have attractive goals | Simulate economy and check 3, 10, 30, 60 min checkpoints |
| **E. Reward readability** | Clear win/miss hierarchy, legible animations without clutter or audio dependence | Screenshot at mobile scale with sound muted |
| **F. Collection / flex** | Rare finds are both desirable and socially visible | Can nearby strangers see why an item is impressive? |
| **G. RNG fairness and explanation** | Genuine odds, meaningful chance, protection against frustration, accurate disclosures | Test 1,000+ roll distributions and special boosts in simulation |
| **H. Social reasons to return** | Friends help or see each other, co-play has value, shareable moments arise | Run 2-6 player server with strangers / friends |
| **I. Repeat-session triggers** | Goals, daily rewards, weather/restocks, offline progress tie back to loop | Second-day and seventh-day user tests |
| **J. UX and performance** | Reliable on phone, tablet, console, low-end device; UI and world remain readable | Device emulator AND physical tests; frame time, memory, crashes |
| **K. Sustainable economy + monetization** | Earning/spending don't break progression; purchasables offer clear value and are actually configured | Economy simulations, transaction tests, player sentiment |
| **L. Packaging + shipping operations** | Recognizable icon/title/thumbnail; metadata accurate; analytics and emergency rollback work | Reduced-size icon preview, storefront tests, launch checklist |

**Three separate verdicts:** (a) feature completeness, (b) release readiness, (c) proven appeal after real player retention and qualified-play data. Do not conflate them.

## 2. Roblox discovery, as documented in 2026

Roblox's documented `Recommended for You` priorities include **play-through rate, first-play bounce rate, play days per user, and playtime per user**. Additional important signals include intentional co-play days, qualified sessions and spending measures. Signals reflect players arriving from Home recommendations; they are not the same as raw total visits. Acquisition and retention cannot be separated: a persuasive icon that attracts the wrong expectations may make early bounces worse. Use the Creator Dashboard's **Home Recommendations** and **similar-experience benchmark cards** once volume permits. Do not chase an invented universal D1 target; consult the 50th-90th percentile range for actual similar players and genres, and check statistical noise.

### Metadata design, not clickbait

- **Title:** concrete object + player action or fantasy, often shorter than 35 characters; verify it is distinct enough in search. For SCS, candidates: `Open a Soccer Card Shop!`, `Soccer Card Shop!`, `Sell Soccer Cards!`. Avoid pretending the game is competitive football matches if it is a collecting tycoon.
- **Icon:** 512x512, readable at ~150x150. One opened foil pack and one striking football card with strong silhouette, rather than ten tiny interface elements. Accurate to actual gameplay.
- **Thumbnail:** 16:9, ideally 1920x1080. Present 1 to 3 authentic moments: owning a card shop, revealing a coveted pull, and growing a visible collection. Avoid essential text at the lower edge where metadata can cover it.
- **Description:** 1-sentence fantasy, then 4-6 concrete verbs, then the actual return hook. Don't promise features that are disabled. Avoid spammed tags.
- **Experiment:** record icon variant and dates; watch impressions, plays, bounce, new-player D1. Design one hypothesis per iteration. Don't treat a few isolated sessions as significant.

Sources: https://create.roblox.com/docs/discovery ; https://create.roblox.com/docs/production/publishing/experience-icons ; https://create.roblox.com/docs/production/publishing/thumbnails

## 3. What to learn from real comparable games

**Grow a Garden** (official Roblox experience): a visually understandable buy -> plant -> wait -> harvest -> upgrade loop; store restocks, offline growing, conspicuous collectible outcomes. Transfer to SCS: clear conveyor stock, timers players understand, visually impressive rare cards, offline value and a visible progression sink. Do not copy its planting theme or assume all of its systems fit SCS.

**Steal an Egg** (official Roblox experience): hatch, earn cash, upgrade base, explore rarity/mutations and socially legible competitive stakes. Transfer: visible collectible/flex loop and players comparing spectacular items. SCS does **not** need a stealing mechanic just because another game uses one; that's a different fantasy and would distract from the card-shop identity.

**Slime RNG**: one simple roll-for-rare fantasy, upgrade, and worlds/friends luck. Transfer: rarity presentation must communicate significance *immediately*, but rare events become dull if ordinary rolls also get enormous cutscenes.

**Football Pack Opening!**: clear free pack + collect/sell + rarer packs + football stars + leaderboard. It directly competes with SCS on pack excitement. SCS's differentiator should be **owning and operating the shop**: customers bargain with you, sales fund improvements, physical card collections earn money, and workers make the shop alive.

Do not infer exact competing-games conversion or retention from descriptions; observe a real play session where possible and mark gameplay claims inferred from their official listings as unverified.

Direct experiences: https://www.roblox.com/games/15007983050/Grow-a-Garden ; https://www.roblox.com/games/107778070777162/Steal-An-Egg ; https://www.roblox.com/games/92416421522960/Slime-RNG ; https://www.roblox.com/games/73780333145452/Football-Pack-Opening

## 4. First-time user experience playbook

**Target flow (SCS):** loading completes -> point out free first pack -> buy -> place with accurate raycast -> timer explanation -> open 3 cards -> instant meaningful collection/cash outcome -> purchase first useful shop button -> introduce the customer desk while the next pack is in progress -> leave one irresistible short-term goal visible.

- Teach controls only in the moment required; don't obscure players with global instructions.
- The FIRST card outcome should establish the fantasy and progression. If scripted/tuned introductory rewards are used, do not present them dishonestly as normal random luck.
- Skip irrelevant VFX/timers on repeats. Use selective rare-pull suspense; allow skip where appropriate.
- Show card earnings explicitly but preserve some mystery and delight.
- Measure these timestamps: join, interact with first free pack, place, reveal, claim, upgrade, customer deal, second pack, tutorial end, quit. Monitor per step and per device.
- Playtest actual new data. A returning developer account with TutorialCompleted=true is **not** a first-time test.
- Give struggling players a contextual hint after a short delay, not continuous flashing.
- Experiment with a *single* tutorial change at a time once you have enough users; no fake certainty from N=3.

Sources: https://create.roblox.com/docs/production/game-design/onboarding ; https://create.roblox.com/docs/production/game-design/onboarding-techniques ; https://create.roblox.com/docs/production/analytics/retention

## 5. A successful 30-minute SCS session

| Time | Main experience | Primary promise |
|---|---|---|
| 0:00-0:30 | First interaction and free starter pack | I can do this |
| 0:30-2:00 | Placement/reveal/claim cash | I got an actual card |
| 2:00-5:00 | Build useful shop addition + meet first customer | I own a shop |
| 5:00-10:00 | Choose next pack, finish small quest, see another player's rare find | I am improving and comparing |
| 10:00-20:00 | Upgrade income, manage stock, see a weather or rarity opportunity | My choices matter |
| 20:00-30:00 | Meaningful collection progress + visible next expensive goal | I want to come back tomorrow |

These are **design targets, not verified timings**. Run telemetry on real players. Keep manually selling entertaining; automation should relieve tedium rather than remove all play.

## 6. Designing quality reward animations without excess

1. Reveal the result at the correct moment, not after multiple unrelated screens. Reward is **meaning**, not particle count.
2. Set three tiers: ordinary (rapid), good (brief emphasis), exceptional (suspense and unique payoff). Compare in real play at repeated frequency.
3. Sound: sparse anticipation -> quieter ticks -> intentional result; different outcomes sound different. Lower background noise when the main reward arrives.
4. Haptics: subtle click / successful choice / premium reveal on supported devices only; honor system settings; don't vibrate constantly.
5. VFX: use the companion VFX document for artistic process. Visual result must look intentional at actual conveyor, holding, and ground placement sizes. Never use a code-only assertion as evidence of artistic quality.
6. Readability: avoid text overlapping rarity odds, superimposed model art, duplicate face textures, or cuts that hide card name/rating.
7. Test 10 consecutive ordinary openings plus one rare, in muted audio and phone-sized viewport; record perceived wait/repetition.

## 7. Progression and virtual economy

- **Currencies:** trace every source and sink: card cash generation, pack costs, selling, deliveries, quests, upgrades, offline payouts, special event boosts, rebirth if activated.
- **Simulate cohorts:** scripted test profiles at 0/5/15/30/60 minutes, 1/7/30 days. Try no spend, casual spend, VIP, luck boost, unlucky rolls, ideal rolls, offline-only, automated-only.
- **Log economy events** on completed server-authoritative transactions to detect whether currencies inflate or stall. Instrument median time-to-first-upgrade, price affordability, acquisition rate per pack, duplicate frustration and median unclaimed money.
- **Progression pace:** upgrades should unlock new capabilities *as well as* multipliers. Don't rely on exponentially inflating labels for all progression.
- **Avoid punishing bad luck:** a protected modest first outcome or steady income floor is less risky than a casino-like dependency on rare draws.
- **Paid items:** all actual purchasable chance modifiers must present numerical odds, outcomes and regional restrictions before purchase. Never claim paid luck products are ready with ProductId=0.
- **Guards:** server validates every purchase, award, sell, trade, and event reward; rate limits; idempotent receipts; rollback on failed state writes.

Sources: https://create.roblox.com/docs/production/analytics/event-types ; https://create.roblox.com/docs/production/monetization/paid-random-items ; https://create.roblox.com/docs/production/monetization

## 8. LiveOps architecture

Roblox describes LiveOps as a sustainable cadence of **content**, **events**, **quality-of-life improvements**, **bug fixes**, and occasional **major updates**. An event is temporary; a content update permanently expands the loop. Every event should change how players approach the core loop, not become an unrelated minigame.

### Four reusable building blocks

**A. EventDefinition (data-driven)**: `Id`, `Version`, `StartUTC`, `EndUTC`, `Eligibility`, `Goal`, `Reward`, `MutationModifiers`, `StockOverrides`, `Announcement`, `Priority`, `SaveKey`, `RollbackFallback`.

**B. Server-authoritative EventService**: computes current event by trusted UTC, guards rewards, replicates a compact read-only state. Admin toggles must be permission-checked. No event grants depend on local UI or local clock.

**C. Event UI**: one unobtrusive status panel with start/end countdown and main action, in the game's actual gradient style. Avoid pushy full-screen modal spam. Console/mobile compatibility. Hide on tutorial/voting/cutscenes.

**D. Measurement**: event impression, event opt-in, first qualifying action, goal completed, reward claimed, effect on pack volume/retention, economy inflation, errors. Write a follow-up comparing before / during / after.

### Cadence for a solo dev (proposed, not mandatory)

| Frequency | Release type | Scope cap | SCS example |
|---|---|---|---|
| Weekly | Existing-system content | 1-2 cards or pack variations, 1 task, a bug fix | Two new rare players + one collection target |
| Every 2 weeks | Micro-event using weather / restocks | Existing mechanics only | Golden Hour weekend: altered mutation opportunities, true timer, small earnable badge |
| Every 4-6 weeks | Larger permanent content drop | One meaningful change | New pack tier / meaningful upgrade / new shop workflow |
| As needed | Hotfix and performance | Highest-impact bugs first | Ghost-placement regression or server data write bug |

### Proposed first 30 days

- **Before launch:** benchmark 5 fresh-player testers. Fix fatal placement/data bugs; correctly configure monetization or honestly disable it; real mobile and gamepad tests; first source/sink logging.
- **Week 1:** patch proven early-funnel blockers; ship only truly useful QoL. Post short, factual update notes.
- **Week 2:** small `Golden Hour` collection challenge using existing weather. One clear earned reward. Don't delete existing card ownership at event end.
- **Week 3:** content cadence drop with a few new cards/one objective, plus rerun economy simulations.
- **Week 4:** measure Week 2 vs control periods and ship a better version or retire it; decide permanent content from feedback.

### Event anti-patterns

Do NOT start a new system every week, force users to return hourly, stage deceptive countdowns, put premium rewards behind paid randomness without odds, give irreversible advantages to early whales, or burn out the solo maintainer. Admin abuse events can be fun, but regular players also need reliable unscheduled experiences.

Sources: https://create.roblox.com/docs/production/game-design/liveops-essentials ; https://create.roblox.com/docs/production/game-design/liveops-planning ; https://create.roblox.com/docs/production/promotion/experience-events

## 9. Test matrix and release gating

| Category | Must pass |
|---|---|
| New-player flow | Fresh save in 5 minutes: buy, place, reveal, claim, build, serve; no soft locks |
| Cross-platform | Desktop mouse/keyboard, touch with mobile controls and safe areas, Xbox and PS default jump/menu navigation |
| Two-player replication | Distinct plots, private income/collection, buyer queues, global event chat, no mixed ownership |
| Three reveal contexts | Pack conveyor, held, floor, cutscene; correct size/UV/logo/VFX, muted audio readability |
| Persistence | Leave/rejoin, crash recovery, offline waiting timers, daily claims, card state, no duplicate receipts |
| Customer AI | Owner absent routes to autoseller, owner at desk gets new customer, protected cards never auto-sold |
| Economy | No-negative balances, max upgrades, opening cost/payback, no impossible first goals |
| Monetization | Real IDs or disabled presentation, correct entitlements, receipts, odds/PolicyService if applicable |
| Performance | Low-end touch FPS, memory trend, join time, 4-6 players, particle stress, NPC movement |
| Release assets | Distinct title, custom icon and thumbnails, meaningful description, correct target maturity/device support |
| Observability | Actual live dashboard instrumented, errors, economic sources/sinks, cohort funnels, version tag |
| Operations | Backups, staging, rollback, clear player-visible changelog, support/feedback triage |

Do not allow a high artistic score to overrule a failing progression/data/monetization/reliability gate.

## 10. Launch telemetry and analysis protocol

**Always separate raw total visits from new-player cohorts.** Dashboard minimum: PTR, first-play bounce under 60 seconds and 61-180 seconds, time-to-first-pack, time-to-reveal, tutorial completion, session duration, packs per session, customer deals per session, D1/D7/D30 retention, intentional co-play days, device, crash/freeze, memory and FPS, revenue conversion and ARPPU once products are configured.

**Suggested event dictionary** (actual names may change; use one consistent canonical name):

| Event | Trigger, after server success | Interpretation |
|---|---|---|
| `ftue_pack_bought` | First pack enters inventory | FTUE reached action |
| `ftue_pack_placed` | Server accepts placement | Mouse/touch/console placement works |
| `pack_opened` | Server commits cards | Core reward throughput |
| `collection_cash_claimed` | Server adds earned money | Value understood |
| `customer_deal_completed` | Deal completes | Shop-fantasy activation |
| `upgrade_purchased` | Upgrade paid and persisted | Progression |
| `order_completed` | Delivery rewards delivered | Secondary loop |
| `goal_claimed` | Quest reward paid | Retention breadth |
| `weather_pack_opened` | Pack opened during mutation weather | Event adoption |
| `event_goal_completed` | Event grant persisted | LiveOps effectiveness |

Add dimensions only where platform field/cardinality limits allow. Don't log thousands of unique user IDs as custom event names. Follow Roblox AnalyticsService limits and enable dashboards rather than assuming they populate themselves.

### How to interpret outcomes

- High icon clicks + high bounce: metadata expectation mismatch, loading friction or weak first action.
- Low first pack claim conversion: unclear ProximityPrompt/UX, insufficient tutorial or broken pricing.
- Good D1 + poor D7: no long goal, weak deeper economy, social vacuum, update exhaustion.
- Long session + low voluntary returns: repeated idling or passive timers, not necessarily fun.
- High monetization + poor retention: price/value mismatch or intrusive upsells.
- High return rate + low new-play PTR: invest in representative icon/title/thumbnail after confirming first-play quality.

Sources: https://create.roblox.com/docs/discovery ; https://create.roblox.com/docs/production/analytics/get-started ; https://create.roblox.com/docs/production/analytics/retention ; https://create.roblox.com/docs/production/analytics/event-types ; https://create.roblox.com/docs/production/analytics/performance

## 11. Continuous improvement template

Every update, fill this in:

```text
VERSION / DATE:
TARGET COHORT:
OBSERVATION: [logs, replay or verified code/property]
PLAYER PROBLEM:
HYPOTHESIS:
SINGLE CHANGE:
EXPECTED DIRECTION: [e.g., reduce first-play bounce]
GUARDRAILS: [crash rate, retention, economy inflation, accessibility]
BACKUP / ROLLBACK:
PUBLISH DECISION:
24-HOUR RESULT:
7-DAY RESULT:
KEEP / REVISE / REVERT:
```

Prioritize fixes by severity, affected player count, and implementation risk; be comfortable deleting features that add friction. Always state what was **not** tested.

## 12. Soccer Card Shop audit snapshot, October 9, 2026

The following are from a direct edit-mode/live Studio inspection, not hypothetical features:

- **Present:** ten active pack definitions, fifteen player cards of each of ten themed card types (150 base cards), six mutation tiers counting Normal (900 possible card-mutation discoveries), visible shop plots, buy/place/open/collect/sell fantasy, customer system, worker settings, auto pack buyers/openers, active natural weather rotation, daily rewards, nine objective definitions, upgrade config, offline earnings, global rare announcements, analytics funnel and custom-event instrumentation, cross-input controllers.
- **Not launch-ready as configured:** all three gamepass IDs and three developer product IDs currently read `0` in `MonetizationConfig`, with `OpenNow.ProductId=0`. Paid luck pre-purchase odds disclosure flag is false. Any advertised functioning Robux passes/products must be configured or hidden before public marketing.
- **Explicitly gated:** `AscensionConfig.Enabled=false`, and the Rebirth frame is hidden. The active `CorePackOpenerServer` is separate from a disabled legacy `PackAutomationServer`; evaluate only the live path.
- **Data limitations:** no genuine first-time playtest observed here because the developer test account has `TutorialCompleted=true` and saved progress; no Creator Dashboard retention/PTR data, real two-player test, or physical mobile/console device proof retrieved in this audit. Thus this is a **structure assessment**, not demonstrated commercial success.
- **Potential performance consideration:** edit-mode workspace ~12,873 descendants, including ~2,786 Part/MeshPart instances; six plots each ~1,817 descendants, plus ~956 painted-grass descendants. Test low-end phone memory/FPS rather than assuming these counts are harmless.
- **Visual opportunity:** the shop is readable and vivid but the current screenshot has a large `Home` header, strong weather UI, tall leaderboard towers and multiple buttons; use first-time player recordings to decide whether they obscure pack fantasy.

Do not mark this snapshot as immutable. Re-open Studio and rescan before every future audit.

## 13. Authoritative reading list (as of October 2026)

1. https://create.roblox.com/docs/discovery
2. https://create.roblox.com/docs/production/analytics
3. https://create.roblox.com/docs/production/analytics/event-types
4. https://create.roblox.com/docs/production/analytics/retention
5. https://create.roblox.com/docs/production/analytics/performance
6. https://create.roblox.com/docs/production/game-design/core-loops
7. https://create.roblox.com/docs/production/game-design/onboarding
8. https://create.roblox.com/docs/production/game-design/onboarding-techniques
9. https://create.roblox.com/docs/production/game-design/liveops-essentials
10. https://create.roblox.com/docs/production/game-design/liveops-planning
11. https://create.roblox.com/docs/production/promotion/experience-events
12. https://create.roblox.com/docs/production/promotion/experience-notifications
13. https://create.roblox.com/docs/production/experiments
14. https://create.roblox.com/docs/production/publishing/experience-icons
15. https://create.roblox.com/docs/production/publishing/thumbnails
16. https://create.roblox.com/docs/production/monetization/paid-random-items

**End of reusable skill doc.**
