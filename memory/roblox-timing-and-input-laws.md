---
name: roblox-timing-and-input-laws
description: "Roblox timing/input traps: os.clock in replicated attributes, VehicleSeat Float axes, re-seat paths wiping ability state, invisible parts casting shadows, mouse-drag tracking, and join-restores that poll a tick count instead of waiting on the profile"
metadata: 
  node_type: memory
  type: reference
  originSessionId: d41bdbd5-fdd9-4a92-bdce-247d9538285f
  modified: 2026-08-14T00:52:09.320Z
---

Four traps, all found the hard way in [[rodeo]] on 2026-08-13. Each one works perfectly in a Studio solo playtest and breaks (or degrades) on a real server or a real device.

**1. `os.clock()` is per-process. Never put it in a replicated attribute.**
The server wrote `ChargeUntil = os.clock() + duration`; clients compared it against their own `os.clock()`. In Studio solo the server and client share one process so it lines up exactly — on a live server they are unrelated numbers, so every charge telegraph, stun window and cooldown read on the client is garbage. Use `workspace:GetServerTimeNow()` on **both** sides for anything that crosses the wire. Purely local timers can stay on either clock, but mixing the two in one file is how this hides: convert the whole file, not just the attribute lines.

**2. `VehicleSeat.Throttle` / `.Steer` are integers; `.ThrottleFloat` / `.SteerFloat` carry the analog value.**
Reading the int properties turns a thumbstick and a phone's on-screen stick into a keyboard: full speed or nothing. Read the Float ones, falling back to the int (`math.abs(float) > 0.05 and float or int`) so no platform is left out. Matters most on mobile, which is the priority platform.

**3. A function that doubles as the "re-seat" path must be idempotent.**
`AnimalService.setMounted` was called by the mode loop every 0.25s whenever the rider was not in the seat. It also cleared `ChargeUntil` / `StunnedUntil` / `DashUntil` and re-pivoted the mount under the rider. So being bumped out of the seat for one tick silently swallowed whatever ability was mid flight. Fix: capture `local entering = entry.mode ~= "mount"` at the top and gate the resets and the re-park on it. State resets belong to the mode *transition*, not to the repair.

**4. An invisible part still casts a shadow.**
Setting `Transparency = 1` on the world for a cutscene leaves dark blobs lying on the floor from triggers and hitboxes that were already invisible. Clear `CastShadow` on **every** part, not just the ones being hidden, and remember the old value so the restore is exact.

**5. A mouse drag cannot be tracked by comparing InputObjects.**
The standard slider pattern is: remember the InputObject from `InputBegan`, then in `InputChanged` check `input == remembered`. That is correct for **touch**, where the same InputObject carries the movement. For a **mouse** it never matches: the press is a `MouseButton1` InputObject and the movement arrives as a separate `MouseMovement` one, so the slider silently degrades to click-to-set with no dragging. Track a boolean plus the touch InputObject, and accept `MouseMovement` unconditionally while that boolean is set.

**6. "Button named the same as its parent" is not enough to mean "card".**
`ButtonAnimator.animationTarget` animated the parent frame whenever the button's name matched its parent's, which was meant for full-bleed cards. It also caught a small Equip button inside a large Equip panel and popped the whole panel on hover. Add a fill test — `Size.X.Scale >= 0.9 and Size.Y.Scale >= 0.9` — before treating the parent as the target.

**7. The ScrollingFrame Scale trap has a UIGridLayout form.**
Same root cause as the egg shop rows: `UIGridLayout.CellSize`, `CellPadding` and a `UIPadding` authored in Scale all resolve against the CANVAS. With `AutomaticCanvasSize` the canvas comes from the content, so the grid grows itself without bound once there are enough tiles to fill a row. Keep the designed proportions but resolve them against the frame's own `AbsoluteSize` and write them back as offsets, and drive that off `AbsoluteSize` only — never off `AbsoluteContentSize`, which puts the loop straight back.

**8. A join-restore must wait on the DATA, not on a tick count.**
Found in [[split-slimes]] on 2026-09-03: a join restored coins, plot and upgrades but no food at all, and nothing warned. Every service that restores something on join was spinning its own `for _ = 1, N do ... IsLoaded ... end` poll with its own hand-picked N, and they had drifted apart — most waited 200 ticks, the food shelf waited 100. On a slow load the shelf is therefore the first and only thing to fall off, and it fails **silently**: the save is perfectly intact, nothing minted the Tools, and the player just has no food for the session. Two lessons. Divergent magic numbers across services that all wait for the same thing is a bug waiting for a slow day — give the data layer one `WaitForLoad(player)` that waits for the profile *or* for the player to leave, and have every restore call it. And when one subsystem is missing after a join but the rest arrived, suspect the wait, not the save — check the DataStore before touching any restore logic.

Related: [[ai-anti-flicker-laws]], [[roblox-optimization-laws]], [[rig-seating-and-anims]], [[ui-scale-only]].
