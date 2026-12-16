# Soccer Card Shop: Prelaunch Success Formula Audit

**Date:** 2026-10-09. **Studio place inspected:** 118444757719309, currently `Sell Soccer Cards!`. **Scope:** direct Edit-mode code/data inspection, one returning-player Studio playtest and screenshot, comparisons to Roblox Creator documentation and public experience listings. **Not included:** Creator Dashboard analytics, real first-time tester, mobile/console hardware testing, 2-6 player concurrency, monetization receipt testing, economy simulations, final art A/B test.

## Executive judgment

- **Core game concept/design:** **7.5 / 10**. Cohesive shop fantasy, clear buy/place/open/collect/sell/upgrade cycle, strong football card collection potential. More distinctive than a simple pack simulator because of physical shop ownership and NPC selling.
- **Feature construction completeness:** **8.5 / 10** (subjective, not a quantified engineering progress fraction). Many major systems exist in active scripts and assets. Not equivalent to launch ready.
- **Launch readiness:** **6 / 10**, conservative due to unconfigured commerce, missing metadata art, no true FTUE/multiplatform/multiplayer evidence, gated rebirth, and unmeasured game economy/performance.
- **Probability of commercial success:** **unknown**. No D1, D7, PTR, first-play bounce, qualified session, real purchases, real-user qualitative tests. Claims of 90% commercial readiness would be unfounded.

## Twelve scorecard pillars

| Pillar | Score | Direct observation | Why it is not higher |
|---|---:|---|---|
| Understandable fantasy | 8.5 | Physical shop, conveyor packs, collectors, cash, staff | Current title may undersell the broader shop fantasy |
| First action & FTUE | 7 (provisional) | Guided tutorial and step-based analytics exist | No new-save usability timing; developer tester had completed tutorial |
| Core repeated action | 8 | Buy > place > timer > open 3 cards > display > collect/sell | Risk that idle pack timers overwhelm human decisions later |
| Rewards and rare reveals | 7.5 | Mutations, foil packs, rarities, presentation/audio and pack VFX | User has repeatedly noticed cutscene feel and visual clarity regressions |
| Progression | 7 | Ten tiered packs, shop builds, upgrades, worker automation | Rebirth system disabled; inflation and stall unknown |
| Collectability | 8.5 | 150 base cards, 10 card types, 6 mutations including Normal | Scarcity signaling and rarity satisfaction need new-user testing |
| Social / flex | 6.5 | Global rare announcements, physical collection boards, friend boost | No strong active co-op goal verified; only announcements/visible plots aren't enough |
| Return incentives | 7 | Daily rewards, nine rotating objective definitions, weather, offline systems | LiveOps cadence not operational; repeatable endgame not proven |
| Economy fairness | 6 | Pack costs/timers configured and cash loops supported | No verified source/sink simulation, conversion or paid-odds audit |
| Cross-device UX | 6 | Controller navigation and touch paths implemented; text scaled | No physical device test; complex UI and world interactions need stress tests |
| Live operations / measurement | 6.5 | FTUE funnels/custom analytics, weather & admin events, 6 plots | No LogEconomyEvent found; no production post-launch measurement cadence shown |
| Discovery / commerce readiness | 3 | Existing game title; placeholder pay-products linked to UI | Custom icon/thumbnail/description undecided; all Robux product IDs are zero |

Do **not** average these as if they were scientifically independent or predictive. Ratings are expert heuristics with explicitly different confidence levels.

## Critical Studio evidence

**Content:** `PackConfig.Order` has **10 pack definitions**, not 15. Prices go from Bronze `100` (22s open timer) to Team of the Year `100,000,000` (108s timer). `CardCollectionConfig.Catalog` has **150 base cards**, **15 each across the ten CardType groups**: Bronze, Silver, Gold, Team of the Week, Ones to Watch, Destined for Glory, Hall of FUT, Hero, Icon and Team of the Year. It defines **6 mutation options** including Normal, for 900 possible catalog/mutation combinations. The launch roadmap previously discussed 15 packs; do not falsely advertise 15. There is no proof from these values alone that pack returns, income, and price ratios produce a healthy curve.

