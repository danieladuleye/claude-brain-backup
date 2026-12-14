STUDIED 2026-12-14
# Double-magazine FPS tactical reload trick in Blender + Roblox viewmodel
11:25 long, 30 fps. Shows the standard FPS viewmodel illusion for pulling a fresh magazine (`Mag2`) out while ejecting `Mag1`, then silently swapping them off-screen before frame 1.

## What the frames show
- **0:00–2:37 (Studio setup):** duplicates the gun's magazine as `Mag2`, poses a round (`Bullet`) inside `Mag2`, welds `Bullet` to `Mag2` using Easy Weld (`Animatable` unchecked on the bullet), unanchors/no-collides everything, and copies `Mag1`'s exact position onto `Mag2`. Also drags the idle arms down slightly before exporting so players don't briefly see T-posed straight arms while loading (`2:37`).
- **4:57–7:21 (Blender viewmodel & camera):** exports viewmodel to Blender, deletes default scene, `Rebuild Rig`, adds Camera (`FOV = 100`) constrained with `Copy Location` + `Copy Rotation` to `FakeCamera`, enables Auto Keying (`Location & Rotation`), and keys an initial `I` pose across all bones.
- **8:33–11:01 (the double-mag illusion):**
  1. On **Frame 1**, moves **`Mag2` completely off-screen below the bottom-left corner** (`8:33`) where the left hand will reach;
  2. During the reload (`9:36`), left arm drops off-screen, grabs `Mag2`, brings it up, knocks out `Mag1` (which falls off-screen below), and seats `Mag2` into the magwell;
  3. While `Mag1` is hidden off-screen below at the end of the clip, **teleports `Mag1` instantly back into the gun / `Mag2` back off-screen** (`10:21–10:39`) on 1 frame so Frame N seamlessly loops back to Frame 1 (`11:01`)!

## Technique (my words)
1. **Two magazines (`Mag1` + `Mag2`) solve single-mesh reload loops:** hide `Mag2` off-screen under the camera on frame 1, swap it in during reload while `Mag1` drops out of sight, then 1-frame snap-reset both while concealed so the next shot/reload matches Frame 1.

## What I take / fix
- **Off-screen 1-frame prop reset (`10:21`)** is a classic FPS/sword-sheath/item-toss trick: any time a reload or throw needs a "fresh" prop, hide a duplicate off-screen and snap-swap while concealed.
