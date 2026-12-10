---
name: stop-the-robbers
description: "Stop the Robbers — the committed next game: traditional TD where robbers loot the vault and RUN BACK OUT with the bag; kill the carrier before the exit and the money returns. Reuses Steal's defence/raid stack."
metadata: 
  node_type: memory
  type: project
  originSessionId: 6762b646-4f54-411f-905e-df97489d1d73
  modified: 2026-08-03T13:32:02.485Z
---

**Stop the Robbers** — committed 2026-08-02, chosen over Stop the Virus, Save the Picnic
(too close to Stop The Bugs) and Stop the Prison Break (weaker theme). Beat Clone TD on
lane cleanliness: initial search found Roblox robbery/vault games but no serious
traditional TD built on this exact steal-and-escape mechanic.

**The pitch.** Robbers march down a road toward your vault; you place security units along
it. The tiny twist: reaching the vault doesn't kill you — the robber grabs a visible money
bag and runs BACK toward the entrance. Kill him before he escapes and the money returns;
if he escapes, that bag is permanently lost. The whole defense gets one last chance.

**Design pillars:**
- Completely traditional TD otherwise. No anime summons. Buy units, upgrade in-match,
  unlock stronger ones through progression.
- Units: Security Guard (rapid pistol), Taser (slow + stun), Shotgun Guard (close spread),
  Sniper (long heavy), Police Dog (fights on the path).
- Enemies: Robber, Fast Burglar, Armored Robber, Getaway Driver, Giant Bank Robber boss.
- Thumbnail/money shot: masked robber sprinting for the exit with a giant cash bag while
  guards shoot at him.

**Formula verdict ([[success-formula]]):** Explode ✓ (verb-a-noun, universal fantasy,
mechanic IS the money shot). Earn ✓ (unlocks/skins/multipliers fit the fantasy). **Last is
the open pillar** — session variation and long-term goals (endless? difficulty tiers?
collection depth?) need designing before launch.

**Riskiest assumption (test first):** that the grab-and-escape moment creates felt tension
— players notice the bag, panic, celebrate the door-line kill. Vertical slice = one map,
2–3 units, Robber + Fast Burglar, vault grab, escape run, return-on-kill. Nothing else
until that proves out.

**The build shortcut:** [[steal-game]] already contains most of the hard half —
Steal's raid system IS this game's enemy system:
- Server-data/client-render raiders (server tables, streamed positions, client easing) —
  needed to run big waves on mobile.
- DefenceService combat brain ports whole: target commitment + hysteresis, round-robin
  spread, facing, melee-on-downstroke, **carriers-first threat priority** (already
  implemented!), per-unit pcall, law #67 (First = furthest along path).
- AnimEvent directed-animation system, placement + living ghost, GroundFX, health
  rescaling, NpcGuns baked-in prop pattern.
- New work is mostly: fixed-road pathing (not a plot), the bag visual + return-on-kill
  payout, wave scheduler, and the TD match economy (in-match cash per kill).

Also relevant: [[ptt-enemy-trap-rebuild]] (the earlier TD's server-data/client-render
rearch). Status of Steal at time of commit: playable, shop ids still 0, not launched.

**Build state (2026-08-02, unsaved "Place1", MCP instance anon).** Six decagon plots
(unions, 152.84² after Z-stretch) as Models in a ring, R=190, each PrimaryPart=Hex facing
map centre — ALL building goes through `PrimaryPart.CFrame` relative frames to mirror.
Per plot: Hex, Spawn (invisible, non-collide, at local (0,1,-48), non-neutral),
Border/Edge1-10 (invisible raycast rails hugging the measured outline, CanQuery on,
future enemy-spawn markers), Display (hex clone ×0.2 at centre, UNANCHORED, spun by a
motorised HingeConstraint at 12°/s so players get carried; server-pinned network owner),
Shops folder (UnitShop + WeaponShop tents from Steal at local (±32,45) facing centre),
Units folder. Architecture: Main→Services {PlotService, DisplayService, PlacementService},
ClientMain→Controllers {PlacementController} — BOTH have explicit ORDER lists new modules
must be added to. PlotService: no remotes, attribute-replicated, rejoin-same-pad,
kick-on-full; hooks OnAssigned/OnReleased (PlacementService owns OnReleased → clears
units). Placement: EditHammer equip → living ghost + Highlight legality, client sends
PLOT-LOCAL (unit, x, z), server re-derives all (raycast-on-own-hex, spacing 4, cap 20,
display-radius 18, cooldown 0.25s, NaN guards). Cloned from Steal: Satchel (RunContext
Client loader in ReplicatedStorage), WeaponModels (21 tools + NpcGuns + EditHammer),
shop tents. MaterialVariants all cleared (528) for a later visual rebuild; user must set
MaxPlayers=6 in Game Settings (read-only to scripts). Placeholder unit = UnitTemplates
.Guard navy box; real roster + feet-rule seating still to come.

