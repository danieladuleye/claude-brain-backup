---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (lua-scope-and-rename-law)
---

# Lua Scope and Rename Law

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

**Standing rule:** ask Daniel before starting any playtest, even where this note suggests one.

Six separate bugs in one session, all the same two shapes. Both **compile fine** and only surface at runtime, which is why they kept reaching playtests.

## 1. Lua locals do not hoist

A local declared *after* the function that reads it is a **nil global** inside that function. It does not error at load; it errors at call, or worse, silently no-ops.

Real cases:
- `slam()` placed above `landHit`/`clampCombatHop` → "attempt to call a nil value", which took the **whole march loop** down and made Smashers look frozen rather than merely failing to hit
- `effectVolume` declared at line 269, read by `prepare` at line 98 → every sound would have thrown
- `showPlates` declared inside the sweep, read by `barsVisible` above it → bars silently ignored the setting
- `applyBarVisibility` written above `local bars` → `pairs(nil)`
- `player:GetAttributeChangedSignal` in `PlateController`, which has **no `player` local** (only `Players`) → threw at init, so **no slime had a nameplate at all**

**Check before shipping any new function:** every name it reads must be declared above it. A cheap audit:
```lua
-- find declaration line vs first-use line for each new local
```

## 2. A rename must move its consumers

Renaming a producer and leaving readers behind:
- `library` → `template` in PodiumController, one line still said `library` → **every roll threw**
- `slot` deleted when the spawn maths changed, one line below still used it → nil arithmetic
- `CoinsController`→`CashController` renamed the attribute read to `Cash`, but `EconomyService` still writes **`Coins`** → HUD showed 0 while the upgrade panel showed the real value (`SetAttribute("Cash")` x0, `GetAttribute("Cash")` x3)

**After any rename, grep the WHOLE codebase for the old name**, not just the block being edited.

## The meta-lesson

Reading code back to myself is not verification. `solo_playtest` + exercising the actual path takes 30 seconds and would have caught every one of these. Compiling only proves syntax.

Also: **`grep_scripts` gives false negatives** — read the source directly. And the plugin `require` cache serves stale modules; `loadstring(node.Source)` gets a true reading, or restart the playtest.

## Testing traps that produced false conclusions
- **Client-set attributes do not replicate to the server.** Setting one client-side then firing a remote and re-reading it locally compares against your own stale write. Set server-side, fire from client, read server-side.
- Judging a rig's weapon grip with **no animation playing** — the arm sits in a default pose. Play the idle clip first.
- An empty plot reads as "0 nameplates" and looks like a broken toggle.

See [[Rig Seating and Animation Laws]] for the R15→R6 grip law found the same way.

## 3. Two more silent-failure shapes (speed-game prototype, 2026-09-07)

**`Instance:GetDebugId()` is PluginSecurity.** It works in `execute_luau`/plugin context, so it reads as a normal API — but from a regular Script or LocalScript it *throws*. Used it as a per-pad cooldown key on the first line of a `Touched` handler, so every upgrade pad silently did nothing. The `Touched` event itself fired fine (a probe connection counted 6 hits); the handler died on line one. **Never key a table by `GetDebugId()` in game code — key by the Instance itself.**

**Flooring a fractional gain every tick rounds it to zero forever.** Walking paid `distance * 0.05` ≈ 0.16 per 0.2s tick into an IntValue via `math.floor(amount + 0.5)` → `floor(0.66)` = 0, every single tick. Walking earned literally nothing and it looked like the detection was broken. **Bank the remainder in a float accumulator and flush only whole numbers:**
```lua
s.fraction += amount
local whole = math.floor(s.fraction)
if whole >= 1 then s.fraction -= whole; value.Value += whole end
```
Any per-tick reward smaller than 1 has this bug.

## More testing traps
- **`Humanoid:Move()` from the SERVER does not move a player character.** The client is the network owner and overrides it — the rig drifts ~5 studs and stops, which reads as "the movement reward is broken". Drive the character from `eval_client_runtime` instead. (Server-side `PivotTo` teleports *do* work; it is continuous control that doesn't.)
- **A cooldown will fail your own test.** Testing "can't afford" then "can afford" on the *same* pad inside the 1.5s debounce made a working purchase look broken. Use a different target, or wait past the cooldown.
- With an animation package equipped, **`Animate.run.RunAnim` stays the default `913376220`** — the clip you actually see while moving is `walk.WalkAnim`. Prefer WalkAnim and play it faster.
- **`PlayerScripts.PlayerModule` may not exist at all.** A fresh 2026 baseplate had only `RbxCharacterSounds` in PlayerScripts — the control scripts are internal now. So `require(PlayerModule):GetControls():GetMoveVector()` throws, and it is not a safe way to read movement intent. `Humanoid.MoveDirection` is also useless as a fallback the moment you set `WalkSpeed = 0` (it reads 0,0,0), and the internal controller overwrites any `Humanoid:Move()` you call every frame.
- **The treadmill lesson from that:** don't zero WalkSpeed to hold a player in place. Detect "standing still" from `AssemblyLinearVelocity` (paired thresholds) and just play the run animation at Action priority. The player is held in place by *not pressing anything*, so walking off needs no special case, no jump-to-exit, and no input plumbing.

