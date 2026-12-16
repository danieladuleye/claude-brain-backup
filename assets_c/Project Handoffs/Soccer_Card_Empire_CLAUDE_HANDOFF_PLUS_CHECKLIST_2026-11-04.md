# MY SOCCER CARD EMPIRE | CLAUDE RESTART BRIEF
## Everything changed after Claude's previous pass, what the owner asked to relay, what passed, and what remains

**Prepared November 4, 2026.** This introductory brief is specifically written for Claude returning to the project after a previous handoff. Following this brief is the complete 802-line V8 historical master handoff with its 27 sections and approximately 192 original outstanding tasks. **Read BOTH this brief and the attached historical ledger.** The newest changes below take precedence over stale descriptions in the older checklist.

**IMPORTANT EVIDENCE LIMIT:** This is the latest preserved development record, not a new live Studio inspection. As of preparation, no Roblox Studio process was connected to this ChatGPT session. `[Saved]` means source/hierarchy was reportedly changed in Studio; `[Tested]` means a narrow actual Studio runtime check took place; `[Open]` means there is no sufficient proof of complete behavior. None of the work below was reported published to Roblox.

## 0. Exactly where Claude stopped versus where ChatGPT continued

**Claude's previous reported contributions**, before the subsequent ChatGPT editing passes, were: maintaining the user-authored unified counter rather than treating its 3 Counter + 3 CounterTop parts as six separate checkout counters; till/camera exit adjustments; two-column phone scrolling; reviewing flyer/entrance bell/rain scripts; trying to reproduce the Card Game Thing rainbow-edge Robux purchase prompt effect; cash-label sync; checking pack prices; and pad styling. Those were earlier reports, **not acceptance tests of the current build**. Claude then ran out of usage credits / stopped.

**ChatGPT's subsequent edits fundamentally shifted the project:** a physical checkout prototype was migrated into the real game as V3, prior checkout UI was archived, camera/click/payment handling was revised against the owner's changed blockout, the world was narrowed to one claimable Plot1, Home/phone/modal/admin UI behavior was rewritten, game startup and hotbar bugs were addressed, genuine Location2/Location3 buildings and per-location save/travel were implemented, building grid and description bugs were fixed, Admin Luck's conveyor/card/mutation/persistence pipeline was corrected, both Admin pack lists gained real ScrollSizing, a pure level-up preview command was added, and several missing flag/NPC asset issues were diagnosed. **This is real progress but NOT a completed game or validated release.**

**Current place:** `My Soccer Card Empire`, place ID `118739277643069`; last known Studio process `instance:ohs-ta4` (ephemeral and must be re-discovered). Checkout prototype reference `ui and table test`, place ID `82218072468875`. The main place has ONE claimable `Workspace.Plots.Plot1` and separate travel destinations `Workspace.Plots.Location2`, `Location3`. The original primary Plot2–Plot6 were *archived to ServerStorage*, not permanently deleted. Treat the latest edit-state as authoritative, not a backup or the prototype.

## 1. Non-negotiable owner instructions to pass along

1. **Respect owner-authored changes.** Do not relocate Home's default position, resize or redesign the original tutorial/quest banner, shrink the level bar's Y dimension or alter its moved-up placement, redesign the original loading screen, overwrite manually edited CheckoutV3 Exit/Notice, or replace the owner's verified admin-message artwork. Change ONLY the behavior/placement specifically requested.
2. **Physical-only checkout.** A real NPC brings items to the physical tray; click highlighted cards/packs; objects fly into the real bag; use the physical computer screen for itemized count/totals; NPC holds cash or payment card toward the cashier; click that physical tender; a card visibly swipes through the POS. Only a short instructional hint and Exit are allowed as checkout UI. **NO** old scan list, on-screen change-counter, bargaining/negotiation panel, payment keypad, fake tender selection or cash/card amount input screen. The old code is archived; **DO NOT restore it**.
3. **Plot1 is currently an intentional BLOCKOUT.** Owner simplified the actual counter/computer/tray/reader/bag. Do not add ornate decorations or rebuild the other five multiplayer plots until Plot1 design is approved. Locations 2 and 3 are the owner's later requested *separate progression locations*, NOT two restored multiplayer starter plots.
4. **Editable UI in Studio EDIT mode**, not invisible runtime-only frames. This especially applies to the Locations dock and its Rows, admin UI, phone apps, CheckoutV3 Notice/Exit, build UI. Keep the original template hierarchy/styling.
5. **Full-screen HUD choreography must be consistent:** while modal windows open, appropriate HUD groups leave screen smoothly; phone must not fight FrameFocus; Home should be visible in normal free roaming but hide for an actual tutorial, modal or admin vote; during checkout every non-tutorial HUD element stays hidden even if an unrelated controller tries to bring it back. Restore saved original positions/interactivity on exit. Only add blur to menus, not build/checkout.
6. **Level bar displays `Lv CURRENT` on LEFT and `Lv NEXT` on RIGHT**, adjusts X fill proportionately, never changes authored Y height. Day/time details belong in phone, not a bulky level-bar label.
7. **No UIStroke/TextSizeConstraint design drift:** use TextScaled, appropriate scaled strokes, maintain authored style. Avoid rays, excessive thick strokes, garish colors and stray panel clones. Use ScrollSizing for ScrollingFrames that contain content.
8. **Single task group at a time, but NEVER lose the master checklist.** Do actual fixes, small demonstrable acceptance tests, report what was changed/passed/open, preserve backups and user edits. The owner repeatedly complained about tiny generic checklists and broad unearned “done” statements.
9. **Do not silently publish, duplicate, delete or wipe a real datastore.** Preserve the current main Roblox Studio edit state, server authority, owner settings and the owner's existing Studio profile. The live datastore and Studio testing datastore are separate; prior tests used `CardShop_studio3` (vs live `CardShop_v3`).
10. **Sound/asset reference fidelity:** study `Card game thing`, `Tackle Soccer Stars!`, `slime rng (1).rbxl`, `LimonkowyTemplate.rbxl`, and `Roll a Slime Army` as references where useful. Available Slime RNG *Toolbox* sounds only; don't claim unrelated/private sounds can play. Spritesheets for weather VFX rather than many performance-heavy beams, although deliberate trigger beams are fine.

## 2. What was changed AFTER Claude: physical checkout and camera

**[Saved] Production V3 migration.** The earlier `ui and table test` prototype was treated as a source, not the finished game. In main, `StarterPlayer.StarterPlayerScripts.CheckoutV3Client` is the active checkout client; `ServerScriptService.Modules.CheckoutWorld` handles world visuals; `CheckoutEngine` handles server state/validated actions; `CashierZoneController` controls zone activation; `ShopCore` remains the authoritative underlying shop economy/data integration. Live remotes include `CheckoutV3Start`, `CheckoutV3Stage`, `CheckoutV3World`, `CheckoutV3End`, `CheckoutV3Action`. Old clients and GUIs were archived in `ServerStorage.ArchivedCheckoutLegacy`; do NOT conflate necessary ShopCore state with obsolete legacy UI.

**[Saved] GUI behavior and owner art.** Live `StarterGui.CheckoutV3` has the minimalist `Notice` and `Exit`, using the author's own positions and styling. Removed old V3 `Panel`, `Payment`, `Offer`; old `ReplicatedStorage.CheckoutV3Template` was archived as `CheckoutV3Template_OLD_DO_NOT_USE`. Client binds to real `PlayerGui.CheckoutV3`, sourced from StarterGui. Following a late startup fix it can create ONE fallback clone from the *same authored StarterGui version*, not from obsolete assets. Notice lines were converted from shouty all-caps into sentence case. When tutorial step < 6, `TutorialKit` is allowed during physical checkout for onboarding spotlight, but general HUD remains hidden. `UiLock.Lock('checkout')` prevents rogue HUD re-enables during sales.

**[Saved] Owner's reworked simple desk.** Plot1's actual user-authored gray computer/POS/single tray/physical multi-part bag was retained. Existing monitor face Part was renamed `Screen` so scripts and camera can address it; its `SurfaceGui` is on the Right face. PackingBag.Base was made its actual model PrimaryPart. CashierZone retains owner's position/size; volume has faint green transparency .91, non-collidable and perimeter beams. Do not insert prototype ornamental counter art or misinterpret the real 6-piece structural counter as duplicate registers.

**[Saved] Camera revisions.** An early geometry-aware client version used FOV 74, responsive fit and restrained parallax: positional X `mouseX*0.12`, positional Y `-mouseY*0.05`, vertical focus `-mouseY*0.14`, and corrected excessive focus sweep. Later edited to account for the owner-facing monitor orientation and simplified Plot1, so **inspect current source rather than paste an old camera revision**. Target is quick, pleasant mainly horizontal parallax with only a little vertical travel; camera raised slightly, free cursor, monitor AND tray in view, no avatar/NPC blocking, correct oriented payment view. Space/jump or Exit/gamepad B restores Custom camera, mouse, movement and HUD; exit positions player beside register, not at rear of shop.

**[Saved] Interactions.** ClickDetector route and additional proximity selection detect only actual ready tray items or hand-held tender, including mouse/touch; controller A/X physical action and B exit; server validates. `CheckoutWorld.createItem` fixed undefined variable `index` to correct `i`; queued tray items now spawn at the center of tray, up to four unbagged in 2×2 grid; basket removed only after last physical item arrives on tray. Tender model is welded into customer's right hand with R15 IK reach / R6 shoulder fallback, oriented toward cashier. Card payment uses reader-local X motion, not absolute world X. `CheckoutEngine.Act` rejects a second TakeTender action. Cash popup over bag clones authored `StarterGui.HUD.Stats.Cash.Number` and `Double` to preserve genuine gradient, outline and typography. Shop title on in-world computer now uses actual `player.Name` rather than `DisplayName`/placeholder.

**[Tested, narrowly]** A prior playtest entered the zone and saw Scriptable camera/physical props, one tray item existed, server Scan accepted, physical tender appeared, TakeTender accepted, Space restored camera/mouse/HUD. Later one-client blockout test created a highlighted item, customer and physical CustomerCard; some stage movement was seen. **NOT tested to sign-off:** actual player clicks and visual journey, item trajectory/squish feedback, register screen readability, full cash+card sales, 3+ consecutive customers, NPC queue/customer bag exit, exploit/race cases, mobile/console, or broad multiplayer. Current physical checkout is still a major open milestone.

## 3. What was changed AFTER Claude: UI choreography, admin appearance, tutorial and inventory

- **[Saved] `FrameFocus`** now detects `HUD.Frames` visible modals and slides Stats and Dock LEFT, Buttons RIGHT, DayBar UP, Boosts and Notif DOWN; positions derive from original `StarterGui.HUD`, preventing creeping offsets. Cancels old tween chains on rapid toggles, considers reduced motion, ZIndex raised; menu blur now size 7 and camera-parented, NOT a huge Lighting size 18. No menu blur during build/checkout/vote. A later fix corrected non-interactable offscreen buttons (`(not shouldHide) and state.interactable`).
- **[Saved] `PhoneClient`** respects shared `FrameFocusOpen` attribute, closes/defers on modal opens, no longer looks for deleted legacy checkout and preserves its own owner's artwork/phone motion. Home is animated by its own `HomeTeleportController`, not two conflicting tween sources. Home hides during modal and `AdminVoteActive`, but is normally visible outside tutorial.
- **[Saved] `Presentation.AdminVoteController`** sets/clears `AdminVoteActive`, closes overlapping modals, moves Stats upward like Tackle Soccer Stars while voting, cancels stale tweens and restores state after vote.
- **[Saved] Admin global message renderer** preserves owner's actual `AdminMessageTemplate.Background` image `rbxassetid://72045598550718`, renamed `VerifiedIcon` (it's a custom verification graphic). `GlobalMessageView` no longer overwrites name/message gradients, strokes, colors, dimensions or authored transparency. It fills filtered sender/colon/body and Double texts and animates message stack/fade. Admin-sent message remains separate from automated weather/luck announcement template; do not flatten both into one generic event popup. A truncated `AdminPanel` source was restored from full 463-line backup.
- **[Saved] ServerScriptService.HotbarService was disabled**, because it reparented every Tool to nil and generated ghost/empty inventory state. `PackCarryService` now reconciles visible equipped pack model with actual equipped Backpack Tool, clears orphan motor/IK visuals and rebuilds missing visual when valid. **Runtime full inventory verification is open**.
- **[Saved] `BuildClient.setLabel`** now updates actual authored Name/Text/Double overlays, fixing black unreadable item descriptions; controller selection also updates info text. Still needs device visual review.
- **[Saved] Tutorial:** first-sale `TutorialKit` can show during V3 checkout, but adaptive pointer/cutout/animation full flow remains unfixed. Keep original banner size/design and merely its revised position; pointer image `14252552237`, texture `14252552196`; adapt spot to actual 2D/3D object bounds, screen inset and mobile scaling, don't block physical payment.

## 4. What was changed AFTER Claude: real locations, independent saves and build system

**[Saved] The Locations dock exists in Studio.** `StarterGui.HUD.Dock.Locations` is `Visible=true` and shows even with one owned shop. `StarterGui.HUD.Frames.Locations.Row1/Row2/Row3` are REAL editable rows cloned from existing design (not created only when game runs). `LocationsClient` binds owned/current/locked states, handles server switch, modal closing and controller focus. `DockClient` handles Settings/Shop mutual exclusion, console B, correct V3 focus. Dock's four button layout was made square/even without changing authored Dock position.

**[Saved] Actual location buildings.** Separate genuine `Workspace.Plots.Location2` and `Location3` are copies of the owner's Plot1 blockout structure, with Shop, CheckoutStation, staff/customer paths, doors, conveyors, upstairs shell and ShopSpawn. Initially built 360 and 720 studs along X but then relocated to avoid collidable mountain/rock geometry: last positions approximately **Location2 `(0,0.7,700)`, Location3 `(500,0.7,700)`**. They are flagged as location shells and **are not** primary player claims. Plot2–Plot6 were archived and should stay untouched for now. Each shell originally counted ~356 descendants.

**[Saved] Server semantics.** `PlotManager.ChangeLocation` uses `RequestStreamAroundAsync` BEFORE releasing/claiming and rechecks ownership; `PlotManager.Get(player)` resolves active physical location. `MetaService` snapshots current shelves, stock, furniture, upgrades, appearance and second-floor state into per-location `data.Shops`, restores destination and teleports, while global cash/collection/reviews remain shared. `Boot` reclaims saved location on join. Owner can't switch during checkout/build/pack opening. `MetaService` serializes per-player SwitchShop/Franchise to avoid duplicate calls. Unlock requires actual next location model and correct floor/upstairs prerequisites, uses authoritative `PackCards.LocationCost`, refunds on aborted switch using SetCash; UpgradeService hides fake pad if no available next location; second-floor and release hooks have race guards. Server makes location models available only to the player allowed to own them. **This is not a full multiplayer architecture** because one shared shell cannot serve multiple independent owners.

**[Saved] Offline income guard.** ShopCore's first shop load marks `OfflineSettled` so switching from Location1 to 2 to 3 doesn't repeatedly credit the same offline period. This is a DUPLICATE-PAYOUT FIX, not a claim that separate owned locations all generate offline earnings.

**[Tested, narrowly on existing Studio owner save]** Loaded `yo_aduns` with DataLoaded true, `ShopCount=3`, `ActiveShop=1`; SwitchShop 1→2→3→1 worked via actual server RemoteFunction, client and server active shop consistent. Distinct furniture counts Plot1=60, Location2=1, Location3=13; those separate layouts survived switches; restart still loaded the saved profile, all three owned and 8 held/Backpack Tools present. Invalid Location4 returned `false, "No such shop"`. This account ALREADY OWNED all three: **first real unlock with money/level requirements was NEVER tested**, nor rejoining while actually on Location2 or 3, nor multi-user ownership, high-traffic NPC streams, mobile/console. No launch-ready claim.

**[Saved] Build grid.** `BuildClient.showGrid` displays snapped grid plus exact outline border of currently unlocked room, preventing visually short grid. `PackCards.Bounds`, `GridBounds`, `KeepOutZones`, `CanPlace`, `walkMap` now accept per-location optional width and pad state; BuildService/client use current location's actual upgrade pads rather than shared global assumptions. Verified static stage1 range [-32,32] snap centers [-30,30], stage2 [-43,43] centers [-42,42], stage3 [-54,54]. Real moving/rotating/placing, collision, controller touch, ceiling/stairs/second floor and location switching while holding stock **remain unverified**. The owner specifically wants snapping to keep working after expansion and never remove a purchased second floor.

**P0 architectural warning:** MaxPlayers was 60 while only Plot1 is a claimable primary plot, and the secondary locations are single shared shells. More than one concurrent full owner is not supported. Before public testing, enforce a supported player count or design a separate primary-plot and per-owner location allocation scheme. **Do not mistake Location2 and Location3 for multiplayer Plot2/Plot3.**

## 5. What was changed AFTER Claude: Luck, Admin scrolling and level preview (most recent pass)

**[Saved + focused test] Luck now affects three different points in the lifecycle:**

1. `ConveyorService` stamps spawning belt packs with `SpawnLuck`; when picked up, grants max(spawn-time, pickup-time luck). It also biases belt pack selection toward higher **already unlocked** pack tiers without bypassing unlock progression.
2. `ShopCore.GivePack` stamps actual pack Tool `AcquiredLuck` (x1–x256). Administrative/phone grants use current luck when there is no explicit carried imprint. Stocking/freezing/thawing, shelves, returning tools and location saves carry the `l` imprint; legacy saves safely default to x1.
3. `PackOpenService` uses **max(AcquiredLuck, luck currently active when opening)** when rolling each card, so a pack in hotbar benefits when opened during a boost AND a pack acquired during boost retains its luck when opened later. Do not multiply stacked boosts. Other existing LuckyPacks mechanic remains independent.
4. `WorldVFX.Config.RollMutation` was changed because the old x256 method made most lucky mutations GOLD by hitting first threshold. Both overall mutation chance and relative chances for DIAMOND, BLOOD, AURORA and RAINBOW now rise. Weather priority remains.
5. `AdminService` tracks separate `AdminServerLuck` and `AdminGlobalLuck` with distinct expiration and safe monotonic updates; ending local luck must not cancel global. Aggregate legacy attributes remain for compatibility.

**[Tested]** x256 actually appeared as `ShopCore.AdminBoost("Luck")==256`; spawned conveyor packs had SpawnLuck 256; a disposable Bronze pack stamped AcquiredLuck 256; x8 Server luck started then stopped while x256 Global stayed active. Statistical test 5,000 rolls per x1/x256 produced materially more rare mutations across all five names. **[Open]** Controlled opening of an imprinted pack AFTER boost expiry, saved/rejoined boosted pack, repeated stocking/unstocking and balance under real play; do not confuse code path and simulation with end-to-end inventory persistence validation.

**[Saved + tested] Admin Packs scroll bug FIXED.** Both real `StarterGui.HUD.Frames.Admin.Inside.Main.Packs` lists `GlobalRestock` and `GlobalPackSpawning` now call `ScrollSizing.bind(scroller)` AFTER `Presentation.AdminPanel` creates all six pack rows. The desktop test could scroll approximately 322/355 pixels and reach the Champion pack at bottom in BOTH lists; responsive metrics on iPhone 13 landscape, iPad 10th gen and Xbox 1080p also exposed last row. Physical finger scrolling/controller focus still untested.

**[Saved + tested] Level-up preview command:** owner username `yo_aduns` may execute `!levelupfx` or `!levelupfx 20` in chat. `AdminChatCommands` sends Progress `LevelUpPreview`; `LevelUpEffects` plays the existing golden level-up sequence, sound, outlines and particles with `PREVIEW ONLY`. It never grants XP/cash/items or edits DataStore. Verified client rendered `LEVEL 20!` and gold FX and before/after cash/XP/level stayed unchanged. Actual natural level-up still needs device visual review.

**[Saved] Startup/asset issues.** `CheckoutWorld` was once truncated and failed to compile: restored closing `end)` + `end` + `return CheckoutPresentation`. 118 active Lua scripts passed later syntax checks, **not** all functional runtime tests. Persistent `Workspace.Customers` Folder and `ServerScriptService.AdminChatDispatch` BindableFunction stop two previous absent-dependency infinite yields; `AdminService` marks dispatch Ready after OnInvoke bound; command dispatcher fails fast while unready. Bounded waits added to FrameFocus/LocationsClient to diagnose slow GUI replication. Two invalid flags in CardCollectionConfig were fixed to actual texture IDs: Hungary `11868247069`, Switzerland `12221326197`. A generated NPC hair asset `62234425` was found to reference missing texture `81504106` and is specifically removed by NpcAppearancePool, leaving all other accessories alone; new test had ten NPC walkers without that texture. **Still open:** recurrent `203785492` asset-type warning of unknown cause. Do not blindly blame plugin or change unrelated assets.

## 6. Extra separate task the owner requested in another project

**This is NOT a Soccer Card Empire code change**, but the owner asked for it during the same period and may expect Claude to know: In connected `slime rng (1).rbxl`, username `yo_aduns` / UserId `1753695066` was granted admin in server `Services.AdminService` and client `AdminUtils`, with live `isAdmin()` true and Q menu shortcut. An owner-only TextChatService command `/skiptutorial` (alias `/skipintro`, best-effort `!skiptutorial`) was added to mark tutorial complete in that project's DataService. Registration tested; rejoin persistence not fully certified. Do not port those Slime RNG paths into Soccer Card Empire.

## 7. Exact remaining priorities and owner wishes still outstanding

**Highest priority** is not more overdesigned GUI. It is robust enjoyable gameplay. The entire 192-item checklist remains attached below; highlights:

- **CHECKOUT** physical cursor click and targeting, scan beep `71623474626926`, curved fly into bag, bag squash, real computer line items and totals, NPC basket unload while scanning, held cash/card reach/swipe, queue animation, result payment/cash/XP once, seller/customer bag exit, no old UI, fully restore camera/HUD, cash+card consecutive sale tests. Verify actual real click, not only a forced `InvokeServer` action.
- **TUTORIAL** full actionable physical shop loop; moving spotlight/pointer exact 2D/3D target bounds on every screen, full screen dark panels covering topbar insets, banner moved upward without design changes, no clipped instructions; tutorial must point to V3 physical models not deleted controls. Home hides only for relevant tutorial/modals/votes/checkout; returns to original authored place afterward.
- **NPCS** live workers/greeter, seller near desk, path around player furniture, alive/customer bubbles, properly spaced queue and walk-in/exit, door bell on crossing, no item duplicated in hand/basket, staff turn/idle/talk.
- **FLYERS** actual Backpack Tool count for five sheets, return at stand with changing ProximityPrompt, nearby simple rectangular **block** trashcan rather than cylinders, floor-aligned position on every plot, animation of flyer passing to NPC, accepted NPC genuinely walks to shop (not immediately despawns), refusal behavior, inventory/respawn/rejoin correctness.
- **BUILDING/LOCATIONS** expand grid/room stages, placement after unlock, stage2/3 ceiling and stairs, second floor survives Edit mode, level gating, true per-location shelves/stock and saved upgrades, first unlock deduction, rejoin at secondary, global cash correctly shared but locations independent, multi-client allocation/capacity plan.
- **WEATHER** final six labeled icons are **Sunny, Golden Hour, Diamond Skies, Rainbow, Blood Moon, Aurora Borealis** (NOT the older Cloudy/Rainy/Snowy/Storm/Windy request). User approved a glossy golden sun for Sunny. Others need matching crisp, polished, pure BLACK outline, NO white sticker rim, clean transparent **256×256** PNG, proper authorized OpenCloud upload and on-client render. Check weather effects, mutations, admin controls, high-quality announcements, rain spritesheets and global luck message formatting (not ugly yellow or a dot separator).
- **SOUND/VFX/ECONOMY** cash fly targeting Stats HUD, real green/white gradient, distinct scanner/pack/bell/level up/Robux sound, rainbow-edge Roblox *prompt-time* effect instead of generic post-purchase confetti, fair initial pack affordability and low-cash prompts, buy pads rounded cylinder rotated 90° and green when affordable, shelf/game economy, five cards per pack consistency, gifts/receipts/marketplace audit.
- **PHONE/HUD/ADMIN** phone ScrollingFrame + ScrollSizing, actual Reviews/Quests/Orders/Calls apps and rating Stats, right-side buttons hide while phone open, every Admin list scrollable, readable command feedback, proper server/global luck scopes and verified admin template, Index/Rewards/Invite functioning, TopbarPlus real package, Home placement preserved, no duplicate panels or accidental legacy handlers. Remove phone Games/Flappy Bird minigame: the owner explicitly rejected it.
- **WORLD/MODELS/QA** plot name/avatar billboards, conveyor/customer head prompt billboards, `AlwaysOnTop=false` except justifiable exceptions, online orders landing off awning, Card Game Thing trees and efficient grass, simple double main entry + upstairs single door, clean pack textures, inspect system comparison, correct bad assets, console/touch, DataStore and load, offline payout integrity, one-plot single-player capacity vs MaxPlayers=60, performance and authoritative anti-exploit checks.

## 8. Claude's first 10 actions when returning