**Weapons + edit polish (later same day).** The hammer is EDIT-ONLY now (no ghost
placement — units will place via their own tools; Place remote still live server-side).
Focus rotate TWEENS via a CFrameValue drive (0.18s), drags ease with exp-lerp. Weapon
stack: `Config.WeaponConfig` (Steal's 19-melee roster, all price 0, shared swing anim
139916702931926), `Config.SoundConfig` (every Steal Combat+UI sound id), `SoundPlayer`
(cached UI one-shots), `WeaponService` (session owned/equipped as attributes
OwnedWeapons/EquippedWeapon, stats ride the Tool as attributes, swoosh Sound baked into
Handle at refit, swing remote = cooldown-gated Sound:Play), `WeaponShopController`
(user-authored Frames.Weapons list UI: rows cloned per weapon, CanvasSize CALCULATED =
rowScale*N + gaps + padding; Buy→Owned/Equip/Unequip state machine, trigger-touch opens,
walk-away poll closes), `WeaponController` (client swing anim, tracks warmed at hand-out,
one hook per tool instance). Both ORDER lists updated. One unreproduced anomaly: a test
unit vanished once during instrumented testing — spies on all three remotes showed clean
traffic on the re-run; suspected test-harness click-while-focused pickup.

**Idle fix + Steal core port.** WeaponController is now Steal's full held-tool system
(Movement-priority idle gated on intent+motion+state, per-character track cache warmed in
the Backpack via PreloadAsync, cache reset on respawn, swing rate-scaled into its
cooldown, trail window, client-side swoosh-on-input, impact burst). Tools carry
Weapon/IdleAnim attrs from WeaponService; EditHammer has IdleAnim baked (held, never
swung). Ported verbatim from Steal: UIStyle, Notify(+Remotes.Notify)+NotifyController,
Juice, GroundFX, CollisionService (CombatActors group, boots first), HudController +
TopbarController (chrome slide + ModalShade + Satchel hotbar slide + Escape/B close;
nil-safe about this place's missing DistanceBar/Raid/Rebirth/Speed frames),
ResponsiveController. Weapons panel now REGISTERS with HudController (build-on-show);
Edit stays contextual. DataService deliberately NOT ported — DataStores untestable in an
unsaved place (placeId 0) and the schema is Steal-shaped; do a proper pass post-publish.
Client boot order: Hud, Topbar, Notify, Responsive, Placement, WeaponShop, Weapon.

**Roll podiums + raid MVP.** Plot5 is the layout source of truth now (user re-placed
shops: UnitShop local (-10,~,71), WeaponShop (9,~,71)); its Shops mirror to all plots via
frames (podium hinge attachments unaffected — they live on Hex). UnitShop = Steal's roll
podium (tag ShopPad + attr Shop="Units", ClickDetector on Button.Clicker). Roll stack
ported: RollConfig verbatim, UnitRollService (free rolls, ownership via PlotService,
winner block + self-fading blackout Highlight + Take prompt), UnitRollController (reel
of template blocks, Tick=UI.Pop + Reveal=UI.PodiumRollReveal cloned from UnitTemplates
onto each machine Top, Purchase sting on roll event). UnitTemplates = rarity block
MODELS (Common/Rare/Epic/Legendary, Weight 100/25/8/2, Health 100/220/450/900) + the two
Sounds. UnitTool = block-as-handle. PLACING SPENDS THE TOOL (server finds+destroys the
held tool; no tool = no place) — the podium is the unit source. Placement excludes
shops/podium: the down-ray includes plot.Shops and only a hex hit counts (client padHit
mirrors it). PlacementController v4: unit-tool ghost mode + hammer edit mode in one file.
Raid MVP: RaidService (enemy TABLES in plot-local space, streamed @0.12s via Remotes.Raid;
spawn every 2s ONLY from border edges whose inward Blockcast meets a unit; walk 8st/s to
centre keep-clear r20, turn, exit own door r80; ATTACK anything within 3.5 for 15/s,
resume prior direction after the kill; per-plot pcall; chains PlotService.OnReleased
after PlacementService) + RaidController (renders EnemyTemplates.Robber blocks in
workspace.RaidFX, exp-lerp eased, faces travel, attack tint; owns GUI.Top Start/Stop,
visibility follows plot attr RaidActive). ExpressivePrompts ported (unused yet). All
verified live incl. no-units refusal. MCP note: hung `OnServerEvent:Wait()` in an eval
killed the bridge — the 58741 stale-listener recipe fixed it.

**PUBLISHED as "stop the raiders", place:98278279155020** (gameId 10621556892). Data +
waves + upgrades pass: DataService (PlayerData_v1 store: cash/networth/waves/upgrades,
leaderstats "Networth" + "Waves Survived", Cash/Networth attributes, autosave 60s,
BindToClose; persistence VERIFIED across restart). Wave system: wave n = 3+2n enemies,
1.4s drip, survived when all spawned+gone → AddWave + 4s break → next; plot attr Wave
drives GUI.RaidStatus "Current wave: n" (visible while RaidActive). Enemies have hp
streamed as ratio; HealthBar module (steal's pill+gradient look) on units (attribute-
driven, UnitBarsController) AND enemy bodies. Units CanCollide=false (walk-through).
**LAW LEARNED: raycasts/shapecasts respect collision groups** — putting units in
CombatActors made the spawn Blockcast (Default group) skip them entirely; blocks use
CanCollide=false + Default group instead. Spawn sweep capped at 70 studs so far-side
edges don't count. Upgrade tree ported whole (UpgradeGui + UpgradeConfig + RebirthConfig
(TierRebirths zeroed — no rebirths here) + EconomyConfig + UpgradeService + controller);
buy verified ($250 contract). Roll tick pitch now WINDS DOWN with the reel. Top +
RaidStatus added to HudController chrome. **TESTING LAW: StarterPlayerScripts modules are
CLONED into PlayerScripts — eval-requiring the StarterPlayer path gives a FRESH module
state, not the running one. Always require via Players.LocalPlayer.PlayerScripts.** Half
a session was lost to "bugs" that were this. ClientMain records boot failures in
_G.bootErrors (client LogService invisible through the bridge).

