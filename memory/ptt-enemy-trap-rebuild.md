---
name: ptt-enemy-trap-rebuild
description: "Active rebuild in \"protect the treasure\" — enemies eggs→R6 Rig (template-style server-data/client-render rearch) + units→traps with new mechanics"
metadata: 
  node_type: memory
  type: project
  originSessionId: ff1c733d-6e17-4a2c-893c-ed17a2089a1b
---

Game: **protect the treasure** (aka "protect the loot"), a tower-defense game. Roblox placeId 103537180609971. Worked on live via robloxstudio MCP. A reference place "tower defense template.rbxl" demonstrates the performant enemy pattern.

**Goal 1 — migrate enemies from eggs → R6 `Rig`.** Today enemies are egg `Model`s (`ReplicatedStorage.Eggs`) spawned/moved server-side by `RaidService` (929L) with injected Humanoids + manual `PivotTo` + egg voxel physics. User chose **full re-architecture** to the template's pattern: server holds enemies as pure data (no models/Humanoids), clients render+interpolate the rigs. `workspace.Rig` (R6) is the placeholder model for ALL enemy types until the user finishes character designs (scale/tint by stats; bosses = Rig scaled up).

**Goal 2 — retheme the 20 tower units → traps with NEW mechanics** (not just reskins). Cannon=splash, Arrow/Ballista=pierce, Crushing Wall=AoE slam, Frost=slow, Tesla=chain, etc. `UnitsConfig` (20 units, Block* names) keeps stats; add mechanic fields. Proposed lineup mapped but names are tweakable.

**Key files:** `ServerScriptService.Systems.RaidSystem.Modules.RaidService` (spawner/mover — to be replaced by data core), `RaidConfig` (waves/50 mob stats/10 bosses — PRESERVE all tuning), `BuildSystem.PlacementServer` (unit combat: scans `workspace.ActiveMobs` + `humanoid:TakeDamage`), `SwordServer` (player melee, same pattern), `ReplicatedStorage.UnitModels`, plot path = `workspace.Plots.PlotN.Points` (50 numbered BaseParts).

**Strategy:** build new modules ALONGSIDE the live egg system, cut over only when end-to-end working (keeps game playable, reversible).

**Phases:** ALL DONE + playtest-verified (solo playtest). Built alongside old system, cut over.

**Delivered (all in placeId 103537180609971):**
- `ReplicatedStorage.RaidShared.PathMover` — distance→CFrame along 50-pt polyline (shared server+client).
- `ServerScriptService.Systems.RaidSystem.Modules.EnemyCore` — data-driven waves/movement/health/base, API `QueryInRange/Damage/ApplySlow/GetPos/IsAlive` + `Debug`. Streams to owner via new `ReplicatedStorage.Remotes.EnemyStream`. Preserves all RaidConfig tuning.
- `StarterPlayerScripts.EnemyController` (client) — clones `workspace.Rig` per enemy, interpolates along PathMover, walk anim (rbxassetid://180426354), HP bar, death FX.
- `BuildSystem.PlacementServer` + `SwordServer`/`SwordTool` re-pointed onto EnemyCore (no more `ActiveMobs`/Humanoid). Trap mechanics: single/splash/pierce/chain/slow/crush.
- `UnitsConfig` rethemed (ids kept; DisplayName→trap names + Mechanic fields).
- Cutover: `RaidSystem.server` now starts EnemyCore (old `RaidService` left in place, unused, for rollback).

**Verified live:** enemies spawn as rigs, walk+animate+HP bars, base takes leak damage, placed Cannon(splash) auto-fires and drops enemy HP, ApplySlow gives ~¼ speed, Damage kills. Old `ReplicatedStorage.Eggs` models + `RaidService` + `ActiveMobs` now unused (cleanup later). When real per-enemy models exist, map `info.name`→model in EnemyController (all use Rig for now).

**Known leftover (not mine):** admin `Gui.InterfaceManager:155` errors `SoundService.SFX.GameMusic` missing — pre-existing admin-pack issue, unrelated.

**2026-07-01 stabilization pass (all playtest-verified):**
- **Duplicate-script epidemic fixed**: the codebase had a folder-vs-direct-child duplicate pattern (`X.server` Script + `X/server` Script both enabled). Retired to `ServerStorage.Backups.ObsoleteScripts`: legacy `BaseUpgradeOverride.server` (stomped the BaseUpgrade remote, wrote dead flat `data.BaseLevel` — cause of "base upgrade doesn't work/save"), duplicate `DataSystem.server` (double PlayerDataService.Start), old `StockSystem.server` + `CrateSystem.server`. Also moved obsolete `BuildSystem.server` (was already Disabled). `PlayerDataService.Start()` now has a re-entry guard. One script per system now; watch for this pattern recurring.
- **EnemyCore fixes**: dropped-loot 25s expiry now counts as stolen via `loseLoot` (was silently destroyed → unwinnable raid); defeat check now also requires no outstanding ground drops; wave completion now waits `sess.alive == 0` (carriers walking loot out keep wave open) with a route-round-trip-based stuck timeout that force-removes survivors and refunds carried loot.
- **Daily rewards → Daily Chests**: `DailyRewardsConfig.RollChest(day, seed?)` rolls ONE instantly-granted reward scaling infinitely with streak day (cash ~2500*day^1.25 w/ rarity-by-amount; Unit/Sword pools gated+weighted by day; NO crate category — user wants zero wait timers, everything instant). On claim, `grantDailyReward` fires the existing `CrateOpened` remote with `{config, pool=DailyRewardsConfig.BuildRollPool(day)}` so `ChestPresentationClient`'s RollScreen roulette plays over the all-obtainables pool (units+swords+cash cards w/ real drop %s) — SwordsClient auto-adds won swords via same remote. `RewardsClient` rewritten: no Next button (user deleted it — old script hung on WaitForChild("Next")), Current=claim→roulette, ClaimNow=always prompts skip product. 24h daily cadence + ClaimNow dev-product kept.
- User's own save has legacy flat `data.BaseLevel=7` from the broken era (map-level field is authoritative now).
- **Plot owner billboards**: each `Plots.PlotN.Part` has a user-made BillboardGui (children `Image`/`Text`, StudsOffset 0,100,0); `PlotService.updateSign` also drives it — username + headshot when claimed, "Available" + hidden image when empty.

**Git repo:** https://github.com/Aduns-fr/protect-the-loot-scripts (gh authed as Aduns-fr), local clone `C:\Users\Eriol\Projects\protect-the-loot-scripts`. Scripts-only export of the place: `src/<GetFullName with "." → "/">` + suffix `.server.lua`/`.client.lua`/`.lua` (Script/LocalScript/ModuleScript), CRLF, no BOM in .lua; `scripts-manifest.json` = PS 5.1 ConvertTo-Json style with BOM, sorted by path; `export-meta.json` 2-space JSON. To push updates: dump all 6 services' scripts via execute_luau returning JSONEncode (results auto-save to tool-results files), rebuild src/ wholesale with a python assembler (wipe + rewrite so moves/deletes show), regen manifest via PS ConvertTo-Json, commit+push.

Related: [[clipper-project]] is a different game.
