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