**Fidelity pass (user called out sloppy ports).** Reel items wear the BLACK SILHOUETTE
Highlight again (dropped in the block adaptation — the reel shows shapes, not answers).
ExpressivePrompts WIRED via ported PromptController (skins every prompt: Style=Custom,
near-black theme; module is self-contained, Seam bundled). HealthBar has the Info hp/max
label INSIDE the track (steal's spec); Set(gui, hp, max) now; enemy stream carries hp+max.
Bars only show during that plot's raid (RaidActive flips gui.Enabled; full-green bars 24/7
= noise). GetHit thud plays from the unit when Health drops (attribute IS the hit).
AmbienceController: Background 135785023249405 (0.35) ⇄ RaidMusic 137653609245859 (0.4)
crossfade 1.2s on own plot's RaidActive; HomeVolume attr pattern. Wave≥2 rollover plays
Notify sting (wave 1 rides the start click). SOUND LENGTHS MEASURED and written into
SoundConfig header (Swoosh .32 < dagger cd; Pop .20 vs reel gaps .09–.46; GetHit .53 <
1s attack tick; Reveal 1.40 covers mask fade; RaidMusic 30s loop, Background 170s loop).
Shops pulled together on Plot5 (podium x=-5.4, weapons x=8.3, 3-stud gap, both bottoms
at y=1.05 — weapons was clipping into the pad) and re-mirrored. Verify-through-the-bridge
law: arm _G watchers BEFORE triggering timed sequences — round-trips eat 2-4s windows.