**Real playable systems:** one working plot template duplicated to six plots; conveyor, card wall, customers, front desk, pack opener/buyer, auto counter, physical progression buttons, online orders, world weather. A returning developer account entered a Studio playtest with `TutorialCompleted=true`, `PacksOpened=11`, and `CustomersServed=8`. A runtime screenshot showed a striking colorful world and multiple active affordances, but this is **not** an objective FTUE test or independent player satisfaction result.

**Retention:** 7-day reward definitions (`DailyRewardsConfig`), 9 daily quest definitions (place/open/discover/claim/serve/great deal/upgrade/delivery/buy), natural weather cycling 10 minutes Normal/5 minutes mutation, offline reward controllers, rarity broadcasting. These are *implemented systems*, not proof of D1/D7 results. Important risk: repetitive daily tasks or idling if all objectives devolve into passive countdowns.

**Controls / technical:** 786 authored text UI elements inspected in StarterGui, all `TextScaled=true`. Desktop-focused test cannot certify console or low-end mobile performance. Workspace contained ~12,873 descendants; six plots ~1,817 descendants each; 956 painted-grass descendants. GPU/CPU FPS, joining time and mobile memory have not been measured.

**Revenue P0:** `MonetizationConfig` has **three devproducts with `ProductId=0`**, **three gamepasses with `PassId=0`**, and Open Now product `0`. `PaidLuckOddsDisclosureReady=false`. Thus configured Robux commerce does not exist, despite UI/flow placeholders. Complete product creation, receipts and entitlement tests, or ensure nonfunctional offers are hidden and release explicitly as a non-monetized beta. If offering paid luck/random pack enhancement, numerical *outcome odds*, eligibility and PolicyService requirements must be met.

**Explicitly disabled:** `AscensionConfig.Enabled=false` (rebirth UI also hidden), plus a legacy `PackAutomationServer.Enabled=false` and legacy tycoon service. Do not count these as release features. Active worker paths use separate services.

**Analytics:** `FTUEAnalytics` implements onboarding and pack/customer/build/delivery/upgrade funnel steps and some custom events. No `AnalyticsService:LogEconomyEvent` was found in active server scripts; source/sink dashboards will require instrumentation.

## Proposed storefront and positioning

**Recommended title to test:** `Open a Soccer Card Shop!`.

Why: conveys the *shop ownership* differentiator that generic football-pack titles lack; the word `Open` also hints at opening packs. Current `Sell Soccer Cards!` sounds like only a trading mechanic. A/B or staged title/icon tests should measure actual CTR/PTR and bounce, not personal preference alone.

**Alternative title:** `Soccer Card Shop!` (shortest, strongest brand retention). Avoid putting an update bracket or fake event at the front permanently.

**Game description, copy-ready and consistent with current features:**

> Build your own Soccer Card Shop!
>
> Buy packs, place them in your shop, and reveal 3 football players.
> Collect 150 cards across 10 packs and hunt rare mutations.
> Earn cash from your card display, bargain with customers, and upgrade your store.
> Hire workers, order deliveries, complete daily goals, and catch special weather.
> Show off your rarest pulls and grow your shop even when you're away!
>
> Can you build the ultimate football card collection?

**Icon creative brief, 512×512:** one large **foil pack tearing open** in front of a gorgeous gold/aurora card featuring an invented/licensed-safe football-player visual; glowing particles restrained, thick contrasting light/dark shapes, small portion of colorful card shop background, no UI panels, no sentence text. Verify readability downscaled to 150px. Use actual game artwork rather than imitation of a competitor.

