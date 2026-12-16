# Soccer Card Shop: Codex's parallel work, October 12, 2026

## Separation of ownership

**Codex owns the tasks below in the production place `Card game thing`, placeId `118444757719309`.** Another assistant is **currently editing the cutscene and the weather HUD**, so **do not modify**:
- `StarterPlayer.StarterPlayerScripts.Cards.PackOpeningController`
- `StarterGui.MainHUD.WeatherPrototypeController`
- `ReplicatedStorage.CardShop.Assets.Cutscene3D`, cutscene sound templates, 3D scene visual templates, or `PackOpeningConfig`.

Do not touch the reference places `Place1` or `Rodeo!` except to inspect them. Use edit mode, preserve user-authored UI, take disabled `ServerStorage` backups before script edits, verify Luau compilation, and **do not publish without explicit approval**. Coordinate before starting playtests so an agent does not terminate the other agent's testing. No changes should duplicate or overwrite another agent's active work. Report each issue as **Fixed and runtime verified / Fixed but untested / Blocked**, with exact path, and do not recycle generic release checklists.

## Specific tasks to implement or finish

1. **Real Robux and monetary purchase integrity.** Audit gamepasses, developer products, gifting, server luck, cash bundles, upgrades, online dealer order products, and `ProcessReceipt`. Check that a receipt is idempotent, developer products grant **once**, an online Robux pack reduces dealer stock exactly **once** (a previous double-increment patch exists), a failed purchase grants nothing, and purchased buffs persist correctly. Check `MarketplaceService` timeouts and no phantom charges. **A current Studio runtime log reported `ReceiptId 2bf84fc90f0ec78a996029c74b91ba88 already being processed.`** Investigate the duplicate/in-flight receipt handler safely, check whether expected during playtest or an actual production idempotency/concurrency issue, and do not log/share full player purchase identifiers. The **Starter Pack dev product 3718055538** was reported **off sale** in Creator Dashboard; code cannot enable it, so report the external dashboard block without claiming it is fixed.

2. **NPC customer/worker gameplay and stuck-path bugs.** Stress-test customer arrivals, queue order, Front Desk manual customers buying a player's cards, and *walk-in card sellers* who bring their own card for a **timing minigame that reduces the amount the player pays**. Avoid confusing customer buy and sell directions. Inspect autoseller priority, customer paths, seller trade-in/appraisal distribution, worker buyers, opener routes, stuck desk/aisle cases and collision, disappearing cards, and collection-full recovery. The card-offer player-buying interaction should remain functional when the player has zero owned cards but enough cash. Never strip the authored gameplay to make the bug disappear.

3. **Persistence, recovery, economy-breaking duplication.** Inspect save/rejoin, multiple simultaneous plot workers, offline earnings (the offline 2x product must NOT be double-counted), carried packs, placed packs becoming ready offline, unopened ready packs, customer-purchased cards, receipt replay and cash claim behavior. Ensure a pack cannot be duplicated when the client disconnects during manual reveal or a server receipt arrives late. Do not nerf already-authored rewards without a concrete simulation. Include tests of zero cash, zero cards, full storage, and leave/rejoin.

4. **Console and mobile reliability.** Fix TopbarPlus navigation on gamepad, the left/right MainHUD menu button frame selection, gamepad prompts, first-person front-desk timing UI, custom hotbar, safe scrolling, focus restoration after a modal, mobile button hitboxes. Preserve layout: Scale-first UDim2, aspect constraints, Fira Sans, existing gradients, consistent button styles, keyboard-safe copy, no visible `|` characters, no all-caps UI spam. Test different screen sizes. Do not redesign UI beyond the defects.

5. **UI and economy polish, targeted.** Inspect index collection/packs naming parity, card wall pages and overlays, daily/quest reward flows, offline earnings popup, upgrades, dealer restock timer, cash odometer, world labels and announcements. Find and repair concrete squish/overlap bugs and payout anomalies; provide before/after. Check notifications aren't spammed, and the "full UI" scenes suppress other overlays without permanently hiding controls. Most of the base UI and sounds have already been authored: **verify and preserve**, do not rebuild generically.

6. **DJ party, admin and seasonal features not cutscene-related.** Audit the new `ServerScriptService.Core.AdminDJPartyService` and authored `MainHUD.Frames.Admin.Inside.Main.Global.DJParty` controls from the imported booth and R15 DJ model. Ensure admin-only server validation, duration/cooldown, reliable cleanup, server-wide music/lighting effects, readable control labels, no abnormal model physics, mobile/console. For `RAINBOW` and `AURORA`, validate imported `Lighting.SCS_EventSkies` and existing `Core.WeatherWorldController`; **do not edit** the weather **HUD** while another assistant owns it. Use `Rodeo!` as a reference only.

7. **Release-specific defects newly discovered in logs.** Gather current client/server Studio runtime warnings and fix real regressions, not anticipated hypothetical ones. Don't confuse `[Starter Pack live price unavailable: offsale]` (dashboard action needed) with a scripting error. Keep a brief reproducible bug log, edited source paths, and verification details.

## Important project constraints

- This is a real 6-plot Roblox Soccer Card Shop with 150 cards and 10 configured packs; cards generate passive income, purchasable packs, manual front-desk trading/minigames, workers and online dealer orders.
- **AutoCollect Cash is a paid gamepass** (gamepass `2026352714`), which collects **cash** every **90 seconds**; do not make it free or change it to auto-collect cards.
- Offline boost is **2x**, not 10x, and is not supposed to multiply pre-boosted display earnings twice.
- User wants a visually distinctive authored UI, not generic frame clones, and strong meaningful upgrades without economy-breaking mechanics.
- Take ownership of these separate service/UI files, and tell the other assistant before editing any shared resources that could affect their current work.
- Finish the tasks and report fixes and remaining blockers; don't merely produce another list.
