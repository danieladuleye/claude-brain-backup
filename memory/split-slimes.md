---
name: split-slimes
description: "THE ACTIVE GAME (place 82958929239357): roll slimes at a physical podium, hammer adults to split them, feed babies to adulthood. Architecture, the hitbox law, and the UI scroll law."
metadata: 
  node_type: memory
  type: project
  originSessionId: ca00ee60-a9b4-4aca-b16e-47500630acbb
  modified: 2026-08-16T01:58:38.014Z
---

**Split a Slime** — the active build as of 2026-08-07 (committed 2026-08-04 after the mutation research). Place `place:82958929239357` ("split slimes"). Ports systems from three references: **Steal** ([[steal-game]], the podium reel + topbar), **stop the raiders** (GUI kit, tutorial shape, weapon anim system), **PTL** ([[my-evil-lair]], topbar teleports).

## The loop (level system, rebuilt 2026-08-07)
Plot-based. Click your podium's button → Steal's 16-flick masked reel → winner LAUNCHES onto your pad at **Level 1**. Hammer a Lv1+ slime and the parent is **CONSUMED** — two Lv0 babies land where it stood (split-once, one becomes two). Feeding fills `Growth` (0..1); each full bar is a level. Lv0→1 is the size jump back to full; **every level after pays out in Damage/Health with only ~3.5% size** (`SlimeConfig.Levels`, cap Lv50). `SlimeQuery.sizeFactor(level, growth)` is THE shared size law; `SlimeFactory.refit(slime)` restamps scale+stats+seat; `FeedService.applyFeed(slime, amount)` is the one mouthful both feed paths share. Feeding heals to full (deliberate, for raids). Raid system still planned (`RaidActive` attr drives health bars + topbar).

