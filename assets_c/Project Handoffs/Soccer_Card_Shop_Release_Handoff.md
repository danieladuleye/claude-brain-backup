# Soccer Card Shop: Release Handoff and Remaining Checklist

**Studio place:** `Soccer card game`, place ID `118444757719309`.
**Status:** This is a handoff, not an implementation report. The tasks below have NOT been completed by the creation of this checklist. Never publish the game or alter actual player save data without explicit permission. Always verify changes in Studio edit mode and with isolated tests, then stop the tests.

## Verified baseline from the current Studio build (8 October 2026)

- **11 defined pack types** in `ReplicatedStorage.CardShop.Configs.PackConfig`.
- **54 actual distinct catalog entries** in `ReplicatedStorage.CardShop.Configs.CardCollectionConfig.Catalog`; `TotalBaseCards = 54` and `TotalDiscoveries = 324` with six mutations.
- **Target:** 15 pack types x **10 distinct base cards per pack** = **150 base cards** and up to **900 base-card/mutation discoveries** with the existing six mutations. Add 4 packs and 96 base cards, and redistribute/expand all pack pools to 10 each. Do not count variants as additional base cards.
- **Critical confirmed data mismatch:** In `CardShopServer`'s first-ever pack, the source claims to grant Rafael Leão, Griezmann and Cole Palmer using `MakeCatalogCard(28)`, `(46)` and `(57)`. The live catalog actually resolves index 28 to Pedri (Legendary), 46 to Carlos Tevez (Epic), and **57 is out of range and falls back to Ethan Wheatley (Common)**. Fix the welcome reward with verified valid roster indices and portraits; do not rely on stale comments.
- **UI stroke audit:** 5,102 `UIStroke` instances total, **2,573 FixedSize** (2,454 on text objects, 119 elsewhere), 2,529 ScaledSize, and **5 ScaledSize strokes with thickness >= 1**. Several scripts actively force FixedSize; editing GUI properties alone will not persist at runtime.
- A working `MainHUD.Top.Home` button and server-authoritative Home teleport have already been implemented and tested on each player's plot. **Preserve Top's original position; do not reposition or redesign it**. The user-provided screenshot shows Top visually overlapping the admin voting overlay.
- The tutorial, daily quests, progression, pack cutscene, customer transactions, offline earnings, mutations/weather and FTUE analytics are existing features. **Audit them, do not assume they're missing or recreate them from scratch**. The old phone feature, shoplifter concept, and retired sell implementation are archived; do not resurrect without user approval.

## P0: Immediate HUD and visual work

- [ ] **Top visibility:** Hide `MainHUD.Top` throughout an active tutorial; also hide for new players before the tutorial appears when appropriate. Show after tutorial completion only if no active vote/cinematic prevents it.
- [ ] **Top during admin voting:** While `MainHUD.Other.Voting` has an active vote, hide Top. When vote ends or expires, restore Top only if tutorial is over. Handle joining during votes, overlapping vote/tutorial states, load screen, respawns, replaced votes, and vote dismissal. Make one centralized visibility function. Relevant code: `StarterPlayerScripts.Core.AdminVoteController`, `Tutorial.CardShopTutorialController`, and MainHUD. Do **not** move Top.
- [ ] **Convert all UIStroke modes:** Set `StrokeSizingMode=ScaledSize` throughout authored and dynamically created UI. Keep `Thickness < 1` always; typical text-label range ~0.04–0.14, adjusted visually to size. Review thick decorative frames separately while respecting the user's ScaledSize requirement.
- [ ] **Prevent runtime reversion:** Audit and change every script setting `FixedSize`, especially `Core.CardShopClient`, `Core.UITypographyController`, `Customers.RapidSellController`, `Cards.PackOpeningController`, and `ReplicatedStorage.CardShop.Modules.FootballCardVisual`. Review `Contextual` vs border strokes and shadow/double-layer appearance. Verify both Studio properties and runtime on all six plots, first and second player, mobile sizes.
- [ ] **Minor UI polish:** Correct clipping, incorrect anchors, occlusion/readability at distance, uneven spacing, excess stroke weight, modal/inset behavior, overlaid popups and vote text, blurry icons, responsive scaling and controller navigation. Follow the game's **existing** gradients, font/weight, buttons and frames, not a generic replacement theme. Preserve existing functionality.

## P1: Worker settings return, rebuilt as ONE existing-style frame

