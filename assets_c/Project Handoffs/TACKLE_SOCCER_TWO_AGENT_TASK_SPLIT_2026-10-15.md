# Tackle a Soccer Star: Two-Agent Implementation Split

**Target:** `tackle soccer players` (Roblox placeId `109940126300826`).  
**Reference places:** user-owned `Card game thing` (placeId `118444757719309`), `Roll a Slime Army!` for its genuine Expressive Prompts library, and the user's open Steal an Egg / SLBR reference place.  
**Source instructions:** `Tackle_a_Soccer_Star_Polish_Handoff_2026-10-15.md` plus the October 15 master and next-pass handoffs, and the user's later corrections in chat. **Later, direct instructions take precedence over older handoffs.**  
**Status:** Delegation document only. Implementation status is *not* certified. **No playtests unless the user explicitly authorizes them. No publishing.**

## Shared rules for both agents

1. **Inspect the actual live target tree first.** The user moves GUI and asset hierarchies. Never reconstruct old trees to make an obsolete `WaitForChild` pass. Read the handoffs, inspect donor places, back up each subsystem in a dated ServerStorage folder, then edit the smallest necessary scope.
2. **No playtests without explicit fresh permission from the user.** Studio **Edit mode inspection, static code checks, config enumeration and reports** are permitted; starting Play/Run, multiplayer simulation or publishing is not. Prior documents inviting routine playtests are superseded by the user's prohibition.
3. Respect authored models and UI. **Fira Sans Heavy/Black; `TextScaled=true`; no `TextSizeConstraint`; scale-based sizes; bright gradients only where specifically useful; no ugly borders on transparent UI; no bloated hover/click effects.** Every `TextLabel` whose exact name is `Shadow` must keep `TextColor3` **black**. Preserve original template descendants and ordering unless directly asked otherwise.
4. New Parts use **Plastic**, with no arbitrary MaterialVariant. Weld genuinely rigid attached assemblies appropriately, but do not weld a physical shooting ball to a player, weld a player to a guardian or attach stationary anchored level parts with pointless joints.
5. Respect the intended loop: **tackle guardian → gain real ball possession → aim/shoot, with misses/rebounds still playable → goal → 4–5 different possible packs erupt → pick exactly one → guardian wakes/chases → escape → place/open pack → one card → passive earnings → train and upgrade.** Never silently revert to a no-goal or auto-scoring game.
6. Preserve server-authoritative ownership, rewards, probability, user data, plot attribution and purchase validation. Console and phone controls are not optional.
7. No competing ownership of effects: **Agent B owns tackle/guardian/shot/goal/escape physics and their contact/audio cues. Agent A owns pack-drop animation and rarity billboard, UI, Index, notification system, cutscene, economy and gym.** Never create duplicate goal toasts, audio, particles or ScreenGuis.
8. Agents should work in **separate scripts/assets**, avoid overwrite conflicts and give one another explicit interface requirements instead of silently editing the other's code. If a cross-owner change is needed, request or propose a patch rather than applying it.
9. Every deliverable must include files/Studio paths changed, before/after behavior, static validation performed and **remaining untested items**. No claims of runtime success without an authorized real playtest.

---

# AGENT A: ChatGPT (me) — catalog, packs, gym, authored UI and presentation

**Owns:** `ReplicatedStorage.Game.Configs.PackConfig`, `CardCollectionConfig`, `ReleaseCardExpansion`, `ZonePackOdds`, `TrailConfig`, card visual/mutation/odds modules; `ServerScriptService.Collection.Service`, `Packs.Service`, `Game.PackDrops`, `Progression.Service`, `Training.Service`; `StarterGui.GUI.CollectionClient`, `StarterPlayerScripts.TrailShopClient`, `ProductionSingleCardOpening` and cutscene/HUD controllers, `NotificationController`, `SoccerTutorial`, `GymBuildClient`, `UpgradeSignsClient`, `WeatherClient`, sign/UI rendering, prompt library client side, and relevant owned UI assets. **Does not edit `Game.Service`, `NPCs.Service`, `Slide`, `Shoot` or guardian physics.**

