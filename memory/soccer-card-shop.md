---
name: soccer-card-shop
description: "Sell Soccer Cards! / Soccer Card Shop (place 118444757719309, universe 10768562574) state as of 2026-10-12 from Codex. Commerce IDs, receipt rules, hardening status, packaging direction, rejected V8 aura."
metadata:
  node_type: memory
  type: project
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-02T02:28:17.324Z
---

Imported from Codex 2026-11-01. State as of 2026-10-12; re-inspect before relying on it. Newer work on this place may exist only in Codex sessions.

- **Scope that exists:** 150 cards, 10 families, 10 packs, solo-first loop (build shop, open packs, keep or sell, earn, better packs). Balls, boots, jerseys, plot expansion and fantasy XI are planned, not built.
- **First-join HUD:** `CardShopTutorialController.hideMainHudForTutorial()` hides the main HUD, so a crowded HUD is the returning-player state, not first-time overload.
- **Passes:** Auto-Collect `2026352714`, 2x Cash `2026700714`, Fast Packs `2026628754`, VIP `2026124770`, Auto-Bargain `2027007243` (199 Robux; server caps timing at 0.78 and rapid bargain at 0.65, on purpose).
- **Products:** Open Now `3717854411`, Open All `3717855395`, Offline 2x `3717855438`, `3717855689` is now 2x Server Luck 15 min (79 Robux, capped floor, not a stack). `MonetizationConfig` maps 10 Online Order and 66 upgrade products. Starter Pack `3718055538` at 9 Robux: its Creator Hub for-sale change was an UNSAVED DRAFT, so it isn't purchasable until saved.
- **Receipts:** reward and receipt commit together in the player-data `UpdateAsync`; in-flight duplicates return `NotProcessedYet`. If the player reached the tier with cash while the prompt was open, grant equal cash compensation. Paid-random packs and paid luck stay gated behind exact odds disclosure and `PolicyService`. See [[roblox-gifting-and-receipts]].
- **Hardening status:** Edit mode only, no playtest or publish; only syntax checks passed. Still to verify: receipt retry and rejoin, seller timing, zero-cash recovery, worker routing, mobile and console, DJ audio cleanup. Log: `artifacts/codex_release_hardening/STATUS_2026-10-12.md` in `Documents\New project`.
- **Publishing:** the connected API can't publish places. Creator Hub changes don't publish scripts; a manual Studio Publish is needed.
- **Cutscene:** `StarterPlayer.StarterPlayerScripts.Cards.PackOpeningController`, archive `ServerStorage.SCS_3D_CutsceneArchive_20261012`. During hardening it was off limits because another assistant owned it. Polish unverified.
- **Packaging:** title `Open a Soccer Card Shop!`, money shot is the real blue/cyan pack tear to a blue card reveal, using `art/marketing` `-v2` assets. Generic gold cards are misleading. Use original fictional athletes only.
- **Mutation aura:** V8 is REJECTED, not a baseline. Vault note: Soccer Card Mutation Aura Handoff.

**Edit-mode audit 2026-11-01 (no playtest, no edits):** the place is named "Card game thing" (Studio and public listing), 4 visits, 0 CCU, updated 2026-10-27. Contrary to the "fictional athletes" note below, `CardCollectionConfig` uses REAL player names (Messi, Cristiano Ronaldo, Mbappe, Haaland, Ronaldo Nazario) with portrait assets on all 150 cards; likeness not viewed. 900 discoveries (150 x 6 mutations). All 190 live scripts pass `loadstring` (syntax only). Fantasy XI does not exist: `FantasyLeagueEventService` is a disabled 17-line teaser and the `FantasyLeagueEvent` booth is still in Workspace. No trading or grading found by name in the top-level script list; grep was truncated, so not proven absent. 45 backup folders in ServerStorage hold about 226k lines of script versus about 71k live. Real-name decision still open with Daniel.

**Lane check 2026-11-01:** Daniel was discouraged by My Trading Card Shop (place 104927460048415, 2,138 CCU, created 2026-09-26, BETA, multi-category, 750 likes to 131 dislikes). TCG Card Shop 1,455 (2026-09-21), Collect Cards 787 (2026-09-30). All about five weeks old. Older decay warning: Card Shop Friends 73 from 11.9M visits. Daniel said a crowded lane is fine; my recommendation was to finish this rather than abandon it, with football squad play as the difference. Not yet decided by him.

**From the ChatGPT handoffs of 2026-10-09 to 10-12 (history, re-inspect):**
- Auto-Collect is paid (129 Robux, every 90s). An earlier AI kept making it free and Daniel rejected that. The Oct 10 plan calling it free is superseded.
- Regular customer buys the player's card; walk-in seller brings their own card and the timing minigame lowers the price. Trades and appraisal are separate. Don't conflate them.
- Cutscene calls: no generic pack-burst particles, no rarity stingers (`RareHit` etc. archived), background music ducked to 0.32 and never silenced, Pet Simulator style white-hot pack climax. These apply to Card Game Thing, and [[card-shop-anim-direction]] wins for the new prototype.
- Economy: offline was 10% for 4h. Proposed cap: 2.5% for 1h, at most 10% of the next pack's price, $1M base across the whole collection. Live paybacks ran 7s Bronze to 270s TOTY, and the simulated 60-minute wallet swung from $51.6M to $5.9B on pack availability alone, so no payback table is validated. The offline patch was prepared but not applied at that date.
- Before selling: Robux cash that can buy random packs may count as indirect paid randomness (verify in the docs). The biggest cash pack gave 250x the cash per Robux of the smallest. VIP and 2x Cash could stack to x4. Read prices live for regional pricing.
- A 15-badge plan in batches of 5 per GMT day and 6 extra funnels are in `Sell_Soccer_Cards_Monetization_Badges_Funnels_Release_Audit_2026-10-11.md`. Reusable when badges and analytics get built for the card shop.

Related: [[tackle-soccer-stars]], [[crate-shop-build]], [[codex-working-preferences]].