- [ ] Make one `MainHUD.Frames` Worker Settings modal using the game's established UI. Inside, **three separate content sections/pages**: **Pack Buyer**, **Pack Opener**, **Auto Seller**. Each worker's interaction directly opens its specific section, not a generic landing page. Ensure only one section visible at once and a consistent close button.
- [ ] Add/reinstate a reliable `ProximityPrompt` on each relevant worker with interaction distance, correct owner validation, and mobile/gamepad support; no triggers for another player's worker. Handle multiple buyer/openers opening their respective category as appropriate.
- [ ] **Buyer** settings: enabled/paused, permitted pack tiers, safe cash reserve, optional purchase priorities/budget. Audit actual existing `PackBuyerEnabled`, `PackBuyerAllow_*`, `PackBuyerCashReserve` fields. Define user-facing behavior clearly.
- [ ] **Opener** settings: enabled/paused, allowed tiers, opening priority (e.g. oldest ready first) and safety. Reconnect existing `PackOpenerEnabled`, `PackOpenerAllow_*`, `PackOpenerOldestFirst` fields.
- [ ] **Auto Seller** settings: Off / Duplicates / All with safety guardrails, confirmation of destructive modes, and accurate visual status. Reuse/persist existing `WorkerSellMode` without making it easy to auto-sell rare singletons accidentally.
- [ ] Persist/reload every setting correctly; validate changes server-side and update work queues immediately. Never rely on client-set Attributes for authoritative permissions. Regression test worker NPC movement, reservations, collision, queue state, and recovery after rejoining.

## P2: Release content: 15 packs, 150 cards, 6 mutations

- [ ] Design four additional clear football-themed pack tiers, positioned meaningfully in the existing economy. User will approve names/themes/prices before locking them. Update `PackConfig.Order`, definitions, mutation prices, spawn weights, art, cards, rarity presentation, drop/pity and UI references.
- [ ] **Exactly 10 unique base cards in each of the 15 pack pools.** Current catalog has 54: author 96 more unique cards and expand/reassign existing pools. Ensure indices point to their intended entries; no out-of-range fallbacks, unwanted cross-pool duplication or blank assets.
- [ ] Decide the complete 150-player roster, ratings, rarity distribution, nationalities/flags, income, relevant art/portraits and permissions. Verify text, 3D displays, previews and card cutscene; ensure consistent names and no missing icons.
- [ ] Make the new pools available across conveyor lanes, online order/delivery shop, rewards, index, worker allowlists, special/admin events and serialization. Validate old saved pack keys, collection cards and mutations still decode and display after any catalog migration.
- [ ] Recalculate index set bonuses (currently 9/9 assumptions), page counts, the 150-card maximum, discovery counter and UI performance. 150 x 6 = 900 variant discovery combinations; keep scrolling/index rendering efficient on mobile.
- [ ] Test all 15 pack prices, rarity weights, first free Bronze, 3-card reveals, timers, hold/placement ghost, collection storage capacity, no duplication on disconnect, and 6 mutations with all tiers.
- [ ] **Fix the verified welcome-pack mismatch** listed in the baseline and test actual received cards, names, rarity, OVR and portraits, rather than trusting the code comments.

## P3: Research and rebalance the economy with simulations

- [ ] Research the correct **Anime Card Collection by Crew Simulators** (Roblox place `76285745979410`), its community wiki/pack prices, collection economy, grades, drop tiers, pack unlocks, income and multipliers. There is an unrelated **Peak Anime** experience of the same name, so distinguish them by developer and place ID. Do not invent prices from unsourced sites; if a price isn't verifiable, mark it unverified and measure in-game.
- [ ] Compare additional Roblox card collectors / pack-opening simulators and TCG Card Shop Simulator; identify only mechanics relevant to a fast, solo-development-friendly football shop. Record specific findings, sources/dates, and what is or is not worth borrowing.
- [ ] Build a deterministic simulation covering new-player and advanced-player trajectories, starter cash, the first free pack, earnings per second, pack buyback time, pack timers, NPC purchase/sale income, rewards, workers, upgrades, rebirths, offline income, mutation events, boost multipliers, luck/pity and paid vs free acceleration.
- [ ] Run 5-, 15-, 30-, 60-minute, several-hour and multi-day simulated paths (low-roll, median, high-roll), plus high spender / 100% free-player paths. Identify cash bottlenecks, runaway inflation, dead-end tiers, high-priced pack inaccessibility and rewards that trivialize progression.
- [ ] Establish an explicit pack-price curve and reward curve and compare expected improvement per minute. Keep upgrades useful; make sure the 15-tier addition doesn't break existing purchases, economy, leaderboards or save data.
- [ ] Stress-test purchase concurrency, pack automation and offline earnings to catch free-cash or double-reward exploits.

## P4: Functionality, anti-cheat and quality of life