### A0. Audit & preserve the user-authored source of truth (blocking)
- Confirm target placeId. Diff the actual soccer card shop against Tackle for **all 150 card entries, 10 card types, the 10 corresponding pack families, portraits/stat fields/flags/backgrounds, mutation variants, 3D card view and Index data**. Repair omissions; don't mistake 150 unique data cards for a requirement to spawn 150 heavyweight player character rigs. Independently audit currently available 20 player rigs and use their original art as designed. Do not invent card portraits or default names when real catalog art exists.
- Preserve `CardId`, type/edition, OVR, country, stats, mutation metadata, odds, income fields, all image IDs and prior saved player cards. Check compatibility of legacy IDs and duplicate names.
- Ensure complete 10-zone catalog coverage: every one of the 150 base cards must be realistically obtainable at a documented probability.

### A1. Ten-zone pack spawn probabilities and the full item lifecycle (P0/P1)
- Study the owner's **Steal an Egg `AreaEggService` weighted `DropTable`**. Keep server-roll **per pack**. Different zones shift weight toward advanced families but retain legitimate low-chance alternatives. Show actual, mathematically consistent `1 in N` on goal pack billboards and opened cards, with mutation odds compounded correctly. Validate 10 tables sum to 100% each and all 10 families each have exactly 15 matching cards.
- Trace `goal score → Game.Service calls Drops.Spawn → PackDrops chooses per-drop PackType → pickup callback → Packs.Give → physical Tool → secure on escape → place → save/rejoin → open → Collection.Add → one correct-family card → Index/income`. Fix any lost `PackType`, mis-saved section, duplicate award, wrong family, mutation or biased probability.
- **Preserve exactly 4–5 packs per successful goal; choose exactly ONE; remaining drops expire/disappear.** Goal-to-ground animated launch stays. Once player picks a landed drop, give the real Tool **immediately**, with no unnecessary pack flying from ground to hand. Physically attached Handle and hand orientation must be clean.
- Keep all reward ownership and distance checks on server and include race-safe once-only pickup.

### A2. Goal pack launch and physical reward presentation (P1)
- `Game.PackDrops`: lively short launch from the **goal toward player**, 4–5 readable spatially separated packs, crisp stagger/squash/bounce/glints/trails, easy pickup range, no packs behind/in the net, immediate prompt availability on landing.
- Replace generic/dark/ugly pack billboards with the **actual source Card Game tycoon-purchase and best-card billboard styling**, respecting hierarchy/size and Fira Sans; show correct pack name, rarity and fair odds. No generic yellow Highlight. Keep performance bounded (no unbounded server-updated GUI cloning).
- Coordinate interface only with Agent B: `Drops.Spawn(rig, zone, count, owner, onCollect, goalOrigin)`; `onCollect(player, position, packType)` and `Packs.Give(player, zoneIndex, packType)`. Agent B does not rewrite the package path.

### A3. Restore the four actual treadmills and make training work (P0)
- **Confirmed issue:** the 4 treadmill models were previously left in `ServerStorage.Tackle_BeforeSprintStationV1_20261016.Treadmills`. Clones were placed into the 4 live `Training.Gym` folders in Edit mode during the previous attempt, but their function/visibility was NOT independently verified. Inspect actual presence and avoid doubles.
- Verify `GymLevel=0` keeps **entire Gym folder, floor, treadmill, barbell, Strength pad, treadmill beam/FX and interactions invisible, noncollidable, and disabled**. $200 first upgrade unlocks all intended parts with authored ground-up build animation. Rejoining restores the correct unlocked state. The upgrade sign stays accessible before purchase.
- Repair `Training.Service` speed detection using live `Gym.Treadmill.BeltSlab`, belt placement/CanTouch/CanQuery and foot footprint. Speed actually increases while running; strength still trains at the barbell/pad. Verify all four plot orientations and their visual/collision/owner gates.
- Improve treadmill look using the user's Steal an Egg reference where appropriate, not generic dark blocks. Only Plastic for any new Parts; use actual welded assemblies as necessary; do not overwrite the existing authored model with a poorer design.
- **Later feature, after blockers:** source document mentions a small welded portrait treadmill phone and one-input `Pocket Keepy-Uppy` minigame. Treat as *deferred*, not a replacement for speed training; no design expansion ahead of fixing speed.