**Settings + type pass.** Settings stack ported: SettingsConfig (Music/Sfx/Shake/
LowDetail), SettingsService (profile.settings + Settings JSON attr + MarkDirty — this
game's DataService only saves dirty profiles), SettingsController (adapted: Music →
AmbienceController.SetEnabled, Sfx → SoundPlayer.Muted, LowDetail → GlobalShadows +
GroundFX.LowDetail, Shake stored for future camera work; codes row 5 auto-hides until a
RedeemCode remote exists). Full round trip verified. StyleController (FIRST in client
ORDER): UIStyle Montserrat ExtraBold over GUI + UpgradeGui + DescendantAdded — but NEVER
ExpressivePromptsGui (it measures text with Enum.Font; restyling breaks its widths).
Weapon shop row gradients redone in the game's motif (white top → soft tint, rot 90,
like Edit.Title's white→cream): Name white→(190,205,225), Price mint→green, Damage
cream→ember — not the old neon green→yellow/red→orange. Podium MaterialVariants cleared
(9 parts) + Plot5 Shops re-mirrored (user's Y move; podium local Y 2.10 all plots).

**Tree re-authored for THIS game + UI juice pass.** UpgradeConfig rewritten: 26 nodes,
5 chains all wired live — income (×1.2..2.6 on wave payouts, NEW: waves pay
25×wave×income, notify "+$X"), luck (roll bias via steal's tier curve; pool tiers rank by
weight), unitCap (20..46, replaces MAX_UNITS), unitHealth (seeds placed Health),
unitDamage (ready for combat). Old "contract" purchase carries over (same id). Node icons
BLANK placeholders — steal's icon ids preserved in a config comment; hex tile images +
COIN_ICON kept. THE USER'S GRADIENT TASTE (canonical): bright saturated bottom→top ramps
rot -90 like Stats.Cash (85,255,0→255,255,0) and Stats.Networth fire ramp — NOT the muted
white→tint I guessed first. Weapons rows reverted to originals; Shop banner titles
(Title1-4 under Frames.Shop.ScrollingFrame) styled: VIP=fire ramp, Gamepasses=cash green,
others=ice ramp. HUD buttons: ButtonAnimator.bindAll(hud) — it animates a named UIScale
so GRID LAYOUTS ARE FINE (layout owns Size/Position, scale renders around them); the
buttons were simply never bound. Panels open/close via ButtonAnimator.popOpen/popClosed
(scale pop + Open sound) through HudController + Weapons register. BUTTON_PANELS now
Shop/Index/Maps/Units (user added Maps+Units frames; Maps button dead because it wasn't
in the map). Topbar icons = TEXT placeholders (setLabel), steal image ids in comment
(invite 120623411385668, settings 70977068637719, group 121900435268222).

**THE LOOP IS CLOSED (combat pass).** Units fight back: in stepRaid every placed unit
hits the nearest enemy within UNIT_RANGE 18 once per UNIT_FIRE_GAP 1s; damage = unit's
Damage attr (Common 10 / Rare 18 / Epic 35 / Legendary 70, baked on templates + copied
at placement) × the tree's unitDamage read AT HIT TIME (upgrades bought mid-raid count
for standing units). Kill → bounty 3+2×wave to owner + FireAllClients("die", plot, {id,
x, z, bounty}). Client killBody: Death thud from the body, expanding burst, body shrinks
out (Back-In 0.45s), green "+$X" floats up and fades. Hit feedback: hp drop in a snapshot
flashes the body white for one snapshot (next tint write restores). First-join hint:
RaidService chains PlotService.OnAssigned → profile.waves==0 → "Roll a unit at the
podium" 4s after assign. Verified: 9 kills/25s, cash from bounties+wave pay, 3 Epics
held wave 1. Barebones REMAINING for launch: Shop frame is static art (no ShopService/
gamepass ids), Maps+Units frames empty, real unit/enemy models + all placeholder art,
economy tuning past wave ~5, lose condition (nothing ends a raid badly), session lock on
DataService.