1. Re-discover currently connected Studio processes; identify by place ID, NOT ephemeral instance string.
2. Read this brief AND the full V8 ledger below; reconcile later instructions as overriding earlier conflicting tasks (one primary plot, physical-only V3, final weather icons, owner UI edits).
3. Inspect `Workspace.Plots`, `ServerStorage` archives/backups and the active `StarterGui.CheckoutV3` hierarchy before ever overwriting a script or asset. Confirm owner has not edited it again.
4. Inspect live source of `CheckoutV3Client`, `CheckoutEngine`, `CheckoutWorld`, `PlotManager`, `MetaService`, `ShopCore`, `BuildClient`, `FrameFocus`, `PhoneClient`, `AdminPanel`, `AdminChatCommands`, `PackOpenService`, `ConveyorService`, `WorldVFX.Config`, and `AdminService`. Diff against backup before editing.
5. In agreement with owner on whether testing is currently allowed, review current Output errors and underlying sources. The old `CheckoutWorld` missing-end error was repaired; the persistent `203785492` warning remains unexplained.
6. Prioritize Group 1 checkout proof, not random decorations or global code rewrites; inspect physical counter/camera with actual viewport and actual click/hitboxes.
7. Finish world item → real bag curved flight → computer totals → cash and card completion → bag to NPC, each with server authority and one-time payout.
8. Confirm Checkout V3 doesn't collide with TutorialKit, Home, FrameFocus, AdminVote, phone, checkout UiLock or build/locations.
9. Run small, explicit acceptance tests for each changed behavior with exact logs, screen or state evidence. Record issues remaining. Avoid touching live store/save unwittingly.
10. Update the cumulative checklist and report each new change with **[Saved] / [Tested] / [Open]** labels. DO NOT say “all done / bug-free / published” before independent multi-platform/multiplayer/save validation.

---

# FULL ORIGINAL MASTER HANDOFF V8 | CONTEXT + 192-ITEM TASK INVENTORY

The following is the complete preserved V8 file, included verbatim for continuity. Any instruction from the first 18 sections that conflicts with the dated sections 19–27 or with this current brief must yield to the newest user instruction. In particular, older 6-plot build goals are **deferred** while the owner's single Plot1 blockout is active, and the original early weather icon names are **superseded**.

# SOCCER CARD EMPIRE
## Complete development handoff, instruction ledger, verified state, defects and master checklist

**Handoff date:** November 3, 2026  
**Project:** `My Soccer Card Empire` (Roblox place ID `118739277643069`)  
**Current main Studio connection at handoff:** `instance:ohs-ta4`  
**Separate prototype:** `ui and table test` (place ID `82218072468875`, Studio connection `instance:p4i-0ov`)  
**Status:** **Not finished. Not certified bug-free. The new physical checkout is installed and has passed a narrow single-client functional check, but still needs substantial visual and full-game QA.**

> **READ THIS FIRST IN THE NEXT CHAT.** This document records the user's requirements, past changes, regressions, work left and latest decisions. Treat the **latest instruction as authoritative** when an older design conflicts with it. Do not call something finished just because code exists or a previous assistant reported it. Confirm in Studio, run playtests and present concrete results. **Do work in small reviewable groups, then stop for user approval before proceeding.** Preserve changes the user made directly in edit mode.

---

# 1. Critical takeaways and non-negotiable decisions

1. **The user is not asking for a new simulator pitch or a standalone mockup.** This is a working Roblox game that must be polished in its existing place. Implement actual models, live scripts, real hooks and editable Studio GUI/instances.
2. **New physical-only checkout is the authoritative design.** The `ui and table test` prototype should replace the old cashier interface, **not run alongside or mix with it**. Do not resurrect the legacy scan list, bargaining panel, cash notes UI, card amount keypad or cash change UI. A small instructional hint and Exit button are acceptable. The actual in-world customer, tray, bag, scanner and computer are the interaction.
3. **Hide other on-screen UI for the entire time a player is in checkout**, including UI that tries to re-enable itself mid-session. Restore its prior visibility on exit. Roblox's CoreGui is a separate consideration; don't blindly hide necessary system/accessibility controls.
4. **Camera must make physical gameplay visible.** Fast, responsive first-person counter camera with mostly lateral mouse parallax and a **small** vertical influence, raised a little in Y. It must show **both** tray and computer. Avoid a cashier/own avatar blocking view. Cursor stays free. Exit button, Space/jump and controller exit must restore normal camera/mouse/mobility. Exit must place the avatar **near the register**, not at the back of the shop.
5. **Preserve user's authored visual edits.** Never reposition or redesign existing elements beyond what was explicitly requested: Home button default position; level bar vertical dimensions and moved-up placement; quest banner style/size; loading screen original look; overall UI structure and palette.
6. **Do not claim a “full audit” if only a few scripts or one flow were checked.** Audit real gameplay, six plot orientations, saved data, low cash and edge cases, mobile, console, and multiple players.
7. **Reference games are in Studio**: `Card game thing`, `Tackle Soccer Stars!`, `slime rng (1).rbxl`, `LimonkowyTemplate.rbxl`; other source cited: **Roll a Slime Army**. Study the relevant **actual** source assets, patterns and sounds; do not approximate from memory or blindly paste incompatible scripts. **Slime RNG sounds: only use those actually available in Toolbox**, per the user's restriction.
8. **The owner is a solo developer and wants professional code organization.** Named folders/ModuleScripts/shared utilities, no random loose standalone scripts, no unused GUI clutter. Preserve server authority, anti-exploit guards and existing save/economy code.
9. **Work review cadence:** finish one coherent group (e.g. physical checkout and all edge cases), playtest, report exactly what changed, what passed/failed, then let the user inspect before starting unrelated systems.
10. **Keep the original loading screen.** The attempted redesign was rejected and the user explicitly demanded a revert. Do not redesign it again without a fresh instruction.

## Legend for task status

- **[V] Verified structurally**: directly inspected existing main Studio edit-state objects/scripts as of this handoff; not necessarily gameplay-tested.
- **[T] Narrow playtest**: directly checked behavior in one Studio test; **not** full platform/multiplayer certification.
- **[R] Reported as previously done**: an earlier assistant/Claude claimed it, or a related script exists; current behavior is **not verified**. Must regression-test before marking complete.
- **[ ] Open**: user-requested fix, audit or feature is not yet shown to pass.
- **[D] Deferred, superseded, or explicitly removed**: preserve the latest decision; **do not quietly reinstate**.

---

# 2. Studio workspaces, backups and live architecture

## Main game and sources

| Connected Studio place | Studio identifier (snapshot) | Purpose |
| --- | --- | --- |
| **My Soccer Card Empire** | `instance:ohs-ta4` / place ID `118739277643069` | **MAIN LIVE EDIT TARGET** |
| **ui and table test** | `instance:p4i-0ov` / place ID `82218072468875` | Checkout proof of concept; source/reference, not final production |
| Card game thing | `instance:e9p-v1b` / place ID `118444757719309` | Gameplay/UI/TopbarPlus/NPC/sound/billboard/checkout reference |
| Tackle Soccer Stars! | `instance:clc-iq6` / place ID `109940126300826` | UI, TopbarPlus, admin, HUD, shop, VFX and reference sounds |
| slime rng (1).rbxl | `instance:k03-oz1` | Global events/messages/UI/compatibility reference |
| LimonkowyTemplate.rbxl | `instance:o02-sh4` | Additional animations, polish, sounds and visual reference |
| Roll a Slime Army | Could be another open/source reference; re-discover current instance | Shop/checkout trigger beams, weather/rain event overlay, SFX reference |

IDs are **snapshot identifiers**, not permanent; re-run Studio connection discovery when switching chats.

## Verified in MAIN edit state on November 3

- [V] `StarterPlayer.StarterPlayerScripts.CheckoutV3Client` exists and is enabled.
- [V] `ServerScriptService.Modules.CheckoutEngine` exists.
- [V] `ServerScriptService.Modules.CheckoutWorld` exists.
- [V] `ServerScriptService.Modules.ShopCore` exists and remains authoritative for normal shop gameplay.
- [V] `ServerScriptService.CashierZoneController` exists and is enabled.
- [V] `StarterGui.CheckoutV3` exists and its **only live GUI children are `Notice` and `Exit`** as of the last structural inspection. The rejected `Panel`, `Payment` and `Offer` frames are gone.
- [V] `ReplicatedStorage.CheckoutV3Template` exists as fallback editable template.
- [V] `ReplicatedFirst.UiBootstrap` was updated to recognize V3's `Notice`/`Exit` rather than old panel structure.
- [V] `Workspace.Plots.Plot1` through `Plot6` each have `Shop.CheckoutStation`, `Layout.Tray` and a shop spawn anchor. This does **not** establish that positioning and rendering work in every rotation.
- [V] Old checkout UI/client/camera/presentation objects were archived under `ServerStorage.ArchivedCheckoutLegacy`: `Archived_CheckoutClient`, `Archived_CheckoutV2CameraClient`, `Archived_CheckoutV2ExitController`, `Archived_Checkout`, `Archived_CheckoutBasket`, `Archived_CheckoutPresentation_V2`.
- [V] Earlier original backups also exist under `ServerStorage.CheckoutMigrationBackup_20261103`: `Checkout_Original`, `CheckoutClient_Original`, `ShopCore_Original`, `CashierZoneController_Original`.
- [V] Many older backups also exist under `ServerStorage.ScriptBackups`. **Do not automatically restore old checkout files**, as they reflect superseded UI designs.
- [V] Old checkout remotes such as `CheckoutStart`, `CheckoutEnd`, `Checkout`, `CheckoutV2Action`, `CheckoutV2Ready`, `CheckoutV2Exit` still exist. **Audit references and remove/deprecate only when safe**; don't assume deleting will not break older consumers.
- [V] Live V3 remotes include `CheckoutV3Start`, `CheckoutV3Stage`, `CheckoutV3World`, `CheckoutV3End`, `CheckoutV3Action`.
- [V] Other live client scripts include `BuildClient`, `HudClient`, `DayClient`, `TutorialController`, `PhoneClient`, `WeatherClient`, `WeatherWorldEffects`, `EventRainClient`, `PurchaseCelebrationClient`, `CustomerDoorBell`, `FlyerHandFx`, `FlyerPromptClient`, `LocationsClient`, `AdminChatFeedback`, `NeedCashClient`, `LevelUpEffects`, `StaffIdleClient`, `DockClient`, `TopbarController`, `MetaClient`, `AffordablePadGuide`, `ConveyorClient`, `MusicClient`, `BoostClient`, and others. **Their presence does not prove behavior**.
- [V] Main server scripts include `BuildService`, `ShopFrontService`, `PhoneService`, `WeatherCycle`, `AdminChatCommands`, `AdminService`, `SecondFloorService`, `PlotTravelSpeed`, `CashierZoneController`, `QuestService`, `MetaService`, `ConveyorService`, `UpgradeService` and more.
- [V] Main StarterGui includes `HUD`, `GlobalMessages`, `TutorialKit`, `PhoneAppsDesign`, `PackOpen`, `EventRain`, `PurchaseCelebration`, `CheckoutV3`.

## Narrow checkout tests that actually passed

- [T] Entering the cashier zone switched to a `Scriptable` camera, displayed the checkout interaction hint and hid the ordinary HUD.
- [T] A single highlighted `CheckoutItem_1` existed on the tray.
- [T] Calling `CheckoutV3Action("Scan", 1)` returned success from the server; thus V3's scan validation route was live.
- [T] After bagging, a physical `CustomerCash` model appeared; `CheckoutV3Action("TakeTender")` returned success in that test.
- [T] Exiting returned `CameraType=Custom`, `MouseBehavior=Default`, ordinary HUD visible and character unanchored. Local-space exit offset recorded about `X=7.25` relative to cashier zone, rather than teleporting to the back of the shop.
- [T] On one test, no Lua `ERROR` entries were seen during a brief log window, **but unrelated missing/mismatched asset warnings continued**.
- [ ] These tests **do not** validate real-world ClickDetectors, successful mouse targeting, bag collision/animation, prices, customer departure, repeat customers, NPC visibility, all six rotations, complete cash/card paths, mobile, console, multiplayer or save/rejoin behavior. Camera view framing was still problematic in some sampled projection checks.

## Previous session work (reported; reverify)

- [R] TopbarPlus installation; replacement of corner buttons; HUD and phone control wiring.
- [R] Weather/event implementation and icon IDs in `ReplicatedStorage.CardShop.WeatherIcons`; icon upload/render reports have conflicted across past audits.
- [R] Weather rain overlay, Robux celebration, door bell, flyer tools, item handoff effects and customer path changes.
- [R] Location, Level, Admin, Rewards/Index/Invite and offline earnings logic exists in scripts.
- [R] Some economy, button, kiosk and billboard adjustments; some playtests passed at different dates, but later work could have regressed them.

---

# 3. Product/game direction to protect

**Game fantasy:** Buy soccer card packs from the conveyor, open them for recognizable soccer cards, manage inventory/holding, stock display shelves and cases, operate a growing soccer-card shop, attract customers and serve sales with tactile interactions; earn cash/XP, unlock upgrades and customize/expand the shop. Weather, mutations, global luck events, NPC workers, flyers, phone and tycoon/pad progression are already part of the vision. The user is deliberately learning from **TCG Card Shop Simulator-like Roblox games**, but wants the finished system to feel like this game's own art direction, not a pasted duplicate.

- Keep the game's soccer cards/actual face art, pack-opening moment, mutations, weather and long-term progression.
- The user originally considered bargaining a differentiator, but **the latest physical-only checkout direction supersedes an on-screen negotiation panel**. Do not reintroduce a negotiation UI without a new decision.
- Prefer familiar, meaningful rewards and player-visible changes over random cosmetic systems.
- Preserve one independently functioning player shop per plot across six plots, and do not break other players' cash, NPC queues or items.
- If adding new stations/levels/progression later, they should generate a reason to visit, stay, earn, upgrade or return rather than add dead decoration.

---

# 4. MASTER CHECKLIST: NEW PHYSICAL CHECKOUT (HIGHEST PRIORITY)

This is the **latest** version of checkout. Older cash/card mini-panels in screenshots were inspiration for learning the physical interaction, but were explicitly rejected for production. **No scan list, cashier overlay, keypad, change-counting screen or negotiation UI.** Only short interaction hints and a discreet Exit. Use the actual models in the MAIN game, not placeholder meshes from the prototype.

## A. Migration and architecture

- [V] Create editable production checkout layout in each of six shops, under one professionally organized `CheckoutStation` per shop.
- [V] Keep only V3 checkout client/UI active; archive old UI and controller logic instead of mixing both.
- [ ] Audit **every** live script, remote, shop call and GUI for leftover V1/V2 code, stale dependencies and duplicate events. Current unused old remotes remain. Verify no ghost UI appears in later interactions.
- [ ] Maintain real ShopCore authoritative cash, item removal, XP, stock availability, tips, quests, data and per-plot queues. Do not pay twice for one scan/transaction.
- [ ] Clean up prototype-only or redundant parts. The user's request to “leave one of each counter” means remove **duplicate whole register setups**, **not** remove the structural `Counter`/`CounterTop` pieces of the one original six-piece table. Earlier user was explicit: all three Counter + all three CounterTop pieces form **one unified serving counter**. Preserve table art and player-authored build.
- [ ] Use existing real soccer pack/card templates and textures from the main game; no temporary “Practice Card A/B”, crude placeholders or off-theme computer model.
- [ ] Keep GUI views editable in Studio, but the only active checkout GUI should be the minimal hint/exit UI.

## B. Counter/workspace and computer

- [ ] Precisely locate the counter, tray, computer, register/POS, bag and queue in each plot's rotated coordinate system. Do not hardcode one plot's world orientation, use nearest unrelated countertop or break on shop expansion.
- [ ] Preserve original unified six-piece countertop visually and functionally.
- [ ] Add polished computer monitor, keyboard, reader, scanner and props **that fit this game's own cartoon materials/colors**. Computer is a practical display, not wasted decoration.
- [ ] Computer shows itemized scan summary, count, individual prices, total, transaction stage and next-customer/ready text, legible from the intended camera. Correct orientation/backface and no occluded screen.
- [ ] Scanned item total increment and recent purchase receipt should update on the **computer display**, not force a large UI panel.
- [ ] Eliminate ghost/duplicate registers; provide one functional checkout area per plot unless the user later purchases additional cashiers.

## C. Customer queue, performance and animation

- [ ] Customer arrives at attended position; additional NPCs queue **behind** at realistic distance; queue advances smoothly, no clipping/stacks, no instant teleport when they are seen.
- [ ] Customer carries a small realistic shopping basket/cart with correctly welded handles in hand as they walk. It should not duplicate held stock in the other hand after unloading.
- [ ] Customer animation: walk, stop, reach into basket, bring card/pack out **one item at a time**, place each on tray, wait, present payment, take bag, leave. R6/R15 support or correct game rig-specific fallback.
- [ ] Player **can start scanning before the customer finishes unloading** if an item is already ready; or wait for all. This must work with concurrent place/scan state.
- [ ] Keep tray stack low; allocate multiple tray positions, wait for a space if needed, prevent huge stacks, item overlap and clipping.
- [ ] Customers should not freeze/stare or overlap the counter; varied idle micro-animation, head/hand motion and readable NPC chat bubbles/sounds like Card Game Thing.
- [ ] Once product is put on tray, clear it from the customer's hand/basket. No double-visible copy.

## D. Click, scan, product flight and feedback

- [ ] Each tray product is physically clickable with an orange outline/highlight while ready. Hitboxes must be easy to target from camera angle on mouse and touch.
- [ ] ClickDetector world click must work **from the actual user's cursor**, not only via remote test. The client can send the same validated action but must not allow exploits.
- [ ] Product visibly leaves tray on curved flight **into** open bag, turns/shrinks as it goes, **only disappears after crossing into the bag**. Never instant vanish. If item is pressed twice while moving, reject second request.
- [ ] Bag visibly squishes/bounces each time something enters, and smoothly returns to normal. Keep parts aligned even if Model scaling or welds are involved.
- [ ] Attractive +$price world-space popup above bag (HUD cash gradient, correctly light green/white base, dark-green text outline), subtle animated counting on computer, scan beep `rbxassetid://71623474626926`.
- [ ] Scan state shows scanned product green and/or visually removed; if any minimal item indicator remains, processed items go below and turn green, but **no large scan list UI** in latest design.
- [ ] Correct price aggregation, pack/card names, server inventory, mutations/rarity/value and restock state. Test large customer baskets, very quick clicking and slow unloading.

## E. Payment as physical action

- [ ] After all items are visibly bagged, customer extends arm **toward the player** and holds out a clearly visible cash bundle or payment card; show subtle highlight/label, appropriate bubble and voice.
- [ ] Player clicks the offered payment model in the customer's hand. **No cash denomination UI, no card-amount text input, no physical action duplicated by an on-screen keypad.**
- [ ] If card: animate card on the physical POS, sliding **across the rear slot in its local X-axis**. Correct scale, position, texture, travel, beep, depth and end state. Do not use a sideways-world-axis assumption.
- [ ] If cash: physically collect the offered bills, animate cash to the register/hand, optionally quick sound, then finish. No full-screen count-change minigame.
- [ ] Reuse or create correct sound for distinct collect / beep / cash / success moments and avoid repeating the same mismatched audio in unrelated scenes.
- [ ] Never award money until server confirms a valid completed transaction; protect against double click/replay/exiting mid-payment.
- [ ] After sale, customer holds packed bag and exits along reachable path. A fresh bag is spawned for the next customer, any temporary models/billboards/IKs are cleaned, sale state resets, next customer advances.
- [ ] Correct behavior if player leaves while customer unloading, while item flying, before payment, while payment available, after sale, disconnected, respawns or closes shop.

## F. Trigger, camera, HUD, input and exits

- [T] Cashier-zone entry activates a camera and anchors player for checkout.
- [T] Other HUD hidden while cashier; basic Exit restored HUD/cursor/mobility.
- [ ] Use actual zone trigger geometry (including Roll a Slime Army-style beams if they fit) that is easy to walk into. Do not require ProximityPrompt or click a hidden anchor.
- [ ] On enter, move/align the player in the correct safe cashier place without camera clipping through the NPC, avatar or counter; do not spawn in the wrong plot.
- [ ] Camera POV centered for the monitor, tray, payment hand and checkout area. Current single-case projections showed some objects offscreen at some mouse positions: **visual framing is not certified**.
- [ ] Lateral parallax strong enough to see left computer and right tray with quick, light follow; a **small**, slower-amplitude vertical look/shift, camera slightly up in Y. Don't add heavy laggy drag or wild vertical movements. Use reference loading-screen parallax **motion quality**, not the rejected loading-screen redesign.
- [ ] Mouse cursor remains free; no shift-lock/forced LockCenter after exit. Camera returns to normal, camera subject to own Humanoid. Do not leave hidden NPC/avatar in faded state.
- [ ] No other HUD/phone/quest/purchases/weather notification visually overlays the serving interaction. Restore exactly each previously enabled UI when leaving. Handle GUI instances enabled during checkout.
- [ ] Exit with on-screen button, Space/jump, mobile touch and console ButtonB; valid per-device inputs, no conflicts with text fields.
- [T] Exiting once moved player to side of register, released root, restored camera/HUD.
- [ ] Verify exit area does not land inside furniture, storefront/outside, rear of shop, other player or trigger, and can't instantly retrigger by remaining within zone. Test all plot orientations and expansion layouts.
- [ ] Test the full flow for at least one card payment, one cash payment, multi-item basket and two consecutive customers without any big GUI.

---

# 5. MASTER CHECKLIST: TUTORIAL, SPOTLIGHT, POINTER, INTRODUCTION

- [ ] **Complete tutorial start-to-finish**, including pack pickup, carry, unpack, shelf/stock, customer arrival, register, scanning, payment, earnings and shop expansion without softlocks.
- [R] A previous assistant replaced huge-stroke darkening with four dark panels forming a cutout based on a target's actual rendered GUI bounds. One Scan target was reported within ~2 pixels in a test, but screenshots still showed substantial failures later.
- [ ] Spotlight darkening must cover **entire screen** regardless of Roblox topbar safe area, screen aspect ratio, offsets, inset or viewport, with an accurate configurable padding/overlap around the target. `IgnoreGuiInset` and correct `ScreenInsets` where appropriate.
- [ ] Pointer tracks target without static coordinates, supports 3D-to-screen projection for world targets and GUI absolute bounding boxes for UI targets, regardless of layout changes, scale, resolution, resizing, scrolling or camera movement.
- [ ] Use pointer asset ID **`14252552237`**, texture ID **`14252552196`**. Pointer image must be **somewhat bigger** because its actual artwork is small within the texture; no enormous cursor.
- [ ] Spotlight cutout padding should be slightly generous, but must highlight the **correct actionable object**, not UI behind it; calculate positioning after layout updates.
- [ ] Tutorial instructions must never clip off the **top edge**. Screenshot showed “Click the item on the counter or tap Scan” cut at the viewport top. Keep all text inside safe layout with measured text bounds and responsive positions.
- [ ] Tutorial banner must **retain exact original size, colors, text design, hierarchy and contents**. The user only requested moving its **position upwards**. **Do not redesign or resize it**.
- [ ] Tutorial spotlight and pointer must not cover critical checkout values (“Total $...” or change indicators). Latest checkout is physical-only, so tutorial should target physical items/computer rather than removed scan/payment panels.
- [ ] Home button is **hidden/slides out only during active tutorial** and slides back when tutorial ends; **outside tutorial it stays visible whether the player is on or off the plot**. **Don't move its original authored default position.**
- [ ] Other distracting UI must be appropriately hidden in tutorial, restored after; no flickering.
- [ ] Tutorial camera tweens return to intended regular camera mode; never remain stuck at cashier or force strange angles.
- [ ] Add sounds and quick celebratory feedback at important tutorial milestones, not an endless barrage of UI.
- [ ] Verify fast presses, declining purchases, leaving/rejoining mid-tutorial, being broke, different plots, disabled/missing buttons, mobile and console.
- [ ] Avoid default Roblox chat output for lengthy tutorial/admin feedback; use concise readable dedicated message systems.
- [ ] Check user authored “quest banner”/progress UI positioning only; don't rebuild it.

---

# 6. MASTER CHECKLIST: NPCs, staff, queue, customers, flyers

## Staff/NPC behavior

- [ ] Fix **greeter worker standing idle**. Give real walking/animation/useful actions appropriate to job, with understandable bubbles and voice/sounds.
- [ ] Fix seller/cashier worker distance to desk; reference Card Game Thing autoseller behavior, make actual serving position align with counter and customer queue.
- [ ] Worker AI must pathfind around **player-placed shelves and furniture** and respond to obstacles/blocked paths. Add `Path.Blocked` recovery, replan/cooldown, reachability checks and graceful retry; don't remain stuck forever.
- [ ] Workers should not clip through parts, stand on top of shelves, stack on NPCs or become trapped by shop expansion/second-floor changes.
- [ ] Customers should be animated, turn to player, look at item, think, idle and speak with accessible short text bubbles similar to Card Game Thing; correct NPC voice/sound style.
- [ ] Prevent multiple dialogue bubbles stacking/overlapping (“Hmm...”, offer, refusal all at once); queue and expire messages correctly.
- [ ] Make customers visually **lively** without costly effects/animations that cause lag on low-end mobile.
- [ ] Correct enter/exit navigation: NPCs must reach desks, checkout, shelves, doors and leave world cleanly, with plot orientation correct.
- [ ] Play entrance bell when a customer actually crosses shop doorway, not just when proximity event fires repeatedly; copy appropriate Card Game Thing `IntentBell` setup/asset after validation.
- [ ] Customer with card/pack on countertop must **not** still visibly hold same item in hand.
- [ ] Basic worker/customer review and satisfaction feedback: not just static pose and no response.

## Flyers, distribution and trashcan

