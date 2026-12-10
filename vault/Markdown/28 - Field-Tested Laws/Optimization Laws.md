---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (roblox-optimization-laws)
---

# Optimization Laws

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

Hard-won from the 2026-07-31 optimization pass on Steal (`steal-game`). Check these first, in this order.

**1. `RBX_ANIMSAVES` and imported research models are the biggest instance sink.** Steal was 86,349 instances; **69,906 of them (81%) were in ServerStorage** and none of it shipped anything: an imported `.rbxm` kept for reading one config (36,836) and the Animation Editor's working copies (32,100). `RBX_ANIMSAVES` is Poses and Keyframes the editor writes so you can re-open an animation — **the game never reads it**, it plays animations by asset id. Export it to a file first, then delete; drag the file back when you want to edit those animations. Result: 86,349 → 17,804 instances (-79%).

**2. Studio's memory number is not the game's.** `Stats:GetTotalMemoryUsageMb()` and `get_memory_breakdown` report the whole **Studio process**, identically for the `edit`, `server` and `client-1` roles. Steal read 2,497 MB, of which `Internal` alone was 1,768 MB — that is the editor, not the place. Removing 69k instances moved it only ~185 MB. Judge by instance count, `Instances`/`Gui`/`BaseParts` categories and heartbeat, not the headline total.

**3. `FireAllClients` is the real scale killer, and the fix is a per-owner audience.** Steal streamed every raider's position to every client 10×/sec. The client filtered by distance — but the bandwidth was already spent. The fix: split the batch **per plot owner**, then send to the owner plus anyone within a radius. Cache the audience per tick (one tick fires ~20 messages about the same plot) and clear it on `PlayerRemoving` or it pins departed Players. Keep genuinely global messages (announcements, votes, weather/luck) on `FireAllClients`.

**4. Loading the whole animation library per NPC.** `AnimConfig.Load(animator)` with no set loads all 35; raiders only need 15. The set existed and was simply never passed — check the call site, not the config.

**5. `find_and_replace_in_scripts` IGNORES `scriptPaths`.** It replaces across every script in the place. Earlier edits only *looked* scoped because the patterns happened to be unique. A replace of `stream:FireAllClients(` intended for one service also hit AdminService and EventService, whose broadcasts are meant to be global. **Always make the pattern itself unique to the target file** (include a distinctive payload or event name), and read the `changes` array in the result — it names every file touched.

**6. Deletes and instance creation in edit mode DO survive a playtest stop** — it is `execute_luau` *Source* writes that get rolled back (see [[Studio Edit Persistence Traps]]). Verify anyway; it is one cheap call.

