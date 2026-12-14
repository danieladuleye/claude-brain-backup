STUDIED 2026-12-14
# Intro to Adobe Animate 2021 Full Course (Ep 0–9: Plan to Parallax & Export) — `170:23, 60.00 fps, TipTut`

## What the frames show
- **00:00–22:43.0 (`Ep 0–1`):** Starts before opening Animate (`PureRef` moodboard + comic-strip paper storyboard thinking in minimal panels -> `1080x1080 @ 24 fps`, `ActionScript 3` so filters stay unlocked, turning `Object Mode` off, converting sketch to `Symbol` for `Alpha`).
- **28:33.0–51:06.8 (`Ep 2`):** Plots orange timing-arc guides (`slow ends, fast middle`) for frame-by-frame animation on `2s` vs `1s`, then adds secondary limb/antenna drag behind the main torso.
- **56:47.6–73:49.8 (`Ep 3`):** Demonstrates `Shape Tween` (raw vector morphing), `Classic Tween` (symbol transforms), and `Classic Ease` acceleration/deceleration curves (`73:49.8`).
- **79:30.6–147:39.7 (`Ep 4–6`):** Paints background plains/mountains/clouds without heavy outlines (`visual hierarchy`), builds color harmonies, animates swaying grass loops, and uses **Layer Parenting (`144:28`)** on a waving background cactus—offsetting limb keyframes later via `Alt+drag` so limbs lag organically behind torso sway without extra manual paths.
- **148:34–161:18 (`Ep 7–8`):** Adds impact grunt WAVs onto keyframes (**switches `Sync` from `Event` to `Stream`** so audio scrubs and stays locked to visual lag, sets Publish audio quality up to `Raw`), adds Camera (`C`), opens **`Window -> Layer Depth` (`grass -300`, `bounce 0`, `hero 200`, `cactus 300`, `floor 400`, `mountains 1000`, `clouds 2000`, `sun 2500`, `sky 5000` with `Maintain Size` toggled ON)** (`159:01.2`), and warns to configure `Layer Depth` *before* keyframing because depth keys per frame.
- **162:38–170:23 (`Ep 9`):** Covers Quick Publish (`MP4`/`GIF`), `Optimize for After Effects` (`uncheck Include Hidden Layers`), **`File -> Export Movie -> PNG Sequence`** crash-proofing for long renders, and `Video/Media` `H.264/H.265` export (`up-res freely to 4K since vector`).

## Technique (my words)
1. **Set `Layer Depth` before placing scene keyframes (`Ep 8`):** Once you have multiple keyframes across layers, Animate resets each new key's Z-depth to `0` unless set up front (or tedious per-key updating with `Maintain Size`).
2. **Always toggle Audio `Sync -> Stream` (`Ep 7`):** `Event`/`Start`/`Stop` are Flash-game triggers that desync from timeline scrubbing and ignore frame drops; `Stream` locks audio cleanly to the playhead for lip-sync and impacts.
3. **Layer Parenting + keyframe stagger = instant secondary motion (`Ep 6`):** Parent limbs to torso and slide limb rotation keys `2–4 frames` later (`Alt+drag` copy) to get natural overlapping whip with zero extra keyframes.

## What I take / fix
- Always collect reference into PureRef + draw a tight comic-strip storyboard before opening animation software—skipping Ep 0 is why projects stall halfway.
- Export long scenes as a **PNG Sequence** backup (`Export Movie`) so an overnight crash never costs finished frames.