### A4. Trail Shop: follow the user's LAST correction exactly (P0 UI)
- The current authored `StarterGui.GUI.Frames.TrailShop.Inside.Holder.Template` is **the only design template**. Clone it once for each entry in shared trail config: **Green, Blue, Purple, Red, Gold, Rainbow**. No rebuilt rows, no injected stripes/highlights, no custom new button frames, no reshaping, no changing border gradients, background palette, padding, corner radii, stroke proportions or descendants. Keep original button positions and original hover/click design.
- Only change **row/trail name**, the **name TextLabel**, **price TextLabel**, and optionally put a *bright, clean UIGradient inside its existing PackIcon ImageLabel*. A `Shadow` TextLabel remains **black, always**, in donor and every clone. Other text colors stay as authored.
- Use existing Cash/Robux buttons for legitimate **Buy/Equip/Unequip** state, never insert a new Equip button, never invent product IDs and never give an item to the client without server confirmation. If a trail is owned, adjust *existing* button copy/state rather than create extra objects. Price/ownership/persistence must match server config.
- Keep the existing **walk-through `Workspace.Lobby.Shop.Trigger.Touched`** entry behavior, with rearm/debounce. Do not replace with ProximityPrompt. Compare to Card Game touch/open behavior but **newest instruction forbids restyling template like Online Orders**.

### A5. Repair Index without undoing user's redesigned hierarchy (P0)
- Fix `CollectionClient`'s previous `IndexBody` infinite yield against **live** `Frames.Index.Holder`, `Holder.ScrollingFrame.Section`, `Holder.Side`, `Holder.Unlocked`, etc. Keep user's exact designed children/appearance and reuse their templates; no synthetic old `IndexBody`.
- Populate all 150 cards, 10 families, locked entries as *bare dim card backgrounds only* with no hidden stats/identity, unlocked entries with right portrait/OVR/stats/mutation. Responsive panel and scrolling; selection details and owned counts, close and reopen, respawn/rejoin. Avoid fake reward buttons and invisible overlay/button hitboxes.
- **Older master handoff said user reserved Index**, but the newer handoff explicitly asks to fix the broken Index and the user instructed us to do its tasks. Fix logic/paths, **do not redesign visuals**. Inform user of any ambiguity before altering authored appearance.

### A6. Cutscene has ONE visibility owner (P0)
- Pack reveal permits **only cutscene elements and Skip/Continue**. Suppress ordinary notifications, Stats, side docks, TopbarPlus, tutorial, weather, training popups, panels and glyphs throughout; absolutely no one-frame flashes from competing controllers.
- A central cutscene gate captures state and restores it once on success, skip, error, death or respawn. Respect blur/3D camera/BGM dampening and user's established quick, bouncy single-card reveal; never let overlay or hotbar remain hidden after exit.
- Repair squeezed/squashed buttons by animating the correct parent frame, not fighting multiple simultaneous tween owners.

### A7. All authored HUD, tutorial, notifications, sound and interactions (P1)
- Restore stats (cash/strength/speed), side buttons/Friend Boost and right docks outside cutscenes, correct tutorial beam/pointer/spotlights, short objective text, console glyphs outside buttons, correct Fira Sans. Show the user's actual stats and buttons while playing except where true cinematic focus is required.
- `NotificationController`: errors use a **vivid RED gradient** (e.g. bright red to deep red), not the blue success style; successes remain original. Missing error/claim/purchase/quest/upgrade sounds use licensed assets from the user's Card Game/Rolla Slime Army. One toast per action; no phantom cash-earned popups; zone entry messages regain zone-specific emoji where explicitly requested.
- Port the **real Expressive Prompts library from Roll a Slime Army**, including dependencies, for valid goal drop, pack place/open and related ProximityPrompt interactions. E/R2/mobile once-only activation and correct ownership/distance; remove redundant old custom prompt controller only after correct migration. Gym/Collection upgrade signs remain SurfaceGui buttons; Trail Shop remains Touch trigger.
- Fix both upgrade-sign button groups' hover/click animation using authored Card Game FX; use owner-only SurfaceGuis in PlayerGui. Restore correct profile avatar and names in all four plot owner sign replicas from Card Game, including mirrored positioning and leave/rejoin.
- User's exact global UI rule: **any `TextLabel` named `Shadow` must have BLACK TextColor3**. Audit active authored UI only; do not destructively modify hidden archived donor copies.