**Thumbnail A, 1920×1080:** strong shop ownership story: player standing in vibrant shop, physical wall of valuable cards and NPC customers, a single rare card highlighted, minimal 2-4 word caption such as `BUILD YOUR CARD SHOP` if legible. Thumbnail B: powerful 3-card opening moment, highest rarity center, small inset of the shop, caption `OPEN RARE PACKS`. Test which promise is truer and pulls better first-session retention. Thumbnail C optional: collection progression and weather, not a wall of buttons.

**Competitive comparison:** `Football Pack Opening!` emphasizes free packs, collect/sell and icons; SCS should claim shop ownership and customer negotiation as the difference. `Grow a Garden` shows a famously transparent buy -> wait -> profit loop; SCS can mirror clarity but must foreground active shop management. `Steal an Egg` emphasizes rare collecting plus player-to-player visibility and social stakes; don't bolt stealing onto SCS merely to imitate its trend.

## Shipping gate priorities

### P0: must address before broad traffic

1. **New user outside the developer account:** play five fresh accounts through the tutorial without hints; record confusion or refusal at each step, time-to-first-reward, first customer, next purchase and exit reason.
2. **Commerce:** configure actual IDs, receipts, entitlements and paid-random odds/policy, or remove the purchase promises from marketing/UI before beta. No placeholder upsell buttons that do nothing.
3. **Retention/telemetry:** attach `LogEconomyEvent` to successfully committed cash sources and sinks; run 3/10/30/60 min economy simulations, log rewards, capacity and dead ends.
4. **Device tests:** physically test Android/iOS and Xbox/PlayStation. Buying, placing, collection board select/claim, selling minigames, jump, close, camera, controller menu focus.
5. **Reliability:** at least 2 concurrent players, plots owned correctly, worker queues, autosell no protected value loss, offline save/rejoin, repeated cutscenes, pack placement restored and no duplicate claims.
6. **Visual proof:** final in-game icon/thumbnail card art represents actual packs and collection; capture scaled screenshots; resolve any remaining UI overlap or floor/billboard clipping.
7. **Metadata:** title, description, icon and thumbnail finalized *before* promotional traffic; clear terms and honest device support.

### P1: first few weeks, after stable beta

- Mini-event using existing weather; earned collection reward, transparent timer.
- Additional meaningful social mechanic directly related to cards (friendly collection comparison, cooperative restock objective). Only if tests show players value it.
- Larger permanent pack/content drop when data indicates players are actually reaching late tiers.
- Activate rebirth only after economy/explanation/retention testing; don't force it into launch.
- Icon/thumbnail experiments after basic retention is healthy.

## Verification limits and release decision

**Do not declare the game 90% likely to succeed.** It is visually and functionally much further along than a prototype, but success depends on actual early-session and repeat-session data. **Suggested decision:** polished *closed beta* after P0 checks; hold a large public marketing push until those checks and storefront art are complete. Nothing in this audit changed the production game or published the place.

### Sources and basis

- Studio: `PackConfig`, `CardCollectionConfig`, `GoalsService`, `DailyRewardsConfig`, `AscensionConfig`, `MonetizationConfig`, `FTUEAnalytics`, six plot descendants, current UI, one returning-account playtest.
- Roblox discovery: https://create.roblox.com/docs/discovery
- Roblox core loops: https://create.roblox.com/docs/production/game-design/core-loops
- Roblox onboarding: https://create.roblox.com/docs/production/game-design/onboarding
- Roblox LiveOps: https://create.roblox.com/docs/production/game-design/liveops-essentials
- Roblox metadata: https://create.roblox.com/docs/production/publishing/experience-icons and https://create.roblox.com/docs/production/publishing/thumbnails
- Roblox paid random items: https://create.roblox.com/docs/production/monetization/paid-random-items
- Comparable official Roblox listings: https://www.roblox.com/games/73780333145452/Football-Pack-Opening ; https://www.roblox.com/games/107778070777162/Steal-An-Egg ; https://www.roblox.com/games/15007983050/Grow-a-Garden