- [R] Earlier assistant/Claude implemented a physical flyer Tool with count, billboard, prompts and animation; six plots reportedly had stands and discard mechanisms. This must be tested now.
- [ ] Taking five flyers from the stand **must visibly equip/create real Backpack Tool(s)** with correct remaining count, identifiable handle and flyer sheets; should show in inventory.
- [ ] When returning, the flyer stand ProximityPrompt changes logically to “Put back”/“Return flyers” and restores unused flyers. Trashcan discards held flyers and removes Tool/count.
- [ ] **Fix flyer NPCs accepting flyer then instantly despawning**. On yes, the NPC must actually travel to the player's shop, enter, wait/shop, affect traffic and not disappear en route. On no, bubble refusal and continue normal path.
- [ ] Flyer handoff animation shows a printed flyer physically travel from player's hand to NPC with timing, sound and success/failure feedback.
- [ ] Real stand/trashcan positions must raycast onto correct ground level at every plot orientation; user screenshot showed them floating above floor/grass.
- [ ] Trashcans must be visually decent **block-based** models. User specifically rejected ugly cylinder-shaped trashcans: avoid cylinders for bins and study reference images if redesigning them.
- [ ] Ensure stand, trashcan and promoter/navigation are outside walkable paths and not blocking entry, no accidental prompts at long distance, no double prompt loops.
- [ ] Test tool counts, trash/return interaction when empty, other player interaction, death/rejoin, multiple repeated handouts, accept/refuse, shops with closed doors, and customer arrival.
- [ ] Customer acceptance should influence relevant shop customer/marketing systems honestly, without duplicating NPCs or money.

---

# 7. MASTER CHECKLIST: BUILDING, FURNITURE, SNAP, STORAGE, EXPANSIONS