### A8. Progression, weather, events, saving (P1/P2)
- Audit cash/income balancing, collection slots/capacity, claimed vs unclaimed earnings, first gym upgrade, training multipliers, offline income, PackType persistence and saved card mutations. Restore the 10m Sunny/5m weather cycle, visible weather dock, World FX, server-controlled mutation odds, event bonus and `HugeRush` spawn/odds fairness.
- Do not increase common rewards to billions by accident. Every persistence/state mutation server-validated and backwards-compatible.
- Coordinate with Agent B on stop/show of UI when entering/leaving ball possession, Run danger, death and safe exit, but don't rewrite physics.

**Agent A acceptance (no unauthorized playtest):** 150 base cards/10 families statically audited; every PackType accounted for across persisted stages; all 4 Gym folders contain actual authored treadmill and source art; config-driven Trail Shop clones preserve descendants/Shadow black; Index has no stale hierarchy paths; cutscene visibility and notification ownership traceable; backend assertions/syntax checks clear. **Mark everything requiring gameplay as NOT YET PLAYTESTED until permission arrives.**

---

# AGENT B: Codex / second agent — tackling, guardian, ball, shooting and goal feel

**Owns:** `ServerScriptService.Slide`, `ServerScriptService.Slide.Ragdoll`, `ServerScriptService.NPCs.Service` and `.Config`, `ServerScriptService.Game.Service`, `ReplicatedStorage.Game.Config`, `ReplicatedStorage.Game.Modules.GoalGeometry`, `ReplicatedStorage.Slide.Config`, client `StarterPlayer.StarterPlayerScripts.Slide`, `.Shoot`, `.Game`, `.GameplayFeedback`, `.GuardChasePolish`, `.GoalRewardJuice`, goal/ball rig physics, zone geometries and guardian head alert billboards. **Does not edit** `Game.PackDrops`, `Packs.Service`, `Collection.Service`, `Progression.Service`, `Training.Service`, `TrailShopClient`, `CollectionClient`, `Frames.Index`, or any authored Trail Shop template.

### B0. Diagnose player tackle collapse before all polish (P0)
- Current screenshot shows **the player falls over or gets thrown** during successful slide into the giant guardian. Fix force/collision interactions, R6 ragdoll pivot, guardian contact mass/collision, `NoCollisionConstraint` lifetime, humanoid states, velocity/angular velocity, animation interference and network ownership. Successful tackle: **player remains upright and immediately controllable**, only guardian falls. Missed slide recovers without stuck force. Never weld player and guardian or anchor player to conceal the bug.
- Guardian ragdoll physically falls backward away from hit vector and stops without hovering, endlessly rolling or staying anchored. Restore R6 Motor6Ds/humanoid state on wake. Inspect the actual guardian torso and Hitbox scaling in all 10 zones; use meaningful welds where needed only for rigid NPC accessories.

### B1. Guardian must chase, touch, dispossess and actually launch the player (P0)
- **Known fault:** guard fails to chase/catch/knock back even on contact. Trace `NPCs.Caught` → `Game.Service` phase/grace validation → `finish(caught)` → `GuardKnockback` client. Ensure the guardian can recover and pressure during **ball possession, shooting/in-flight and pack escape**, with fair short grace after recovery. No stationary stunned guard after pickup.
- Catch server validates real player/body hitbox overlap and distance, not only root-point range or a ray blocked by the guardian's own geometry. Implement reliable high-frequency chase contacts with debounce; exactly one ejection, no duplicate client launch. Controlled knockback/stumble and guaranteed recovery; no camera lock, ragdoll or terrain clipping. Reset possession/ball/tool/UI correctly.
- Clean state machine: `Idle/dribbling → Stunned → Recovering → PursuingBall/ChasingPack → Caught/Returned → Idle`. Restore possession to guardian appropriately on catch and out-of-bounds. Stop chase on safe lobby exit immediately. Player ownership, server validation and target switching remain safe.
- Fix laggy guard motion: direct chase/MoveTo when lane clear; throttle pathfinding when blocked, adapt agent radius to large R6 scale, avoid running against decorative walls, velocity-aware animation stride/turning and path cancellation on phase change; never unlimited `ComputeAsync` spam.

### B2. Failed tackle against stronger guardian (P1)
- Respect `RequiredStrength`: rejected tackle does not grant ball. Play **`rbxassetid://139341401874820`** if asset is permitted, trigger brief **controlled backward knock/stumble** and a timed **laughing-joy emoji BillboardGui** over guardian; remove after short interval. Don't introduce a prolonged ragdoll or stun-chain. Distinguish valid, invalid/weak and cooldown effects.
- Redesign the existing **guardian head exclamation alert** simply: transparent frame/background, white TextLabel `!` with vivid RED `UIGradient` and black text UIStroke, Fira Sans; no chunky colored badge, border or extra clutter. A prior edit attempted this in 10 zones; inspect whether it survives and is actually visible when danger begins before editing again.