**FIGHTER AI + FULL PERSISTENCE.** RaidService owns BOTH sides now: fighters are server
tables in plot-local space (unit model pivots NEVER move server-side — the pivot IS the
post; placement/edit/spawn-sweeps all read the post). Brain laws from steal: target
COMMITMENT (keep till dead/leashed), least-covered SPREAD (coverage counts, nearest
tiebreak), BRACE (enemy heading at you within 30 + dot>.55 → meet it at the post),
aggro 55 measured FROM THE POST, leash 45, F_SPEED 10 > enemy 8, reach 6. Post follows
server pivot each sync so mid-raid Move edits relocate home live. Stream = ("state",
plot, enemies, fighters{fid,x,z,st}); units get Fid attr during raids (cleared on stop).
CLIENT walks the real models: modelByFid, ease pivots (client-only, doesn't replicate),
face target in fight / travel dir moving, and a RECOVER pass walks survivors back to
stored home CFrames when they leave the stream — without it models strand where the last
frame left them (client pivots never self-correct). Verified: kills=6/14s, drift 27.7
studs, states home/move/fight/return all seen, Fids cleared + recovery on stop.
PERSISTENCE (all verified across restart): profile.units (syncPlaced snapshot after
place/move/sell; restored on OnAssigned with CURRENT tree multipliers), profile.pocket
(SyncPocket snapshot on claim/consume; regranted EVERY CharacterAdded — Backpack wipes
on death), profile.weapons + profile.equipped (restored+re-equipped on join),
profile.codes. CodesConfig (RAIDERS 250, RELEASE 500) + CodeService (1s rate limit,
once per profile) + RedeemCode RemoteFunction; SettingsController codes row RESTORED
(steal's flash-over-the-box pattern) — it was hidden only because no backend existed.
ButtonAnimator.bindAll(frames) in HudController = every close button/cloned row juiced
(bind() double-guards). NOTE: direct server-eval planting bypasses syncPlaced — only the
real place/move/sell paths write the profile.

**Weapon anim set v2 (user's own anims).** WeaponConfig: swing 109967697598104, idle
124074010662978, equip 86127725795503, walk 85456893586980 (bat-era steal ids kept in a
comment: swing 139916702931926, idle 111900857073886). Tools carry EquipAnim/WalkAnim
attrs too. WeaponController = FOUR-track system: equip+swing at Action, idle+walk BOTH
at Movement, one LOCOMOTION SELECTOR owns which of idle/walk plays (still→idle,
moving→walk, airborne/sliding→none, action tracks veto both). Equip track restarts from
0 on every Equipped. Walk trigger = MoveDirection OR (Running state + speed>2) — MoveTo
in eval contexts drives NEITHER MoveDirection nor... it moves with md=0, so the velocity
fallback is what makes walk robust (and covers platforms). Hammer untouched (IdleAnim
only → idle behavior, no walk/equip/swing).

**Weapons LIVE + map materials + tutorial.** WeaponConfig has REAL prices (Dagger 0 —
the tutorial buys it — then 150→400k ladder); tryBuy gates through SpendCash + "Not
enough cash" toast; shop rows Format prices + afford-picks Purchase/Error sound.
WEAPON HITBOX = server-side arc vs the raid tables: Swing remote carries flat aim,
WeaponService validates + passes (damage, range from tool attrs) to
RaidService.PlayerSwing — nearest enemy within range+2 and dot>0.35 takes the hit, one
target per swing, kills pay bounties through the same killEnemy path. Swings REQUIRE the
tool in the character (holstered = rejected — cost 20 min of debugging when the user had
holstered mid-test). Map wears the user's MaterialVariants (both Plastic-base, already
in MaterialService): floors (Baseplate+Hex) = Inlet, machinery (Display+Shops) = Weld;
variant only renders when part.Material == BaseMaterial so everything set to Plastic.
TUTORIAL (steal-shape, 3 steps, profile.tutorial once-ever): welcome → step1 "Roll 3
units at the podium" (beam→Button.Clicker, counts UnitRollService.OnRolled) → step2
"Buy the Dagger" (beam→WeaponShop.Trigger, WeaponService.OnBought) → step3 "Place your
units, then press Start" (no beam — UI target) → RaidService.OnStarted → "Good luck",
flag saved. TutorialStep attribute drives the client beam (guide-beam recipe: TARGET in
Attachment0 — arrow points at slot 0). Hooks added: OnRolled/OnBought/OnStarted.
RaidService's old first-join hint REMOVED (tutorial owns onboarding). OnAssigned chain
is now THREE deep: Placement restore → (Raid removed) → Tutorial. Verified end-to-end
WITH THE USER playing along live — they completed the tutorial in the window while the
probes ran. 16 aimed dagger swings = 8 kills.

**QUEST BANNER + tutorial pacing/replay.** TWO KINDS OF MESSAGE now: Notify cards = it
HAPPENED (fade); QuestController banner = still TO DO (sticky until done). Banner is
built in code (GUI.Quest, top-centre 0.5/0.17 — clear of Top ~y.145, RaidStatus top-left,
Notif bottom-centre y.577+), driven ONLY by replicated attrs QuestText/QuestCount/
QuestGoal so it survives respawn+late join. Counter+progress bar only render when goal>1
("Roll 3 units at the podium   2/3"); tick = Pop + scale bump, final tick = Purchase +
green flash, appear = Notify + slide-from-above. TUTORIAL = 4 steps (roll 3 → dagger →
PLACE A UNIT (added: they'd otherwise be stuck with units they can't use) → press Start).
PACING (measured exact): SETTLE 3.5 → welcome → AFTER_WELCOME 4.5 → step 1; on completion
CELEBRATE 1.6 (finished quest holds) → banner clears → BETWEEN 2.6 → next. Replay 0.6s
instead of SETTLE. `!tutorial` in chat restarts (5s rate limit): server Player.Chatted
AND client TextChatService.OnIncomingMessage → Remotes.Tutorial (both wired; the chat
path was verified live via TextChannels.RBXGeneral:SendAsync). PRECHECKS per step
auto-tick a quest already satisfied (owns Dagger / has units placed) 1.1s after it shows
— without them a replaying player DEAD-ENDS, because tryEquip no-ops when the weapon is
already in hand so no event ever fires. New hooks: WeaponService.OnEquipped +
WeaponService.Owns, PlacementService.OnPlaced. **LUA TRAP HIT: `setStep` called `bump`
which was declared BELOW it as `local function` → resolved to a nil GLOBAL and every
precheck died silently inside its task.delay. Fixed with a forward `local bump`
declaration. Watch this any time two locals call each other in these service files.**

**Ship-eve polish.** Hammer: renamed to "Hammer" (template + PlacementService lookups),
now carries IdleAnim/EquipAnim/WalkAnim — ONLY the swing is weapon-gated in
WeaponController's loadTracks (`Weapon` attr absent → no swing, Activate does nothing).
ALL UI IS AUTHORED IN EDIT MODE NOW: GUI.Quest (banner + Text + Track.Fill + QuestScale)
and GUI.ModalShade are real instances; QuestController `bind()`s them (warns if a child
is missing) and HudController just hides the shade. Nothing builds screen UI at runtime.
(Still runtime, by design: world-space HealthBars, bounty popups, tutorial beam anchor +
TutorialGlow — per-entity/per-step adornments, not layout.)
HOTBAR SLOTS: new HotbarService pins weapon=1, hammer=2, units after. Satchel has NO slot
API — a new tool takes the lowest empty slot, a real removal shifts everything left, and
equip/unequip preserves slots. So Sort() detaches every tool, YIELDS A FRAME, re-attaches
in rank order, re-equips. **THE YIELD IS LOAD-BEARING: instance signals are DEFERRED, so
detach+reattach in one resumption means every ChildRemoved handler sees the tool already
back in the Backpack and keeps its old slot — the sort silently no-ops.** Triggers:
CharacterAdded (+0.6s) AND a late pass (+3s, because the weapon restore waits on the
profile and lands after the first sort) AND an explicit WeaponService.refit call (a swap
mints a new tool). Tutorial highlights: one reused Highlight (mint, AlwaysOnTop, fill .8)
adorned per step — 1 UnitShop model, 2 WeaponShop model, 3 plot.PrimaryPart (Hex), 4 none.
All verified live. **BAREBONES COMPLETE — user called it ready to ship.**

**ANALYTICS + ECONOMY + AUDIT (final session).** `Modules.Analytics` = pcall-guarded
wrapper (Onboarding/Funnel/Economy/Progression/Custom) carrying steal's API gotchas:
LogProgressionEvent's levelName is a STRING ARG between level and customFields,
transactionType is a STRING not an enum, custom values must be stringified.
`Services.AnalyticsService` boots LAST and instruments everything WITHOUT touching other
files: it CHAINS single-assignment hooks (OnAssigned/OnRolled/OnTaken/OnBought/
OnEquipped/OnPlaced/OnStarted/OnWave/OnRaidEnded/OnStep/OnFinished/OnShopClosed) and
WRAPS DataService.AddCash/SpendCash so every coin logs a Source/Sink with ending balance
— a REFUSED spend logs `purchase_denied`, the best signal in the whole economy.
12-step native onboarding funnel (joined→plot→tutorial→first roll→3 rolls→unit taken→
dagger→shop closed→unit placed→raid started→wave 1→tutorial done), each logged once via
a `reached` set; custom funnels Roll/WeaponShop/Upgrade/Raid/Tutorial with per-player
session counters; Progression event per wave. **TRAP: UpgradeService.OnPurchase is a
REGISTRAR (`OnPurchase(fn)` appends a listener), NOT a hook slot — assigning it deletes
the registrar and silences every listener. Call it, don't assign it.**
UNITS COST CASH now (Common 40 / Rare 120 / Epic 350 / Legendary 900 as a `Cost`
attribute on each template): the roll is free, the TAKE charges via SpendCash with the
price in the prompt's ActionText; new profiles start with 200 cash so the tutorial can't
dead-end broke. Weapon trails: every weapon's imported trail/particles/attachments were
BINNED and the Bat's Trail cloned onto all 19 (properties copied, but the attachment
POSITIONS preserved per weapon so a dagger's arc isn't a trident's). Confetti moved to
QuestController (TutorialController's copy never fired — cause never isolated; the
attribute path in QuestController works, 96 pieces verified). HOTBAR FIX: sortNow now
`humanoid:UnequipTools()` FIRST — an equipped tool lives in the Character, not the
Backpack, and that asymmetry let it keep a stale slot through the re-seat, which is why
the order kept drifting back. Verified 1=weapon 2=Hammer on boot AND after a swap.
FULL AUDIT PASSED: 6/6 plots intact (primary/units/spawn/10 border rails/both shops/
unanchored display), 12/12 remotes, 14 services + 18 controllers boot clean, profile
carries 11 fields, deny path refuses without charging, combat+wave payout live
(wave 2, payout 72, 3 units held).

**RIGS + THE REAL SATCHEL FIX.** SATCHEL IS PATCHED at source now (its
OnChildAdded "New!" branch): a tool carrying a `PreferredSlot` attribute claims that
index by bubbling the occupant down a place — the same trick its StarterTool path used to
force index 1, generalised. WeaponService stamps PreferredSlot=1 on every weapon,
Hammer template has 2. This REPLACES the fragile external re-seat (HotbarService still
runs as a boot-time tidy but no longer carries the guarantee). Verified across buy AND
three consecutive equips: slot 1 held every time.
UNITS AND ENEMIES ARE THE USER'S R6 `ReplicatedStorage.Rig` now. `prepare()` strips the
Animate script AND the Humanoid (a Humanoid drags a state machine + physics that fight a
server-driven position), adds an AnimationController+Animator, ANCHORS THE ROOT ONLY (or
the Motor6D chain freezes), and kills collision/query/shadow. Unit rarities are the same
rig tinted via BodyColors, carrying the same Weight/Health/Cost/Damage attributes so
every existing system kept working untouched. `Modules.RigAnim` is the shared animator:
idle/walk at Movement (looped, per-rig playback jitter), punch combo (3 clips)/hurt (2)/
death at Action, Preload on adopt, and Die() RETURNS THE CLIP LENGTH so the collapse
finishes before the body fades. Steal ids: Punch 138946317159907/106693157241397/
71983737482769, Hit 105619929930117/118888269472026, Death 74840929689576; rig's own
idle 180435571 + walk 180426354. **TRAP: RigAnim.Adopt now returns ONE controller per
model from a weak registry — UnitRigController and RaidController both adopt the units,
and two controllers meant two track sets, so a unit played idle AND walk simultaneously
forever.** Second trap: a raid ending leaves units mid-stride with NOTHING playing, so
UnitRigController watches RaidActive and force-reasserts idle (rig.current = nil first).
Seating switched to the FEET rule everywhere (PlacementService.BottomOffset, the ghost,
and both raid populations) — an R6 pivot sits at the torso so half-height buries it;
verified feet at exactly pad-top y=1.00.

**RIGS DONE PROPERLY (user called out that I hadn't copied Steal).** THE LESSON: when
Steal already solves something, PORT IT — I anchored every part of the rig, which freezes
the Motor6D chain, and that broke both the roll pedestal and the carried figurine.
Fixed by copying Steal's actual rules: placeWinner anchors ROOT ONLY and plays the idle
at Core priority (server-played is reliable *because* of root-only anchoring); UnitTool
rebuilt as Steal's real figurine — separate invisible Handle cube welded to the rig root
(a welded root fights the Motor6D chain), NOTHING anchored, unjointed parts welded,
ScaleTo 0.45, Grip at chest height, and UnitTool.PlayIdle called client-side on equip.
The roll REEL now flicks whole models (ScaleTo/PivotTo per frame; Models have no Size to
tween) instead of a lone root part. ANIMATIONS (user's, replacing mine): idle
83802670401466, run 131449087454809 (charging an enemy), walk 110629904109330 (returning
to post), punch 127935981769910 / 77587588359377 / 82512582728887; zombie walk
73107155719369 (its ONLY clip — it borrows the punches). RigAnim has no hurt/death clip
yet: Hurt() is a no-op and Die() just stops tracks, both ready for real clips.
First enemy is the ZOMBIE (EnemyTemplates.Zombie, rot-green); units are torso-tinted only
so the crew reads as one family. Tutorial now asks for 2 rolls. Edit's Delete is REMOVE:
the unit goes back to the pocket (UnitTool.Build + SyncPocket) instead of being destroyed.
HITBOXES ARE NUMBERS, not parts: every rig carries a `Radius` attribute measured from its
own bounding box, and every reach test (fighter↔enemy, enemy↔foe, player swing) subtracts
both radii — accurate contact for zero physics cost. AI: unit targeting now scores
coverage×1000 + distanceToCentre×2 + distanceToSelf + 40-if-leaving, so the crew hits the
raider CLOSEST TO THE VAULT rather than merely the nearest one; enemies get a light
separation shove (2.2 studs) so a wave reads as a crowd, not one zombie with shadows.
**TRAP: renaming EnemyTemplates.Robber→Zombie silently killed RaidController** (top-level
`ReplicatedStorage.EnemyTemplates.Robber` index → module error → no enemies rendered at
all, only the idle from UnitRigController survived). Now a WaitForChild("Zombie").
All verified live: 6 unit anims + zombie walk/punches firing, figurine idles in hand,
pedestal winner idles with 1 anchored part, Remove returns the unit to the hotbar.

**Raider retaliation + tutorial hardening (final pass).** RAIDERS FIGHT BACK:
`RaidService.Provoke(enemy, kind, ref)` sets foeKind "fighter"|"player" + aggroUntil
(AGGRO_TIME 7s); called wherever damage lands — stepFighter's hit (a fighter's F_REACH 6
out-ranges a raider's ATTACK_RANGE 3.5, so without this they get beaten while walking)
and PlayerSwing. stepEnemy rewritten around it: `enemy.leg` is the journey
(advance/return, survives any brawl), `enemy.state` is only the streamed label
(advance/return/hunt/fight). Chase stops past AGGRO_GIVEUP 70 or when the grudge expires,
so one sniper can't drag a wave off the path. PLAYERS TAKE DAMAGE NOW (PLAYER_DAMAGE 8/s)
— swing at a raider and it hunts you; verified 100→92. Client tints fight=orange,
hunt=red. NOTE: with many units placed, raiders get re-provoked to the nearest unit every
second, so player-aggro rarely survives — correct (most recent attacker wins) but it made
the first three verification attempts read as "no retaliation"; isolate with ONE distant
unit to test the player path. Weapon equip sound 133331985238497 → SoundConfig.Combat
.WeaponEquip, cloned onto each tool Handle as a child named "Equip" (the name
WeaponController already plays on Equipped). Tutorial: step-1 `done` toast removed;
step-4 precheck = RaidActive (restarting mid-raid used to strand it forever since
startRaid no-ops when a raid runs — verified it now self-completes); prechecks wrapped in
pcall; bump() clears stray quest attributes when no walkthrough is running.