- [ ] **P0: Fix grid snapping broken by shop expansion.** Placement coordinates must derive from currently unlocked area and plot local-space transforms, not a hard-coded old floor or origin. Include raycast height/ground and bounds for all rotation variants.
- [ ] Build grid must cover the **entire** allowed area (including extensions), stop precisely at boundaries, and not end early.
- [ ] Do not allow placing on adjacent player plot, outside purchased room, below/above floor incorrectly or inside critical NPC paths if blocking rules apply.
- [ ] Grid snapping, rotations, collision, preview ghost, move/place/undo and saved transformations must work on mobile, controller and PC.
- [ ] Support furniture placement during/after new shop expansion without wrecking old items or second floor. Second floor ceiling stays until upgrade, then upstairs/stairs spawn/unlock appropriately. Building **must not erase second floor**.
- [ ] Proper room upgrade: ceiling, stairs, expanded zone, walls, doors, storage and customer routes update together; no floating invisible spaces.
- [ ] Restore original requested build/placement system with clean UI in edit state; **no blur** and no ugly mismatched overlay.
- [ ] Study `https://roclicks.gg/make/building` as note/reference for Claude, **not a requirement to copy blindly**.
- [ ] Add meaningful build categories where suitable: Store, Decor, Walls, Floor, Ceiling, Storage, Areas, Color (reference UI). Do not automatically replace existing style; adapt user interface components to Soccer Card Empire.
- [ ] Clear **item descriptions** and price/level badges. Current user complaint: build description text appears **full black and unreadable**. Fix contrast, font, alignment, hover/select info and scaling.
- [ ] Locked items display required level, price, unavailable treatment. Green when affordable, grey/red appropriately when not; item descriptions reflect actual function.
- [ ] Consider/storage utilities: shelves, racks, bins, air conditioning, extra registers, display cases, and themed decorations if feasible (the user's reference includes these). Implement gameplay backend, not dead buttons.
- [ ] Proper item purchase gating: all items unlock at correct XP/level milestones, no premature “Level 10” item purchase; server enforces money and level.
- [ ] Prevent workers from becoming stuck due to newly placed shelves/furniture, or adapt navigation dynamically.
- [ ] Build/shop expansion should not break physical checkout location, tray, camera, customer reach, grounds or the home spawn.
- [ ] Proximity prompts for build-related objects should work consistently across players/devices. Use default Roblox prompt unless specifically requested otherwise.
- [ ] Ensure all editable UI frames and widgets are authored in **Studio edit state** so the developer can revise layout, instead of runtime-only generated UI.

## Locations / multiple shops

- [ ] “Open New Location” cannot just be a red **$1.25B** pad that sends the player nowhere. The user explicitly reported “new locations aren't new locations” and “no extra shop”. Either make a genuine independent location and progression or suppress fake purchase until ready.
- [ ] Ensure Locations frame and dock button exist **in edit mode** with actual backend. Respect user-authored dock placement and UI style.
- [ ] Make separate location ownership, plot/teleport/spawn, progression and item persistence clear; no charging huge money for a placeholder.
- [ ] Verify unlock price, level gates, ownership, persistence, cash handling and multiplayer plot allocation before declaring it done.

---

# 8. MASTER CHECKLIST: WEATHER, MUTATIONS, VFX AND SIX ICONS

## Six FINAL soccer-shop weather/event icons

**Names:** `Sunny`, `Golden Hour`, `Diamond Skies`, `Rainbow`, `Blood Moon`, `Aurora Borealis`. These are the six in the user's comparison image. Earlier generic weather (`Cloudy`, `Rainy`, `Snowy`, `Storm`, `Windy`) belonged to an earlier direction and must **not replace the six final labels**.

- [ ] Keep the user's approved SUNNY artwork/style (golden glossy smiling-looking sun/star form with precise black outline). They specifically said use the supplied sun as the Sunny icon.
- [ ] Redo/finish the other five to match the **higher-quality glossy/vector-like second reference**: bold **pure black outline only, no white sticker rim**, tight clean shapes, deliberate highlight, cohesive saturated-but-controlled gradients, sharp iconic silhouettes, little or no AI-looking irregularity.
- [ ] Final exports **256×256 PNG with transparent background**, high-quality antialiasing. Optionally create larger clean source for downsampling, and/or SVG if feasible, but main delivered game assets must be 256×256 PNG.
- [ ] No unwanted text/background/shadows or giant dark blurry halos behind icons; no excessive white outlines. User compared first flat/simple illustration against second polished 3D-glossy-style vector and preferred the latter's finish.
- [R] There is a `ReplicatedStorage.CardShop.WeatherIcons` table in main Studio; old audit reports are inconsistent about whether images were uploaded/wired. **Verify asset IDs really exist, are owned/authorized, render in a fresh public client, and are used by the active weather scheduler.** Do not fake OpenCloud publishing status.
- [ ] Upload confirmed final approved assets through available Roblox Open Cloud with proper credentials/permissions, confirm moderation/ID, and wire all icon references to weather HUD, banners/admin controls and effects. Do not call it published until verified.

## World weather, mutations and event effects

- [ ] Weather scheduler, state and mutation multipliers all sync server→client, including purchases, UI, pack billboards and new players joining mid-weather.
- [ ] Rain overlay should draw inspiration from **Roll a Slime Army** luck rain: sizes/spin/visual movement, depth and screen scaling; existing `EventRainClient` script present but full test pending.
- [ ] On-screen effects for weather/luck feel clean and intentional, don't obscure gameplay/tutorial/checkout or crash on GUI load. Use spritesheets rather than expensive beams for large weather VFX, per earlier user VFX constraint. Beams are separately allowed/desired for deliberate trigger effects.
- [ ] Make global weather notification/reveal “WEATHER EVENT” / kickoff text polished; user called “new weather” kicker design bad. Match overall font and green/blue/orange palette context, not default garish yellow.
- [ ] Weather and admin luck events should use the attractive global announcement system inspired by **Slime RNG / Roll a Slime Army**, with gradients, tasteful sound, readable message hierarchy and duration. Do not simply send spam into Roblox chat.
- [ ] Fix messages such as **“Admin Luck x16! Started By thug · 5m remaining”**: yellow text is ugly, the dot separator is rejected, capitalization hierarchy is wrong. Design a concise natural message with tasteful gradient/stroke and clear creator/time; match reference conventions.
- [ ] Display level as **`Lv 9`, `Lv 10`** etc., not “LEVEL 9” all caps in unrelated global announcements.
- [ ] Add/admin start/end announcements for luck/weather/global banners, server/all-server propagation only where intended, clear state if event ends or player rejoins.
- [ ] Check weather pack price/mutation affordability. Old assistant concluded base pack prices match Card Game Thing, and mutation price markups are smaller; user still complained broke/too expensive. Audit real new-player experience rather than arbitrary sweeping economy edits.
- [ ] Verify other weather/world/pack spritesheets and VFX are correct on mobile, low end and all plots.

---

# 9. MASTER CHECKLIST: AUDIO, FEEDBACK, AND VISUAL CONSISTENCY

- [ ] Perform an **actual sound map audit** across game systems: no missing audio, deafening loops, asset mismatches, awkward unrelated sounds or duplicate playback. Reuse verified reference sounds when licensed/available.
- [ ] Reference **Card Game Thing**, **Tackle Soccer Stars**, **Roll a Slime Army**, **LimonkowyTemplate** and available **Slime RNG Toolbox sounds**. Pick the appropriate SFX for each action, not random substitutions.
- [ ] Cash sound when buying a soccer card/pack, money collection and pad purchase; scanner beep `71623474626926` when actual successful scan; item whoosh/bag rustle/paper landing; satisfying but restrained card receipt and sale completion.
- [ ] Customer door bell on actual door crossing; NPC talk/bubble effect; pack rip/open, rare reveal, mutation, upgrade/unlock, cashier success/error, trash/return flyer, call/notification, build place/rotate/invalid, weather event, level up, offline claim and Robux prompt/success each need purposeful feedback.
- [ ] **Robux purchase prompt effect:** Card Game Thing has a **rainbow-edge glow + blur + bell while purchase prompt is open**, not just confetti after purchase. If desired, port the real one, respect platform prompts, remove/simplify mismatched confetti. Previous assistant said it installed confetti instead.
- [ ] Cash fly VFX must target **actual Stats cash HUD** and match real cash gradient/stroke. User screenshot showed too-dark green. Base text Color3 should be `255,255,255` when gradient carries color; stroke matches HUD cash display. Not all numbers should be green.
- [ ] Apply the exact HUD green cash gradient and outline consistently to pads/earnings/profit/checkout prices as specifically requested. Red/grey for unaffordable buttons where appropriate. Do not globally recolor unrelated numerical text.
- [ ] Animation restraint: juicy feedback, but don't drown navigation in screen flashes, rays, blur, oversized UI strokes or long delays.
- [ ] Check TextScaled, legible outlines, correct z-order and device-specific sizing for EVERY notification and SFX-linked popup.
- [ ] Fix outstanding visual quality complaints beyond checkout through deliberate screenshot comparisons with the four reference places.

---

# 10. MASTER CHECKLIST: ECONOMY, TYCOON PROGRESSION, MONETIZATION

- [ ] Make the first 10–20 minutes affordable and satisfying. User could barely afford packs. Check starting cash, pack price distribution, mutation multiplier and first-sale feedback. Don't randomly lower reference prices without measuring pacing.
- [ ] **When unaffordable pad/pack tapped, show a clear “Not enough cash” notification** and optionally offer a relevant Robux cash package whose value covers the actual shortfall. Must use genuine Developer Product IDs and proper purchase confirmation, never prompt irrelevant products or repeatedly nag.
- [ ] Buy pads: rounded **cylinder buttons rotated 90°**, sizes/colors accurately matched to Card Game Thing, green when affordable, billboards exact alignment with correct style. Keep existing physical pad system unless deliberately changed.
- [ ] Retain correct labels, price formatting, currency icons, rarity/level availability; no floating UI without interaction clarity.
- [ ] Restore the meaningful pack opening/holding pipeline (five cards, held in front of player, shelf stock) and verify **five-card pack vs earlier `CARDS_PER_TRAY = 4` mismatch** from previous audit; ensure item counts do not disappear.
- [ ] Check shelf stock, sale payouts, profit calculations and NPC cart counts. Avoid item duplication/race conditions when two buyers target same shelf.
- [ ] Improve customers' organic arrivals/traffic from flyers, ratings, promoter boosts, stations, weather and upgrades; not only artificial constant spawn.
- [ ] Consider a **low-priced starter pack** with transparent value, and a clearly communicated **temporary gamepass trial** (idea from Discord screenshot, not implemented requirement yet). Do not secretly take a permanent paid entitlement away or trick users about what was purchased; any trial must disclose time limit and expiration.
- [ ] Audit monetization prompts, Robux cash products, gamepasses (Bigger Hands, speed, convenience, promoter/auto sell as applicable), purchase receipts, ownership, auto seller, gifts, rewards and badges. No unconfigured fake buttons.
- [ ] **Gifting**: verify actual user ID lookup and product delivery works and cannot redirect rewards to wrong players; was a historic user concern.
- [ ] **Offline earnings**: ensure server-calculated balance, save/rejoin claim, no duplicate payouts or exploits. Old assistant reported it exists but not full save/rejoin tested.
- [ ] **Rewards/Index/Invite/Admin**: button interaction, unique styles, navigation, correct icons and working functionality; no nonfunctional decorative panels.
- [ ] Daily/XP progression: level should unlock gameplay and be visibly rewarding. Day/time display belongs in phone per user's latest HUD preference; **do not reintroduce day/time on level bar**.
- [ ] **Level bar**: user moved it up and changed layout. Preserve fill Y size, calculate progressive fill **X only**. Label on **LEFT** shows **current** `Lv n`; label on **RIGHT** shows **next** `Lv n+1`. Don't accidentally set both labels to the same value. One earlier edit attempted this; verify live and edge cases.
- [ ] Consider additional station income and end-of-day results only as separate milestone after checkout stable; don't let it interrupt existing economy/progression.

---

# 11. MASTER CHECKLIST: PHONE, HOME, HUD, TOPBAR AND ADMIN

## Home/phone/travel

- [R] Home was moved from a phone app to a top button; a separate shop spawn anchor exists on all six plots. **Actual navigation, screen states and visibility still need verification.**
- [ ] **Home button ALWAYS visible outside tutorial**, whether inside home lot or outside. Slide out during tutorial and slide back after tutorial; **preserve default edit-mode position** exactly.
- [ ] Home teleport uses actual `ShopSpawn`/inside-shop `SpawnLocation` near useful stations; no long walk to the shop while learning. Validate ground clearance, stairs/doors and proper plot ownership.
- [ ] Avoid moving Home button when changing level bar/quest banner. Respect z-order, topbar inset and existing native Roblox HUD.
- [ ] Phone apps must fit into a **ScrollingFrame with ScrollSizing module**, not squished tiles. Previously noted two-column grid should preserve square-ish icons, scroll limits and small-screen responsiveness.
- [ ] When phone opens, **tween right-side buttons offscreen** and hide all unrelated UI; restore when closing. Opening phone should never permanently hide Home or misplace UI after tutorial ends.
- [D] User tried a Games app / Flappy Bird fullscreen phone minigame, but **explicitly later requested removing the phone minigame entirely**. Do not build another phone Games app without a fresh request.
- [ ] Real phone apps: Reviews (shop rating), Quests, Orders, Calls and other existing authored apps; enable all design frames in edit state for developer work but wire actual data/actions. Fix rating display in Stats.
- [ ] Outside-plot walk speed faster for travel, normal speed on own plot. Server-safe, no speed flicker at boundary.

## General HUD, TopbarPlus and GUI style

- [ ] Use original **TopbarPlus** actual package and icons, not a buggy hand-rebuilt approximation. Left/right alignment and integration studied from Card Game Thing/Tackle Soccer Stars. User previously reported missing, jittery icons.
- [ ] Only functional, needed HUDs. Remove obsolete/tutorial duplicate panels and unused screens. No multiplying UI elements.
- [ ] Proper scale layout, `IgnoreGuiInset`/`ScreenInsets` for screen-cover overlays, TextScaled, appropriate scaled UI strokes, layered hierarchy and no invisible interactive areas.
- [ ] Admin UI must use ScrollingFrames with actual **ScrollSizing**, including Packs tab and other long lists. User could not scroll to critical pack content.
- [ ] Fix `!` command output: clean, readable, understandable (prefer styled custom global/system notices to chat wall), concise syntax/feedback and clear permission errors.
- [ ] Admin weather/luck/global broadcast UI should follow Slime RNG/Roll a Slime Army references: readable gradients, corrected hierarchy, correct event start/stop, no ugly yellow/black blobs, no dot separators.
- [ ] Owner-only admin, server-side checks, no public admin exploits, rate limiting; verify all commands and UI inputs.
- [ ] Shop, Rewards, Index, Invite, Admin, Settings, Boosts and phone must share compatible main frame/header/close button anatomy based on approved frames from prior games; green index where requested, no random purple.
- [ ] Cash labels, tooltips, status, buttons and billboards should match authored colors, gradients and stroke thickness across systems. Preserve designer edits when only placement was requested.

---

# 12. MASTER CHECKLIST: SHOP, PLOT, ASSETS, WORLD AND TECHNICAL CLEANUP

- [ ] Six plots mirror the approved Plot1 layout properly, with a little added spacing. No mirror/rotation mistake or missing door/plot sign.
- [ ] Owner plot billboard name + avatar picture matches reference visibility and `AlwaysOnTop` rules; overhead pack/customer/Gary signs, conveyor price billboards, queue thought balloons must be legible and world-appropriate.
- [ ] **BillboardGui `AlwaysOnTop=false`** unless an exceptional design reason; avoid stroke backgrounds on billboard text as user specified. Check visibility range and positioning.
- [ ] Front entrance **double door** and upstairs conveyor room **single door** remain simple blockout, functional and don't jam NPC routes.
- [ ] Online-order packages should land correctly **inside intended target**, not stuck on top of awning.
- [ ] Replace trees with Card Game Thing approved trees and add performant grass blades; preserve existing map geometry.
- [ ] Pack textures should not be wrinkled if user rejected that look.
- [ ] Clean guide/spotlight/camera/Topbar decorations; make entire game feel one cohesive style.
- [ ] Fix **inspect system** so it behaves like the user's other reference games (object detection, focus, inspect animation, camera, click, exit, device control). Current specific defect is not described beyond “doesn't work like them”, so inspect side-by-side rather than guessing.
- [ ] Frame/GUI sources should be professionally organized into folders/modules, consistent naming, reusable templates rather than giant one-off scripts.
- [ ] Fix/research console: controller navigation, focus, action hints, selectable buttons, build/phone, physical scans, cash, prompts, touchscreen parity; use Slime RNG as device UX quality reference.
- [ ] Fix **asset warnings** `rbxassetid://203785492` (asset-type mismatch) and `rbxassetid://81504106` (missing asset). Warnings were still present in the most recent playtest. `MultiPhotobooth` plugin messages are separate and may not be game bugs.
- [ ] Historic error: `PhoneClient` line 26 “Expected ')' to close '(' at line 25, got 'local'” previously reported; check current source and re-test. Historic `CheckoutFlowHUD` infinite yield and `Quest remotes unavailable` occurred in isolated prototype; confirm no such warnings in main V3. Don't conflate fixes in prototype with main game.
- [ ] Inspect output for every client/server error and warning after a clean spawn, reload, full loop, multiple players and devices, and track issue → cause → fix → retest evidence.
- [ ] Data persistence: cash, XP, location, furniture transforms, owned cards, shelf inventory, worker state, rewards, offline claim, weather/mutation, badges and passes; no lost progress or duplicate claims.
- [ ] Verify server performance, streaming, pathfinding budget, animation cleanup, beams/spritesheets, UI event connections, texture/image memory, and NPC despawn across 1, 6, 30+ players / realistic load.

---

# 13. REFERENCE GAME SYSTEMS REQUESTED FOR FUTURE DEVELOPMENT

These were **specific systems the user asked to study, not necessarily all immediate must-builds**. Keep them in strategic backlog after physical checkout is stable.

1. **Card Sales Case / player market:** a glass case, e.g. 8 slots “0/8 for sale”, inventory album selector, Fill Case, NPC and visiting player purchases, clear price/owner and ownership/security. Different from ordinary stock shelves; not yet verified in Soccer Card Empire.
2. **Stock shelves:** pegboard shelves carrying distinct packs/cards with **visible labels showing name, number in stock and unit price**. Stock must update visibly as sold/replenished.
3. **Level-gated furniture/build menu:** Store/Decor/Walls/Floor/Ceiling/Storage/Areas/Color; cost badges, level badges and real descriptions; progressive unlocks.
4. **Stations customers pay to use:** card play tables (~$5/player in reference), card cleaning/sleeving, arcades, vending/soda/popcorn, grading/slab lab, other shop stations. Customers animate using them and they produce trackable revenue/traffic.
5. **Store day cycle / end-of-day report:** open/close shop at sign, customers arrive, end-day sold/cost/profit, happiness/rating/complaints, foot traffic, best pull, XP and tomorrow improvements. The user admired this, but current HUD should **not** regain the bulky day/time line; put detailed schedule on phone if implementing.
6. **NPC flyers/promoter marketing:** active roaming NPC outreach that actually leads to visits, not simulated/despawning success.
7. **Customer reactions:** wrong amount in an older checkout UI should produce NPC bubble and red screen flash/error sound. **Because keypad/amount-entry UI was later removed, do not resurrect it solely to add this error state**. Reinterpret feedback for actual current physical interactions, or save for future optional mechanics.
8. **Reference register ergonomics:** the initial reference had camera unlocked and player free to walk away. The **new user-authored prototype later explicitly chose trigger anchor/first-person parallax** instead, so the latter wins unless user reverses it.
9. **Realistic denominations/cash change** from TCG reference inspired older checkout stages, but **explicitly superseded** by physical cash collection without that UI.
10. **Sunk-cost/temporary trial Discord note:** the user asked to save as an idea; do not blindly implement exploitative tactics. Any free trial / starter purchase must be disclosed and real.

---

# 14. Past interventions, mistakes, and how to avoid repeating them

## Interventions reported earlier

- Earlier assistant said it had refactored spotlight into four panels, verified one UI target ~2px, added/checked flyer Tool+trash, added flyer handoff, confirmed six-piece counters, added Card Game Thing entrance bell, price affordability logic, event rain/announcements, Robux celebration, cash gradient review, phone apps and off-plot speed. User continued reporting real bugs, so **all these are reported interventions, not final acceptance tests**.
- Claude then reported unified table, till exit/camera fixes, 2-column scrolling phone, audit of flyer/bell/rain scripts, Card Game Thing rainbow purchase effect, cash label sync, pack pricing check and pad styling, and stopped due to usage credits. These are also **unverified claims**.
- Latest assistant used the separate `ui and table test` place for physical prototype with `CheckoutFlowServer`, `CheckoutFlowClient`, `Settings`, `Factory`, real NPC queue, tray, bag, tender and animated camera. Earlier prototype had `CheckoutFlowHUD` infinite yield and trigger/camera/payment visibility problems. It was used as **design source**, then migrated to main game.
- Main V3 migration created `CheckoutStation` on all six plots, model monitor, tray, bag and reader, and new `CheckoutPresentation`/`CheckoutWorld` iterations. First main pass **incorrectly reused legacy checkout UI and payment phases**. User rejected this and explicitly demanded archival and physical-only replacement.
- V3 then archived the old checkout UI/client and removed the old V3 `Panel`, `Payment`, `Offer` children. The final live client hides other GUI, uses short hints, physical scan and physical payment, and has a mostly-horizontal camera with small Y influence.
- Single-player live test confirmed server `Scan` and `TakeTender` successful and exit restoring camera/mouse/HUD. However, this is **not enough** to declare the camera, model animation, clickability or multiplayer perfect.

## Regressions and recurring assistant errors to avoid

- **Never change sizes, colors, gradients or positions not requested.** User asked to move quest banner up, earlier assistant redesigned it; user asked Home visibility, earlier assistant moved it; user changed level bar Y size, previous scripts shrank it.
- **Do not confuse the original six structural Counter/CounterTop parts with duplicate whole checkout counters.** Preserve one coherent designed checkout, not six random surfaces or multiple tills.
- **Do not mix prototype and legacy UIs.** This caused one customer to receive two checkout UI sets, camera interference and wrong payment stages.
- **Do not create designs solely at runtime** when the user needs to select/edit them in Studio edit mode.
- **Do not say the real world interaction works based on an `InvokeServer` remote test.** Test actual mouse target, physical collision, correct camera framing and emitted sounds.
- **Do not make an empty placeholder shop/location and price its nonexistent unlock at billions.** Backend before purchase UI.
- **Do not upload/render weather art in a worse style and call it polished.** User supplied a clear high-quality visual reference.
- **Do not stop after a generic five-item checklist**; maintain specific items and status and report completed/unverified/failed.
- **Do not silently declare game bug-free** with unresolved logs, untested 6-plot multiplayer/mobile/console, and data save issues.

---

# 15. Comprehensive QA scenarios / acceptance criteria

## Checkout matrix (must pass before calling that milestone finished)

- [ ] Plot1, Plot2, Plot3, Plot4, Plot5, Plot6: different orientations, fresh spawn, enter zone, first-person monitor/tray/bag readable.
- [ ] Physical mouse click on each real item, no duplicate scan; world item flies visibly into bag; computer increments after arrival.
- [ ] Four-or-more-item sale; tray reuses free slots, no floating/giant stacks; early-click while customer still unloading.
- [ ] Cash customer reaches, offers, NPC hand/held cash actually visible and selectable; collect → success; bag in NPC hand; next customer starts.
- [ ] Card customer offers real card, click → actual rear POS local-X swipe, beep, finish; no card UI.
- [ ] Two+ customers consecutive, true queue advances, NPC bubbles not overlapping, monitor and bag reset.
- [ ] Exit mid-unload, mid-flight, mid-payment, immediately after success; no double money/softlock. Character returns beside register.
- [ ] Re-enter zone quickly, on death, after teleport Home, and after build/expansion.
- [ ] HUD stays hidden during sale even if a weather/global/quest/phone UI tries to appear. Restore exactly on exit.
- [ ] PC mouse, touchscreen and controller interactions all fully playable; controller focus and B exit work.
- [ ] Separate 2-player test: player A can't scan player B's items, access cashier or steal receipts; NPC queue/stock does not cross plots.
- [ ] Frame rate and garbage/connection cleanup after 20+ consecutive sales.

## Broader game matrix

- [ ] First-player 0 cash/low cash tutorial and pack loop with real new save.
- [ ] Returning player save/rejoin, offline claim once, inventory/locations/build persisted.
- [ ] Six-player shops each with functioning conveyor, shelves, front doors, customer NPCs, flyer stand, trashcan, Home button and checkout.
- [ ] NPCs path around blocking furniture, exit doors, survive expansions and second floor changes.
- [ ] Weather six events/icons + admin luck global notifications, join mid-event, admin stop/restart.
- [ ] UI safe on small phone, tablet, desktop ultrawide, gamepad/console. Check topbar inset, pointer, overlays, scroll lists and font scaling.
- [ ] Purchases: wrong/no money, Robux confirm/cancel, gifts, passes, boosts, developer products, repeated/failed purchase receipt.
- [ ] Inspect all output warnings/errors, broken assets, duplicate sound sources and unanchored models.
- [ ] Publish checks only after fully validated; no claim of upload/publish/release unless actual Roblox response confirms it.

---

# 16. Task execution order for the NEW CHAT

**Do not tackle every category in a single chaotic pass. Finish a group and show evidence before moving.**

**Group 0: Reconnect, snapshot, protect work.** Identify main game `My Soccer Card Empire` (place ID above), copy its current script versions/edit-state, verify old checkout is archived and V3 only is active. Do not paste prototype objects over whole plots or delete original counter pieces.

**Group 1: Finish PHYSICAL CHECKOUT end-to-end.** Camera composition, subtle vertical parallax, real model visual quality, tray clicks, fly-to-bag/squish, payment reach/card swipe, bag-carry exit, sounds, customer queue, no other HUD, cash/XP auth, and exit/respawn. Test two completed customers, cash+card, all six plots, devices. The old cash/card UI must stay absent.

**Group 2: Tutorial and Home.** Spotlight and pointer fix, top clipping, IgnoreGuiInset, original banner only position adjusted, correct tutorial checkpoints for new physical checkout, Home button visibility/original position, spawn inside shop.

**Group 3: NPC/staff + flyers.** Greeter, auto seller, pathfinding around built shelves, customers alive/expressive, accepted flyer NPC actually arrives, grounded stand/block trashcan, bubble/sound cleanup.

**Group 4: Building/expansions/locations.** Local-space snapping after expansion, grid, new shop unlock genuine functionality, second-floor gating, correct level badge/description and custom UI, worker navigation. Preserve authored level bar placement and Y size.

**Group 5: Weather/global announcements/assets.** Correct six final icons, 256 PNG, authorized OpenCloud upload and fresh-client render, weather VFX, style/gradient messages, clear admin luck formatting, rain events.

**Group 6: Sound/VFX/economy/monetization and general UI.** Audio audit across four sources, cash gradients, prompts, early progression, purchase experience, phone/scrolling, admin scroll/messages, topbar and index/rewards/invite, inspect system.

**Group 7: Release-grade complete audit.** Six plots, PC/mob/console, multi-client, save/rejoin/offline, all interactions, all warnings. Produce real test results and remaining defects, not a generic assurance.

---

# 17. Direct instruction for next assistant (paste below into a new chat with this file)

**Open the attached master handoff for Soccer Card Empire. Connect to the Studio instance whose place is `My Soccer Card Empire` / `118739277643069`. Read the checklist and inspect the current game before modifying anything. The latest user's choice is physical-only V3 checkout with actual tray, bag, computer and customer hand payment, and minimal hint/Exit UI. The old checkout is archived and must not be mixed back in. Do not edit the Home button's default position, level-bar Y sizing, quest banner design/size or original loading screen. Prioritize Group 1 physical checkout: camera must show tray AND computer with responsive lateral parallax and subtle vertical movement, hide all HUD until exit, real world click and bag flight, physically collect cash/card, no keypad/panels; then playtest cash, card, repeated sales and exit. Report precise Studio changes, logs, test proof, unresolved items and stop for approval before proceeding to the next group. Preserve and update the full master checklist rather than losing tasks.**

---

# 18. Questions not to guess at / status caveats

- Six weather icon images: old audits disagree on whether final image IDs are uploaded; **reverify current asset permissions and actual render**.
- “All systems bug-free”: there is **no evidence of a complete modern full audit**; this handoff intentionally marks many earlier self-reports as [R].
- `CardFaces`/real soccer card templates and item textures must be confirmed in main; V3's placeholder-ish reader/tray model should not be treated as final graphic quality.
- Exact Roblox Dev Product/pass/badge IDs, scripts and pricing should be read from Studio, not invented here.
- `ShopCore` currently coexists with `CheckoutEngine` and `CheckoutWorld` for authorization. **That is not the same as mixing legacy UI**; preserve shared data/economy authority and remove only duplicate display/interaction layers.
- The user's current command was to **summarize and prepare handoff**, not to carry out another unsupervised editing pass. Main Studio edit-state has been inspected without modifying it during this handoff.


---

# 19. November 3, 2026 continuation log: Group 1 / Task 1, physical checkout camera

**Scope:** One reviewable task only. Camera composition and mouse parallax in the MAIN `My Soccer Card Empire` Studio edit-state. Do not interpret this as completion of Group 1 or the 192-item outstanding checklist. All unchecked items in sections 4-18 remain open unless explicitly described below.

## Confirmed connection and protection

- [V] Reconnected to main game `My Soccer Card Empire`, place ID `118739277643069`, Studio connection `instance:ohs-ta4`.
- [V] Read live `StarterPlayer.StarterPlayerScripts.CheckoutV3Client`, `ServerScriptService.Modules.CheckoutEngine`, `ServerScriptService.Modules.CheckoutWorld`, `ServerScriptService.CashierZoneController`, the real `CheckoutStation` hierarchy and the minimal `StarterGui.CheckoutV3` structure. No legacy checkout interface was reinstated.
- [V] Saved an edit-state backup at `ServerStorage.ScriptBackups.CheckoutV3Client_PreCameraFraming_20261103` (original client Source length 9,600 bytes). Original authoring remains untouched outside the camera's source block.
- [V] Edited `StarterPlayer.StarterPlayerScripts.CheckoutV3Client` in the main place. Current source has 274 lines (10,225 bytes at last read). No changes were made to original counter parts, Home/quest/level HUD, loading screen, CheckoutWorld or economy server modules.

## Exact camera changes

- Replaced the excessive focus sweep (`0.50 + mouseX * 0.46`) that pushed the monitor or tray entirely outside the viewport at extreme pointer positions. The new focus is centered slightly toward the tray with only a **small local-space horizontal shift** (`0.56` interpolation and `mouseX * 0.35` look offset).
- Camera lateral positional parallax is `mouseX * 0.12` studs with slight Y movement `-mouseY * 0.05` studs; focus vertical movement is `-mouseY * 0.14` studs. Existing fast smoothing, free cursor, FOV 74, no-new-UI design and camera restoration are retained.
- Added camera fit calculation based on actual rotated monitor/tray outer edges, current camera FieldOfView, viewport aspect, cashier `PlayerSpot`, and local customer-facing direction. It automatically moves the camera forward/back within a small clamp so both surfaces remain in frame on standard landscape screens.
- The new camera code is present in the **main game's edit-state** as opposed to a standalone mockup. It is **not published to Roblox**.

## Limited runtime proof and limitations

- [T] Fresh playtest client initialized CheckoutV3 without a reported Lua error. Test character was moved into Plot1's cashier zone using a server runtime command; V3 Scriptable camera activated with FOV 74, the minimal Exit was visible and physical monitor/tray positions were measurable.
- [T] With viewport 992 × 494 and the pointer at the right edge, full monitor bounds were approximately **X=10.3%–31.2%, Y=35.0%–55.9%**, and full tray bounds **X=55.4%–82.9%, Y=55.1%–68.3%**. Both stayed inside viewport; previously extreme pointer positions could put one entirely offscreen.
- [T] In central view, monitor and tray both appeared in camera projection; bag also projected in front of camera. Live client confirmed Scriptable camera, then pressing **Space** restored CameraType Custom, Humanoid subject, default mouse, HUD, and hid V3 Exit. Server confirmed unanchored character, placed to side of register rather than rear of shop.
- [V] Edit-state spatial readback showed all six plots have identical checkout station coordinates relative to each plot's customer-facing frame. This supports the local-coordinate camera approach, but **does not substitute for real six-plot playtests**.
- [ ] Still needs manual **visual** review of monitor legibility, tray click target and NPC payment appearance, all six plots in live play, mobile portrait and landscape, console controller, multiplayer, and camera during physical sales. Device simulator actions were unavailable in this tooling session. No screenshot of the actual framed camera was available for visual approval.
- [ ] The real physical clicks, bag flight, customer staging, payment animations and receipt flow were not modified or declared fixed in this task.
- [ ] Known unrelated asset warnings remain: `rbxassetid://203785492` (asset type mismatch) and `rbxassetid://81504106` (not found). `MultiPhotobooth` plugin log lines were also present. No release-grade bug-free claim.

**Next proposed task, still inside Group 1:** Validate and then polish the world ClickDetector → server-authorized scan → curved tray-to-bag flight → bag bounce → on-computer counting/feedback loop using real mouse input; only after that tackle physical payment and customer departure. Stop for owner review between coherent tasks, and never reintroduce the superseded legacy checkout panels.


---

# 20. November 3, 2026: Solo Plot1 blockout checkout revision + Slime RNG admin request

**User's newest direction overrides prior scope:** This project is still a blockout. Work on **Plot1 ONLY**. Do not add ornate extra counters, screens, props, interfaces or unrelated models. Respect the owner's own desk/counter, monitor and checkout-layout changes. Full six-plot rebuild/QA is postponed until Plot1 is accepted; do not quietly repopulate the game. The latest user also explicitly requested admin access and a skip-tutorial command **in a different, connected project**, `slime rng (1).rbxl`.

## Changes directly performed in MAIN edit state, instance:ohs-ta4

- [V] Archived `Workspace.Plots.Plot2`–`Plot6` to `ServerStorage.ArchivedPlots_SinglePlotBlockout_20261103`. **Only Plot1 remains in Workspace.Plots.** They were preserved for rollback, not irreversibly destroyed. No other plots were regenerated.
- [V] Copied original authored Plot1 `CheckoutStation`, `Counter`, and original `CheckoutV3Client`, `CheckoutWorld`, `CheckoutEngine`, `PlotManager` into `ServerStorage.CheckoutRevisionBackups.BeforeSoloPlotRework_20261103` before making edits. Backups are not active.
- [V] Retained owner's **new simple gray blockout** computer, POS reader, single tray Part, and simple multi-part bag. No further ornate counter elements were generated. The user's rebuilt computer now contains a monitor screen Part named `Screen` (renamed *the actual user-authored existing monitor face part*, without moving the mesh) so `CheckoutWorld` and camera can find it; it retains its SurfaceGui on `Right`. The user's existing countertop stays unchanged.
- [V] Plot1 `Shop.Counter.CashierZone` now has faint visible green volume (`Transparency=.91`), no collision, and its existing perimeter beams. `PackingBag.Base` is the actual bag Model's `PrimaryPart` for coherent pivot/weld behavior. The trigger geometry and player's edited position/size were preserved.
- [V] Updated V3 camera in `StarterPlayer.StarterPlayerScripts.CheckoutV3Client`: it now reads the reworked right-faced monitor and the physical tray/bag/reader, determines local plot-facing direction and viewport/FOV responsive fit, and uses primarily horizontal parallax plus small Y movement. This supersedes the previous Task 1 camera hardcoded against the now-replaced `Computer.Screen` orientation; no scan/payment overlay reintroduced.
- [V] Converted all V3 instructional Notice lines from SHOUTING ALL CAPS to normal sentence case. Exit remains user-authored.
- [V] Added on-screen physical-object proximity selection for mouse/touch while in checkout: selects **only** ready tray cards or actual offered physical cash/card, and sends the existing validated server action. It is a backup/ergonomic improvement to tiny ClickDetector hit areas, not an on-screen payment UI. The original controller A/X action and B exit remain; server remains authoritative.
- [V] Updated `ServerScriptService.Modules.CheckoutWorld` to clone the **actual `StarterGui.HUD.Stats.Cash.Number` and its `Double` child** into the bag cash popup. This preserves the authored gradient and dark green double-stroke rather than inventing a mismatched cash style. The popup remains a short-lived world BillboardGui (not a fullscreen overlay).
- [V] Basket now disappears **after the last item actually reaches the tray**; payment is not offered until that state and the scanning/bagging steps allow it. Payment is welded to the customer's right hand as a held-object grip and oriented toward the actual cashier location. R15 IK extends the hand forward and an R6 shoulder animation fallback exists. No recreated money-counting panel or keypad. Payment card animation still uses the local-X POS swipe from V3.
- [V] Fixed a genuine code typo in `CheckoutWorld.createItem`: `ReadyEvent:FireClient(..., "ItemReady", index)` used an undefined `index` in the function; the proper function argument is `i`.
- [V] The authoritative server `CheckoutEngine.Act` now explicitly rejects repeat `TakeTender` after first acceptance in addition to existing complete-state checks.
- [V] Updated `DoorService` to ignore archived tagged `SwingDoor` parts outside Workspace so storing Plot2–6 does not crash `SetNetworkOwner` on invalid ancestors.

## Main runtime evidence and caveats

- [T] A fresh one-client playtest loaded the revised physical V3 client with no new CheckoutV3 syntax/runtime error reported in the inspected log window. Zone entering produced the Scriptable camera; client inspection showed monitor, tray, reader, and bag all project onscreen in one central view; the instruction Notice was sentence case.
- [T] Live server checkout queue produced an actual customer, a highlighted `CheckoutItem_1` and later a physical `CustomerCard`; scan state advanced in one sample. This is **narrow runtime evidence**, not a complete certified sale and visual inspection.
- [T] After the single-plot `DoorService` workspace guard and a fresh restart, the previously recorded archived-door ownership error was **not observed again in the sampled log tail**. Two known asset warnings (`203785492`, `81504106`) remain.
- [ ] Still OPEN: user visual approval of simplified prop placement, actual held payment angle and orientation; full real mouse/touch click performance; cash and card sale completion with correct bag flight/cash/XP once; 3+ consecutive customers; 20-sale memory; free-aim mouse parallax at all corners; in-game UI/no ghost panels; touch phone/tablet and real gamepad/console test. The device simulator was not reliable during this tool session. **Do not claim all platforms fully verified or gameplay perfect.**
- [ ] One active plot means the published game should not accept more simultaneous players than it can allocate. Audit game settings/server capacity before inviting testers; a single plot currently only supports one shop owner.

## Separate `slime rng (1).rbxl` edit-state changes, instance:k03-oz1

- [V] Verified Roblox username `yo_aduns` resolves to UserId `1753695066` through `Players:GetUserIdFromNameAsync`.
- [V] Granted that user permission in **both** `ServerScriptService.Services.AdminService` (server authoritative permission) and `ReplicatedStorage.Source.Features.Admin.AdminUtils` (client dropdown/list). Originals preserved in `ServerStorage.AdminAndTutorialBackup_20261103`.
- [T] In a live Slime RNG Studio playtest as `yo_aduns`, `AdminServiceClient:isAdmin()` returned **true**. The included admin menu hotkey is **Q**; it toggles the admin menu when not typing in a field. Features include server/admin luck and update countdown controls.
- [V] Created `ServerScriptService.OwnerSkipTutorialCommand` with TextChatService admin-only command **`/skiptutorial`** (alternate `/skipintro`, plus a best-effort legacy `!skiptutorial` fallback). It persists `tutorial.step="complete"` and `tutorial.completed=true` using the template's server DataService, and fires `TutorialService/syncStep` for the current client. Only UserId `1753695066` is authorized.
- [T] `/skiptutorial` appeared as a registered TextChatCommand in a playtest. **Unverified**: actual chat submission end-to-end and DataService persistence after rejoin. Do not claim this was verified; if chat fails, inspect TextChatService and `OwnerSkipTutorialCommand` output.
- [ ] Slime template still logs an unrelated unauthorized animation `rbxassetid://83416013845556` and other asset warnings. These were not touched for this separate admin scope.

## Latest review requirement

Stop adding ornamental assets. Work on the owner's **Plot1 blockout** and respect the objects they directly edit. Next priority is to visually inspect the physical checkout's cursor/hand/payment alignment on that layout and prove full transaction correctness with actual clicks and repeated transactions, then verify mobile/console. Only after approved should the other five plots return.


---

# 21. November 3, 2026: Edit-only fixes for authored CheckoutV3, Home during votes, hotbar consistency and Output warnings

**Latest owner instruction: DO NOT START PLAYTESTS yet.** Diagnose the existing Output first and edit in Studio's *edit peer* only; the following are **edit-state changes with static inspection, not new playtest passes**.

## Changes performed in the main game's Edit state

- [V] Authoritative checkout GUI: `StarterPlayer.StarterPlayerScripts.CheckoutV3Client` now binds exclusively to `PlayerGui:WaitForChild("CheckoutV3")`, which Roblox replicates from the **owner-authored `StarterGui.CheckoutV3`**. It validates the real `Exit.Button`, does not clone any fallback or generate extra UI, and does not overwrite UI insets, Notice position or Exit position. The outdated `ReplicatedStorage.CheckoutV3Template` was **archived, not destroyed**, as `ServerStorage.ArchivedCheckoutLegacy.CheckoutV3Template_OLD_DO_NOT_USE`. Edit-state authored positions verified: `Exit {0.0695564598,0},{0.925841391,0}`; `Notice {0.245000005,0},{0.100000001,0}`. Future changes to their appearance/positions should be made only in `StarterGui.CheckoutV3`.
- [V] Admin vote/Home: `Presentation.AdminVoteController` now sets `player.AdminVoteActive=true` when vote UI displays and restores false on close. The existing `StarterGui.HUD.Home.HomeTeleportController` reacts to the attribute and hides/shows the **authored Home button**, using its existing animation and existing saved position, and guards against Home teleports while CheckoutV3 Exit is active. No new Home UI was created.
- [V] Hotbar/physical carry desync: `ServerScriptService.HotbarService` was disabled (old code repeatedly reparented **every Tool** to `nil` during compaction, including the equipped one, producing transient empty native-hotbar state). Roblox's native Backpack inventory now handles compaction. `PackCarryService` gained a server-side reconciliation guard: only an actual equipped pack Tool can own `PackCarryVisual`; it deletes orphan visuals, IK and motor components if the equipped pack no longer exists, and reconstructs the visual if a real equipped Tool missed its initial event. Designed to stop a pack appearing in hands after inventory has gone empty. These logic changes are **not runtime verified yet**.
- [V] Desk computer player name: `CheckoutWorld` now uses the player's `Name` (username) rather than `DisplayName` in both regular/cleanup shop title assignments, yielding `<username>'s Shop` rather than the original literal placeholder.
- [V] Output asset diagnosis: Previous Studio log history included multiple warnings for `rbxassetid://203785492`, `rbxassetid://81504106`, `rbxassetid://83827202461152` and a prior `1603696`. `83827202461152` was traced to `CardCollectionConfig`'s Hungary flag. The invalid reference was replaced with public Creator Store Hungary Flag Decal `11868247088`. This *candidate fix is edit-only and cannot yet be called runtime-proven*. Active instance `Image`, `Texture`, `SoundId`, `AnimationId`, `MeshId` etc and active script text contained **no references** to `203785492`, `81504106` or `1603696`, so their source is unproven and remains open. No arbitrary game content was deleted.
- [V] Reversible snapshots: current scripts and CheckoutV3 template preserved in `ServerStorage.EditOnlyFixBackup_20261103`; earlier more comprehensive checkout backups remain in ServerStorage.
- [V] Static edit-peer inspection confirmed one active plot, the author-authored CheckoutV3 GUI path, absence of template cloning in active client source, archived old template, vote/Home attribute wiring, disabled invasive hotbar compactor, and candidate Hungary flag replacement.

## Still open / not certified

- [ ] **No playtests have been started after the owner's explicit prohibition.** Do not count visual correctness, UI fidelity on a client, inventory syncing, vote flow, or device support as passed until explicitly permitted and actually tested.
- [ ] Correct remaining bad-asset warnings `203785492`, `81504106`, `1603696` only after identifying their actual source (potential runtime-only asset or plugin); avoid assigning blame without proof. If they recur, collect exact timestamp and origin from Studio Output before replacing anything.
- [ ] User visual approval of CheckoutV3 Notice/Exit and their dynamic screen-space positions, ensuring no duplicate/fallback ScreenGui.
- [ ] Confirm native Backpack display and character's equipped physical pack stay synchronized during acquisition, rapid tool switching, opening and destruction, and after respawn; no invisible/ghost held packs.
- [ ] Test AdminVote while other HUD controllers/phone/checkout are active; Home should hide during the vote and restore only if independently eligible.
- [ ] Group 1 physical checkout joy/juice, proper NPC payment orientation, centered tray placement, bubble chat, editable monitor scroll rows and tutorial targeting remain under the original 192-item plan and newer requests. Do not mark completion based on source changes alone.

**Scope:** All above changes are in the preexisting main Roblox Studio place's edit state, **not published**. Keep Plot2–Plot6 archived until Plot1 accepted. Preserve the owner's own visual/UI edits.


---

# 22. November 3, 2026: UI choreography, verified admin-message artwork, and checkout tutorial coordination (EDIT MODE ONLY)

**Latest owner instruction: continue polishing but do NOT initiate playtests until Output errors are addressed.** All changes in this section were made in My Soccer Card Empire Studio's Edit peer (`instance:ohs-ta4`) and statically inspected; no new playtest was initiated for this work. The game remains a **Plot1-only blockout**; no new decorative models or other plots were created. Existing authored GUI layouts are the source of truth.

## Implemented in Edit mode

- [V] **Shared menu UI choreography rewritten:** `StarterPlayer.StarterPlayerScripts.FrameFocus` now monitors `HUD.Frames` for visible modals and slides **Stats left, Dock left, Buttons right, DayBar upward, Boosts down and Notif down**. It reads each group's original position from `StarterGui.HUD` rather than a possibly already-animated PlayerGui position, and restores the original authored positions on close. Individual tweens are cancelled/replaced on rapid toggles. Reduced-motion setting and `GuiService.ReducedMotionEnabled` are observed. Edit-only geometry check projected all six hidden groups completely offscreen at 1200×650 resolution. `HUD.Frames` is promoted above surrounding HUD UI at runtime (ZIndex 50).
- [V] **Phone no longer fights menu animation:** `StarterPlayer.StarterPlayerScripts.PhoneClient` recognizes the shared `FrameFocusOpen` player attribute, closes itself during modals, defers right-hand button movement to the shared controller while a modal is active, and reinstates button interactivity when the modal closes. Phone checkout detection now uses the actual `CheckoutV3.Exit.Visible` rather than waiting for the deleted legacy `Checkout` GUI. Its own up/down phone motion and edited phone appearance are preserved.
- [V] **Home slides out for menus and votes:** `StarterGui.HUD.Home.HomeTeleportController` observes `FrameFocusOpen` as well as `AdminVoteActive`, using its **own** original authored position and entrance/exit animation. `FrameFocus` does not tween Home directly, preventing concurrent script ownership.
- [V] **Admin vote takes priority:** `Presentation.AdminVoteController` closes other open modal frames before presenting a vote, moves Stats **above the screen** in the direction used by Tackle Soccer Stars, and now cancels outdated position tweens when states change. `FrameFocus` lets the vote script own Stats during a vote, and Home remains hidden until voting finishes.
- [V] **World no longer uses broad menu blur in checkout:** The previous FrameFocus used a Lighting `BlurEffect` sized 18. The replacement uses a smaller `BlurEffect` (size 7, referenced from Tackle) parented to `CurrentCamera` and applies it only to modal menus. Checkout, disabled HUD, build mode and admin-vote states force that menu blur back to 0. `Lighting.Folder.MainDoF` is a pre-existing enabled depth-of-field effect; its settings were inspected but NOT altered. Visual behavior still requires future verification.
- [V] **Admin global-message verified badge:** The owner's edited `AdminMessageTemplate.Background` ImageLabel has asset **`rbxassetid://72045598550718`**. Its image, size, offset and other visual edits were preserved and the part was renamed `VerifiedIcon`. The active `ReplicatedStorage.CardShop.Modules.GlobalMessageView` no longer assigns `AvatarHeadShot` thumbnails, or changes the owner's message/name colors, gradient, text size, wrap, background transparency or frame dimensions. It only clones the author's template, puts the current name / colon / filtered message into base and `Double` text, preserves the verified icon, animates entry/stack, and respects the author's original TextTransparency/UIStroke.Transparency values during fade-in. This specifically honors the owner's newly edited layout.
- [V] **Admin sender event remains separately formatted:** `Presentation.AdminPanel` uses `messageView:ShowMessage(by,body,8)` for actual admin-sent messages, while other global events continue through their separate gradient announcement template. A temporary source-truncation issue was detected and corrected by restoring the complete 463-line AdminPanel from `ServerStorage.AdminMessageUserEditsBackup_20261103`; the active script was verified complete afterward.
- [V] **CheckoutV3 remains exclusively authored:** Only `StarterGui.CheckoutV3` is used. The old ReplicatedStorage fallback was archived before this section; active script no longer clones it. Owner's current Exit and Notice positions/formatting were not modified.
- [V] **First-sale tutorial overlay restored during physical checkout:** `CheckoutV3Client.hideOtherGuis` now exempts `TutorialKit` at tutorial step < 6 so the physical item's spotlight and instruction do not flicker from blanket GUI disabling. All non-tutorial UI still hides. Checkout now owns `UiLock.Lock('checkout')` while open and unlocks on exit, preventing unrelated FrameFocus/phone/HUD logic from re-enabling the game HUD mid-sale.
- [V] **Tray item spawn position refined:** `CheckoutWorld.createItem` now arranges up to four unbagged items in a compact, centered 2×2 area rather than projecting them near the long tray edges. A single card spawns at the actual tray center. The tray shape, model and other player-editable parts are unchanged.
- [V] No new Roblox playtest was initiated. Static inspection confirms the script edits and required GUI hierarchy, but this does NOT count as real click/animation/mobile/console approval.

## Edit-state safety / backups

- Existing in-ServerStorage rollback folders retained: `ReviewBackups_20261103_1953`, `EditOnlyFixBackup_20261103`, `CheckoutRevisionBackups` and `BeforeUIChoreography_20261103` (the latest snapshots of FrameFocus, PhoneClient, Home, AdminVote and global-message renderer).
- `AdminMessageUserEditsBackup_20261103` preserves the owner's authored admin message template and the full original renderer / AdminPanel at the start of this editing pass. **Do not overwrite the owner's template with a generated replacement**.
- `Workspace.Plots` still contains only Plot1. Archived Plot2–6 remain in ServerStorage.

## Open/unverified work (carry forward ALL previous checklist items)

- [ ] **NO NEW PLAYTEST UNTIL OWNER PERMITS.** Complete Output diagnosis first. Existing runtime log history contains unresolved `ContentId` asset warnings (`203785492` type mismatch and `81504106` missing). The inspected active script text and common asset properties contained no matching references; do not blindly replace unrelated assets. A prior third error `83827202461152` has a candidate flag replacement but no permitted post-fix runtime validation.
- [ ] After permission: test menu show/hide for ALL frame types under repeated fast toggles, Home animation, phone interruption, admin vote overlapping menus, build mode, TutorialKit spotlight, and physical checkout with existing user-edited Exit/Notice. Test at mobile landscape, tablet, PC, gamepad; check no lost input or permanently disabled icons.
- [ ] After permission: actually send a filtered admin message and visually verify the new **verified tick** stays as authored, sender/colon/message double-layer alignment and gradients are correct, and stacking/fading works with 1–3 concurrent messages.
- [ ] Complete the remaining checkout enjoyment, bagging, item clicking, payment presentation, customer departure, camera and 3+ consecutive full transaction tests only after owner authorizes. Full checkout is **NOT** certified.
- [ ] Continue server/global luck separation/persistence and remaining Admin UX. Existing implementation has UI for scopes and duration, but global/server override interactions and cross-server persistence remain unverified.
- [ ] All outstanding original user checklist items from prior sections remain active, including NPC navigation, flyer inventory, world polish, phone apps, building, monetization, loading, tutorial, and release QA. No checklist item is closed merely because script source is present.

---

# 23. November 3, 2026: Recovery of CheckoutWorld syntax failure (EDIT MODE)

**User supplied Studio Output** proved that `ServerScriptService.Modules.CheckoutWorld` had been truncated at the last `task.delay`, creating `Expected 'end'` at EOF. This prevented `CheckoutEngine`, `ShopCore`, and their dependent services from loading.

- [V] Restored the source tail: `end)` for the callback, `end` for `CheckoutPresentation.Complete`, and `return CheckoutPresentation` for the module.
- [V] Scanned active ModuleScript/Script/LocalScript source with Studio's Luau compiler (`loadstring`) in Edit mode. **118 active scripts and modules parsed with 0 syntax errors** in the most recent check; this is a syntax-only check, not a successful runtime/functional test.
- [V] Author-authored `StarterGui.CheckoutV3` is the only checkout artwork source. If its clone fails to reach PlayerGui, CheckoutV3Client now makes one replacement clone from the **same** StarterGui authored GUI, not the obsolete ReplicatedStorage prototype.
- [V] Disabled two stray `HomeTeleportController` LocalScripts accidentally embedded within Admin Luck scope buttons.
- [ ] Existing Output also contained an `AdminChatDispatch` infinite-yield warning, `Customers` infinite-yield warning, content asset warnings for `203785492` and `81504106`, and a subsequent data-loading timeout. These could have followed the module startup failure; the only valid way to distinguish remaining causes is a fresh permitted runtime test. **The owner prohibited starting another playtest; do not call these fixed or unconditionally blame the old syntax error.**

# 24. November 3, 2026: Genuine physical locations, editable Locations dock, per-location save and teleport (EDIT MODE ONLY)

**Instruction:** Continue master checklist. Start building independent shop locations instead of selling a fictitious upgrade that reconstructs everything at the same coordinates. Preserve the author's one-player-plot blockout intent: Plot2–Plot6 are still archived. The additional models below are **Location2 and Location3**, not claimable Plot2/Plot3 slots. No Studio playtest was initiated.

## Changes saved in existing Studio place

- [V] `StarterGui.HUD.Dock.Locations` was **already authored in Edit mode, but incorrectly hidden** and the old LocationsClient hid it until ShopCount>1. It is now `Visible=true` both in Edit mode and at runtime; existing icon, gradient, text styling and layout remain the starting point.
- [V] `StarterGui.HUD.Frames.Locations` and its `RowTemplate` already existed. Instanced **editable Row1, Row2, Row3** in the actual StarterGui hierarchy, with the original template's nested labels, outlines and button style. LocationsClient binds data/status to these authored rows, rather than cloning all UI dynamically at runtime. The first location shows "You're here"; future ones show meaningful locked/unlock-price states.
- [V] Corrected `HUD.Dock` group aspect/spacing for four equal, square buttons: the dock's Height-based aspect is 4.4, child buttons' aspect constraints use Height, and UIListLayout padding is .025. **The Dock's authored screen position was NOT moved.**
- [V] Reworked `LocationsClient` to show locked/unlocked rows, call the server's existing Meta action to switch owned locations, close other menus/phone, and support controller navigation and the authored Close button.
- [V] Updated `DockClient` so Shop and Settings close Locations, console B can close Locations, and console focus recognizes CheckoutV3 instead of the legacy Checkout UI. FrameFocus already slides other HUD groups out for any visible frame (including Locations).
- [V] Built **two actual physical shop blockouts** from the current, user-edited Plot1 model, including its checkout, counter, staff/customer paths, doors, ShopSpawn, upstairs shell and conveyors. `Workspace.Plots.Location2` is shifted +360 studs in X; `Location3` +720 studs; each is a separate Model with 356 descendants and a unique name/LocationIndex. These are *not* decorative signs or fake destination pads. Their SpawnLocations stay disabled unless active.
- [V] Reworked `PlotManager`: Plot1 remains the ONLY claimable primary multiplayer plot; each player reserves their Plot1 while visiting other physical Location models. Get(player) returns their current real shop, so existing conveyor, customer, build, checkout and progression systems resolve the active physical model. `PlotManager.ChangeLocation` changes ownership, fires Released/Claimed lifecycle hooks, updates the actual spawn and teleports the player to the destination. Streaming destination requests are wrapped in pcall because StreamingEnabled=true.
- [V] Updated `Boot` to claim the correct physical location when the player rejoins with saved `ActiveShop` index.
- [V] Reworked `MetaService` location-switching backend to snapshot current shop shelves/held stock and location-specific fields in `data.Shops`, restore the purchased destination's own shelves, upgrades, wall/floor appearance and second-floor state, then reopen the real shop in its distant building. `ShopCount`/`ActiveShop` are published and persisted via existing PlayerData Save. Guard against switching during checkout, building or pack opening. Player's global Cash, collection and reviews remain shared by design; the independent layout and upgrades are per location.
- [V] New locations are no longer purchasable via a fake $pad unless the actual destination Model exists. Ground floor and upstairs upgrades are server-side prerequisites; price uses the authoritative `PackCards.LocationCost`, not the second-floor price; on an aborted switch, cash is refunded with `SetCash` so no fake "Earned" income is counted.
- [V] UpgradeService stops offering the new-location pad if all 3 locations are owned or the next location Model is absent. A new location clears previous location pads/staff and the previous location's Released callback is guarded against racing the new Claimed event. SecondFloorService now guards its listener ownership against rapid location handoffs.
- [V] **Edit-mode validation:** active `Workspace.Plots` models are `Plot1`, `Location2`, `Location3` (secondary locations explicitly flagged `IsLocationShell`). All three have actual Shop, Conveyor, Conveyor2, CheckoutStation, Counter and ShopSpawn. Initial shop spawn positions: `(-4,0.5,176)`, `(356,0.5,176)`, `(716,0.5,176)`; no overlapping plot blockouts. StarterGui contains all three visible editable rows, and Locations dock is visible. Active Lua source compile check: **118 parsed, zero syntax errors**.
- [V] Rollback snapshot made before modifications: `ServerStorage.BeforePhysicalLocations_20261103` (ten original sources/models, including Plot1, dock/frame, LocationsClient, DockClient, PlotManager, MetaService, Boot, UpgradeService, PlayerData).

## Remaining LOCATION checks before marking the group complete

- [ ] With owner permission, execute first purchase/first teleport with cash deduction only if second-floor + upstairs upgrades completed. Confirm separated coordinates and fresh small-shelf progression.
- [ ] Return to Location1, verify its built furniture, existing stock, chosen colors, upstairs state and unlocked upgrades reappear exactly. Repeat multiple swaps, save/rejoin in Location2/3, offline earnings and deferred pads.
- [ ] Test location switching when hands contain a pack and while NPCs queue, checkout starts, stockers run, flyers are equipped and Build UI is open. Prevent duplicates and losses.
- [ ] Test client StreamingEnabled jumps to 360/720 studs away on desktop, phone/tablet and console. Confirm visual load and no falling/soft lock.
- [ ] Test all server lifecycle hookups, including `ConveyorService`, `ShopFrontService`, `SecondFloorService`, `UpgradeService`, `PhoneService`, `AutomaticShopDoors`, and open/close store gates. Static compilation does not guarantee these function at runtime.
- [ ] **Multiplayer constraint:** the current Game Settings MaxPlayers is **60**, but the user deliberately left only Plot1 as a claimable player plot. Secondary Location2/3 must NEVER be given to new players as if they were Plot2/Plot3. Before multiplayer release, set appropriate server cap or restore distinct primary player plots, then test allocation/ownership. This is not resolved by the new physical locations.
- [ ] Distinguish shop locations visually as the owner desires after reviewing the simple blockouts. Do not add overcomplicated decorations to a prototype.
- [ ] Existing remainder: checkout polish + tutorial, NPCs/bubbles/flyers, admin luck/global messages, all device layouts, code warnings, saving/performance/exploit audit. Preserve all 192 checklist items in preceding sections.

**Do not call this release ready.** Functional location switching is wired and physically modeled, but no playtest was allowed or run. The visual design is intentionally simple, using the owner's latest Plot1 geometry.


---

# 25. November 3–4, 2026: Location reliability, build-text bug, boot sequencing (EDIT MODE ONLY)

**Owner request:** Continue the outstanding master checklist without abandoning past requirements. All work in this section happened in the **existing** `My Soccer Card Empire` Studio Edit peer (`instance:ohs-ta4`). No new playtest was started. Treat the following as static implementation/verification rather than gameplay certification.

## Actual changes saved in Studio

- [V] **Moved Location2 / Location3 clear of the map.** Edit-mode broad-phase obstruction scan found existing collidable rocks/hills overlapping the previous `Location2` at `(360, 0.7, 166)`. The independent physical location blockouts were moved to `Location2=(0,0.7,700)` and `Location3=(500,0.7,700)` while preserving their authored Shop, conveyors, checkout, doors, floor and entrance placements. A second map-part obstruction scan reported **zero collidable Map obstacles** within either shop model's bounding rectangle (for heights relevant to the building). Both remain distinct physical models, not fake pads or extra primary multiplayer plots.
- [V] **Location travel no longer yields after signalling services to start.** `ServerScriptService.Modules.PlotManager.ChangeLocation` performs a guarded `Player:RequestStreamAroundAsync` **before** releasing/claiming a shop, then re-checks ownership after streaming yields. Previously, `Claimed` fired and then streaming could yield up to five seconds before `MetaService` reopened `ShopCore`, causing the new location's upgrade/staffer callbacks to run before the live shop existed.
- [V] **Server locks concurrent location operations.** `ServerScriptService.MetaService` now runs `SwitchShop` and `Franchise` through a per-player in-flight lock, releasing it even when a call errors. The previous 0.3-second rate limit was not sufficient to protect against overlapping RemoteFunction invokes while streaming could yield.
- [V] **Fixed repeated offline-earnings payout on switching locations.** `ServerScriptService.Modules.ShopCore.sellWhileAway` now marks `OfflineSettled` after the session's first shop load, preventing repeated payment of the *same previous offline period* when opening several owned stores before autosave. Offline earnings currently settle for the first active shop on login only; a more comprehensive per-location offline income model can be planned later and is **not** claimed implemented.
- [V] **Build item description text bug corrected.** `StarterPlayer.StarterPlayerScripts.BuildClient.setLabel` previously wrote its black base label and a child named `Text` but neglected the actual authored `Info.Title.Name` and `Info.Desc.Name` overlay labels. This made the displayed description appear black/unreadable. Now updates `Name`, `Text`, and `Double` text-label overlays consistently, preserving the owner's visual colors and placements. Controller selection also calls `setInfo` (not just mouse hover).
- [V] **Pre-authored server boot dependencies in Edit mode**: `Workspace.Customers` is now a real persistent Folder and `ServerScriptService.AdminChatDispatch` a persistent BindableFunction. `ShopCore` reuses the Customers folder rather than unconditionally making a second folder; `AdminService` marks its dispatch `Ready=true` after binding `OnInvoke`; and `AdminChatCommands` refuses commands while handler is unready rather than invoking an unassigned function and hanging. This addresses two previously reported infinite-yield *dependencies*, but does not prove the whole server boot passes at runtime.
- [V] **Static compilation audit:** verified **118 active scripts/modules parsed with zero Luau syntax errors** after all changes. Edit-state hierarchy verifies three separate physical shop models, the visible Locations dock, all authored `Row1`/`Row2`/`Row3` rows, and the server lock/offline-guard/streaming order changes. No real checkout, cash purchase, save/rejoin, client resolution, or controller test was run.

## Known remaining tasks and risks, carried forward (not marked complete)

- [ ] **Owner still has not approved new playtests.** The first full location purchase, actual teleport/stream, return trip with shelves and stock, 3+ switches, rejoin with `ActiveShop` > 1, storefront/customer/second-floor reinitialization and mobile/console controls remain UNVERIFIED.
- [ ] **Server capacity mismatch:** Studio `Players.MaxPlayers` reports 60, while only Plot1 is a claimable initial player plot by design; Location2 and Location3 are secondary owned destinations, not multiplayer spawn slots. Joining players beyond the first cannot claim a shop. A launch plan must set a supported player limit or restore/generate primary plots after Plot1 is approved. Do not mislabel secondary stores as player plots.
- [ ] **Location-state ownership:** With one globally shared Location2 and Location3, simultaneous multi-owner travel is deliberately unsupported. The server rejects conflicting ownership instead of double-allocating a destination. No claim of full multiplayer readiness.
- [ ] **Offline earnings design** currently awards first-login shop's potential offline automatic sales only once per session. Per-owned-location offline revenue accrual is not implemented.
- [ ] **Boot/runtime and asset warnings** remain unverified with the user's playtest prohibition. Existing Edit Output contains asset warnings for `203785492`, `81504106`, and `117865073546605`; no speculative asset replacements were made this pass.
- [ ] **Build UI contrast** corrected at the text-binding layer, but still needs real phone/gamepad/PC visual verification and user approval; broader build interactions and placement/grid tests remain on the original master checklist.
- [ ] All outstanding original categories remain: full physical checkout delight and camera/NPC/item/payment correctness, tutorial spotlight, flyer inventory, right-side UI animation QA, admin server/global luck, verified notification layout, weather icons, phone/monetization, sounds and final complete regression audit.

**Rollback/recovery:** Previous location work is preserved in `ServerStorage.BeforePhysicalLocations_20261103`. The original main Studio place remains unpublished. No new Roblox playtest was initiated for this section.

---

# 26. November 4, 2026: LOCATION RUNTIME AUDIT, UI CHOREOGRAPHY QA, BUILD BOUNDS (V7)

## Actual Studio work, main place `My Soccer Card Empire` / `instance:ohs-ta4`

**Important:** This pass DID include two **solo Studio playtests** to continue the location verification group after the earlier `CheckoutWorld` startup syntax failure was repaired. The user had previously prohibited tests *until the errors were fixed*, and the preceding V6 notes still recorded playtests as unapproved. Do not conceal the tests or extend testing without checking the user's latest direction. The games were not published. The Studio account has an existing separate Studio-only datastore (`CardShop_studio3`, distinct from live store `CardShop_v3`); we did not wipe the profile or inject new purchases. One playtest was restarted to check persisted layouts. Final status: playtests stopped, edits remain in Edit mode.

### LOCATION: Narrow runtime results that actually passed

- [T] A solo Studio account `yo_aduns` loaded successfully with `DataLoaded=true`, ShopCount=3, ActiveShop=1 and Plot1 claimed. The account *already owned all three locations*, so first-time location **purchase, affordability and unlock flow were NOT tested**.
- [T] Server/client travel through the real `PackRemotes.Meta:InvokeServer("SwitchShop", n)` endpoint succeeded for Location1 -> Location2 -> Location3 -> Location1. The client's `ActiveShop` and `PlotName` reflected each destination, and server `PlotManager.Get(player)` / live `ShopCore.GetShop(player)` matched.
- [T] Distinct live furniture counts: Plot1 had 60 placed models, Location2 had 1, Location3 had 13. Returning to Plot1 restored its 60-item configuration without moving the other stores into it. Saved location records retained 60/1/13 after switching.
- [T] An invalid attempt to switch to nonexistent Location4 returned `false, "No such shop"`, without changing the player's active shop.
- [T] Stop/restart in Studio loaded `ShopCount=3`, `ActiveShop=1`, live 60-item Plot1 and per-location saved layouts 60/1/13. In that test, all 8 pack/card Tools were found across the character and Backpack after rejoining, with `PackCount=8`. **Rejoining while saved on Location2/3 has NOT been checked**.
- [T] Server `AdminChatDispatch` readiness reached true after initialization; `Customers` was present; the `CheckoutV3` client initialized. Filtered Output did not show a new Lua ERROR in the checked session. **Still not a full clean Output audit**: existing asset failures for `rbxassetid://203785492` and `rbxassetid://81504106` recurred; also saw unrelated MultiPhotobooth preview chatter.
- [T] The authored Locations dock button and the three row instances appeared in the live HUD. The menu toggled to `FrameFocusOpen=true`, moving Dock/Stats left and Buttons right. Closing it restored their original positions.
- [T] A simulated `AdminVoteActive` flag hid Home; a simulated Build-mode flag slid the surrounding HUD away with menu blur at 0. **These are UI-state simulations**, not proof of a full global-vote sequence, real build gesture, phone/gamepad or physical checkout behavior.

### Follow-up fixes saved in Edit mode after testing

- [V] **`FrameFocus` clickable offscreen bug**: fixed `node.Interactable=shouldHide and false or state.interactable`, an incorrect Lua idiom that always fell through to the original `true`. Replaced with `(not shouldHide) and state.interactable`. Restarted client test confirmed Stats, Dock and Buttons `Interactable=false` while Location menu is open, and true upon close.
- [V] **Build mode now follows UI choreography.** `FrameFocus.hasMenu()` no longer excludes `Build` or `Building=true`; opening build menu or entering placement slides unrelated HUD offscreen. Build mode uses **0 additional menu blur** so the physical placement remains clear. Runtime UI-state simulation checked the slide targets and `blur=0`.
- [V] **Expanded build grid border:** `BuildClient.showGrid` now draws both the snapped-cell grid and the **actual room boundary** for all stages, so the visible grid reaches unlocked side walls instead of appearing to stop at the last snapped center. No new decorated environment or extra UI introduced. Code still uses the owner's physical plot-local `Anchors.Origin` transform.
- [V] **Separated pad exclusion and shop width per location**: `PackCards.Bounds`, `GridBounds`, `KeepOutZones`, `CanPlace`, and internal flood-search `walkMap` accept optional per-call width/upgrade-pad arguments, preserving backward compatibility. BuildService passes the current owner's unlocked width and whether the physical current shop has `Pad_*` models, rather than mutating shared `PackCards.HalfWidth` or assuming `workspace.PadsOn=true` for every store. BuildClient passes the same values to its placement preview and exclusion overlays. This avoids stale blocked-pad rectangles in a fully upgraded separate location.
- [V] Freshly evaluated `PackCards` source in **Edit mode** (not the old editor VM's `require` cache) reported stage1 physical bounds `[-32,32]` with last snap center `[-30,30]`, stage2 `[-43,43]` with last snap center `[-42,42]`, stage3 `[-54,54]` with matching snap center. With pad argument `false`, 5 ground-floor keep-out zones were returned; with `true`, 6 were returned. Both sides are now separately controllable.
- [V] All **118 currently active scripts/modules parsed with zero syntax errors** after the Build and FrameFocus source edits. This is **NOT** evidence that all runtime behavior or device layouts pass.
- [V] A recoverable snapshot of the three build sources was created in `ServerStorage.BeforeBuildBoundsFix_20261104`. Earlier handoff backups remain in place. None of the user's authored CheckoutV3 Notice/Exit or admin-message artwork was touched this pass.

### Required next checks (remain OPEN)

- [ ] **P0**: End-to-end real first unlock of Location2 and Location3 with a fresh independent test profile, correct upgrade prerequisites, charged money exactly once and no extra products. Do not tamper with or wipe the owner's existing saved profile to simulate this.
- [ ] **P0**: Save while active at Location2 or Location3 and rejoin there; confirm correct spawn, furniture, cash, held items, staff and UI, then return home. Test stock on shelves, multiple place/move/undo actions and paint changes after switching.
- [ ] **P0**: Verify build grid visually on stage1/2/3, both floors, expansions and different screen aspect ratios. Confirm physical walls and patio block real placement where applicable; no collision or NPC aisle bypass; perform actual PC/controller/touch placement tests.
- [ ] Verify location switching while genuinely carrying pack/card Tool, while shopping NPCs queue, while in checkout, while building, while flyers held, and during concurrent RemoteFunction calls. Confirm no lost stock, duplicate items, money, or stuck NPC/worker loops.
- [ ] Validate full global vote against Home + Stats with server events, rapid menu switching, and auth admin messages in the edited verified-tick template; state-simulation alone is not proof.
- [ ] Fix original asset warnings `203785492` mismatch and `81504106` missing once source is identified; don't invent replacements. Test all mobile/tablet/console gamepad interactions. Keep publish status blocked.
- [ ] Original master checklist sections 1-25 remain authoritative, including physical-only checkout joy, tutorial spotlight, customer bubbles, flyer tool/trashcan, phone UI, admin luck, weather, Roblox sounds, progression, monetization and final cross-platform audit. Do **not** mark these as complete because separate location tests passed.

**Result:** Location travel and basic location-specific persistence are now backed by actual narrow Studio runtime evidence. The full Locations group is still not certified because first purchase, rejoin-to-secondary, high-traffic, multiplayer and devices remain untested. Building grid changes remain edit-mode/static verified, not visually certified.

---

# 27. November 3–4, 2026: LUCK PIPELINE, ADMIN PACK SCROLLING, LEVEL-UP PREVIEW, ASSET QA (V8)

## Scope and verification standard

This work was performed on the existing **My Soccer Card Empire** Studio edit instance `instance:ohs-ta4`. All code/GUI changes were saved in Edit mode. Multiple **solo Studio playtests** were run for focused verification and **stopped** at the end. There is **no claim of published changes, 60-player compatibility, full regression completion, or device-interaction certification**. The user's original master checklist, including unresolved physical checkout and tutorial work, remains intact in the earlier sections of this file.

### A. [V] Admin Luck actually influences conveyor packs, mutations, and pack-opening odds

**Previously:** `PackCards.Roll` multiplied rare-card odds by current Admin Luck, and `WorldVFX.Config.RollMutation` divided a single uniform random roll by the luck multiplier. This old mutation method caused extreme Luck (x16–x256) to land almost always on **GOLD**, because GOLD was evaluated first; the genuinely rare Diamond/Blood/Aurora/Rainbow mutations became disproportionately difficult to roll. It was possible for a player to acquire a pack during Luck, store it, open it afterward and lose the entire time-of-acquisition luck boost.

**Now implemented:**

- [V] `ServerScriptService.ConveyorService` stamps each spawned conveyor pack with authoritative `SpawnLuck`, resolves the higher of spawn-time and pickup-time Luck, and forwards that to `ShopCore.GivePack` when the player actually takes the pack. It also uses the current Luck to favor the highest **already unlocked** pack types on the belt without granting locked tiers; existing affordability and free-pack checks remain.
- [V] `ServerScriptService.Modules.ShopCore.GivePack` stamps Tool attribute `AcquiredLuck` (clamped to x1–x256). Ordinary received packs, admin gifts and phone-delivered packs use current Luck unless an explicit saved/earned imprint exists.
- [V] `ServerScriptService.PackOpenService` now rolls card tiers using **max(pack.AcquiredLuck, currently active Admin Luck)**. Thus: a previously owned hotbar pack opened while Luck is active benefits; a pack earned while Luck is active retains the boost if opened afterward; overlapping events do **not multiply** into unbounded luck. `LuckyPacks` retains its separate existing mechanic.
- [V] The persistent pack inventory/shelves pipeline carries acquisition Luck through `ShopCore.freezeTools`, `giveFrozen`, `packStock`, `freeze`, `thaw`, shelf stocking, give-back, and location saves. Older saves without the new `l` field safely default to x1, but still use active event Luck if opened during the event.
- [V] `ReplicatedStorage.WorldVFX.Config.RollMutation` was corrected to boost BOTH overall mutation chance and rarer mutation selection, keeping visible Golden Hour / Diamond Skies / other weather priorities. It uses stronger-of-server/global luck with the same x256 cap and allows an explicit luck override for statistical testing. It no longer turns x256 into almost-guaranteed GOLD.
- [V] `ServerScriptService.AdminService` now maintains **independent** `AdminServerLuck` and `AdminGlobalLuck` attributes with individual end times and monotonic updates. Ending server luck does not cancel an active global boost; restoring a persisted global event does not overwrite an unrelated server-only event. `AdminGetState` reports both separately when active. Older aggregate `AdminLuck`/`AdminLuckEndsAt` attributes are retained for compatibility; server probability uses the individually checked scope end times, not potentially stale aggregate values.

**Measured tests:**

- [V] Edit-mode controlled random simulation of **5,000 mutation rolls each**: x1 gave GOLD 495, DIAMOND 117, BLOOD 55, AURORA 58, RAINBOW 24, no mutation 4,251; x256 gave GOLD 961, DIAMOND 570, BLOOD 405, AURORA 521, RAINBOW 428, none 2,115. This verifies the rarity distribution changes as intended in the no-special-weather test state; the numbers are sample results, not guaranteed live percentages.
- [V] In a live **Studio test server**, global Luck x256 was already active from the owner's prior Studio admin event. The server returned `ShopCore.AdminBoost("Luck") == 256`, and actual spawned conveyor packs had `SpawnLuck=256`, including a Champion Pack. A disposable server-created Bronze pack had `AcquiredLuck=256`; it was removed immediately afterward, and that check did not alter cash or the Opened count.
- [V] Server-only x8 Luck was started and then ended via the existing owner-validated dispatch. The x256 Global Luck remained intact and effective afterward. Global luck was **not ended or reset**; its existing Studio expiration was preserved.
- [ ] Still needs a controlled physical pack-opening test **after** a Luck event expires, a real rejoin with an imprinted pack, and an acquisition/stocking/location-return check while boosted. Code path and simulated probabilities are verified; exhaustive persistence behavior is not yet certified.
- [ ] Economy balance/rarity rates must be tested with real player sessions before release. x256 is deliberately extremely powerful. No claim that the current odds are optimally balanced.

### B. [V] Both Admin > Packs ScrollingFrames use ScrollSizing

- [V] `StarterPlayer.StarterPlayerScripts.Presentation.AdminPanel` still generates all six rows for each pack section from the owner's existing `Template` in `StarterGui.HUD.Frames.Admin.Inside.Main.Packs`. It now calls `ScrollSizing.bind(scroller)` for all descendant ScrollingFrames **after** cloning their pack rows. No artwork, item cards, colors, or owner-designed positions were replaced.
- [V] Confirmed the two exact scrolling lists: `GlobalRestock` and `GlobalPackSpawning`. Before this patch both had `CanvasSize={0,0},{0,0}` and clipped the list beyond about four packs.
- [V] Playtest desktop: **six visible generated rows in each frame**, with vertical maximum scroll distances of ~322 and ~355 pixels, respectively. Scrolling to the maximum shows the final **Champion** row fully inside each viewport.
- [V] Device-simulator metric checks (not physical-device interaction tests): iPhone 13 landscape, iPad 10th generation and Xbox 1080p all yielded positive scrolling distance and a fully visible final Champion row in **both** lists. The simulator was reset afterward; no client device preset was left active.
- [ ] Still review finger scrolling, scroll-wheel input, controller focus navigation, and text readability visually. These viewport/layout checks are not a full mobile/console UX certification.

### C. [V] Pure level-up VFX command available to `yo_aduns`

- [V] In `ServerScriptService.AdminChatCommands`, owner-only TextChatCommand alias **`!levelupfx`** is now registered. Optional explicit level argument: **`!levelupfx 20`**. The handler calls `PackRemotes.Progress:FireClient(player, "LevelUpPreview", level, unlocked, 0)` and deliberately does NOT call `Progress.AddXP`, `PlayerData.AddCash`, DataStore write, or modify unlocked items.
- [V] `StarterPlayer.StarterPlayerScripts.LevelUpEffects` accepts both genuine `LevelUp` and preview-only `LevelUpPreview`, plays the **existing** golden panel, sound, gold highlight and particles, and displays **PREVIEW ONLY** rather than a fake cash payout. A generation ID prevents delayed cleanup from an earlier preview from killing a newer replay.
- [V] Server QA command invocation left Level, XP, Cash unchanged in the immediate before/after check. Client QA immediately observed `GoldenLevelUp.Enabled=true`, `LEVEL 20!`, an active Sound and `PREVIEW ONLY`. `TextChatService.CardShopCommand_levelupfx` exists with alias `!levelupfx` in the Studio playtest.
- [ ] Test an actual normal XP-earned level-up with the simultaneous day report, and review level panel scaling at phone/console resolutions. Preview works, but is not proof all progression timings are polished.

### D. [V] Startup warnings and two concrete flag-image issues

- [V] Changed unbounded `WaitForChild("HUD")` and `WaitForChild("CheckoutV3")` in `FrameFocus`, and `WaitForChild("HUD")` in `LocationsClient`, to bounded waits with explicit fallback diagnostics. This addresses the temporary generic **Infinite yield possible** Output warnings that had appeared when StarterGui replicated late; the checkout continues to use the actual authored `StarterGui.CheckoutV3` fallback.
- [V] Identified two earlier **invalid flag images** in `ReplicatedStorage.CardShop.Configs.CardCollectionConfig`. Creator Store decal IDs had been used directly as GUI images. Replaced them with their actual underlying Image texture IDs, independently verified by `ContentProvider` successful preload: **Hungary = 11868247069**, **Switzerland = 12221326197**. The complete module passed Luau compilation after correcting comma placement.
- [V] Traced historical **81504106** asset warning to a dynamically generated passer-by's `Workspace.Walkers.Walker.Hat1.Handle.TextureID`. Its one `HumanoidDescription.HairAccessory` asset was `62234425`, which requests a now-missing texture. `NpcAppearancePool` now removes **only this known-broken hair accessory ID** from generated NPC descriptions, preserving all other accessories and the real player's avatar. A restarted Studio test had **10 walkers and zero instantiated MeshParts carrying 81504106**; no claim that every possible Roblox avatar will always load without errors.
- [ ] The separate **203785492** asset type warning still occurs in Studio. It was not found in game Lua source or ordinary live game descendants during the asset search; the source is unresolved. DO NOT claim this warning is fixed or automatically attribute it to a plugin without proof.
- [ ] All other prior exceptions, device glitches and UI design/polish tasks remain open until tested individually.

### E. Runtime and rollback status

- [V] After these patches, Edit-mode `loadstring` checked **118 active scripts/modules with zero syntax errors**. This was re-run after the flag-texture edit; an intermediate missing comma was **detected immediately and corrected before the final result**.
- [V] Focused solo playtests showed `DataLoaded=true`, owner `yo_aduns` inside `Plot1`, admin event dispatch ready, proper Admin packs canvas growth and actual boosted conveyor pack stamping. New runtime mutation rolls at x256 included GOLD, DIAMOND, BLOOD, AURORA and RAINBOW, not solely GOLD. No new game-script syntax or server exception was observed during these focused checks. Studio still emitted `203785492` asset type warnings.
- [V] Finished with **solo playtest stopped**, edit peer available, and device simulator **off**. The place was **not published**.
- [V] Recovery clones for changed core scripts and the originally authored Admin UI controller exist in `ServerStorage.BeforeLuckScrollPreview_20261104`. Extra `NpcAppearancePool` and `CardCollectionConfig` backups were added to this folder before the asset fixes. Existing preceding snapshots are still present.

## Next checklist priorities; DO NOT lose these

1. **Locations (still open):** first-time purchase with real cash/prerequisites; persistence of `AcquiredLuck` and shelf stock across Location1→2→3 and rejoin; queuing/NPC/staffer/conveyor lifecycle; multiplayer capacity mismatch (60 allowed, ONE primary Plot1). Never treat Location2/3 as multiplayer starter plots.
2. **Building (still open):** visually verify grid covers all three unlocked widths, actual furniture placement/rotation/collision, second-floor gating, controller/touch, refund/Undo, item descriptions; respect owner edits and keep world blockouts simple.
3. **Physical checkout (still open):** camera/parallax, accurate center-of-tray card placements, tangible customer payment/basket, adaptive input on all platforms, computer listing, receipt/juice, customer bubbles, cash fly matching Stats, UI Notice/Exit using author's Edit-mode properties, tutorial focus. No unnecessary overlays or excessive counter model details.
4. **Tutorial / NPCs / flyers (still open):** adaptive spotlight and pointer, clipping, NPC pathfinding/customer decision/flyer acceptance, real flyer Tools and return/trashcan, visible speech bubbles and wait/browse/leave animations.
5. **Admin / world / UI (still open):** manual server/global luck UI review, full notifications gradients/double text and verified tick artwork, weather/icons/VFX uploads, correct sound IDs, HUD/Home/phone animation regression, monetization, online orders, stats/level bar, cross-device accessibility and all tool Output warnings.
6. **Release audit (still open):** DataStore race/consistency, admin permissions/exploits, multi-client ownership and economy, performance/latency/memory, supported party size, console input, mobile game performance, repeated checkout, and publishing readiness.

**Reminder: No task is finished just because its source compiled.** Only the individually verified facts marked [V] above passed the stated checks; other acceptance criteria remain active in the original 192-item master checklist.


---

# ADDENDUM: CONSOLIDATED ACTION CHECKLIST

# MY SOCCER CARD EMPIRE — MASTER ACTION CHECKLIST FOR CLAUDE
## Complete actionable tracker, implementation ledger, acceptance tests, and original requirements

**Snapshot date:** November 4, 2026  
**Main Roblox place:** My Soccer Card Empire — `118739277643069`  
**Related handoff:** `CLAUDE_START_HERE_Soccer_Card_Empire_Nov_04_2026.md`  
**Basis:** Latest saved V8 master handoff and development log; this checklist is **not** a fresh inspection of Roblox Studio.  
**Publish status:** No publish confirmed; changes are reported in Studio Edit state.  

> **CLAUDE: READ FIRST.** The owner wants the COMPLETE checklist, not another generic five-item outline. Keep this file updated as a durable action tracker. `- [x]` under **Recorded implementation** means a change or narrow test was documented, **not** that the entire gameplay feature is production-ready. `- [ ]` under action/checklist sections means **not fully accepted**. Do not mark those complete without actual evidence. Work in coherent reviewable groups, preserve backups and the owner's GUI/world edits, and report exactly what changed and how it was tested.

## Current-state overrides: read before interpreting older instructions

- The current owner-approved scope is **ONE claimable primary `Plot1` blockout**. Original `Plot2`–`Plot6` are archived, not deleted. They should be restored only after the owner approves Plot1 and a multiplayer plan. **Location2/Location3 are actual additional shop destinations for progression, NOT claimable multiplayer spawn plots.** MaxPlayers=60 while one primary claimable plot exists is a **release blocker**.
- Checkout must be **physical-only V3** with actual computer, tray, bag, held NPC payment, short instruction and Exit. Old scan list, bargaining panel, cash count UI and keypad are rejected. Do not restore archived legacy clients/UI.
- The original user-designed counter, monitor, payment reader, tray, CheckoutV3 Notice/Exit, admin VerifiedIcon, Home default position, level bar Y size, tutorial/quest banner design, loading screen and Dock placement are **protected authored assets**. Change only explicitly requested aspects.
- Final event/weather icon set: **Sunny, Golden Hour, Diamond Skies, Rainbow, Blood Moon, Aurora Borealis**. Deliver 256×256 transparent PNGs with cohesive glossy finish and **pure black outline, NO white sticker rim**. Generic Cloudy/Rainy/Snowy/Storm/Windy was superseded.
- Current Luck behavior must affect **conveyor spawn/pickup packs, pack type odds subject to unlocks, pack-opening card odds, and rarer mutations**. A pack imprinted under Luck should retain Luck across storage and expiration; an old pack opened during Luck should benefit too. Never incorrectly stack to infinite boosts.
- Previously requested phone Games/Flappy Bird app was removed from scope; do not rebuild without a fresh request.
- Older six-plot checklist items remain a **deferred future rollout/QA target**, not instructions to overwrite the simplified current game. Older "DO NOT PLAYTEST" warnings were time-specific; more recent V7/V8 logs contain focused tests. Confirm current owner expectations before extensive tests or data changes.
- Avoid double-checkout economies: `ShopCore` is shared authoritative business logic even though obsolete legacy UI/controllers are archived. Do not remove valid shared services while removing ghost display layers.

## Evidence and completion rules

**[CODE]** Source/object change was saved or inspected. **[TEST]** A specific Studio runtime check was performed. **[OPEN]** Not shown to pass end-to-end. **[DEFER]** Deliberately postponed or superseded. **[R]** Older assistant/Claude report, regression-test before relying on it.

To close ANY feature, record: exact Studio instance and object/script paths; changed behavior; test profile/mode; reproducible test steps; client/server output; result of negative/edge test; and owner approval for changed visuals. Compiled Luau alone is **NOT** a pass. A direct remote invocation alone is **NOT** proof of physical mouse/gamepad interaction. Simulator screen metrics alone are **NOT** proof of actual touch/controller interaction.

## A. 20 IMMEDIATE ACTIONS (EXECUTION ORDER)

- [ ] **NOW-01 — Confirm active Studio.** Re-discover process, match place ID `118739277643069`; do not trust old ephemeral `instance:ohs-ta4` if changed.
- [ ] **NOW-02 — Snapshot before edits.** Compare current objects/source with `ServerStorage` checkout, UI, location, Luck and build backups; protect recent owner-authored changes.
- [ ] **NOW-03 — Check startup.** Run approved syntax/runtime review; determine if `203785492` type mismatch still emits; capture exact origin before changing anything. Recheck repaired `CheckoutWorld` and other boot dependencies.
- [ ] **NOW-04 — Checkout frame.** With actual Plot1 counter, verify computer, tray, bag, customer and payment remain visible at mouse extremes and diverse viewport sizes; tune small vertical / stronger lateral parallax without moving owner's physical models.
- [ ] **NOW-05 — Real scan click.** Use physical mouse and touch hitbox, not just `InvokeServer`: ready card highlights, click begins server-authorized scan once and cannot double-trigger.
- [ ] **NOW-06 — Real bagging.** Card animates in arc into bag; only disappears after entering; bag squashes/rebounds; physical computer line item/count/total updates; beep and +cash popup align with Stats style.
- [ ] **NOW-07 — Customer unload/queue.** NPC carries basket, places multiple real items one at a time (allow scanning while unloading), clears held duplicates, queue behaves naturally.
- [ ] **NOW-08 — Physical cash.** NPC extends right hand toward player holding cash, input hits it, cash moves to register, no keypad, payout happens only once after server success.
- [ ] **NOW-09 — Physical card.** Held card visible/clickable; swipe physically across POS rear slot in reader-local X, proper sound and confirmation, server-authorized completion once.
- [ ] **NOW-10 — Consecutive sales and exits.** 3+ sales cash/card/mixed baskets, NPC leaves holding bag, next bag/queue resets; leave mid-stage, die, re-enter and check no lost stock, duplicated income, camera/HUD softlock.
- [ ] **NOW-11 — Tutorial.** Make first-sale tutorial target physical V3 items; fix viewport-wide darkening and responsive spotlight/pointer, message clipping, banner position-only, Home hide/restore.
- [ ] **NOW-12 — NPC/flyer regression.** Verify greeter/seller paths, door bell, physical flyer Tool, return/trash logic, and accepting NPC really visits shop.
- [ ] **NOW-13 — Build regression.** Real placement/collision/snap in stage1/2/3 plus expanded area, grid border, second floor and input devices; confirm black description fix visually.
- [ ] **NOW-14 — Real location purchase.** Test first-ever Location2 and Location3 unlock on a SAFE throwaway profile; validate prerequisites, one-time deduction, spawn/load, no fake pad.
- [ ] **NOW-15 — Location persistence.** Save and rejoin while at Location2 or 3 with cards, imprinted packs, shelves, upgraded floors, staff, furniture; return to original shop with no duplicates.
- [ ] **NOW-16 — Luck physical test.** Spawn/pickup under x16/x256, end event, open exact pack afterward, stock/remove, change locations, save/rejoin; verify tier and mutation distribution without relying on simulations alone.
- [ ] **NOW-17 — Admin/UI review.** Real finger/controller scroll in both admin pack lists; luck scope start/end; verified global messages; phone, Home, modal, vote, checkout overlays under rapid toggles.
- [ ] **NOW-18 — Economy/monetization.** New player cash-to-pack-to-sale pacing; genuine Dev Products/receipts; low-cash prompts; no duplicates from location/checkout/offline; correct five-card pack contents.
- [ ] **NOW-19 — Multiplayer plan.** Fix the one-Plot1 vs MaxPlayers=60 issue and per-owner Location2/3 conflict BEFORE testing as a public multiplayer game. No cross-owner checkout/stock/money access.
- [ ] **NOW-20 — Release gate.** Full PC/mobile/tablet/console + multiple real clients + save/rejoin + performance/output audit. Publish only after approval and documented passes.

## B. RECORDED IMPLEMENTATION / TEST LEDGER (NOT FULL ACCEPTANCE)

The checkbox means **this implementation or focused verification was documented**, not that the larger feature passes all end-to-end acceptance criteria. Review current Studio state for later owner edits and regressions.

### Checkout / one-plot blockout
- [x] **REC-001 [CODE]** Migrated physical V3 checkout into main game; active CheckoutV3Client, CheckoutWorld, CheckoutEngine and CashierZoneController; old checkout GUI/controllers archived.
- [x] **REC-002 [CODE]** Rejected UI removed from live CheckoutV3; retained owner-authored Notice + Exit and its original template appearance.
- [x] **REC-003 [CODE]** Plot1 owner-designed gray screen, physical reader, tray and bag retained; actual monitor face `Screen`, `PackingBag.Base` PrimaryPart; faint green cashier volume/beams.
- [x] **REC-004 [CODE + limited TEST]** Geometry-sensitive V3 camera, restrained horizontal/vertical mouse parallax and normal-camera restoration, including exit beside register.
- [x] **REC-005 [CODE]** Physical ready-item selection and payment-object selection paths for mouse/touch, validated server action; centered tray positions and `index`/`i` bug fixed.
- [x] **REC-006 [CODE]** Basket removal after unload, NPC held payment with R15 reach/R6 fallback; physical POS local-X card swipe; duplicate `TakeTender` rejection.
- [x] **REC-007 [CODE]** World cash popup copies author's Stats.Cash.Number + Double styling; original CheckoutV3 Notice switched to sentence case.
- [x] **REC-008 [limited TEST]** Remote Scan and TakeTender succeeded in a solo test; basic enter/exit camera/HUD state passed; **not** real full physical sale certification.
- [x] **REC-009 [CODE]** Archived initial primary Plot2–Plot6 for owner's Plot1-only blockout; preserved backups and separate physical locations.

### UI, inventory, startup
- [x] **REC-010 [CODE]** FrameFocus sends Stats/Dock left, Buttons right, DayBar up, Boosts/Notif down for modal menus, restoring original authored positions; reduced motion and tween cancellation.
- [x] **REC-011 [CODE]** Corrected offscreen HUD `Interactable` logic; Build follows slide choreography with no extra blur.
- [x] **REC-012 [CODE]** Phone recognizes shared modal `FrameFocusOpen` and physical CheckoutV3 instead of deleted old Checkout; original phone appearance preserved.
- [x] **REC-013 [CODE]** Home responds to admin vote, modal, checkout and tutorial flags while preserving its original position; vote takes priority for Stats.
- [x] **REC-014 [CODE]** Global admin-message renderer preserves author's `VerifiedIcon` asset `72045598550718`, text colors, gradient, sizing and double overlays.
- [x] **REC-015 [CODE]** Checkout UiLock prevents unrelated HUD from reappearing; TutorialKit permitted when first-sale lesson needs spotlight.
- [x] **REC-016 [CODE]** Disabled intrusive legacy HotbarService; PackCarryService reconciles equipped Tool and orphan carry visuals/IK/motors.
- [x] **REC-017 [CODE]** Repaired truncated CheckoutWorld source; created persistent Customers and AdminChatDispatch dependencies and guarded early calls.
- [x] **REC-018 [CODE + syntax TEST]** Latest saved scan parsed 118 active Luau scripts/modules with zero syntax errors; a different claim from full runtime QA.

### Physical locations / building
- [x] **REC-019 [CODE]** Created genuine editable Location2/Location3 shop models, kept one initial claimable Plot1; locations relocated clear of mapped obstructions.
- [x] **REC-020 [CODE]** Visible editable Locations Dock button and three authored Locations rows; actual client open/switch/close navigation.
- [x] **REC-021 [CODE]** PlotManager/MetaService/Boot implement physical travel, stream-before-claim sequencing, per-location shop state and rejoin load; guarded concurrent switches.
- [x] **REC-022 [CODE]** Franchise purchase guarded by existing model/prerequisites, no fake pad for absent location, shared/global and per-location fields separated.
- [x] **REC-023 [CODE]** `OfflineSettled` prevents repeated settlement of same offline earnings by rapid location switching; not an independent multi-location offline income system.
- [x] **REC-024 [limited TEST]** Location1→2→3→1 actual solo travel and independent recorded placed-model counts 60/1/13; invalid Location4 request rejected; Studio restart found 3 location records.
- [x] **REC-025 [CODE]** Build grid boundary draws across unlocked physical bounds; PackCards placement math accepts per-location stage width/pad-exclusion flags.
- [x] **REC-026 [CODE]** Build item Title/Description updates author's overlay `Name`, `Text`, `Double` fields instead of black-only base; controller selection participates.

### Luck / admin / assets, latest V8
- [x] **REC-027 [CODE]** Conveyor packets now carry `SpawnLuck`; pickup uses stronger of spawn/pickup boost; pack-type weighting respects unlocked tiers.
- [x] **REC-028 [CODE]** Pack Tool `AcquiredLuck` stamped and carried through freeze/thaw, pack storage, shelf and per-location save paths; old saves safely default.
- [x] **REC-029 [CODE]** PackOpenService uses stronger of saved acquisition Luck and current active Luck, bounded x256; does not multiply overlapping boosts.
- [x] **REC-030 [CODE + simulation TEST]** Mutation roll algorithm corrected to boost rare mutation types instead of collapsing x256 into mostly Gold; simulated 5k rolls each.
- [x] **REC-031 [CODE + limited TEST]** `AdminServerLuck` and `AdminGlobalLuck` have independent expirations; solo test ended local x8 without cancelling global x256.
- [x] **REC-032 [CODE + limited TEST]** Both Admin Packs ScrollingFrames (`GlobalRestock`, `GlobalPackSpawning`) bind ScrollSizing after six rows; Champion row accessible in tested viewport metrics.
- [x] **REC-033 [CODE + limited TEST]** Owner-only `!levelupfx [level]` displays preview animation/audio without changing XP, level, cash or save.
- [x] **REC-034 [CODE + limited TEST]** Hungary/Swiss flag images fixed to `11868247069` and `12221326197`; broken generated NPC hair accessory excluded from NpcAppearancePool.
- [x] **REC-035 [OPEN]** `203785492` asset-type warning still unresolved. This line is checked only to record that it was identified, **not fixed**.

---

## C. LATEST NEW/REFINED REQUIREMENTS (NOT SAFELY CLOSED BY EARLIER CHECKLIST)

### Production source protection and data
- [ ] **DELTA-001:** Reinspect the real current Studio object hierarchy before using any saved paths, especially manually edited GUI, counter, locations, and saved owner layouts.
- [ ] **DELTA-002:** Keep owner profile and real data untouched during destructive/first-unlock tests; use isolated profile and Studio-only datastore. Do not fabricate successful saves.
- [ ] **DELTA-003:** Recheck PlayerData's `data.Shops` serialization schema for `AcquiredLuck`, display stock, location appearance and floor unlock; migration for older save data.
- [ ] **DELTA-004:** Verify `CheckoutV3` GUI fallback clones ONLY author's StarterGui version and never revives ReplicatedStorage CheckoutV3Template_OLD_DO_NOT_USE or the original Checkout GUI.
- [ ] **DELTA-005:** Prove cash, XP, stock and quests update only once per completed V3 sale; ShopCore/CheckoutEngine shared authorization cannot double-charge or double-pay.
- [ ] **DELTA-006:** Confirm public capacity and server ownership before restoring multi-shop plots; avoid inter-owner Location2/Location3 teleport/stock conflicts.

### Recent Luck fixes: behavior acceptance
- [ ] **DELTA-007:** Physically pick up conveyor pack during admin x16 and x256, verify SpawnLuck vs AcquiredLuck at pickup and correct type within player's unlocked tier.
- [ ] **DELTA-008:** Open an OLD hotbar pack while event is active and confirm card tier boost, including purchased, gifted and phone-delivered packs.
- [ ] **DELTA-009:** Pick up pack during event, WAIT until event ends, open it and confirm its imprinted boost persists.
- [ ] **DELTA-010:** Pack acquired under luck → place on shelf → travel location → rejoin → retrieve → open, check imprint and no duplicate/vanished Tools.
- [ ] **DELTA-011:** Compare mutation frequency and rarity over large real player sessions with and without special weather, avoiding extreme Gold-first selection bias and economy inflation.
- [ ] **DELTA-012:** Admin local/global event overlaps: different durations, same duration, cancel one, restart, late join, persistence/rejoin, server isolation, zero expiration bugs.

### Recent UI / Admin fixes: behavior acceptance
- [ ] **DELTA-013:** Actual touch scroll and Xbox/controller focus through all six packs in each Admin Packs list, not only positive CanvasSize metrics.
- [ ] **DELTA-014:** Real `!levelupfx`, `!levelupfx 20` on own account; preview can replay fast, genuine XP level-up still works, no fake cash/rewards, mobile panel remains legible.
- [ ] **DELTA-015:** Admin filtered verified message shows correct owner's icon, sender, colon, filtered content, background and Double text alignment; 1–3 messages stack/fade correctly.
- [ ] **DELTA-016:** With Location menu open, all HUD groups animate offscreen and stay non-interactable; pressing Close/Shop/Settings and rapid modal toggles restores original positions.
- [ ] **DELTA-017:** During vote modal, Home and Stats animate correctly and restore after; opening phone or checkout concurrently produces no stuck GUI or sound/blur.
- [ ] **DELTA-018:** During physical checkout, any GUI that tries to re-enable itself is suppressed except authorized tutorial spotlight; restore exactly what was visible previously.

### Recent locations / build fixes: behavior acceptance
- [ ] **DELTA-019:** Test first-ever Location2 purchase on a disposable profile with real level, ground-floor and second-floor prerequisites, correct one-time cash subtraction.
- [ ] **DELTA-020:** First-ever Location3 purchase and retry/cancel/error case; ensure no $1.25B fake unlock and no charging for absent destination.
- [ ] **DELTA-021:** Save while ACTIVE at Location2 and Location3, restart and verify spawn, original location layouts, shelf stock, worker state, cash, upgrades, hands, colors and owned count.
- [ ] **DELTA-022:** Travel carrying Tool, during rapid server requests, with NPCs, checkout or Build active; rejection must be clear, no corrupted active shop, cross-plot ownership or lost items.
- [ ] **DELTA-023:** Validate boundary lines at room stages 1/2/3 and both floors in physical placement mode; correct walls, keepouts and expanded floor geometry, incl. mobile/controller.
- [ ] **DELTA-024:** Test `OfflineSettled`: first login grants appropriate income only once, moving locations does not repeat the previous session payout; plan separately if every owned location should earn offline cash.
- [ ] **DELTA-025:** Test streaming travel 500–700 studs away in all devices; prevent falling through floor or arriving before source models load.

### Current open bug / code QA
- [ ] **DELTA-026:** Identify actual source of `rbxassetid://203785492` type mismatch from runtime/Output evidence and correct without deleting unrelated assets.
- [ ] **DELTA-027:** Watch for old `81504106` or missing 1603696/117865073546605 content warnings with a fresh client; do not assume they are all fixed or all game-originated.
- [ ] **DELTA-028:** Confirm 118-script syntax check is still true after any new code, then separately run a clean server/client runtime audit.
- [ ] **DELTA-029:** Inspect native hotbar and physical pack Tool consistency during rapid tool switching, equipped pack deletion/opening, respawn and server transitions.
- [ ] **DELTA-030:** Check phone/admin/locations GUI ready timing, older `CheckoutFlowHUD` and `Quest remotes unavailable` errors do not recur in production; no infinite yields.
- [ ] **DELTA-031:** Confirm Menu Camera BlurEffect resets, and original `MainDoF` was not silently modified; on devices only show desired modal blur.
- [ ] **DELTA-032:** Check each physical location's `DoorService`, customer/staffer/conveyor initialization after claim, release and rejoin, not merely matching a PlotManager reference.
- [ ] **DELTA-033:** Validate any LevelBar scripted text updates current `Lv N` left / next `Lv N+1` right and fills X only, keeping user-adjusted Y layout intact.
- [ ] **DELTA-034:** Check all global luck/admin test commands remain owner-only and do not grant unintended inventory/cash/XP or leak to arbitrary players.
- [ ] **DELTA-035:** Verify all six event icon asset IDs are actually uploaded/accessible and correctly mapped to active weather UI; final 256 PNGs user-approved first.
- [ ] **DELTA-036:** Check saved owner-authored Home, VerifiedIcon and CheckoutV3 Notice/Exit after a fresh clone in StarterGui/PlayerGui; no hidden competing template.

---
## D. FULL HISTORICAL TASK INVENTORY: 201 ORIGINAL REQUIREMENT / QA ENTRIES

This section is carried forward from the preserved V8 ledger **without dropping any original checklist items**. The source's original status is shown next to each item, but the task's **acceptance checkbox remains open** until the current build actually satisfies it. Example: an original `[V]` means a previous edit-state object was once present, **not** that the new one-Plot1 / three-location game is fully tested. An original `[D]` means deferred/superseded and must be resolved against the latest owner's direction, **not blindly rebuilt**.

Each `HIST-...` ID is stable within this file for Claude to refer to in progress reports. The earlier source calls its outstanding plan a “192-item checklist”; counting the current preserved sections 4–12 **plus the QA matrix in section 15** yields **201 checklist lines**. We preserve all 201 rather than silently losing any.

# 4. MASTER CHECKLIST: NEW PHYSICAL CHECKOUT (HIGHEST PRIORITY)
## A. Migration and architecture
- [ ] **HIST-CHECKOUT-001** [old verified structure] Create editable production checkout layout in each of six shops, under one professionally organized `CheckoutStation` per shop.
- [ ] **HIST-CHECKOUT-002** [old verified structure] Keep only V3 checkout client/UI active; archive old UI and controller logic instead of mixing both.
- [ ] **HIST-CHECKOUT-003** [OPEN] Audit **every** live script, remote, shop call and GUI for leftover V1/V2 code, stale dependencies and duplicate events. Current unused old remotes remain. Verify no ghost UI appears in later interactions.
- [ ] **HIST-CHECKOUT-004** [OPEN] Maintain real ShopCore authoritative cash, item removal, XP, stock availability, tips, quests, data and per-plot queues. Do not pay twice for one scan/transaction.
- [ ] **HIST-CHECKOUT-005** [OPEN] Clean up prototype-only or redundant parts. The user's request to “leave one of each counter” means remove **duplicate whole register setups**, **not** remove the structural `Counter`/`CounterTop` pieces of the one original six-piece table. Earlier user was explicit: all three Counter + all three CounterTop pieces form **one unified serving counter**. Preserve table art and player-authored build.
- [ ] **HIST-CHECKOUT-006** [OPEN] Use existing real soccer pack/card templates and textures from the main game; no temporary “Practice Card A/B”, crude placeholders or off-theme computer model.
- [ ] **HIST-CHECKOUT-007** [OPEN] Keep GUI views editable in Studio, but the only active checkout GUI should be the minimal hint/exit UI.
## B. Counter/workspace and computer
- [ ] **HIST-CHECKOUT-008** [OPEN] Precisely locate the counter, tray, computer, register/POS, bag and queue in each plot's rotated coordinate system. Do not hardcode one plot's world orientation, use nearest unrelated countertop or break on shop expansion.
- [ ] **HIST-CHECKOUT-009** [OPEN] Preserve original unified six-piece countertop visually and functionally.
- [ ] **HIST-CHECKOUT-010** [OPEN] Add polished computer monitor, keyboard, reader, scanner and props **that fit this game's own cartoon materials/colors**. Computer is a practical display, not wasted decoration.
- [ ] **HIST-CHECKOUT-011** [OPEN] Computer shows itemized scan summary, count, individual prices, total, transaction stage and next-customer/ready text, legible from the intended camera. Correct orientation/backface and no occluded screen.
- [ ] **HIST-CHECKOUT-012** [OPEN] Scanned item total increment and recent purchase receipt should update on the **computer display**, not force a large UI panel.
- [ ] **HIST-CHECKOUT-013** [OPEN] Eliminate ghost/duplicate registers; provide one functional checkout area per plot unless the user later purchases additional cashiers.
## C. Customer queue, performance and animation
- [ ] **HIST-CHECKOUT-014** [OPEN] Customer arrives at attended position; additional NPCs queue **behind** at realistic distance; queue advances smoothly, no clipping/stacks, no instant teleport when they are seen.
- [ ] **HIST-CHECKOUT-015** [OPEN] Customer carries a small realistic shopping basket/cart with correctly welded handles in hand as they walk. It should not duplicate held stock in the other hand after unloading.
- [ ] **HIST-CHECKOUT-016** [OPEN] Customer animation: walk, stop, reach into basket, bring card/pack out **one item at a time**, place each on tray, wait, present payment, take bag, leave. R6/R15 support or correct game rig-specific fallback.
- [ ] **HIST-CHECKOUT-017** [OPEN] Player **can start scanning before the customer finishes unloading** if an item is already ready; or wait for all. This must work with concurrent place/scan state.
- [ ] **HIST-CHECKOUT-018** [OPEN] Keep tray stack low; allocate multiple tray positions, wait for a space if needed, prevent huge stacks, item overlap and clipping.
- [ ] **HIST-CHECKOUT-019** [OPEN] Customers should not freeze/stare or overlap the counter; varied idle micro-animation, head/hand motion and readable NPC chat bubbles/sounds like Card Game Thing.
- [ ] **HIST-CHECKOUT-020** [OPEN] Once product is put on tray, clear it from the customer's hand/basket. No double-visible copy.
## D. Click, scan, product flight and feedback
- [ ] **HIST-CHECKOUT-021** [OPEN] Each tray product is physically clickable with an orange outline/highlight while ready. Hitboxes must be easy to target from camera angle on mouse and touch.
- [ ] **HIST-CHECKOUT-022** [OPEN] ClickDetector world click must work **from the actual user's cursor**, not only via remote test. The client can send the same validated action but must not allow exploits.
- [ ] **HIST-CHECKOUT-023** [OPEN] Product visibly leaves tray on curved flight **into** open bag, turns/shrinks as it goes, **only disappears after crossing into the bag**. Never instant vanish. If item is pressed twice while moving, reject second request.
- [ ] **HIST-CHECKOUT-024** [OPEN] Bag visibly squishes/bounces each time something enters, and smoothly returns to normal. Keep parts aligned even if Model scaling or welds are involved.
- [ ] **HIST-CHECKOUT-025** [OPEN] Attractive +$price world-space popup above bag (HUD cash gradient, correctly light green/white base, dark-green text outline), subtle animated counting on computer, scan beep `rbxassetid://71623474626926`.
- [ ] **HIST-CHECKOUT-026** [OPEN] Scan state shows scanned product green and/or visually removed; if any minimal item indicator remains, processed items go below and turn green, but **no large scan list UI** in latest design.
- [ ] **HIST-CHECKOUT-027** [OPEN] Correct price aggregation, pack/card names, server inventory, mutations/rarity/value and restock state. Test large customer baskets, very quick clicking and slow unloading.
## E. Payment as physical action
- [ ] **HIST-CHECKOUT-028** [OPEN] After all items are visibly bagged, customer extends arm **toward the player** and holds out a clearly visible cash bundle or payment card; show subtle highlight/label, appropriate bubble and voice.
- [ ] **HIST-CHECKOUT-029** [OPEN] Player clicks the offered payment model in the customer's hand. **No cash denomination UI, no card-amount text input, no physical action duplicated by an on-screen keypad.**
- [ ] **HIST-CHECKOUT-030** [OPEN] If card: animate card on the physical POS, sliding **across the rear slot in its local X-axis**. Correct scale, position, texture, travel, beep, depth and end state. Do not use a sideways-world-axis assumption.
- [ ] **HIST-CHECKOUT-031** [OPEN] If cash: physically collect the offered bills, animate cash to the register/hand, optionally quick sound, then finish. No full-screen count-change minigame.
- [ ] **HIST-CHECKOUT-032** [OPEN] Reuse or create correct sound for distinct collect / beep / cash / success moments and avoid repeating the same mismatched audio in unrelated scenes.
- [ ] **HIST-CHECKOUT-033** [OPEN] Never award money until server confirms a valid completed transaction; protect against double click/replay/exiting mid-payment.
- [ ] **HIST-CHECKOUT-034** [OPEN] After sale, customer holds packed bag and exits along reachable path. A fresh bag is spawned for the next customer, any temporary models/billboards/IKs are cleaned, sale state resets, next customer advances.
- [ ] **HIST-CHECKOUT-035** [OPEN] Correct behavior if player leaves while customer unloading, while item flying, before payment, while payment available, after sale, disconnected, respawns or closes shop.
## F. Trigger, camera, HUD, input and exits
- [ ] **HIST-CHECKOUT-036** [old narrow test] Cashier-zone entry activates a camera and anchors player for checkout.
- [ ] **HIST-CHECKOUT-037** [old narrow test] Other HUD hidden while cashier; basic Exit restored HUD/cursor/mobility.
- [ ] **HIST-CHECKOUT-038** [OPEN] Use actual zone trigger geometry (including Roll a Slime Army-style beams if they fit) that is easy to walk into. Do not require ProximityPrompt or click a hidden anchor.
- [ ] **HIST-CHECKOUT-039** [OPEN] On enter, move/align the player in the correct safe cashier place without camera clipping through the NPC, avatar or counter; do not spawn in the wrong plot.
- [ ] **HIST-CHECKOUT-040** [OPEN] Camera POV centered for the monitor, tray, payment hand and checkout area. Current single-case projections showed some objects offscreen at some mouse positions: **visual framing is not certified**.
- [ ] **HIST-CHECKOUT-041** [OPEN] Lateral parallax strong enough to see left computer and right tray with quick, light follow; a **small**, slower-amplitude vertical look/shift, camera slightly up in Y. Don't add heavy laggy drag or wild vertical movements. Use reference loading-screen parallax **motion quality**, not the rejected loading-screen redesign.
- [ ] **HIST-CHECKOUT-042** [OPEN] Mouse cursor remains free; no shift-lock/forced LockCenter after exit. Camera returns to normal, camera subject to own Humanoid. Do not leave hidden NPC/avatar in faded state.
- [ ] **HIST-CHECKOUT-043** [OPEN] No other HUD/phone/quest/purchases/weather notification visually overlays the serving interaction. Restore exactly each previously enabled UI when leaving. Handle GUI instances enabled during checkout.
- [ ] **HIST-CHECKOUT-044** [OPEN] Exit with on-screen button, Space/jump, mobile touch and console ButtonB; valid per-device inputs, no conflicts with text fields.
- [ ] **HIST-CHECKOUT-045** [old narrow test] Exiting once moved player to side of register, released root, restored camera/HUD.
- [ ] **HIST-CHECKOUT-046** [OPEN] Verify exit area does not land inside furniture, storefront/outside, rear of shop, other player or trigger, and can't instantly retrigger by remaining within zone. Test all plot orientations and expansion layouts.
- [ ] **HIST-CHECKOUT-047** [OPEN] Test the full flow for at least one card payment, one cash payment, multi-item basket and two consecutive customers without any big GUI.

# 5. MASTER CHECKLIST: TUTORIAL, SPOTLIGHT, POINTER, INTRODUCTION
- [ ] **HIST-TUTORIAL-001** [OPEN] **Complete tutorial start-to-finish**, including pack pickup, carry, unpack, shelf/stock, customer arrival, register, scanning, payment, earnings and shop expansion without softlocks.
- [ ] **HIST-TUTORIAL-002** [old reported only] A previous assistant replaced huge-stroke darkening with four dark panels forming a cutout based on a target's actual rendered GUI bounds. One Scan target was reported within ~2 pixels in a test, but screenshots still showed substantial failures later.
- [ ] **HIST-TUTORIAL-003** [OPEN] Spotlight darkening must cover **entire screen** regardless of Roblox topbar safe area, screen aspect ratio, offsets, inset or viewport, with an accurate configurable padding/overlap around the target. `IgnoreGuiInset` and correct `ScreenInsets` where appropriate.
- [ ] **HIST-TUTORIAL-004** [OPEN] Pointer tracks target without static coordinates, supports 3D-to-screen projection for world targets and GUI absolute bounding boxes for UI targets, regardless of layout changes, scale, resolution, resizing, scrolling or camera movement.
- [ ] **HIST-TUTORIAL-005** [OPEN] Use pointer asset ID **`14252552237`**, texture ID **`14252552196`**. Pointer image must be **somewhat bigger** because its actual artwork is small within the texture; no enormous cursor.
- [ ] **HIST-TUTORIAL-006** [OPEN] Spotlight cutout padding should be slightly generous, but must highlight the **correct actionable object**, not UI behind it; calculate positioning after layout updates.
- [ ] **HIST-TUTORIAL-007** [OPEN] Tutorial instructions must never clip off the **top edge**. Screenshot showed “Click the item on the counter or tap Scan” cut at the viewport top. Keep all text inside safe layout with measured text bounds and responsive positions.
- [ ] **HIST-TUTORIAL-008** [OPEN] Tutorial banner must **retain exact original size, colors, text design, hierarchy and contents**. The user only requested moving its **position upwards**. **Do not redesign or resize it**.
- [ ] **HIST-TUTORIAL-009** [OPEN] Tutorial spotlight and pointer must not cover critical checkout values (“Total $...” or change indicators). Latest checkout is physical-only, so tutorial should target physical items/computer rather than removed scan/payment panels.
- [ ] **HIST-TUTORIAL-010** [OPEN] Home button is **hidden/slides out only during active tutorial** and slides back when tutorial ends; **outside tutorial it stays visible whether the player is on or off the plot**. **Don't move its original authored default position.**
- [ ] **HIST-TUTORIAL-011** [OPEN] Other distracting UI must be appropriately hidden in tutorial, restored after; no flickering.
- [ ] **HIST-TUTORIAL-012** [OPEN] Tutorial camera tweens return to intended regular camera mode; never remain stuck at cashier or force strange angles.
- [ ] **HIST-TUTORIAL-013** [OPEN] Add sounds and quick celebratory feedback at important tutorial milestones, not an endless barrage of UI.
- [ ] **HIST-TUTORIAL-014** [OPEN] Verify fast presses, declining purchases, leaving/rejoining mid-tutorial, being broke, different plots, disabled/missing buttons, mobile and console.
- [ ] **HIST-TUTORIAL-015** [OPEN] Avoid default Roblox chat output for lengthy tutorial/admin feedback; use concise readable dedicated message systems.
- [ ] **HIST-TUTORIAL-016** [OPEN] Check user authored “quest banner”/progress UI positioning only; don't rebuild it.

# 6. MASTER CHECKLIST: NPCs, staff, queue, customers, flyers
## Staff/NPC behavior
- [ ] **HIST-NPC-FLYER-001** [OPEN] Fix **greeter worker standing idle**. Give real walking/animation/useful actions appropriate to job, with understandable bubbles and voice/sounds.
- [ ] **HIST-NPC-FLYER-002** [OPEN] Fix seller/cashier worker distance to desk; reference Card Game Thing autoseller behavior, make actual serving position align with counter and customer queue.
- [ ] **HIST-NPC-FLYER-003** [OPEN] Worker AI must pathfind around **player-placed shelves and furniture** and respond to obstacles/blocked paths. Add `Path.Blocked` recovery, replan/cooldown, reachability checks and graceful retry; don't remain stuck forever.
- [ ] **HIST-NPC-FLYER-004** [OPEN] Workers should not clip through parts, stand on top of shelves, stack on NPCs or become trapped by shop expansion/second-floor changes.
- [ ] **HIST-NPC-FLYER-005** [OPEN] Customers should be animated, turn to player, look at item, think, idle and speak with accessible short text bubbles similar to Card Game Thing; correct NPC voice/sound style.
- [ ] **HIST-NPC-FLYER-006** [OPEN] Prevent multiple dialogue bubbles stacking/overlapping (“Hmm...”, offer, refusal all at once); queue and expire messages correctly.
- [ ] **HIST-NPC-FLYER-007** [OPEN] Make customers visually **lively** without costly effects/animations that cause lag on low-end mobile.
- [ ] **HIST-NPC-FLYER-008** [OPEN] Correct enter/exit navigation: NPCs must reach desks, checkout, shelves, doors and leave world cleanly, with plot orientation correct.
- [ ] **HIST-NPC-FLYER-009** [OPEN] Play entrance bell when a customer actually crosses shop doorway, not just when proximity event fires repeatedly; copy appropriate Card Game Thing `IntentBell` setup/asset after validation.
- [ ] **HIST-NPC-FLYER-010** [OPEN] Customer with card/pack on countertop must **not** still visibly hold same item in hand.
- [ ] **HIST-NPC-FLYER-011** [OPEN] Basic worker/customer review and satisfaction feedback: not just static pose and no response.
## Flyers, distribution and trashcan
- [ ] **HIST-NPC-FLYER-012** [old reported only] Earlier assistant/Claude implemented a physical flyer Tool with count, billboard, prompts and animation; six plots reportedly had stands and discard mechanisms. This must be tested now.
- [ ] **HIST-NPC-FLYER-013** [OPEN] Taking five flyers from the stand **must visibly equip/create real Backpack Tool(s)** with correct remaining count, identifiable handle and flyer sheets; should show in inventory.
- [ ] **HIST-NPC-FLYER-014** [OPEN] When returning, the flyer stand ProximityPrompt changes logically to “Put back”/“Return flyers” and restores unused flyers. Trashcan discards held flyers and removes Tool/count.
- [ ] **HIST-NPC-FLYER-015** [OPEN] **Fix flyer NPCs accepting flyer then instantly despawning**. On yes, the NPC must actually travel to the player's shop, enter, wait/shop, affect traffic and not disappear en route. On no, bubble refusal and continue normal path.
- [ ] **HIST-NPC-FLYER-016** [OPEN] Flyer handoff animation shows a printed flyer physically travel from player's hand to NPC with timing, sound and success/failure feedback.
- [ ] **HIST-NPC-FLYER-017** [OPEN] Real stand/trashcan positions must raycast onto correct ground level at every plot orientation; user screenshot showed them floating above floor/grass.
- [ ] **HIST-NPC-FLYER-018** [OPEN] Trashcans must be visually decent **block-based** models. User specifically rejected ugly cylinder-shaped trashcans: avoid cylinders for bins and study reference images if redesigning them.
- [ ] **HIST-NPC-FLYER-019** [OPEN] Ensure stand, trashcan and promoter/navigation are outside walkable paths and not blocking entry, no accidental prompts at long distance, no double prompt loops.
- [ ] **HIST-NPC-FLYER-020** [OPEN] Test tool counts, trash/return interaction when empty, other player interaction, death/rejoin, multiple repeated handouts, accept/refuse, shops with closed doors, and customer arrival.
- [ ] **HIST-NPC-FLYER-021** [OPEN] Customer acceptance should influence relevant shop customer/marketing systems honestly, without duplicating NPCs or money.

# 7. MASTER CHECKLIST: BUILDING, FURNITURE, SNAP, STORAGE, EXPANSIONS
- [ ] **HIST-BUILD-LOC-001** [OPEN] **P0: Fix grid snapping broken by shop expansion.** Placement coordinates must derive from currently unlocked area and plot local-space transforms, not a hard-coded old floor or origin. Include raycast height/ground and bounds for all rotation variants.
- [ ] **HIST-BUILD-LOC-002** [OPEN] Build grid must cover the **entire** allowed area (including extensions), stop precisely at boundaries, and not end early.
- [ ] **HIST-BUILD-LOC-003** [OPEN] Do not allow placing on adjacent player plot, outside purchased room, below/above floor incorrectly or inside critical NPC paths if blocking rules apply.
- [ ] **HIST-BUILD-LOC-004** [OPEN] Grid snapping, rotations, collision, preview ghost, move/place/undo and saved transformations must work on mobile, controller and PC.
- [ ] **HIST-BUILD-LOC-005** [OPEN] Support furniture placement during/after new shop expansion without wrecking old items or second floor. Second floor ceiling stays until upgrade, then upstairs/stairs spawn/unlock appropriately. Building **must not erase second floor**.
- [ ] **HIST-BUILD-LOC-006** [OPEN] Proper room upgrade: ceiling, stairs, expanded zone, walls, doors, storage and customer routes update together; no floating invisible spaces.
- [ ] **HIST-BUILD-LOC-007** [OPEN] Restore original requested build/placement system with clean UI in edit state; **no blur** and no ugly mismatched overlay.
- [ ] **HIST-BUILD-LOC-008** [OPEN] Study `https://roclicks.gg/make/building` as note/reference for Claude, **not a requirement to copy blindly**.
- [ ] **HIST-BUILD-LOC-009** [OPEN] Add meaningful build categories where suitable: Store, Decor, Walls, Floor, Ceiling, Storage, Areas, Color (reference UI). Do not automatically replace existing style; adapt user interface components to Soccer Card Empire.
- [ ] **HIST-BUILD-LOC-010** [OPEN] Clear **item descriptions** and price/level badges. Current user complaint: build description text appears **full black and unreadable**. Fix contrast, font, alignment, hover/select info and scaling.
- [ ] **HIST-BUILD-LOC-011** [OPEN] Locked items display required level, price, unavailable treatment. Green when affordable, grey/red appropriately when not; item descriptions reflect actual function.
- [ ] **HIST-BUILD-LOC-012** [OPEN] Consider/storage utilities: shelves, racks, bins, air conditioning, extra registers, display cases, and themed decorations if feasible (the user's reference includes these). Implement gameplay backend, not dead buttons.
- [ ] **HIST-BUILD-LOC-013** [OPEN] Proper item purchase gating: all items unlock at correct XP/level milestones, no premature “Level 10” item purchase; server enforces money and level.
- [ ] **HIST-BUILD-LOC-014** [OPEN] Prevent workers from becoming stuck due to newly placed shelves/furniture, or adapt navigation dynamically.
- [ ] **HIST-BUILD-LOC-015** [OPEN] Build/shop expansion should not break physical checkout location, tray, camera, customer reach, grounds or the home spawn.
- [ ] **HIST-BUILD-LOC-016** [OPEN] Proximity prompts for build-related objects should work consistently across players/devices. Use default Roblox prompt unless specifically requested otherwise.
- [ ] **HIST-BUILD-LOC-017** [OPEN] Ensure all editable UI frames and widgets are authored in **Studio edit state** so the developer can revise layout, instead of runtime-only generated UI.
## Locations / multiple shops
- [ ] **HIST-BUILD-LOC-018** [OPEN] “Open New Location” cannot just be a red **$1.25B** pad that sends the player nowhere. The user explicitly reported “new locations aren't new locations” and “no extra shop”. Either make a genuine independent location and progression or suppress fake purchase until ready.
- [ ] **HIST-BUILD-LOC-019** [OPEN] Ensure Locations frame and dock button exist **in edit mode** with actual backend. Respect user-authored dock placement and UI style.
- [ ] **HIST-BUILD-LOC-020** [OPEN] Make separate location ownership, plot/teleport/spawn, progression and item persistence clear; no charging huge money for a placeholder.
- [ ] **HIST-BUILD-LOC-021** [OPEN] Verify unlock price, level gates, ownership, persistence, cash handling and multiplayer plot allocation before declaring it done.

# 8. MASTER CHECKLIST: WEATHER, MUTATIONS, VFX AND SIX ICONS
## Six FINAL soccer-shop weather/event icons
**Names:** `Sunny`, `Golden Hour`, `Diamond Skies`, `Rainbow`, `Blood Moon`, `Aurora Borealis`. These are the six in the user's comparison image. Earlier generic weather (`Cloudy`, `Rainy`, `Snowy`, `Storm`, `Windy`) belonged to an earlier direction and must **not replace the six final labels**.
- [ ] **HIST-WEATHER-001** [OPEN] Keep the user's approved SUNNY artwork/style (golden glossy smiling-looking sun/star form with precise black outline). They specifically said use the supplied sun as the Sunny icon.
- [ ] **HIST-WEATHER-002** [OPEN] Redo/finish the other five to match the **higher-quality glossy/vector-like second reference**: bold **pure black outline only, no white sticker rim**, tight clean shapes, deliberate highlight, cohesive saturated-but-controlled gradients, sharp iconic silhouettes, little or no AI-looking irregularity.
- [ ] **HIST-WEATHER-003** [OPEN] Final exports **256×256 PNG with transparent background**, high-quality antialiasing. Optionally create larger clean source for downsampling, and/or SVG if feasible, but main delivered game assets must be 256×256 PNG.
- [ ] **HIST-WEATHER-004** [OPEN] No unwanted text/background/shadows or giant dark blurry halos behind icons; no excessive white outlines. User compared first flat/simple illustration against second polished 3D-glossy-style vector and preferred the latter's finish.
- [ ] **HIST-WEATHER-005** [old reported only] There is a `ReplicatedStorage.CardShop.WeatherIcons` table in main Studio; old audit reports are inconsistent about whether images were uploaded/wired. **Verify asset IDs really exist, are owned/authorized, render in a fresh public client, and are used by the active weather scheduler.** Do not fake OpenCloud publishing status.
- [ ] **HIST-WEATHER-006** [OPEN] Upload confirmed final approved assets through available Roblox Open Cloud with proper credentials/permissions, confirm moderation/ID, and wire all icon references to weather HUD, banners/admin controls and effects. Do not call it published until verified.
## World weather, mutations and event effects
- [ ] **HIST-WEATHER-007** [OPEN] Weather scheduler, state and mutation multipliers all sync server→client, including purchases, UI, pack billboards and new players joining mid-weather.
- [ ] **HIST-WEATHER-008** [OPEN] Rain overlay should draw inspiration from **Roll a Slime Army** luck rain: sizes/spin/visual movement, depth and screen scaling; existing `EventRainClient` script present but full test pending.
- [ ] **HIST-WEATHER-009** [OPEN] On-screen effects for weather/luck feel clean and intentional, don't obscure gameplay/tutorial/checkout or crash on GUI load. Use spritesheets rather than expensive beams for large weather VFX, per earlier user VFX constraint. Beams are separately allowed/desired for deliberate trigger effects.
- [ ] **HIST-WEATHER-010** [OPEN] Make global weather notification/reveal “WEATHER EVENT” / kickoff text polished; user called “new weather” kicker design bad. Match overall font and green/blue/orange palette context, not default garish yellow.
- [ ] **HIST-WEATHER-011** [OPEN] Weather and admin luck events should use the attractive global announcement system inspired by **Slime RNG / Roll a Slime Army**, with gradients, tasteful sound, readable message hierarchy and duration. Do not simply send spam into Roblox chat.
- [ ] **HIST-WEATHER-012** [OPEN] Fix messages such as **“Admin Luck x16! Started By thug · 5m remaining”**: yellow text is ugly, the dot separator is rejected, capitalization hierarchy is wrong. Design a concise natural message with tasteful gradient/stroke and clear creator/time; match reference conventions.
- [ ] **HIST-WEATHER-013** [OPEN] Display level as **`Lv 9`, `Lv 10`** etc., not “LEVEL 9” all caps in unrelated global announcements.
- [ ] **HIST-WEATHER-014** [OPEN] Add/admin start/end announcements for luck/weather/global banners, server/all-server propagation only where intended, clear state if event ends or player rejoins.
- [ ] **HIST-WEATHER-015** [OPEN] Check weather pack price/mutation affordability. Old assistant concluded base pack prices match Card Game Thing, and mutation price markups are smaller; user still complained broke/too expensive. Audit real new-player experience rather than arbitrary sweeping economy edits.
- [ ] **HIST-WEATHER-016** [OPEN] Verify other weather/world/pack spritesheets and VFX are correct on mobile, low end and all plots.

# 9. MASTER CHECKLIST: AUDIO, FEEDBACK, AND VISUAL CONSISTENCY
- [ ] **HIST-AUDIO-001** [OPEN] Perform an **actual sound map audit** across game systems: no missing audio, deafening loops, asset mismatches, awkward unrelated sounds or duplicate playback. Reuse verified reference sounds when licensed/available.
- [ ] **HIST-AUDIO-002** [OPEN] Reference **Card Game Thing**, **Tackle Soccer Stars**, **Roll a Slime Army**, **LimonkowyTemplate** and available **Slime RNG Toolbox sounds**. Pick the appropriate SFX for each action, not random substitutions.
- [ ] **HIST-AUDIO-003** [OPEN] Cash sound when buying a soccer card/pack, money collection and pad purchase; scanner beep `71623474626926` when actual successful scan; item whoosh/bag rustle/paper landing; satisfying but restrained card receipt and sale completion.
- [ ] **HIST-AUDIO-004** [OPEN] Customer door bell on actual door crossing; NPC talk/bubble effect; pack rip/open, rare reveal, mutation, upgrade/unlock, cashier success/error, trash/return flyer, call/notification, build place/rotate/invalid, weather event, level up, offline claim and Robux prompt/success each need purposeful feedback.
- [ ] **HIST-AUDIO-005** [OPEN] **Robux purchase prompt effect:** Card Game Thing has a **rainbow-edge glow + blur + bell while purchase prompt is open**, not just confetti after purchase. If desired, port the real one, respect platform prompts, remove/simplify mismatched confetti. Previous assistant said it installed confetti instead.
- [ ] **HIST-AUDIO-006** [OPEN] Cash fly VFX must target **actual Stats cash HUD** and match real cash gradient/stroke. User screenshot showed too-dark green. Base text Color3 should be `255,255,255` when gradient carries color; stroke matches HUD cash display. Not all numbers should be green.
- [ ] **HIST-AUDIO-007** [OPEN] Apply the exact HUD green cash gradient and outline consistently to pads/earnings/profit/checkout prices as specifically requested. Red/grey for unaffordable buttons where appropriate. Do not globally recolor unrelated numerical text.
- [ ] **HIST-AUDIO-008** [OPEN] Animation restraint: juicy feedback, but don't drown navigation in screen flashes, rays, blur, oversized UI strokes or long delays.
- [ ] **HIST-AUDIO-009** [OPEN] Check TextScaled, legible outlines, correct z-order and device-specific sizing for EVERY notification and SFX-linked popup.
- [ ] **HIST-AUDIO-010** [OPEN] Fix outstanding visual quality complaints beyond checkout through deliberate screenshot comparisons with the four reference places.

# 10. MASTER CHECKLIST: ECONOMY, TYCOON PROGRESSION, MONETIZATION
- [ ] **HIST-ECON-001** [OPEN] Make the first 10–20 minutes affordable and satisfying. User could barely afford packs. Check starting cash, pack price distribution, mutation multiplier and first-sale feedback. Don't randomly lower reference prices without measuring pacing.
- [ ] **HIST-ECON-002** [OPEN] **When unaffordable pad/pack tapped, show a clear “Not enough cash” notification** and optionally offer a relevant Robux cash package whose value covers the actual shortfall. Must use genuine Developer Product IDs and proper purchase confirmation, never prompt irrelevant products or repeatedly nag.
- [ ] **HIST-ECON-003** [OPEN] Buy pads: rounded **cylinder buttons rotated 90°**, sizes/colors accurately matched to Card Game Thing, green when affordable, billboards exact alignment with correct style. Keep existing physical pad system unless deliberately changed.
- [ ] **HIST-ECON-004** [OPEN] Retain correct labels, price formatting, currency icons, rarity/level availability; no floating UI without interaction clarity.
- [ ] **HIST-ECON-005** [OPEN] Restore the meaningful pack opening/holding pipeline (five cards, held in front of player, shelf stock) and verify **five-card pack vs earlier `CARDS_PER_TRAY = 4` mismatch** from previous audit; ensure item counts do not disappear.
- [ ] **HIST-ECON-006** [OPEN] Check shelf stock, sale payouts, profit calculations and NPC cart counts. Avoid item duplication/race conditions when two buyers target same shelf.
- [ ] **HIST-ECON-007** [OPEN] Improve customers' organic arrivals/traffic from flyers, ratings, promoter boosts, stations, weather and upgrades; not only artificial constant spawn.
- [ ] **HIST-ECON-008** [OPEN] Consider a **low-priced starter pack** with transparent value, and a clearly communicated **temporary gamepass trial** (idea from Discord screenshot, not implemented requirement yet). Do not secretly take a permanent paid entitlement away or trick users about what was purchased; any trial must disclose time limit and expiration.
- [ ] **HIST-ECON-009** [OPEN] Audit monetization prompts, Robux cash products, gamepasses (Bigger Hands, speed, convenience, promoter/auto sell as applicable), purchase receipts, ownership, auto seller, gifts, rewards and badges. No unconfigured fake buttons.
- [ ] **HIST-ECON-010** [OPEN] **Gifting**: verify actual user ID lookup and product delivery works and cannot redirect rewards to wrong players; was a historic user concern.
- [ ] **HIST-ECON-011** [OPEN] **Offline earnings**: ensure server-calculated balance, save/rejoin claim, no duplicate payouts or exploits. Old assistant reported it exists but not full save/rejoin tested.
- [ ] **HIST-ECON-012** [OPEN] **Rewards/Index/Invite/Admin**: button interaction, unique styles, navigation, correct icons and working functionality; no nonfunctional decorative panels.
- [ ] **HIST-ECON-013** [OPEN] Daily/XP progression: level should unlock gameplay and be visibly rewarding. Day/time display belongs in phone per user's latest HUD preference; **do not reintroduce day/time on level bar**.
- [ ] **HIST-ECON-014** [OPEN] **Level bar**: user moved it up and changed layout. Preserve fill Y size, calculate progressive fill **X only**. Label on **LEFT** shows **current** `Lv n`; label on **RIGHT** shows **next** `Lv n+1`. Don't accidentally set both labels to the same value. One earlier edit attempted this; verify live and edge cases.
- [ ] **HIST-ECON-015** [OPEN] Consider additional station income and end-of-day results only as separate milestone after checkout stable; don't let it interrupt existing economy/progression.

# 11. MASTER CHECKLIST: PHONE, HOME, HUD, TOPBAR AND ADMIN
## Home/phone/travel
- [ ] **HIST-HUD-ADMIN-001** [old reported only] Home was moved from a phone app to a top button; a separate shop spawn anchor exists on all six plots. **Actual navigation, screen states and visibility still need verification.**
- [ ] **HIST-HUD-ADMIN-002** [OPEN] **Home button ALWAYS visible outside tutorial**, whether inside home lot or outside. Slide out during tutorial and slide back after tutorial; **preserve default edit-mode position** exactly.
- [ ] **HIST-HUD-ADMIN-003** [OPEN] Home teleport uses actual `ShopSpawn`/inside-shop `SpawnLocation` near useful stations; no long walk to the shop while learning. Validate ground clearance, stairs/doors and proper plot ownership.
- [ ] **HIST-HUD-ADMIN-004** [OPEN] Avoid moving Home button when changing level bar/quest banner. Respect z-order, topbar inset and existing native Roblox HUD.
- [ ] **HIST-HUD-ADMIN-005** [OPEN] Phone apps must fit into a **ScrollingFrame with ScrollSizing module**, not squished tiles. Previously noted two-column grid should preserve square-ish icons, scroll limits and small-screen responsiveness.
- [ ] **HIST-HUD-ADMIN-006** [OPEN] When phone opens, **tween right-side buttons offscreen** and hide all unrelated UI; restore when closing. Opening phone should never permanently hide Home or misplace UI after tutorial ends.
- [ ] **HIST-HUD-ADMIN-007** [DEFERRED or superseded] User tried a Games app / Flappy Bird fullscreen phone minigame, but **explicitly later requested removing the phone minigame entirely**. Do not build another phone Games app without a fresh request.
- [ ] **HIST-HUD-ADMIN-008** [OPEN] Real phone apps: Reviews (shop rating), Quests, Orders, Calls and other existing authored apps; enable all design frames in edit state for developer work but wire actual data/actions. Fix rating display in Stats.
- [ ] **HIST-HUD-ADMIN-009** [OPEN] Outside-plot walk speed faster for travel, normal speed on own plot. Server-safe, no speed flicker at boundary.
## General HUD, TopbarPlus and GUI style
- [ ] **HIST-HUD-ADMIN-010** [OPEN] Use original **TopbarPlus** actual package and icons, not a buggy hand-rebuilt approximation. Left/right alignment and integration studied from Card Game Thing/Tackle Soccer Stars. User previously reported missing, jittery icons.
- [ ] **HIST-HUD-ADMIN-011** [OPEN] Only functional, needed HUDs. Remove obsolete/tutorial duplicate panels and unused screens. No multiplying UI elements.
- [ ] **HIST-HUD-ADMIN-012** [OPEN] Proper scale layout, `IgnoreGuiInset`/`ScreenInsets` for screen-cover overlays, TextScaled, appropriate scaled UI strokes, layered hierarchy and no invisible interactive areas.
- [ ] **HIST-HUD-ADMIN-013** [OPEN] Admin UI must use ScrollingFrames with actual **ScrollSizing**, including Packs tab and other long lists. User could not scroll to critical pack content.
- [ ] **HIST-HUD-ADMIN-014** [OPEN] Fix `!` command output: clean, readable, understandable (prefer styled custom global/system notices to chat wall), concise syntax/feedback and clear permission errors.
- [ ] **HIST-HUD-ADMIN-015** [OPEN] Admin weather/luck/global broadcast UI should follow Slime RNG/Roll a Slime Army references: readable gradients, corrected hierarchy, correct event start/stop, no ugly yellow/black blobs, no dot separators.
- [ ] **HIST-HUD-ADMIN-016** [OPEN] Owner-only admin, server-side checks, no public admin exploits, rate limiting; verify all commands and UI inputs.
- [ ] **HIST-HUD-ADMIN-017** [OPEN] Shop, Rewards, Index, Invite, Admin, Settings, Boosts and phone must share compatible main frame/header/close button anatomy based on approved frames from prior games; green index where requested, no random purple.
- [ ] **HIST-HUD-ADMIN-018** [OPEN] Cash labels, tooltips, status, buttons and billboards should match authored colors, gradients and stroke thickness across systems. Preserve designer edits when only placement was requested.

# 12. MASTER CHECKLIST: SHOP, PLOT, ASSETS, WORLD AND TECHNICAL CLEANUP
- [ ] **HIST-WORLD-TECH-001** [OPEN] Six plots mirror the approved Plot1 layout properly, with a little added spacing. No mirror/rotation mistake or missing door/plot sign.
- [ ] **HIST-WORLD-TECH-002** [OPEN] Owner plot billboard name + avatar picture matches reference visibility and `AlwaysOnTop` rules; overhead pack/customer/Gary signs, conveyor price billboards, queue thought balloons must be legible and world-appropriate.
- [ ] **HIST-WORLD-TECH-003** [OPEN] **BillboardGui `AlwaysOnTop=false`** unless an exceptional design reason; avoid stroke backgrounds on billboard text as user specified. Check visibility range and positioning.
- [ ] **HIST-WORLD-TECH-004** [OPEN] Front entrance **double door** and upstairs conveyor room **single door** remain simple blockout, functional and don't jam NPC routes.
- [ ] **HIST-WORLD-TECH-005** [OPEN] Online-order packages should land correctly **inside intended target**, not stuck on top of awning.
- [ ] **HIST-WORLD-TECH-006** [OPEN] Replace trees with Card Game Thing approved trees and add performant grass blades; preserve existing map geometry.
- [ ] **HIST-WORLD-TECH-007** [OPEN] Pack textures should not be wrinkled if user rejected that look.
- [ ] **HIST-WORLD-TECH-008** [OPEN] Clean guide/spotlight/camera/Topbar decorations; make entire game feel one cohesive style.
- [ ] **HIST-WORLD-TECH-009** [OPEN] Fix **inspect system** so it behaves like the user's other reference games (object detection, focus, inspect animation, camera, click, exit, device control). Current specific defect is not described beyond “doesn't work like them”, so inspect side-by-side rather than guessing.
- [ ] **HIST-WORLD-TECH-010** [OPEN] Frame/GUI sources should be professionally organized into folders/modules, consistent naming, reusable templates rather than giant one-off scripts.
- [ ] **HIST-WORLD-TECH-011** [OPEN] Fix/research console: controller navigation, focus, action hints, selectable buttons, build/phone, physical scans, cash, prompts, touchscreen parity; use Slime RNG as device UX quality reference.
- [ ] **HIST-WORLD-TECH-012** [OPEN] Fix **asset warnings** `rbxassetid://203785492` (asset-type mismatch) and `rbxassetid://81504106` (missing asset). Warnings were still present in the most recent playtest. `MultiPhotobooth` plugin messages are separate and may not be game bugs.
- [ ] **HIST-WORLD-TECH-013** [OPEN] Historic error: `PhoneClient` line 26 “Expected ')' to close '(' at line 25, got 'local'” previously reported; check current source and re-test. Historic `CheckoutFlowHUD` infinite yield and `Quest remotes unavailable` occurred in isolated prototype; confirm no such warnings in main V3. Don't conflate fixes in prototype with main game.
- [ ] **HIST-WORLD-TECH-014** [OPEN] Inspect output for every client/server error and warning after a clean spawn, reload, full loop, multiple players and devices, and track issue → cause → fix → retest evidence.
- [ ] **HIST-WORLD-TECH-015** [OPEN] Data persistence: cash, XP, location, furniture transforms, owned cards, shelf inventory, worker state, rewards, offline claim, weather/mutation, badges and passes; no lost progress or duplicate claims.
- [ ] **HIST-WORLD-TECH-016** [OPEN] Verify server performance, streaming, pathfinding budget, animation cleanup, beams/spritesheets, UI event connections, texture/image memory, and NPC despawn across 1, 6, 30+ players / realistic load.

# 15. Comprehensive QA scenarios / acceptance criteria
## Checkout matrix (must pass before calling that milestone finished)
- [ ] **HIST-QA-001** [OPEN] Plot1, Plot2, Plot3, Plot4, Plot5, Plot6: different orientations, fresh spawn, enter zone, first-person monitor/tray/bag readable.
- [ ] **HIST-QA-002** [OPEN] Physical mouse click on each real item, no duplicate scan; world item flies visibly into bag; computer increments after arrival.
- [ ] **HIST-QA-003** [OPEN] Four-or-more-item sale; tray reuses free slots, no floating/giant stacks; early-click while customer still unloading.
- [ ] **HIST-QA-004** [OPEN] Cash customer reaches, offers, NPC hand/held cash actually visible and selectable; collect → success; bag in NPC hand; next customer starts.
- [ ] **HIST-QA-005** [OPEN] Card customer offers real card, click → actual rear POS local-X swipe, beep, finish; no card UI.
- [ ] **HIST-QA-006** [OPEN] Two+ customers consecutive, true queue advances, NPC bubbles not overlapping, monitor and bag reset.
- [ ] **HIST-QA-007** [OPEN] Exit mid-unload, mid-flight, mid-payment, immediately after success; no double money/softlock. Character returns beside register.
- [ ] **HIST-QA-008** [OPEN] Re-enter zone quickly, on death, after teleport Home, and after build/expansion.
- [ ] **HIST-QA-009** [OPEN] HUD stays hidden during sale even if a weather/global/quest/phone UI tries to appear. Restore exactly on exit.
- [ ] **HIST-QA-010** [OPEN] PC mouse, touchscreen and controller interactions all fully playable; controller focus and B exit work.
- [ ] **HIST-QA-011** [OPEN] Separate 2-player test: player A can't scan player B's items, access cashier or steal receipts; NPC queue/stock does not cross plots.
- [ ] **HIST-QA-012** [OPEN] Frame rate and garbage/connection cleanup after 20+ consecutive sales.
## Broader game matrix
- [ ] **HIST-QA-013** [OPEN] First-player 0 cash/low cash tutorial and pack loop with real new save.
- [ ] **HIST-QA-014** [OPEN] Returning player save/rejoin, offline claim once, inventory/locations/build persisted.
- [ ] **HIST-QA-015** [OPEN] Six-player shops each with functioning conveyor, shelves, front doors, customer NPCs, flyer stand, trashcan, Home button and checkout.
- [ ] **HIST-QA-016** [OPEN] NPCs path around blocking furniture, exit doors, survive expansions and second floor changes.
- [ ] **HIST-QA-017** [OPEN] Weather six events/icons + admin luck global notifications, join mid-event, admin stop/restart.
- [ ] **HIST-QA-018** [OPEN] UI safe on small phone, tablet, desktop ultrawide, gamepad/console. Check topbar inset, pointer, overlays, scroll lists and font scaling.
- [ ] **HIST-QA-019** [OPEN] Purchases: wrong/no money, Robux confirm/cancel, gifts, passes, boosts, developer products, repeated/failed purchase receipt.
- [ ] **HIST-QA-020** [OPEN] Inspect all output warnings/errors, broken assets, duplicate sound sources and unanchored models.
- [ ] **HIST-QA-021** [OPEN] Publish checks only after fully validated; no claim of upload/publish/release unless actual Roblox response confirms it.
---

## E. LATER FEATURE IDEAS / FUTURE BACKLOG (DO NOT IMPLEMENT AS PART OF CURRENT BUG FIX PASS)

- [ ] **FUT-001:** Optional 8-slot glass Card Sales Case with album picker, player/NPC selling prices, fill case, security and ownership validation. Check current reference before scoping.
- [ ] **FUT-002:** Rich visible pack shelf labels: pack name, count in stock, unit price, real-time sold/restock status.
- [ ] **FUT-003:** Store/Decor/Walls/Floor/Ceiling/Storage/Areas/Color sections with server-validated unlocks, previews and useful descriptions; user authoring style first.
- [ ] **FUT-004:** Customer-paid tables, card cleaning/sleeving, vending, arcades, grading stations etc., ONLY if actual player/NPC usage, costs and save data are scoped.
- [ ] **FUT-005:** Day open/close cycle and end-of-day earnings/profit/ratings report, integrated without unwanted bulky level HUD clutter.
- [ ] **FUT-006:** Transparent temporary starter trial or affordable starter pack, not fake paywalled mechanics or deceptive purchase prompts.
- [ ] **FUT-007:** Real customer marketing/ratings progression, including accepted flyers translating to real future visits.
- [ ] **FUT-008:** Additional locations with distinct progression/visual identity after 2 and 3 pass, without fake new-location pads and without turning them into multiplayer spawn plots.

## F. RELEASE QA MATRIX — LOG EVIDENCE, NOT JUST GREEN CHECKMARKS

For each accepted release feature, Claude should fill out the following:

| Feature / task IDs | Studio source changed | Test method + build state | Result and screenshot/log proof | Platform(s) | Owner visual approval | Remaining issue |
| --- | --- | --- | --- | --- | --- | --- |
| Plot1 V3 physical checkout | Pending | Real mouse + cash/card + consecutive customers | Pending | PC / mobile / console | Pending | Open |
| Tutorial spotlight, Home and modal choreography | Pending | First-player guided loop + interruption tests | Pending | PC / phone / tablet / console | Pending | Open |
| Locations 2–3 | Narrow tested | Separate first-time unlock, travel, save at location and rejoin | Only owned-account travel/save to Plot1 checked | PC / phone / console | Pending | Open |
| Expanded build & item descriptions | Code/static tested | Place/edit/undo/rotate after expansion | Awaiting real gesture test | PC / phone / console | Pending | Open |
| Admin Luck & pack imprint | Code/simulation/narrow server tested | Open boosted pack after expiry/rejoin/shelf | Awaiting complete item lifecycle | PC / phone | Pending | Open |
| Admin Packs scrolling | Desktop + simulator metrics | Real touch/scroll wheel/controller focus | Awaiting interaction audit | PC / phone / tablet / console | Pending | Open |
| Offline claims | Code guard saved | Rejoin once, switch location repeatedly | Awaiting full payout test | Server | Pending | Open |
| Multiplayer & server capacity | Unresolved | Multiple owners/plots/locations, exploit attempts | No release test | 2+ clients, max player plan | Pending | BLOCKER |
| Assets and Studio Output | Partial fixes | Clean server/client spawn, 30-minute realistic play | `203785492` unresolved | PC / server | Pending | Open |

## G. CHANGELOG TEMPLATE CLAUDE MUST MAINTAIN

After every coherent task group, append:

```text
Date/time and Studio instance:
Tasks closed (IDs):
Exact scripts/instances changed:
Owner-edited objects protected:
What was tested with real game input:
Server Output + Client Output:
DataStore/test profile used:
What passed:
What failed or is unverified:
Backups or rollback path:
Owner screenshot/visual signoff:
Next still-open IDs:
Published? (Only yes with actual publishing confirmation):
```

**Don't let the owner lose any requirement.** This checklist intentionally distinguishes historical code delivery from accepted gameplay and keeps all original tasks plus later changes in one place. The companion 925-line Claude restart brief contains exact implementation history, script paths, and context for the owners' changes.