### B3. Make slide fast, impactful and consistent (P0/P1)
- Inherit actual horizontal player velocity and movement direction (including training-upgraded speed), with sane caps/taper. Fast players must not decelerate to a beginner fixed speed when tackling. Immediate validated contact reaction and precise stop; do not let slide endlessly propel the player or clip guardian.
- Add polished but restrained directional slide animation, whoosh, foot streak/ground VFX, tackle contact feedback, short hit-stop/camera reaction only after validated hit, clean recovery. No separate redundant massive GUI. Ensure one slide one hit.
- **Hide/disable Slide** while carrying/dribbling the football or during shooting, restore at the right phase. Repair wrong F key glyph shared by both Shoot and Slide. Touch/controller controls coherent.

### B4. Rebuild real football possession and zone rebounds (P0)
- Track authoritative football state: `GuardianPossession`, `PlayerPossession`, `LooseBall`, `BallInFlight`, `GoalScored`, `OutOfBounds`, `Resetting`. **Current script manually PivotTo's a model every update and missed shots snap back to Player mode; that's insufficient for physically playable rebounds.**
- Make the dribble ball visually roll just in front of player's feet using appropriately tuned `AlignPosition`/`AlignOrientation` or comparable assisted control, with explicit detach/reattach handoff and server shot validation. No jitter, foot clipping or rigidly welded ball. Consistent replicated movement and secure network ownership.
- Build active-zone **ball-only** boundary/collision-group handling, especially Zone 1 side borders and overshoot into Zone 2: rebounds bounce realistically and remain catchable/shootable; **do not teleport/reassign ball simply for missed shots or ordinary wall contact**. Player movement should not be blocked by an invisible ball-only boundary. If ball truly leaves bounds/falls out/stalls/crosses gap, reset once to the original guardian. Swept high-speed tests should avoid tunnel-through and cross-zone collisions.
- Preserve author-made zones and increasing Z lengths in ServerStorage, orientation and border thickness. Don't make physical borders noncollidable to solve pathing. No independent bonus ball in another section.

### B5. Shooting must be satisfying and ONE action (P0)
- The latest handoff explicitly rejects **G then click**. Upon gaining possession, target/power HUD is immediately ready. Desktop **one mouse click to shoot**, or press/hold/release as a single gesture, with **no prerequisite G**, plus clear mobile shoot button and correct console dedicated binding/glyph (Y if remaining mapping). Remove input and Slide conflicts. Clear on death, miss, successful goal, guardian catch and escape.
- Strong direction/aim feedback based on facing/camera, nonlaggy short anticipation, exact foot-contact SFX/animation, real ball velocity/arc/spin, dynamic ball Trail active only during kicked flight, controlled camera impulse and short whoosh. Ball should not pop to goal by server tween or be forced into net from arbitrary angle. Misses remain playable and rebounds recapturable.
- Read public Blue Lock: Rivals / Rematch feel references for **observable design**, not their private code. Tune for contact timing and readability, not random massive explosions. Maintain server-authoritative shot validation/one goal event.

### B6. Goal impact, confetti, escape safety and world audiovisuals (P1)
- A confirmed net hit triggers **one** satisfying coordinated goal sound and punchy short camera/net effect. Use the user's **actual goal's three existing crossbar ConfettiLeft/Middle/Right emitters** with a 0.35–0.65 s bright, lateral one-shot burst and small shimmer; never create fake full-screen procedural confetti squares or repeated emissions. **Agent A owns the separate goal-launched physical packs and their billboards; do not edit `PackDrops`.**
- On confirmed safe exit: cancel pursuit, `Run!` warning and chase/danger audio **immediately**, emit one short world escape confetti fan behind player, no extra giant center-screen win overlays or repeated cash toasts. Respect volume controls and reduced-effects modes, one audio/effect owner each.
- Fix guardian player-state and NPC zone transitions while reaching/escaping deeper sections. Ensure shoot/trail/ragdoll/sound cleanup on death, disconnect and rejoin.