- [ ] Full first-time tutorial validation, including slow and rapid clicking, buying before loading, having no cards at checkout, another pack waiting/opened, gamepad/mobile, disconnect, and respawn. Check the claim, front-desk construction, customer arrival and trade success. Confirm the user can finish the full loop naturally.
- [ ] Save/rejoin/load test every important state: cash, 150-card collection, discovered variants, packs held/placed/timing state, customer checkpoint, builds, workers and their settings, upgrades, claims, quests, offline earnings, deliveries, daily rewards and codes. Verify idempotency and failure recovery.
- [ ] Customer pathfinding/queue checks: ordinary customers, collector/high roller/bargain hunter/trader, manual/auto counter priorities, workers, simultaneous queues, missing stock, collision, rare arrivals and interrupted trade minigame. No persistent camera lock or cursor trapping.
- [ ] Pack flow checks: buy prompt price matches server charge, free-pack recovery, first 8-second pack, ghost and placement validation, ready/open prompt, multiplayer contested prompts, skip reveal, cutscene freeze, duplicate request, storage-full failure, worker opening and autosell interactions.
- [ ] **Server-side anti-cheat pass:** remote throttling, plot ownership, allowed pack keys/mutations, server-verified prices/rewards, placement bounds, debouncing, collection manipulation, cash and income, rewards/codes/deliveries and secure admin commands. Test exploit-like inputs in synthetic Studio sessions; don't affect live player data.
- [ ] **Multiplayer + stress:** 2/6-player tests with full plots, conveyor + NPC density, late join/rejoin, parallel transactions, rapid action spam, orphan GUI, second-player world SurfaceGui visibility, memory and replication load. Stop tests after each pass.
- [ ] **Performance/mobile/console:** test aspect ratios, touch targets, InputGlyphs, TextScaled and ScaledSize strokes, UI density, low-end VFX, streaming enabled/long-distance billboards, particle budgets, network ownership and NPC physics.
- [ ] **QoL pass:** clear validation feedback, predictable interaction prompts, highlight what to do next without clutter, short and meaningful notifications, skip/fast-forward, accessibility toggles, concise worker status, convenient collection claiming/bulk tools, notification suppression during cutscenes/loading, persistent UI state consistency.
- [ ] **Technical restructuring:** modularize large scripts carefully, consolidate duplicate GUI/control and ownership code, single source of truth for packs/cards/worker modes, clean deprecated code without breaking save compatibility, remove unused listeners and excessive event polling. Set up a quick reproducible regression matrix instead of large untargeted rewrites.

## P5: Release review, telemetry and signoff

- [ ] Keep and verify **existing** `ServerScriptService.Core.FTUEAnalytics` (already tracks tutorial funnel, purchases, milestones, upgrades, deliveries and session duration). No need to recreate it. Confirm events are correct in Studio and Roblox production reports after permitted release. Track real user dropoff rather than inventing retention scores.
- [ ] Final audio/visual pass: card reveal sounds, win feedback, gradients, card portrait/OVR visibility, animation consistency, worker feedback and clear first/late-game payoff.
- [ ] Inspect published-vs-edit state, all remotes/events, warnings/errors, saved-data migrations, underpowered devices, UI consistency and purchase monetization fairness. Require a tested rollback/backup and explicit approval before publishing.
- [ ] Invite genuinely new Roblox players to try the first five minutes without coaching. Observe confusion/abandonment and only fix *reproduced* issues.

## P6: Only after Soccer Card Shop is release-ready

- [ ] Begin planning and building the **Fantasy League** update. Do not fold Fantasy League scope into the initial 15-pack / 150-card release unless user explicitly changes priorities. Draft how Fantasy League complements existing collection, cash and customer loops without introducing a second confusing game.

## Working rules for the next chat

1. Inspect the live Studio build before changing anything; verify item already exists and identify its actual hierarchy/style.
2. Apply small targeted edits in **Studio edit mode**. Don't relocate the user's `Top` frame or recreate finished systems.
3. Run solo and two-player synthetic tests, verify outcome and lack of new runtime errors, then **stop** testing sessions.
4. Never publish, overwrite real user saves or alter production data without explicit permission.
5. Distinguish **confirmed bug**, **unverified risk**, and **design opinion**. Report actual outcomes, not generic Roblox advice.

## Initial external reference notes

- Anime Card Collection by **Crew Simulators**, Roblox place `76285745979410`: https://www.roblox.com/games/76285745979410/Anime-Card-Collection
- Reference overview https://earnaldo.com/blog/anime-card-collection; an August 2026 community summary reported **44 packs x 9 cards** as a dated floor, not a verified current count. Exact pack prices must be verified against a correct-game wiki or direct current gameplay before incorporation.
- Avoid confusing it with Anime Card Collection by **Peak Anime**, place `81089945895600`; similarly named sites can cover a completely different game.
