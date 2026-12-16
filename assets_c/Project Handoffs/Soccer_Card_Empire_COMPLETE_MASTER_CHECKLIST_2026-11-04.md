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
