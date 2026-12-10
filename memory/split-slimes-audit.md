---
name: split-slimes-audit
description: "Split a Slime full audit (2026-08-15): the perf wins taken, the weak-table correctness bugs found, and the two DMCA-risk packs still shipping in the place."
metadata: 
  node_type: memory
  type: project
  originSessionId: e17e4887-4232-4191-bb74-6d22f810d0be
  modified: 2026-08-16T00:53:54.595Z
---

Whole-game audit of Split a Slime. See [[split-slimes]], [[console-and-mobile-input]].

## RESOLVED 2026-08-15: both packs REMOVED, and that killed a live bug too

Backed up to Eriol's Desktop (`SlimePack_BACKUP_removed_from_place.rbxm`, `SlimeMegaPack_BACKUP_removed_from_place.rbxm`) then deleted from the place. **ReplicatedStorage 3,705 -> 1,065** (what every client downloads on join, cut 71%), ServerStorage 7,568 -> 4,967, place total 17,799 -> 12,552. Verified safe first: the reel had ALREADY moved to spinning `SlimeTemplate` tinted per variant, and nothing resolved `SlimeModels` at runtime. After: 88 scripts compile, all 60 variants resolve, a roll returns a variant, all 20 enemies resolve from `workspace.Enemies`.

**AND IT WAS THE SOURCE OF THE RECURRING "asset permission" ERROR.** `The experience doesn't have access permission to use asset id 86955811550194` had been spamming Studio and live sessions. Grepping local place/model files found that id in exactly one thing: the SlimeModels backup, i.e. the pack itself. It referenced a mesh owned by the original creator's account, so this experience could never load it -- the documented "other-account assets never load" law. Removing the pack removes the error.

**Debugging trick worth keeping:** when the MCP bridge is down, Studio and Player logs live in `%LOCALAPPDATA%\Roblox\logs`. Player logs are mostly OTHER games Eriol played; the Studio log carries this place's output. And a raw `Select-String` for an asset id across local `.rbxl`/`.rbxm` files finds which asset pack owns a failing id without the bridge at all.

## (historical) THE DMCA PACK IS STILL IN THE PLACE, TWICE

`SlimeVariants` says outright that the pack "is gone -- stolen from Slime RNG, so shipping it risks a DMCA on the place", and the 60 variant ids were baked into code **specifically so the folder could be deleted**. That deletion never happened:

- `ReplicatedStorage.SlimeModels` -- **2,639 instances** (67 models, 335 meshes, 198 textures), and ReplicatedStorage **replicates to every client on join**
- `ServerStorage["[67+] SLIMES MEGA PACK | VIRAL|"]` -- **2,600 instances**

Live slimes do NOT use it (`SlimeFactory` builds from the plain cube in `SlimeTemplate`; the pack is read only by the podium reel). **Not deleted without Eriol's say-so** -- it would break the reel and it is his call. Flag it every session until resolved.

Other dead weight in ServerStorage (server-only, so place size and load time rather than client cost): `BowAndArrowSystem (reference only - harvested)` **3,009**, `PlotArchives` **1,515**, `AssetLibrary` **336**. ServerStorage totals **7,568 instances**.

## PERF WINS TAKEN (measured, zero visual change -- screenshot-verified)

- **Shadow casters 1,199 -> 935 of 1,446 parts (83% -> 65%).** Two safe classes: **51 fully invisible parts still casting shadows** (pure waste -- the documented "invisible parts still cast shadows" law), and **213 Nature decor parts under 40 cubic studs** (a mushroom's shadow is invisible at play distance and still costs shadow-map work). Trees, podium, stall and enemies keep theirs.
- **6 uncapped BillboardGuis** (the per-plot "Food Store" titles) had unlimited `MaxDistance`, rendering from anywhere on the map. Capped to 220.
- **`SlimeModels` removed from the join preload in `LS`.** It was handing `PreloadAsync` 335 meshes and 198 textures that a live slime never uses, so every player on every device waited at the bar for the pack. The reel streams on demand instead; character and HUD still preload.

## WEAK-TABLE LAW: FOUR MORE VIOLATIONS, TWO OF THEM CORRECTNESS BUGS

A weak Instance key does NOT mean "drop it when the instance dies" -- the userdata **wrapper** is collected on an ordinary GC cycle while the instance is still in the tree, and the entry vanishes underneath you. Found and fixed:

- **`SlimeFactory.reservations`** -- the worst one. Keyed by plot, holds in-flight roll/split reservations. Emptied, `reservedOn()` reports 0, `full()` under-counts by exactly the slimes about to land, and **a roll or split that should be refused walks the colony past its capacity cap.**
- **`ButtonAnimator.bound`** -- the double-connect guard for ~118 buttons. Emptied, `bind()` sails past the guard and attaches a SECOND set of hover/press/Activated handlers: doubled click sounds and **every Activated consumer firing twice, which on a Buy button is two purchase attempts.** Swept amortised (every 64 binds) because walking it per bind is O(n^2) across a panel build.
- **`ShopController.hooked`** -- emptied, `hook()` adds a second `Touched` connection so walking into the stall opens the panel twice, doubling again each time.
- **`VisualController.rigs`** -- per-slime rig state. Emptied, `adopt()` rebuilds and resets every blink timer and squash spring, so the colony's idle motion restarts in lockstep: the "bot-like" look this law was first written about.

Left weak deliberately: `SlimeQuery.podiumZones` (pure memo, recompute is harmless) and `FeedController.applied`.

## CLEAN ON AUDIT

Boot lists duplicate-free both sides; no while-true without a yield (the two flagged were regex artifacts); all 90 scripts compile; scripts pure ASCII; the only camera writes in the game are `LS` and `Juice.shake`, both VR-gated.

## STILL OPEN

- **13 `FireAllClients` sites** are unscoped. Plot-local FX (attack, laser, hit sounds) broadcast to all six players though plots sit 210 studs apart. Distance-scoped `FireClient` (~200 stud radius: covers your own plot, excludes a neighbour parked on theirs) would cut most of it. Deliberate global ones -- the reel and launch, so neighbours can watch a lucky pull -- should stay.
- **`CapacityHardCap` 600** is 158% packed even on the 1.25x plot; the yard fits ~380. Balance call, left alone.
- **No defence stat** anywhere in the upgrade tree, which is why deep waves floor every slime at 2 hits.