### B7. Rigid assembly/collision audit and mechanical performance (P1)
- Check guardian animated parts/accessories, goal ball, ball collision state, NPC attachment and ball/player body collisions. Add WeldConstraints only to rigid nonanimated assemblies, Motor6Ds/physics constraints where appropriate; remove impulses/forces on release. Don't modify treadmill or Trail Shop owned by Agent A.
- Profile potential costly chase loops and physics/goal event serialization **statically until tests are authorized**. Document simulated cases for 10 zones, varied movement speed, front/side/back contact, walls/goals, mobile/console controller and 2 players; don't falsely report them run.

**Agent B acceptance (no unauthorized playtest):** server state paths fully audited; player cannot be left stuck by any static code path; guardian catch dispatch reaches ejection for ball and pack phases; ball loss/rebound path exists instead of snap-on-miss; controls require one action; one-shot goal impact and safe-exit cancellation traced; syntax/static checks clear. **Mark natural gameplay as NOT YET PLAYTESTED until permission.**

---

## Non-overlap integration contract

| Interface | Agent A | Agent B |
|---|---|---|
| `Game.Service` scoring | Does not edit or hook duplicate score events | Calls existing `Drops.Spawn(...)` once per confirmed goal |
| `PackDrops.Spawn` + `Packs.Give` | Owns pack-family rolls, visuals, pickup, PackType lifetime | Passes zone/goal context; does not rewrite these modules |
| `Collection.Add` | Owns rarity and card roll/serialization | Does not award cards directly |
| Ball/shot/guardian | Does not rewrite physics/input | Sole owner of authoritative states, motion, kick, catch |
| Goal VFX/SFX | Only pack eruption and pack world SFX | Sole owner of net-contact SFX/confetti and escape world FX |
| `NotificationController` | Sole owner of toast error/success style | Requests notifications through agreed event, no second toast UI |
| Cutscene/HUD state | Sole owner of UI gate and modal visibility | Updates game state/event/possession, does not force-open GUI |
| Training/progression | Sole owner of model visibility/stats and save | Reads (but doesn't change) Strength/Speed/thresholds during tackle/chase |
| Prompt library | Owns real Expressive Prompts and pickup/place/open UI | Leaves prompt internals alone and validates allowed callback states |
| UI cosmetics | Sole owner of Index/TrailShop/owner signs | May adjust existing Slide/Shoot/hazard alert UI only; `Shadow` always black |

### Current partial changes to AUDIT, not claim finished

- 150 card data records, ten card types/families of 15 and copy-equivalent catalog/config modules were previously observed in both user's Card Game and current target. **Not proof every portrait/rendition/runtime is correct**; physical footballer rigs in target were about **20**, not 150.
- `ReplicatedStorage.Game.Configs.ZonePackOdds` was created with ten zone tables and samples taken in Edit mode. This table is provisional until loot pacing approved. `PackType` propagation edits were attempted through `Game.Service`, `Game.PackDrops`, `Packs.Service` and `Collection.Service`; **full lifecycle not tested**.
- Four authored treadmill models were cloned from the user's ServerStorage backup into each live plot's `Training.Gym`; actual visibility/training still needs audit.
- The head alert was modified toward transparent badge and red gradient text; guard chase/catch and knockback paths were edited. **Not verified on player contact.**
- A rewrite of `TrailShopClient` was made to clone the original row and avoid injected decoration; **not visually tested**, and must be compared to actual template/user requirements.
- `CollectionClient` had its stale Index paths adapted, but the Index rendering had **not been accepted by the user**. Do not redesign the user's Index.
- Roblox Studio bridge later returned `McpServerError: Session terminated`, so no further live edit/QA could be done. Do not infer its state remains identical when it reconnects.

### Final delivery expectations

- Each agent reports a changelog with **exact paths, names, modifications, static checks, unresolved warnings, risk and what needs user-authorized playtest**.
- Handoff to each other before modifying a shared interface; avoid both users changing the live same source at once. **Stop, don't revert another agent's edits.**
- Once the user explicitly approves playtests, test the complete real first-zone and late-zone loop (including ball bounce/miss/recover, guard catch, one 4–5 pack goal, one pack choice, escape, place, timed open, Index, $200 gym unlock, speed/strength, TrailShop and save/rejoin) on desktop, touch and controller before anyone claims polished. No publish without approval.
