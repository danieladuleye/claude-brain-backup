STUDIED 2026-12-14
# R6 procedural raycast leg-stepping system using a pants-only leg ViewModel
10:39 long, 30 fps. Builds a client-side procedural leg-planting system for R6 characters by cloning a leg-only ViewModel and raycasting terrain height with alternating step locks.

## What the frames show
- **0:00–2:55 (setup):** forces R6, spawns a blank R6 rig (`ViewModel`), deletes `Head`, `Torso`, `Left Arm`, `Right Arm` leaving only legs + pants (`ReplicatedStorage.ViewModel`), creates a `1x1` `RayPart` (`ReplicatedStorage.RayPart`), and drops a LocalScript into `StarterCharacterScripts`.
- **3:40–7:21 (welding ray emitters + single-leg alternation):** clones `ViewModel` into the character (`CanCollide = false`), welds two `RayPart` emitters above/in front of the left and right hips, stores the default leg `CFrame` offsets, and tracks `leftLegTurn` / `rightLegTurn` booleans so **only one leg steps at a time**.
- **7:43–10:03 (raycast + step offset):** raycasts downward from each `RayPart` (`RaycastFilterType.Exclude` filtering both the character and `RayPart`s), grabs the hit `Y` height + forward stride offset (`7:43–9:40`), and updates the ViewModel leg `CFrame`s inside `RunService` loop (`10:03` notes adding death cleanup + server replication later). Also admits in the intro (`0:00`) that mutating the player's own `Motor6D.C0`/`C1` directly is cleaner than duplicating a leg ViewModel.

## Technique (my words)
1. **Alternating step lock (`leftLeg` / `rightLeg` turn flags):** prevents both legs from lifting/stepping simultaneously on slopes or stairs.
2. **Prefer `Motor6D.C0`/`C1` over a cloned leg ViewModel** (as the author notes at `0:00`) to avoid double-leg shadow/accessory sync bugs, keeping the exact same downward raycast + forward stride target math.

## What I take / fix
- **Mutate existing `Motor6D.C0` / `IKControl` rather than hiding real legs + spawning a leg ViewModel** — cleaner shadows, armor, and multiplayer replication.
- **Filter both character AND ray emitter parts** in `RaycastParams` so rays never self-collide.