## Architecture
- Server: `ServerScriptService.SlimeServer` boots `SlimeServices` in an explicit ORDER list (PlotService first, TutorialService last). Services: Plot, SlimeFactory, Economy, Tool, Podium, Split, Seller, FoodShop, Upgrade, Data, Tutorial.
- Client: `StarterPlayerScripts.SlimeClient` boots `SlimeControllers` (HudController owns every panel's Visible; PodiumController owns the reel; VisualController procedurally animates pack rigs — the pack ships no working animations).
- Shared: `ReplicatedStorage.SlimeShared` (SlimeConfig = every tunable, Effects, Text, ButtonAnimator, Juice, SlimeQuery, SlimeVariants).
- Server settles truth in one frame, client plays back at render rate (slimes are anchored); state replicates via attributes, not remotes.
- Hotbar/topbar = Satchel bundle at `ReplicatedStorage.Satchel.SatchelLoader.Satchel.Packages` (the stack-count badge lives INSIDE the satchel module, customized in place).

## THE HITBOX LAW (cost a full day)
**The swing animation only exists on the client.** The server's copy of a Tool sits in rest pose, so any server-side "what is the hammer head touching" check misses clean hits every time. The pattern that works: **client detects, server judges** — client sweeps the animated head each Heartbeat over the swing's contact window (`GetPartBoundsInRadius` + a segment raycast between frames for tunneling, Include-filtered to my plot's Slimes folder), nominates the slime; server validates ownership + `plotOf(slime)` + root-to-pivot range + cooldown + growth gates. Also: the hammer's head part is `Sledge_Head`, not `Head`. And a remote fired with NO argument dies silently at the server's `typeof` check — the "hitting but nothing happens" bug was exactly that.

## THE BONE LAW (fixed the bugged faces)
The pack rigs are **skinned**: spine `Root>Low>Mid>High>Top` deforms the whole body mesh (hat included), eyelid bones (`LeftEyeTop/Bot`, `RightEyeTop/Bot`) pinch the eyes, `MouthMid` chain carries the mouth. **Drive `Bone.Transform`, never Motor6D offsets or MeshPart.Size** — motor/size writes fight the bind pose and that's exactly what bugged the faces. Squash mirror: derive yFactor from the cube's volume, distribute `(1-yFactor)*bodyRest` up the spine with gradient weights {Low .12, Mid .36, High .68, Top 1}; blink = lid bones ±`0.4*(bodyRest/4)`. Verified by screenshot in edit mode before committing.

## THE ENEMY RIG LAW (cost 2 sessions + a Codex pass; 2026-08-11)
**A server-positioned rig must have NO Humanoid.** Verified against stop-the-raiders' live `ReplicatedStorage.EnemyTemplates.Zombie`, which is the reference shape:
- `AnimationController` + `Animator` — **no Humanoid at all**
- `HumanoidRootPart`: **Anchored = true** (the server owns its CFrame outright)
- every other part: `Anchored = false`, `Massless = true`, `CanCollide = false`

A Humanoid drags in a state machine, gravity and collision. Against per-frame server CFrame writes that tug-of-war **IS the jitter**, and its fall state is what **drops enemies through the map**. Freezing it is NOT enough — `PlatformStand = true` + `EvaluateStateMachine = false` + disabling states still blends physics and still jitters (Codex tried exactly this; it failed). **Destroy the Humanoid.**
Why the Zombie looked "almost fine" while the Noob glitched: ZombieWalk has near-zero root displacement, the raider charge (Run) has a lot — so the same underlying bug showed far worse on one clip. Once the root is anchored and the Humanoid is gone, root motion cannot move the enemy at all and any clip is safe (harvested Run restored, `moveRate` tunes speed).
`buildRaider` now strips any Humanoid + guarantees an AnimationController at clone time, so a bad template can never reintroduce it. Verified live: `maxYjitter = 0.0000`, 0 humanoids, 0 unanchored roots, both enemies playing walk/attack/hurt/death.

**PHYSICAL TOGGLE BUTTONS SQUASH, THEY DO NOT SINK.** The AutoRoll/AutoRaid buttons only cleared their housing by ~0.5 studs, so a 0.3-stud press translation buried them under the union — unclickable, so the machine could not be switched off. Fix: pin the button's BOTTOM and animate its HEIGHT (resizing a Part grows it about its centre, so every height write must move the centre to keep the bottom pinned). Heights are derived from the measured housing top, never a multiple of the authored size (a blind ×1.8 left the active state clearing by 0.07 studs). `REST_CLEARANCE 0.75 / PRESSED_CLEARANCE 0.30`; verified REST +0.75, ACTIVE +0.32, breathing-pulse min +0.30.

**`find_and_replace_in_scripts` IGNORES `scriptPaths`** — it edits every file that matches the pattern, repeatedly (hit 16 services twice this session). ALWAYS anchor on a string unique to the target file (include a neighbouring line), and re-verify the other files after any shared-line edit.

**THE ECONOMY LOOP (rebuilt 2026-08-09).** The hole: income scaled with colony size × level (~1000×) while every sink scaled only with `1.5^rebirths`, so cash inflated to meaningless — the ENTIRE upgrade tree cost 614,250 (≈5 min of mid-game income) and then died as a sink forever; a roll cost 50 against 2,000/s income (0.025s). Three fixes: (1) **roll cost = `max(base × 1.5^rebirths, incomeRate × RollCostSeconds)`** — the greater of the rebirth floor and 6s of the player's OWN income, so it scales with the colony; capped to seconds-of-income (not derived from the best slime) so a lucky pull can't price them out. Verified 0.03s → 6.0s of income. (2) **Endless tails**: `UpgradeConfig.NodeFor(id)` SYNTHESISES levels past the authored ladder (chains have 5 authored levels) at `cost × 1.55^steps`, `GetValue` extrapolates `value × growth^steps`; only **income and luck** are endless — capacity would mean unbounded live slimes, mutation is a probability ≤1, strength is a tier gate, density must not reach free. (3) `COST_SCALE` 3→6. Plus **rebirth gating**: `UpgradeConfig.Locked(node, rebirths)` (was an always-false stub reserved for "the day rebirths land"), `RebirthGate = {[5]=1}` on authored levels and endless tails at `minRebirths + floor((steps-1)/perLevels)` so each rebirth opens 3 more levels — infinite upgrades gated by infinite rebirths. `buy()` uses NodeFor + enforces the gate server-side. Verified: at 3 rebirths income12 refused, at 4 allowed; capacity7 correctly "unknown".

**A GIFTED PASS IS INVISIBLE TO `UserOwnsGamePassAsync` (fixed 2026-08-09).** Gifting grants via a twin dev-product → `profile.giftedPasses[key]` + a `Pass_<key>` attribute, so the recipient never owns the REAL gamepass. GiftService's duplicate guard only asked `UserOwnsGamePassAsync`, so the same person could be gifted the same pass forever; its `passOwnership` cache couldn't catch it either (per-server, empty on a fresh one), and the `owns` field the search list sends to the client was hardcoded `false`. Fix = `ownsPass(userId, key, cheapOnly)`: an ONLINE recipient's `Pass_<key>` attribute is authoritative for both routes (MonetizationService restores it from `giftedPasses` on join), falling back to the real-pass web call; plus `giftPending()` reads the mailbox so an OFFLINE recipient can't be sent the same pass twice before claiming. `cheapOnly` (attribute + cache, no web call) paints the search list without stalling it. Verified: pending re-gift REFUSED, different pass to same person ALLOWED, self-gift refused. **Ordering trap:** `mailboxKey` is declared below these helpers, so calling it from them resolves to a nil global — the key is inlined.

**NEVER TRUST AN FPS NUMBER MEASURED THROUGH THE MCP BRIDGE (2026-08-09).** Stress testing showed "275 slimes = 60fps, +3 raiders = 15fps", which looked like a raid render collapse. It was not. Toggling ALL 550 nameplates/healthbars changed nothing; toggling the SurfaceGui faces changed nothing; script iteration measured 0.15ms and every slime part is anchored (no physics). The MicroProfiler showed the real hot spots: **RbxTransport 75.9ms / ConnectionHandler.handle 73.5ms / LuaBridge 58.4ms** — Studio's live-edit + MCP plugin transport, not the game (Render was comparatively modest). Spawning hundreds of models replicates thousands of instances through that bridge, which is what tanks the frame. SERVER heartbeat held a locked 60fps at the full 275 capacity, which is the number that actually reflects game logic. Real client perf must be measured in a published/standalone client with the bridge closed. Also: the earlier "36 orphan nameplates" was not a leak — 275 nameplates + 36 InactivePlate billboards on knocked-out slimes = 311.

**THE SCROLLING FRAME LAW (measured 2026-08-09, ends years of guessing).** A child's SCALE height inside a ScrollingFrame resolves against the **CANVAS, not the visible frame** — so scale rows + auto canvas is a feedback loop (measured: a 0.3295-scale row rendered **4316px** tall against a 13140px canvas in a 430px frame). Roblox dodges this by having `AutomaticCanvasSize` IGNORE scale-sized children, which then reports a canvas far too short → tail unreachable; it also ignores `UIPadding` entirely ([open engine issue](https://devforum.roblox.com/t/automaticcanvassize-should-take-into-account-padding/2129514)) and misreads Scale layout padding. So automatic sizing can NEVER work for a padded list of scale rows. `ScrollSizing` is the fix: record each row's authored scale once → resolve rows/padding/gaps to **PIXELS against the frame's AbsoluteSize** (breaks the loop) → strip `UIAspectRatioConstraint` from rows (its height is derived after the layout measures, which is what made rows overlap) → write the canvas by hand as content+padding → flat 26px tail (PTL's `B = 0, 26`). Verified exact: 17 rows × 142 + 16×8 + 13 + 26 = canvas 2581, 0 overlaps, last row visible with exactly 26px slack. Applied to Gift/Food/Backpack/Index/Leaderboard. `prepareRow(row)` on every clone, `bind(scroller)` once.

**EnemyAnim is built on Steal's RigAnim structure (2026-08-09 polish pass).** Three laws, all of which I violated first and had to fix: (1) ONE `Animation` instance per id in a module-level `carriers` table, held forever — an unparented per-load Animation gets GC'd and its track plays at weight 0 forever (documented in [[rig-seating-and-anims]]); (2) ONE track per (rig, id), cached on the handle — `playOneShot` was building a fresh Animation AND track on every single swing; (3) STRONG handle table + manual `prune()`. Attacks CYCLE as a combo (`h.combo`) rather than rolling dice; hurts accept either an array (random, Steal's 2-clip set) or a `{left=,right=,middle=}` map picked by geometry (stop-the-raiders' 3-clip set). Verified: combo even at 58/53/39, directional flinch M123/R48/L14, zero stuck weight-0 tracks, no track leak over 12s of combat.

**RUN CYCLES MUST STOP WHEN THE ENEMY STOPS.** The real cause of the "noobs look face-planted" report: `EnemyAnim.walk` was called ONCE at build, so the run looped forever — including while the enemy stood still fighting. A run leans the torso 20-30° forward; on a body covering ground that's right, on a stationary body it reads as falling over. Fixed with `EnemyAnim.setMoving(rig, moving)` (idle track + change-guarded, free to call at frame rate) driven off `fighting` in the march loop. Verified: Noob 29.8° moving → **0.1° standing**. Every enemy needs an `idle` clip in its config.

**PICK LOCOMOTION CLIPS BY MEASURED TORSO PITCH.** On an anchored-root rig the animation cannot move the enemy, but it still rotates the TORSO about that root — so a lunging clip makes the body look face-planted while the root marches upright. Measure before choosing: clone the rig, play each candidate, sample `root.CFrame:ToObjectSpace(torso.CFrame)` pitch over the cycle. Results: harvested "Run" `131449087454809` = **31° pitch, −0.36 Y** (face-plant); stock R6 run `180426354` = **0°**; harvested Walk = 6°; ZombieWalk = 4° (why the zombie always looked right). Noob now uses `180426354` @ moveRate 1.1 → measured avg **0.0°** in live raids. When auditing, sample pitch ONLY while locomotion is the *sole* playing track — punches/flinches legitimately lean 24-25° and will poison a naive "worst pitch" reading.

**Companion bug (mine):** `EnemyAnim`'s handle cache was WEAK-keyed by rig — the wrapper got GC'd, the entry vanished, and attack/hurt silently found nil (the walk survived only because the engine held the playing track). That's why "attacks never played." Strong table + manual prune. Same weak-table trap as PlateController. Also: preload every clip at boot (`ContentProvider:PreloadAsync`) or a one-shot played before its asset streams in runs at weight 0 = invisible.

## Sound gains (2026-08-11)
Final volume = `SoundConfig.volume × SoundPlayer.GAIN[name]`. Pop was `0.50 × 0.52 = 0.26` — quieter than the ambience (0.22) — which is why splits sounded silent even though all three calls fired correctly (verified by instrumenting `SoundPlayer.play`). `GAIN.Pop = 1.0` → 0.50. Edit-mode store now plays **Steal's Delete** (`127768050243969`), not Pop.

## The floating-baby bug (found 2026-08-07)
IdleController's `brain.base` was `4*Scale` ignoring Level/Growth — a baby's invisible cube breathed back to ADULT size and the bottom-lock hoisted the welded small visual into the air. Baseline must be `4 * Scale * sizeFactor(Level, Growth)` and the rebuild key must include every size input.

## ONE SIZE LAW, NO LOCAL COPIES (the "rolled slimes land tiny" bug)
FeedController's client heartbeat had its OWN growth-blend formula (`MinVisualScale + …*growth`) and `ScaleTo`'d every slime by it. The day levels landed (adults carry Growth=0), that stale copy shrank every full-grown slime to baby scale — while IdleController fought the cube back to 4, so the CUBE read full-size and only the visual was tiny. Symptom of two authorities: `GetScale()=0.45` with `body.Size=4`. Law: any code that sizes a slime calls `Scale * SlimeQuery.sizeFactor(Level, Growth)` — never a local formula. Also: **seat by the CUBE, never GetBoundingBox** (hats/tails stretch the box and hoist the slime) — fixed in SlimeFactory.seat AND FeedController's reseat.

## Other 2026-08-07 session facts
- Nameplates: Montserrat black (`alt = true` in Text.make), exactly two labels — name + "Lv N" — and UIListLayout needs `SortOrder = LayoutOrder` explicitly (default sorts by NAME; "LevelLine" < "SlimeName" put the level on top).
- Anim damping: VisualController `SQUASH_FOLLOW = 0.6`, `BREATH_DEPTH = 0.018`, Idle.BreathDepth 0.028 — Eriol wants "a tiny smooth bounce", skinned meshes amplify.
- `simulate_mouse_input` mouseDown+mouseUp (NOT click) actually presses world ClickDetectors — first way found to test the podium end-to-end.

## THE SCROLL LAW (recurring across games)
`AutomaticCanvasSize.Y` **cannot see children whose height is Scale** — scale resolves against the canvas, the canvas needs the children's size, circular, engine gives up, list never scrolls. Cure every time: rows get **pixel Offset heights computed from the scroller's real width** (`width * 0.98 / aspect`), destroy the template clone's UIAspectRatioConstraint, zero CanvasSize, recompute on AbsoluteSize change. Same fix as stop the raiders' weapon grid.

## Other working recipes here
- Podium launch landing: re-roll `PlotService.RandomSpot` up to 12× rejecting spots inside the podium's bounding-box radius + 4 — or the winner arcs straight back onto the stage.
- Whiff = screenshake ONLY. Ground dust on a miss reads as "something happened". The full burst plays off the server's split event.
- Ground effects grammar: two dust layers (sharp puff w/ `Drag=4` + slow roll), shards stagger 0–50ms and FADE while sinking, droplets ease OUT (`1-(1-a)^2`); everything wears the floor's sampled colour, never the variant's.
- Trees (`workspace.Decor.OuterRing`, 120 pines): HSV brighten `v*1.45+0.06, s*0.92` + per-PART random MaterialVariant Weld/Universal.
- Tutorial beam texture (Steal + stop the raiders both): `http://www.roblox.com/asset/?id=6399401493`, TextureMode Static, Length 5, Speed −2, Width 2/2, LightEmission 0.7, CurveSize0 6, target in Attachment0 ([[guide-beam-recipe]]).
- Raid topbar: `RaidActive` plot attribute → only Stop visible; Home/Shops/Start return when it clears (HudController `applyRaidChrome`).

- Podium reel: seat items by CURRENT scale each frame (`seatAt`), roster filtered to Models (the library also holds an Animations folder + ThumbnailCamera). Launch finale runs INSIDE the flight loop at alpha≥1 (a parallel task.delay raced the last spin frame → upside-down landings) and spins whole turns.
- **FX kill switches (TEMPORARY, Eriol asked 2026-08-07): `SlimeConfig.Fx.GroundFx` and `.Shake` are `false`** — flip both true to restore dust/crater/droplets and camera shake.
- Ring trees: green leaves = 58,125,21 (Eriol's pick), orange = fromHSV(30/360,.83,.58); variants randomized Weld/Universal per part.

## Audit findings (2026-08-07, full-game pass)
- **BOOT LISTS HAD DUPLICATES**: EconomyService twice in server ORDER = two payout loops = DOUBLE INCOME every tick; FeedController twice in client ORDER = doubled feed FX. Audit the ORDER lists after every port.
- Reel silhouette ghost: playLaunch's bin-clear sat BELOW the body checks, so a slow-replicating slime left the black winner standing forever. Clear-first off `data.plot` + a 3s self-destruct on the winner flick.
- Tutorial was broken twice over: `countFood` read attribute `Food` but tools carry `FoodId` (berry step never completed), and the step-6 pointer hunted a button named "Buy" when the row button is "Cash". Also now gated once-per-profile (`profile.tutorialDone`; `!tutorial` replays).
- `SlimeQuery.podiumZone(plot)` is the podium no-go circle — checked by idle hop clearance, split landings, AND the separation pass (podium = immovable body, double push).

## Settings + Topbar (DONE 2026-08-07)
- `SettingsService` (server ORDER): profile-backed toggles mirrored to attributes `SetSfx/SetPlates/SetMotion/SetShake`, `SaveSettings` + `RedeemCode` remotes, codes table (split=250, single-use via profile.codes).
- `SettingsController`: wires Holder rows 1-4 (Sound/Nameplates/UI Motion/Screen Shake) + row 5 Codes; optimistic paint, attribute echo confirms; sole writer of `SoundPlayer.Muted`.
- `TopbarController`: TopbarPlus icons (settings 70977068637719 / invite 120623411385668 / group 121900435268222, GROUP_ID 275563434); settings icon syncs to the panel by watching frame.Visible; `NotifyController.push(text, kind)` is the toast API.

## The overnight build (2026-08-07, all verified in playtest)
- **THE WANDER LAW**: wandering was client-only, so the server measured every range against a ghost at the landing spot — THAT was both the feed snap-back and "10% of feeds land". Now `WanderService` (server) commits every hop as truth + stamps a `Hop` Vector3 attribute; IdleController is presentation-only (draws the arc, one damped `Spring` per slime for ALL squash, clamped 0.88–1.12 mild). Never let the client decide where an NPC is.
- **Template cubes**: pack-rig dressing REMOVED from SlimeFactory (pack stays in ReplicatedStorage.SlimeModels for the reel + the commissioned models later). Live slimes = variant-coloured cube + Face gui.
- **Feeding forgiveness**: FoodController targets by cursor RAY with a 3.5-stud halo; nearest bid wins.
- **RaidService**: RaidSpawn/RaidGoal parts per plot (goal on the podium side, spawn opposite), 4 block enemies (zombie/speedster/brute/flyer, minWave staggered), waves scale off colony count + avg level, slimes auto-attack (Damage attr, "attack" SlimeFx lunge), raiders knock slimes out (InactiveUntil, 45s), goal breach = raid over, Stop remote = called off; bounty coins + `profile.waves` + Waves attr. RaidController = health bars on raiders.
- **Upgrade tree**: density chain repurposed → Rich Diet (food discount, multiplier in `Values.density`, wired into FoodShopService.onBuy). All other chains still live.
- **LeaderboardService**: workspace.Leaderboards Money/Waves/TimePlayed, OrderedDataStores (LB_Money/LB_Waves/LB_Time), 120s refresh, paints SurfaceGuis; also owns `profile.minutes` (1/min).

## Second overnight pass (2026-08-08, verified)
- **THE WEAK-TABLE LAW**: NEVER weak-key a cache by Instance in Luau — with only weak refs the userdata WRAPPER is GC'd each cycle, the cache reads empty, and adopt re-runs (19 stacked nameplates per slime; also reset every idle spring/think = "bot-like" motion). Strong table + `if not key.Parent then cache[key]=nil` sweep, always. Fixed in PlateController/IdleController/WanderService/RaidController.
- Nameplates "missing" had a second cause: the user's own saved `plates=false` setting (reset to on).
- Billboard offsets must be refreshed per tick from CURRENT body size (adopt-time offsets clip after growth).
- `!tutorial` dead because Player.Chatted doesn't fire under TextChatService → real TextChatCommand `/tutorial` + `!tutorial` alias + legacy fallback + existing-player hook.
- Raiders wear Steal's harvested minion rigs (`ReplicatedStorage.RaiderModels`: Henchman/Sniper/Bruiser/Archer/Gunman/Swordsman/Hammerman/Sorcerer/Cannon; scripts+humanoids stripped): RIG_FOR maps enemy→rig, block fallback stays; placeRaider pivots the whole model.
- Roster = 60: 16 authored + 44 generated from unused pack names (alphabetical for determinism, log-spaced odds, golden-ratio hues); stats now RARITY-based (`6*rarity^0.36` dmg, `45*rarity^0.34` hp), tiers spread over Count.
- AI: heading momentum (70% keep + wobble), owner-curiosity hops (30%, 7-22 studs), naps; client turns INTO jumps (rotFrom lerp).
- BoostService (`Boost_<key>`/`BoostEnd_<key>` attrs, welcome 2x luck 10m) + BoostsController (gui.Boosts rows + countdown, authored placeholder chips hidden); podium roll finally consumes luck upgrade × boost (was hardcoded Roll(1)); code `lucky` = 2x luck 15m.

## Tutorial v2 (2026-08-08, verified end-to-end)
Rebuilt on stop-the-raiders' exact architecture: EVENT-DRIVEN bumps (services expose OnRolled/OnSplit/OnBought/OnFed/OnStarted; bump() counts only the CURRENT step's key), state+run-token cancellation, pcall'd prechecks shown-then-ticked (1.1s), pacing constants (SETTLE 3.5 / AFTER_WELCOME 4.5 / CELEBRATE 1.6 / BETWEEN 2.6), toasts for happened vs quest attributes for to-do, TutorialDone is a COUNTER so replay confetti re-fires, restart debounced 5s + clears profile.tutorialDone. 5 steps: roll → split → 4 free berries (enter/leave sets TutorialFreeFood) → feed → Start. Client: glowFor/targetFor/pointerFor per step, pointer parks bottom-right corner with drift + per-frame origin math + actuallyOnScreen walk (berry step has beam AND pointer but the panel-visibility walk keeps them exclusive), !tutorial via client OnIncomingMessage → Remotes.Tutorial "restart" (Chatted is dead under TextChatService). TRAP FOUND: put service hook fires BELOW branch forks — OnBought sat in the mint-only branch and merged (stacked-tool) purchases never counted.

**Why Eriol saw NO quests and NO toasts (three stacked causes, all fixed):**
1. My own verification runs set profile.tutorialDone=true on THEIR save — the walkthrough never started for them. Never complete a tutorial on the real profile while testing; reset the flag after.
2. The catch-up path for already-seated players checked DataService.Get without the profile-load wait loop — at boot the profile is still loading, nil read → silent skip. Catch-up must wait like the join path.
3. **THE INVISIBLE BANNER**: the authored GUI.Quest ships with TextTransparency=1 AND BackgroundTransparency=1 — the quest "showed" as clear air. TutorialController now force-unfades it in code at boot (dark card 0.25, white text, green fill). LAW: when a runtime system adopts an authored frame, normalize every transparency in code — attribute-level verification says "working" while the player sees nothing; screenshot the actual screen.

## Enemies v2 (2026-08-08)
- **stop the raiders IS open now: place:98278279155020** (PYL 103237268662120 open too but has no unit folders — its units live on as Steal's Minions). Harvested StR's real `EnemyTemplates.Zombie` (R6 rig + AnimationController) into RaiderModels; zombie kind wears it now.
- Roster = 6: zombie(Zombie rig)/speedster(Archer)/brute(Bruiser)/flyer(Sorcerer)/gunner(Gunman, wave 5+)/warlord(Hammerman mini-boss, wave 6+, 420hp).
- Combat = StR doctrine: ENGAGE OR MARCH (raiders stop and face what they fight, resume after), threshold PAIR (disengage at range×1.35), REACTION 0.35s before the first blow. Verified live: wave 1 zombies spawned in rigs, fought, died; wave loop advanced; breakthrough ends the raid.
- StR also has WeaponModels (Bat/Machete/etc.) — future: arm the raiders.

## Enemies v3 — armed + animated (2026-08-08)
- **RigAnim module imported verbatim from StR** (`ReplicatedStorage.RigAnim`): the whole NPC animator — Idle/Walk/Run/ZombieWalk/Punch1-3/BowIdle-Run-Shoot/Hurt(directional)/KnockedOut, shared Animation carriers (the weight-0 GC trap already solved inside), Adopt/Set/Punch/Shoot/Hurt/Die API. Adopt needs the AnimationController as a DIRECT child — pass the rig, not the raider model.
- **THE T-POSE LAW: Motor6Ds only animate UNANCHORED limbs.** Raider rigs now: limbs unanchored+massless, rig root WeldConstraint'd to the anchored proxy cube, PivotTo carries the pair, server-side Animator tracks replicate on their own. Verified live: tracks playing, walk cycles visible.
- `WeaponModels` imported from StR (all melee + NpcGuns folder). Weapons weld to the hand (bows LEFT hand, rest right, butt-in-palm grip); Folder-valued WEAPON_FOR entries pick a random child (gunners get random guns).
- Roster = 8: zombie(fists,ZombieWalk) / brawler(Henchman,fists) / speedster(Swordsman+Dagger,fast) / archer(Archer+HeroBow,ranged→Bow set) / brute(Bruiser+SpikedClub) / flyer(Sorcerer+Staff) / gunner(Gunman+random gun,ranged) / warlord(Hammerman+Sledgehammer). Swings=Punch/Shoot on the attack tick, flinch=HurtFrom on being hit, death=Die() collapse then destroy 0.9s later (state.dead gates march/swing/targeting).
- PYL has NO speedster/flyer MODELS left, but **the specs live in PYL's LairConfig** (place open): Speedster "Kinetic Rogue" = neutral R6 recoloured (arms primary 64,236,255 lerp-white .28, legs secondary 132,92,255 lerp-black .48, torso/head 31,44,78), fists, blitz (never two swings on one victim), slowImmune; Flyer "Sky Sentinel" = low altitude, laser beams, 220,120,200. Ported v4 (2026-08-08): speedster = recoloured Zombie rig + blitz retarget; flyer = fly 2.2 + `laser=true` (SlimeFx "laser" kind → neon bolt in SlimeClient); per-kind `reach` overrides (ranged standoff 16); NEW **marauder** kind = random rig (MARAUDER_RIGS) + random Tool ("ANY") from the StR rack; slimes converge on raiders during RaidActive (WanderService defence bias beats curiosity, >6 studs stop gap). StR WeaponConfig references per-weapon player anims only in a comment ("bat-era anims from steal", swing 139916702931926 idle 111900857073886) — future: dedicated weapon-swing anims per weapon instead of the punch set.

## Backpack / storage (DONE 2026-08-08, verified end-to-end)
- BackpackService: `profile.storage` array {v,l,w,s}, mirrored to client as ONE JSON attribute `StorageJson` (no display remotes); StoreSlime validates own-plot+not-Busy, cap 50; UnstoreSlime validates capacity like the podium, spawns at a clear pad spot (podiumZone-aware) and fires SlimeFx `drop` → the OLD DropController sky-fall (play(slime, groundY)), server owns Busy for 1.5s.
- Edit tool: minted in ToolService (attribute `EditTool`, neon cube handle); BackpackController = edit mode (ray-halo pick like feeding + blue hover Highlight + click stores) + the shelf (Template rows: Name/Level labels via FindFirstChild — NEVER row.Name, that's the property — and Button unstores by index). Backpack Holder uses the weapons scroll law with PIXEL cell height.
- Tutorial v3.1: persistent hint pill (shows QuestText whenever the banner is hidden OR slid off-screen `AbsolutePosition.Y < 0` — chrome slides move Position, not Visible); **spotlight cutout** (Eriol's trick: frame + UICorner + black UIStroke thickness 1000 transparency 0.5 = dimmed screen with a hole over the button), positioned per-frame with the pointer's measured-origin maths (siblings share origin); pointerFor resolved EVERY frame (berry step: Shops top button until Food panel opens, then the row's Cash).
- Marauders: neutral Zombie rig + BANDIT block (charcoal torso 52,54,62, night legs, masked head 92,94,104, random accent arms from MARAUDER_ACCENTS) — no more borrowed minion rigs.

## Raid combat v5 fixes (2026-08-08, verified)
- **StR's `Rig:Hurt(from)` takes the attacker POSITION** (it calls HurtFrom itself) — passing HurtFrom's string result crashed the whole wave loop (RigAnim:137), which froze every raider mid-march with anims looping ("walking in one place"). One bad Hurt call = the entire raid dead.
- Raiders raycast their ground per step (groundAt in the wave loop, excludes Raiders+Slimes); the spawn part's height is not ground truth. `Dead`-attribute guard + `continue` skips collapsing raiders.
- **Hammer hits raiders**: HammerController's sweep includes the plot's Raiders folder; SplitService.onSplit forwards `Raider`-attributed models to `RaidService.PlayerHit` (34 dmg, reach 16, death marked via model attribute because the wave's live list is loop-private). Verified 64→30.
- Boosts = the AUTHORED chips (LuckBoost/CashBoost/FriendBoost/Premium, each Frame>Button>Boost label) — never runtime-built rows; premium +10% and friends +25%/each stack into EconomyService's one multiplier line.
- Backpack grid: authored scale cells LOOKED safe with AutomaticCanvasSize only because the canvas never outgrew the window (few items). **CORRECTED by the Index (2026-08-08): scale inside a ScrollingFrame resolves against the CANVAS — with an auto-growing canvas that's a feedback loop and the grid mangles.** The full law: convert the authored design to PIXELS measured off the window (cell height = authored Yscale × window.Y, padding likewise), and take the COLUMN COUNT as a stated design fact (Index = 5 per row), never derived — the page's UIScale child poisons any computation from cell scales. Width = (window.X − gaps×(cols+1) − scrollbar 8px)/cols. Eriol's law: NEVER change how many fit per row or the template look; only convert units.
- Tutorial: hint pill bottom-centre (white/black-stroke, not mint), spotlight stroke 10000, step-4 Home-button pointer when >40 studs from the plot spawn.
## Exclusive Shop (DONE 2026-08-08, verified)
- `MonetizationConfig` (SlimeShared): Passes VIP/DoubleCash/DoubleLuck + 4 coin packs + StarterPack/2, Bundle1/2, ServerLuck — **all ids 0 until Eriol creates them on the dashboard**; id-0 cards render but Buy says "isn't on sale just yet". Cards table maps authored section/child → entry.
- `MonetizationService`: pass ownership → `Pass_<key>` attributes (join check + live prompt-finished), THE ProcessReceipt (dedupe by receipt PurchaseId in buyer's profile.receipts — the gifting law applied early), ServerLuck sets `workspace ServerLuckEnd`.
- `ExclusiveShopController`: wires every card, OWNED state, gift buttons hidden until GiftService port, themed pass copy (2x Coins / slime-flavoured info), Server Luck countdown.
- Consumers: EconomyService income line ×2 DoubleCash ×1.25 VIP; Podium roll luck ×2 DoubleLuck ×2 ServerLuck.
- **SCROLL LAW, final form**: a scale-authored ScrollingFrame's children were designed against the AUTHORED CanvasSize depth (Shop shipped 4.5 windows deep) — convert Y through `scale × window.Y × designDepth` (read CanvasSize.Y.Scale BEFORE zeroing it). Without designDepth everything squashes to 1/depth of itself.
- **Eriol's shop laws (2026-08-08)**: the Shop frame's authored properties are LAW — its fixed 4.5-window canvas + scale children render correctly NATIVELY; ExclusiveShopController touches CONTENT only (every code "fix" squashed it). Auto-Roll pass BUILT (4th pass, card 5/3, loop in PodiumService through the real onClick, paused during tutorial); Mega Colony REJECTED as pay-to-win — don't re-suggest stat-wall passes.
- `BadgesService`: 5 badges (Welcome join / Tutorial finish / FirstWave / Waves50 / Waves100), ids 0 pending dashboard, profile.badges dedupe, pcall'd AwardBadge, hooks in TutorialService.finish + RaidService wave counter.
- Tutorial hardening: RaidStart refuses while TutorialStep < 5; BackpackService store refuses during any tutorial step; AutoRoll skips tutorial players.
- Upgrade-tree hex images: told Eriol 512×512 transparent PNG, hex ~480px point-to-point, same orientation as current sprites.
- Gifting LIVE (lean rail, 2026-08-08): GiftProducts twins in config (ids 0), `GiftIntent` remote declares recipient BEFORE the prompt, receipt grants pass to recipient + persists in recipient's profile.giftedPasses (refreshPasses re-applies on join); recipient = NEAREST other player MVP (full picker later). FoodProducts (berry/loaf/roast/cake, ids 0) → FoodShopService.Grant; food Robux buttons always visible, id-0 → polite notify. Shop Buy buttons: Title AND its Double child must BOTH be set (setText) or old text ghosts. Hexes from UpgradeTree.rbxl: all 3 states = rbxassetid://78177596646611. Raid: SLIME_ATTACK_RANGE 14, defence hop is FORCED (hop=true) when a raider's near.
- **DASHBOARD IDs NOT CREATED YET** — Eriol asked me to create passes/products in the browser Creator tab; deferred (needs its own session): 4 passes + 4 gift twins + 4 coin packs + 5 products + 4 food products, then paste ids into MonetizationConfig + BadgesService.Ids (5 badges).
- **find_and_replace scriptPaths TRAP re-confirmed**: it can hit a DIFFERENT file sharing the anchor text (FoodShopService.Grant landed in TutorialService via the identical berryCount tail). Always check the changes[].name in the result.

## Index (DONE 2026-08-08, verified)
- Plan: 250 slimes = modeller's 50 × 5 mutation families (normal/red/green/blue/golden, names not final). Page 1 = normals (first 50 of the sorted roster); pages 2-5 locked ??? placeholders until mutations exist.
- `IndexService`: discovery ledger — `Record(plot, variantId)` called from **SlimeFactory.spawn** (the one door: roll/split/restore/unstore all count), profile.index → `IndexJson` attribute.
- `IndexController`: builds 50 slots per page from the authored Template (locked = black ImageColor + ???/???; unlocked = white + name + "1 in N"), scroll law canvas-only, buttons 1-5 → UIPageLayout:JumpTo, selected button cue via TextTransparency, **CurrentPage watcher** so swipes count, `current` survives close → reopen restores last page (verified: jumped to 4, closed, reopened on 4). Progress label "%d out of 250 slimes found".
- The Template's label child is named "Name" — reach it with FindFirstChild ONLY (row.Name is the instance name property).
- Tutorial spotlight now GLIDES between targets (exponential smoothing on a spotRect, snap on first show; stepPointer takes RenderStepped's dt).

## 2026-08-15 fixes (all verified by measurement, none playtested live yet)

**THE SAVE BUG (colony lost on leaving, reported live).** Two defects, both in the write path. `profile.slimes` is written ONLY by PlotService's `BeforeSave` hook, and (1) `BindToClose` called `save()` directly, never `release()`, so the hooks never ran and a shutdown wrote whatever colony was loaded at JOIN; (2) the hook never called `MarkDirty`, so an autosave with a clean flag returned before writing anything. Fix: `runBeforeSave()` now runs inside `save()` itself, **before the dirty check** (declared above `save` -- locals do not hoist), so every durable write carries a current colony. The hook marks dirty only when a colony SIGNATURE changed (variant/level/growth/scale per slime); **position is deliberately excluded** or wandering would dirty every profile on every autosave and throw the optimisation away.

**KNOCKED-OUT SLIMES ATTACKED.** `combatSlimes` is rebuilt every `SLIME_SNAPSHOT_TICK` (0.1s) but slimes swing every `SLIME_ATTACK_TICK` (0.9s), and the attack loop checked body/target/range but never `InactiveUntil` -- so a slime downed inside that window still swung. Intermittent by construction. Added `canFight(slime)` and asked it at the moment of the swing AND at raider target acquisition. Same doctrine as the hammer hitbox: **a cached list is a performance shortcut, never the authority.**

**THE SCROLLSIZING DESIGN-DEPTH LAW (global leaderboards "scaled tiny").** A child's Scale inside a ScrollingFrame resolves against the CANVAS, so a frame authored with `CanvasSize.Y.Scale = 5.5` has rows written as a fraction of THAT. `ScrollSizing` resolved every scale against the window alone, so leaderboard rows rendered **11px on a 600px board (1.8%) instead of 59px (9.9%)**. Now captures the authored depth and multiplies every Y scale conversion by it, **remembered as an attribute** because `fit()` rewrites CanvasSize to pure pixels and a later bind would otherwise read 1 and squash them again. Frames with no canvas scale get 1 and are unchanged. Also fixes **Shop (4.5 deep)** and **Hammers**, which ShopController binds and which had been silently squashed the same way.

**COMBAT REWORK (rolls were fodder).** Measured: a level-1 roll is downed in TWO hits from wave 10 onward and never improves, so late-game rolling actively worsened your defence. Two changes: (1) **a colony floor on the roll** -- a pull never arrives below HALF the colony's average level (the rarity tier roll still stacks on top). Self-balancing and tutorial-safe: a new colony averages 1, so the floor is 1 and the opening is untouched; and since only feeding lifts the average, rolls at half of it always pull it back down. (2) **the enemy rubber-band halved**, `avgLevel * 0.08 -> 0.04` -- at wave 20 a colony going from average level 1 to 30 used to raise incoming damage 59 -> 100, eating most of what levelling bought. Result: a fresh roll goes from 2 hits to 4-5 in the band where it matters. Deep waves (30+) still floor everything at 2 because slime HP is LINEAR (+20%/level) against exponential raider power -- that remains the real long-term ceiling, and the tree still has **no defence stat**.

## THE UPGRADE TREE GROWS ITSELF (2026-08-15)

**Endless chains now spawn a real hex per level** instead of re-labelling one tile. The old `effectiveNode` made a chain's LAST authored tile quietly become "Income Lv 7", then 8, then 9 -- so you clicked the same spot forever, the tree LOOKED finished, and buying felt like pressing a button rather than advancing.

- `UpgradeConfig.TailCoords(key, level)` hands each tail level **its own cell**, claimed by the exact rule authored nodes use (preferred side, then around the RING, then `nearestFree`), memoised and registered in `occupied` so later tails route around earlier ones. `NodeFor` returns those coords instead of `base.coords`. Verified: income6..11 march outward at (0.40, -4.95) -> (0.40, -9.45), **0 collisions across 36 authored + 24 generated cells**, coords stable across calls.
- Controller builds tiles up to `owned + 2` on every repaint, so a purchase spawns its successor in the same pass and there is always the next hex plus one hint. One new hex per purchase, verified.
- **`tailCoords` counts the ladder top INLINE rather than calling `topOf`** -- `topOf` is a local declared further down the file and Lua locals do not hoist, so calling it from above resolves to a nil global. Same trap as [[lua-scope-and-rename-law]].
- **`bindTile` is forward-declared** at module level and assigned later: `buildTailTile` must call it but sits above it. A hex nobody can click is worse than no hex.
- **The `∞` marker is gone** -- it existed to say "this continues" when only one tile was drawn. The map says it now, and the glyph was non-ASCII smuggled in as byte escapes.
- **CRASH FIXED IN PASSING:** `playOpenAnimation` did a raw `UpgradeConfig.Tree[id]`, which is **nil for a generated tile**, and `layersOf` indexes `node.id` on its first line. Every raw `Tree[id]` lookup must be `Tree[id] or NodeFor(id)`.

**THE PADLOCK IS ART, NOT A CHARACTER.** It was an emoji pasted into the cost TextLabel -- wrong twice: a glyph in a text run renders at whatever size the font gives it and is at the mercy of font fallback, and the cost row is the wrong place to say "you cannot buy this at all". Now a real `LockIcon` ImageLabel beside `Icon`, **42% larger** than the icon it replaces, using the game's own padlock (`rbxassetid://111971911336252`, the same asset the Premium chip uses -- consistent and known to load). The lock REPLACES the icon rather than overlaying it; at hex size two stacked symbols are mud.

## Open
- Backpack functionality; Hammers frame will need the scroll law when populated.
- Restore the FX switches (`SlimeConfig.Fx.GroundFx/.Shake`) when Eriol says so.
- Client food prices don't show the Rich Diet discount yet (server charges it correctly).
- Raid balance is first-pass: wave 1 = 4 zombies vs a 5-slime colony leaked one.

Related: [[studio-edit-persistence]] (the edit/verify traps that bit this project twice), [[mutation-formula]] (why this game), [[success-formula]].

## Catch-up level + territory bound (2026-08-21)

**THE COMBAT LAW THAT INVALIDATES MOST BALANCE INTUITIONS: nothing one-shots a slime, ever.**
`RaidService` ~line 861: `hitsToDown = clamp(2 + (level-1)*0.25, 2, 12)` and
`incoming = min(raiderDamage, maxHealth / hitsToDown)`. Past roughly wave 10 that clamp is what
BINDS, so survival is set by LEVEL ALONE and the wave drops out entirely. A "downed" slime is not
dead either -- health resets and it returns after `KNOCKOUT_SECONDS = 15`. So a level 1 slime at
wave 40 is not erased; it costs you UPTIME (2 hits vs a veteran's 12) and DAMAGE. Never balance
this game as if slimes die.

**Why a health-matching catch-up formula is impossible.** Raider damage = `entry.damage * power`,
`power = (1 + (w-1)*0.12 + avgLevel*0.04) * 1.025^(w-1)` -- EXPONENTIAL. Slime health is LINEAR in
level (+20% each, 10.8x at the Lv50 cap). Solving "survive 3 unclamped hits" saturates at Lv50 by
about **wave 44**, i.e. every roll arrives maxed. Price catch-up in HITS-TO-DOWN, never in health.

**What shipped.** `SlimeConfig.Catchup = { StartWave 8, LevelPerWave 0.26, MaxLevel 25,
BestFraction 0.5 }`, consumed in `PodiumService` where the old floor was. The old floor was
`floor(best * 0.5)` off the colony's BEST slime -- correct but incomplete, because a colony can
itself be all Lv1: auto-roll all night with nothing fed and `best` stays 1, floor = 0, every pull
is Lv1 however deep the run. It never knew what difficulty you faced. Now
`floorLevel = max(floor(best*0.5), waveFloor(highestWave))`.
Measured: wave 20 -> Lv4, **wave 39 -> Lv9**, wave 60 -> Lv14, wave 100+ -> Lv25 (cap).
A fed Lv50 veteran keeps 12 hits and ~2x the damage of the best possible roll, so feeding stays
ahead. Untouched below wave ~14.
`profile.highestWave` is written ONLY on a wave survived ("wave survived: it counts"), persisted
and monotonic -- immune to dipping into an absurd wave and dying.

**Split babies need no catch-up.** `SplitService` already does
`childLevel = max(0, floor(parentLevel/2))` -- progress is handed DOWN, not lost. As rolls get the
wave floor, splits inherit from stronger parents automatically. Forcing a floor here would break
the split-shrink economy and the baby-growth fantasy. Lv0 still gets 2 hits (the clamp floors at 2).

**WanderService already had density-aware territories**; what it lacked was a HARD BOUND.
`share = sqrt(padArea/colony)`, `radius = clamp(share*0.6, 5, Idle.WanderRadius)` gives
1 slime -> 26, 25 -> 10.4, 50 -> 7.4, 100+ -> 5.0. The `pull` blend only BIASES homeward -- at
pull 0.5 half the heading is still wander, so drift is slow, one-directional and cumulative, which
is how a spread colony becomes one clump an hour later. **Steering shapes the average; only a bound
shapes the worst case.** Fix: a test at the top of `clear(candidate)` in `pickTarget` rejecting any
hop that LANDS outside `radius` of `brain.home`.
THE ESCAPE VALVE MATTERS: the condition is `out > radius AND out >= distance`, not just
`out > radius`. A slime is legitimately outside its territory whenever its slot index shifts (the
colony count changed) or a raid shoved it. A bare bound would reject every candidate and freeze it
forever; allowing any hop that CLOSES the gap walks it home over a few thinks. `clear()` returning
false for all 6 sweep angles is already safe -- `pickTarget` returns nil, "boxed in: stay put this
think".
Still open from the plan: "extremely large colony -> fewer hops" (a think-interval change) was NOT
done; only the spatial bound.

## Cash-drop receipt + the hop-jitter fix (2026-08-21)

**THE JITTER BUG, and it is a replication-ordering trap worth remembering.**
`WanderService.commitHop` writes `body.CFrame` and THEN sets the `Hop` attribute ("truth teleports;
the Hop attribute is the client's cue to draw the arc"). Both replicate in the SAME batch, CFrame
first. So `IdleController.startHop`, which fired off the attribute change and read
`body.Position` for its arc origin, was reading a body ALREADY AT THE DESTINATION -- `from == to`,
a zero-length arc, so the slime snapped and bobbed instead of hopping. That is what "lost their
smooth animation / moves around roughly" was.
Fix: take the origin from `brain.restAt` (refreshed from the body every grounded tick, 20Hz near /
12Hz far) instead of the live position, guarded by `STALE_REST_LIMIT = 12` -- a real hop is only
1.4-4.4 studs (HopReach 3.4 x 0.4..1.3), so a larger gap means restAt is stale (slime was beyond
MAX_ANIMATE_RADIUS and got no grounded ticks) and the live position is safer.
GENERAL LAW: **if the server teleports truth and fires a separate "draw it" cue, the client can
never read the current transform as the animation's START.** Cache the previous one.
Ruled out first: my territory bound is NOT the cause -- Monte-Carlo says it rejects 7-36% of single
candidate angles but the odds all 6 sweeps fail is ~0.22% even at the tightest radius (5.0).

**Cash on kill ALREADY existed** -- `EconomyService.add(player, reward, "RaiderDefeated", ...)` at
two sites in RaidService (slime combat loop ~2010, hammer kill ~2196). Reward is
`floor(raider MaxHealth / 3)`. What was missing was only the visible receipt.

**The coin burst is PURELY COSMETIC and that is the whole design.** The money is banked before the
remote fires, so a dropped packet costs a visual and never money, there is no pickup to spoof, and
"what if they never walk over it" answers itself. Auto-collect is tidy-up, not payout.
Server: `dropCashFx(player, raider, reward)` in RaidService, **FireClient not FireAllClients** --
six plots raid at once and nobody wants five other colonies' coins on their screen.
Client: `cashDrop` handler in `SlimeClient`'s `handlers[data.kind]` dispatch table (NEW KINDS MUST
GO IN THAT TABLE or the dispatcher warns and drops them). Four beats: burst (ballistic arc +
tumble + Trail) -> rest (bob, trail off) -> attract (within 14 studs or after 6s, accelerating so it
reads pulled not dragged) -> collect (`SoundPlayer.play("Pop")`, destroy).
Coins are invisible Parts; the visual is a `BillboardGui` + `ImageLabel`. **Cash icon is
`rbxassetid://113796826221922`.** Count = `clamp(2 + floor(sqrt(reward)/3), 2, 7)` -> 3 coins for
trash, 7 for a boss. ONE Heartbeat loop drives every live coin, not a thread each -- a big wave
drops dozens at once.

## Knockouts now last the whole raid (2026-08-21) -- the Be The Final Boss model

Eriol found how BTFB does it: **a unit knocked out in a raid stays out for THAT raid and rejoins the
army when the raid ends.** Split a Slime already had 90% of this -- `InactiveUntil` on the slime,
and a knockout was already documented as "a TIMEOUT, never a death: your slimes grey out and sit the
fight out, they are never taken from you." Only the timer changed.

**What changed in RaidService:**
- `KNOCKOUT_SECONDS` 15 -> `24*60*60`. It is a **SENTINEL, not a duration** -- `clearCombatSlimes`
  wipes `InactiveUntil` on raid end, so nothing ever waits it out.
- `clearCombatSlimes` (only ever called from `stopRaid`) now clears `InactiveUntil` AND restores
  Health to MaxHealth. That IS the "they come back to the army" half.
- **WIPE ENDS THE RAID** -- new check in `landHit`: last conscious defender goes down -> `stopRaid`.

**WHY THE WIPE RULE IS MANDATORY, not optional.** The file already warned that a 45s knockout caused
a death spiral -- "a late raid looked like a field of [INACTIVE] tags with the player standing around
unable to affect anything." Raid-length knockouts are strictly worse than 45s. The root cause was
never the duration: **the raid's terminator is PODIUM HEALTH, which is independent of whether the
colony can still fight**, so a player could sit at zero defenders with a healthy podium and wait.
BTFB never has that dead phase because there the run ends when the boss falls. The wipe rule imports
that terminator. Never lengthen the knockout again without it.

**Two Lua traps hit here, both already known to this file:**
- `landHit` is ~400 lines ABOVE `stopRaid` and locals do not hoist -> forward-declared
  `local stopRaid` beside KNOCKOUT_SECONDS, and the definition dropped its `local`. Re-adding
  `local` there would shadow it and silently restore the nil-call crash.
- The wipe reason string MUST contain `"broke through"` or `"destroyed"` -- `stopRaid` pattern
  matches on those to set `defeated`, which is what raises COLONY DEFEATED and offers the revive.

**Emergent consequences worth knowing:** EconomyService already pauses income while a slime is down,
so a losing raid now bleeds income progressively -- but the wipe rule bounds the blackout. A 1-slime
player loses on the first knockout (intended). And because `stopRaid` runs before the results screen,
a **paid revive resumes the wave with a fully restored colony**, which makes the revive product
meaningfully more valuable than it was.

## Downed slimes phase out (2026-08-21)

Companion to the raid-length knockout: a downed slime must stop occupying the plot so replacements
can be rolled mid-raid. `Downed` is a NEW attribute, deliberately separate from `InactiveUntil`
(stagger sets that too, and a 2s stagger must not fade a slime out and back). Set in `landHit`,
cleared in `clearCombatSlimes`.

Four consumers: `SlimeQuery.countOn` skips downed (opens capacity slots; shared so the HUD label and
the server's roll gate can never disagree), WanderService `separate()` skips downed (the living can
stand where they fell -- this is most of "no crowding"), the territory-radius colony count uses
`SlimeQuery.liveCount` (a half-wiped colony spreads back out), and IdleController fades the Body via
`Downed` + skips grounded animation for them (big perf win -- a bad raid downs most of the colony).

**THE EXPLOIT THIS OPENS, and the fix.** If downed slimes free capacity, you can let a 275 colony be
wiped, roll 275 replacements while they are phased out, and finish the raid with 550 bodies on a pad
tested for 275 -- straight into the documented "500-600 range where placement fell back to stacking".
So `SlimeFactory.full` now has **TWO ceilings**: the soft one is bought capacity measured in LIVE
slimes (the intended play), the hard one is `UpgradeConfig.CapacityHardCap` (325) measured in BODIES
including downed. Verified: a fully wiped 275 colony can roll 49 replacements, then it refuses.
`SlimeQuery.bodyCountOn` is the total-bodies counter added for that check.
Gotcha hit: SlimeFactory did NOT require UpgradeConfig -- `loadstring` still passed because it
resolves as a global. **Syntax-checking a new cross-module reference proves nothing; grep the require.**

## Mouse-targeted drop + the opening-wave ramp (2026-08-21)

**DROP WHERE YOU POINT.** `Tool.Activated` fires on the SERVER, which has no mouse -- so the aim
must come from the client. Sending it on the click RACES Activated and lands late about half the
time; instead `AimController` (new, registered in SlimeClient's ORDER list) publishes the aim at
12Hz **only while a SlimeCarryTool is equipped**, via the new `SlimeAim` remote. The value is always
already on the server when the click arrives.
Server: `resolveDropSpot(plot, pad, player)` in BackpackService. "Not pointing at the plot" is
answered by **CLAMPING, never refusing** -- aim 500 studs off and the slime lands on the nearest
pad edge, which is what the player meant. Two constraints in order: the pad inset 4 studs a side,
then shoved radially out of the podium ring and re-clamped. No/stale aim (>1s, gamepad, first click)
falls back to the original 12-try random scatter, so nothing regresses.
The client ray EXCLUDES Slimes/Raiders/Enemies folders -- otherwise on a crowded plot most rays hit
another slime's body and the drop lands on top of it, which is the crowding this was meant to fix.
Never trusted: worst case a forged Vector3 drops your own slime somewhere legal on your own plot.

**OPENING WAVES ARE NOW A GUARANTEED WIN** (Eriol's BTFB observation). The live curve is
`power = (1 + (wave-1)*0.12 + avgLevel*0.04) * 1.025^(wave-1)`, which **started at 1.04 and climbed
12%/wave from wave 1 -- there was never a free wave.** Added `power *= min(1, 0.45 + 0.11 * wave)`:
wave 1 -44%, w2 -33%, w3 -22%, w4 -11%, **1.0 from wave 5 on and inert forever after**.
The reasoning that matters: a first raid that goes badly teaches "raiding is dangerous, avoid it" --
the opposite of the loop. The player must SEE their slimes win before being asked to invest.
Wave COUNT curve for reference: `clamp(2 + floor(wave/4) + floor(colony/10), 2, min(4+floor(wave/6), 14))`.

## The "your data is in use on another server" kick (fixed 2026-08-21)

**NOT ProfileService** -- DataService rolls its own session lock (`profile.lock = {jobId, at}`
written via UpdateAsync). The kick text was our own.

**THE BUG WAS KICKING ON THE FIRST LOOK.** Leaving fires PlayerRemoving -> release() ->
`save(player, true)`, and that release write is a DataStore call WITH RETRY/BACKOFF -- it can take
seconds. Roblox does not hold your next join until it lands. So on any fast rejoin -- and **always
on an AfkHopService hop, which is a server hop by definition** -- the new server read a foreign
jobId stamped seconds ago and kicked instantly. The lock was never wrong; giving up on the first
read was. Now retries for `LOCK_WAIT = 12`s (`LOCK_RETRY = 1.5`, ~8 attempts); the handover
normally lands on the very next attempt and the player never notices.

**THE INVARIANT, do not break it:** `LOCK_STALE > LOCK_HEARTBEAT + AUTOSAVE`. A live session only
re-stamps its lock when save() actually WRITES, and save() early-returns on a clean profile until
LOCK_HEARTBEAT elapses -- so the true worst gap between stamps is HEARTBEAT + AUTOSAVE. Set
LOCK_STALE below that and an ACTIVE session eventually looks abandoned, a second server takes it,
and two servers write one profile = real data loss.
Was 900/300 (correct, but a crashed server locked players out **15 minutes**). Now **420/120**,
gap 210, margin 2x, worst-case crash lockout 7 min.

**Two causes used to share one message.** `attempt()` returning `not ok` is a DataStore OUTAGE;
returning `ok` with `nil` data is the LOCK (UpdateAsync's transform returning nil cancels the write
without erroring). They now kick with different text, so the message stops lying during a Roblox
outage.

Already correct, checked while here: BindToClose calls `save(player, true)` so it DOES release;
and Studio uses a fully separate store (`SlimeData_v2_Studio`), so editor testing can never lock
live data.

## funnelSessionId > 50 chars: every funnel was silently dropping (fixed 2026-08-21)

**Roblox caps AnalyticsService event field values at 50 characters.** `newSessionId` built
`UserId .. "-" .. funnelName .. "-" .. HttpService:GenerateGUID(false)`.
**THE TRAP: `GenerateGUID(false)` only drops the CURLY BRACES -- it KEEPS its dashes, so it is
still 36 characters.** With a 10-digit UserId and a name like "CoreLoop" that is 56, and every
single `LogFunnelStepEvent` call was rejected. The console spam was the visible part; the real cost
was that **all 10 funnels (CoreLoop, Progression, Raid, Monetization, Social, Merge, Food, Upgrade,
Rebirth, Storage) had been recording nothing at all.** Only "Raid" with a <=7-digit UserId fit.
Fix: drop funnelName from the id -- it is redundant, already passed as its own argument to
LogFunnelStepEvent and the sessions table is keyed by it -- and strip the GUID's dashes.
`UserId-dashlessGUID` is 40-44 chars, clamped `:sub(1, 50)` because Roblox user IDs keep getting
longer. 0 collisions in 20,000 generated ids.
GENERAL LAW: any string sent to AnalyticsService as a field value must be length-checked; it fails
at runtime, per-call, and only shows up in the server console.

**NOT our bug, do not chase it:** `Failed to load Workspace.<username>.Head.SurfaceAppearance. PBR
textures may not be visible in game.` is Roblox failing to fetch that PLAYER'S OWN avatar texture.
It names a player's character model, appears client-side only, and no amount of our code changes it.

## Knocked-out slimes shatter and leave (2026-08-21)

**MY REGRESSION, worth remembering as a class of bug.** Changing `KNOCKOUT_SECONDS` to a 24h
sentinel leaked straight into the UI: `PlateController.stepInactive` rendered an mm:ss countdown off
`InactiveUntil`, so every downed slime wore a permanent **"1439:52"**. A bad wave carpeted the plot
in stacked nameplates, health bars and timers over bodies that were still standing there.
LAW: **a sentinel value in a gameplay attribute WILL surface in any UI that formats that attribute.**
Grep for readers before repurposing a constant into a sentinel.

**The treatment now:** knockout = shatter + gone, not a label.
- `Effects.droplets(pos, 14, 4.2, body.Color)` IS the voxel burst -- cube shards in varied shades
  (some lean white, some dark, ~a third Neon), erupting with spin and easing out. Already existed,
  already respects the player's effects setting. **Reused, not rewritten.**
- `SoundPlayer.playAt("Slime", "Pop", pos, pitch)` -- note `playAt`'s FIRST ARG IS IGNORED (`_` in
  the signature); the group name is documentation only.
- Then every renderable descendant is hidden and the originals recorded for restore. Walked
  **generically** (BasePart/Decal -> Transparency, BillboardGui/SurfaceGui/Highlight/
  ParticleEmitter/Trail/Beam -> Enabled) rather than reaching for `slime.Body`, because slime
  contents have changed more than once and "nothing lingers" must survive the next variant.
- On revive a smaller 8-shard burst plays and everything restores.

**TWO ORDERING TRAPS this hit:**
1. `barsVisible` runs AFTER `stepInactive` in the sweep and sets `bar.Enabled = near` -- it re-enabled
   the bar one line after stepInactive turned it off. It now early-returns on `state.hidden`.
2. `state.plate.Enabled = showPlates` is set BEFORE stepInactive, so that one is fine (false wins).

**STAGGER MUST NOT BE SWALLOWED.** Slam sets the same `InactiveUntil` for 1-2s; vanishing a slime for
that reads as a bug. `KNOCKOUT_MIN = 30` splits them, tested off REMAINING time so it survives
KNOCKOUT_SECONDS being retuned again. Stagger keeps the grey highlight, minus the pointless timer.

## Knockout, actually fixed: TWO OWNERS was the bug (2026-08-21)

**`Downed` is the authoritative knockout flag, NOT `InactiveUntil`.** RaidService sets
`Downed = true` + `CanCollide = false` + the InactiveUntil sentinel on knockout, and
`clearCombatSlimes` clears all of it on raid end. `Downed` exists as its own flag *precisely
because* a 1-2s slam stagger also writes InactiveUntil -- a staggered slime is NOT Downed.
Readers: IdleController (fade), PlateController (plates), WanderService (separation + hops),
SlimeQuery.countOn (capacity), FoodShopService (refuse feed).

**THE BUG I CAUSED: I added a second owner of slime Transparency.** IdleController already owned it
(`DOWNED_FADE` tween on a `Downed` watcher). I added a generic snap-hide in PlateController keyed off
`InactiveUntil > 30`. Two owners, two triggers, one property.
Flicker was the mild symptom. **The severe one: PlateController recorded each part's "original"
transparency to restore later -- if it sampled mid-fade it recorded 1, then faithfully restored the
slime to PERMANENTLY INVISIBLE at raid end.** A slime that still counted, still fought, never seen
again. That is what "very buggy and broken sometimes" was.
LAW (this game has now hit it three times -- see also ModalController owning Visible): **exactly one
module may write any given visual property.** Before adding a hide/show, grep for existing writers.

**Also fixed in the same pass:**
- `state.burst` latch: the sweep runs at 4Hz, so without it a knockout fired ~240 shard bursts and
  240 Pop sounds. Set on entry to Downed, cleared on the not-downed branch = exactly one per knockout.
- `barsVisible` and the `rarityHighlight` line BOTH run AFTER `stepInactive` in the sweep and were
  re-enabling chrome one line after it was turned off. Both now check `Downed` directly.
- **FoodShopService was eating food for nothing.** Feeding a downed slime shaved `growth * 120`
  seconds off the knockout -- fine against 15s, absurd against the 86400s sentinel: **720-2880 feeds
  to revive one slime, consuming food every time.** Now refuses outright with a message and consumes
  nothing, because "down for the raid" is the design. NOTE: this costs food a combat sink -- replace
  with a between-raids heal or fold into Goop.

## "Sometimes slime anims break" -- three races in IdleController (fixed 2026-08-21)

All three were intermittent because all three are REPLICATION RACES, which is why it was "sometimes".

**1. `folder.ChildAdded` fires before the slime's own Body exists.** `bindSlime` did
`FindFirstChild("Body")` and `return`ed if absent -- so that slime got NO brain for the entire
session: no breathing, no jiggle, no hop arc, permanently. A replicated model's children stream in
separately, so the Body is very often not there on the first frame. Now retries via
`task.spawn(... slime:WaitForChild("Body", 10) ...)` then re-binds, guarded on `slime.Parent` and
`not brains[slime]`. NOTE `local function bindSlime` (not `local bindSlime = function`) is what makes
that self-reference legal.

**2. `applyDowned` bailed ABOVE `brain.downed = downed` when the body was unparented.** The attribute
change was then lost and `brain.downed` kept its old value forever -- stuck true means
`animateGrounded` returns every tick and that slime never animates again. LAW: **write state before
the rendering guard; only the DRAWING needs a body.**

**3. `brain.baseTransparency = brain.body.Transparency` sampled at bind.** Bind a slime that is
already downed (join mid-raid, or a re-bind after streaming) and the baseline recorded is **1**, so
the raid-end fade faithfully restores it to invisible -- permanently. Now `0` when Downed, since 0
is the authored default. **This is the SAME bug class as the PlateController two-owners one: never
sample a "restore me later" baseline off a property something else is mid-tween on.**

Also: `animateHop`/`startHop` now bail on `brain.downed`, so a slime knocked out mid-arc stops where
it fell instead of sliding invisibly to the arc's end (which then became its restAt AND its revive
position).

## The lingering was the FACE. Found by playtesting, not reading. (2026-08-21)

**A slime is: `Body` (Part) > `Face` (SurfaceGui: EyeL/EyeR/Mouth Frames) + `Nameplate`
(BillboardGui), plus `HealthBar` (BillboardGui) on the Model.**
`Face` is a **SurfaceGui, and a SurfaceGui does not care about its adornee's Transparency.** Fading
only `Body.Transparency` left **eyes and a mouth hanging in the air** where the slime had been. No
controller owned it -- IdleController only touched Body.Transparency, PlateController only owns the
Nameplate/HealthBar it builds itself. That was the lingering that survived three previous fixes.
IdleController's `applyDowned` now hides it, disabled AFTER `DOWNED_FADE.Time` so the slime melts
rather than being blinded first, with a `brain.downed` re-check inside the delay because a revive can
land in those 0.45s.

**PLAYTEST, DO NOT ONLY READ.** Three rounds of static analysis missed this; one playtest found it in
minutes. The MCP supports it fully: `solo_playtest` start/stop, then `eval_server_runtime` /
`eval_client_runtime` to drive and measure, `get_runtime_logs` for errors.
Useful measurement idiom: **sample every Body.Size, wait ~1s, re-sample** -- a slime whose size never
changes is not being animated. That is a direct behavioural test for "anims broke" with no access to
IdleController's private `brains` table.
**Always control for `SetEffects`.** `SetEffects=false` -> performanceMode -> the animate cull drops
from **125 to 80 studs** and the sweep from 20Hz to 8Hz. My first run showed "4-6 frozen slimes" that
were purely this. Set `SetEffects=true` before measuring, or bucket results by distance.

VERIFIED end-to-end over a real raid: 38/38 breathing pre-raid; knock out -> 33/34 faded with the
last mid-fade; raid ends -> **38 visible, 0 ghosts, 38 faces restored, 0 faces stuck off, 38
nameplates back, 0 unexplained frozen** (all statics beyond the 80-stud cull). **Zero errors and zero
warnings in the runtime log**, and notably no more `funnelSessionId` spam.

## The knockout collapse is a SQUISH-POP, not a fade (2026-08-21)

Eriol: "popped as if it was squished and then goes out". Two beats in IdleController's applyDowned,
0.22s door to door:
**SQUISH** `Juice.tweenShape(body, base, from, 0.24, 0.09, Quad, Out, ground)` -- volume-preserving,
so flattening to a quarter height spreads it to ~2x width and keeps the feet planted. **POP** a
straight Size tween on ALL THREE axes to 5%. **tweenShape is deliberately NOT used for the pop**:
being volume-preserving, driving its yFactor toward 0 makes the slime enormously WIDE, not small.
Face is disabled at SQUASH_TIME so the eyes go out ON the burst, not before it.
`brain.downedSeq` generation counter guards every continuation (these beats yield; a slime can be
downed and revived faster than they finish).

**Measured live curve** (1.80 slime): t+0.03 H1.11/W2.29 -> t+0.10 H0.43/W3.67 (peak squash, face
off) -> small Back rebound -> t+0.24 gone. **feetOffGround = 0.000 the whole way.**

**Transparency must NOT ride a Back tween** -- Back overshoots its start value, measured
Transparency at **-0.09**. Renders fine (Roblox clamps) but leaves an out-of-range value any
"is it faded?" check reads wrong. Shape keeps Back (POP_OUT), opacity gets Quad (POP_FADE).

**Revive restores shape EXPLICITLY and must**: `animateGrounded` culls at 80 studs (perf mode) /125,
so a slime revived across the plot would never get a tick and would stay at 5% size forever. It also
must NOT tween -- animateGrounded resumes writing shape the instant `brain.downed` clears, so a
revive tween is a second writer. `Juice.setShape(...1...)` + `brain.spring:impulse(LAND_IMPULSE)`
lets the EXISTING owner produce the bounce.

**GREY SLIMES ARE NOT DEAD CODE -- grey is the STAGGER visual, not the knockout visual.**
Downed -> squish-pop, invisible. InactiveUntil-but-not-Downed -> grey highlight, stays visible
(a 1-2s Smasher slam should not vanish a slime). The two attributes are always written together by
RaidService. The stagger branch had **no upper bound**, so any desync rendered a knockout-length
inactivity as a grey "back in a moment" ghost -- a lying visual. Now bounded by `STAGGER_MAX = 8`:
past that the countdown is shown and a one-shot desync warning fires.



## Index mutation previews render GREY - root cause (2026-09-02)

**The 250 collection entries are 50 species x 5 mutations, and the four mutation skins SHARE ONE GRAYSCALE ALBEDO MASK.** Verified: `meow_gold` and `meow_ruby` both carry `ViewportColorMap = rbxassetid://125520410214548`; only `SurfaceAppearance.Color` tells them apart (gold 1,0.667,0 / ruby 1,0.204,0.259). `Normal` is the exception - it has its own full-colour map (`82737996174204`), which is why the Normal page looked right and only the mutation pages were grey.

`Viewport3D.bakeColorMapsForViewport` existed because **SurfaceAppearance map properties are PluginSecurity and unreadable from a LocalScript**, so the authored `ViewportColorMap` attribute is baked onto `MeshPart.TextureID` and the PBR object is then destroyed. That destroy is what threw the mutation tint away: `part.Color = surface.Color` does not reproduce it once the texture is a baked grey mask. **Fix applied:** if `SurfaceAppearance.Color` is non-white, keep the SurfaceAppearance (its Color is the only thing that makes the mutation legible) and skip the bake; untinted skins bake exactly as before. **NOT yet visually verified - the Studio bridge dropped before the confirming screenshot.**

Useful facts found on the way: `SlimeVariants` exposes `Collection` (250), `List` (50 species), `Mutations` (Normal/Gold/Emerald/Ruby/Diamond), and `SlimeVariants.Apply` correctly clones the right skin as `ActiveSkin`. The Index grid is NOT broken for scrolling - `ScrollSizing.bind` works and the canvas resolves to 1857px against a 411px window; the visible window just fits **2.23 rows**, so the third row is sliced mid-card. That is a cosmetic snap-to-whole-rows job, not the reported bug.

**The Place1 custom hotbar has ALREADY been copied into this place** (visible in-game: Hammer / Edit / Bat / Apple / Berry / Slimey / ~ Expand) but is still showing the Place1 PROTOTYPE item list, so it is present-but-unwired. Satchel is still active at `StarterPlayer.StarterPlayerScripts.SatchelLoader` + `ReplicatedStorage.Satchel`.
