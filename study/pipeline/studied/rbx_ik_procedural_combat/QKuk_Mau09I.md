STUDIED 2026-12-14
# Roblox ParticleEmitter Flipbooks: grid math (2x2, 4x4, 8x8), read order, and all 4 playback modes
2:34 long, 30 fps. Concise visual reference on Roblox `ParticleEmitter` flipbook sprite sheets (`1024x1024` limit) and every `FlipbookMode`.

## What the frames show
- **0:04.5–0:31.5 (strict grid resolutions):** because Roblox caps uploaded textures at `1024x1024`, only three uniform flipbook grids exist:
  - `2x2` = 4 frames @ `512x512` each (`0:18.0`);
  - `4x4` = 16 frames @ `256x256` each (`0:22.5`);
  - `8x8` = 64 frames @ `128x128` each (`0:31.5`).
- **0:36.0–0:40.5 (sheet order):** reads **left-to-right across each row, then top-to-bottom** down the sheet (like reading English text).
- **0:49.5–2:24.0 (the 4 `FlipbookMode`s + `FlipbookStartRandom`):**
  - `Loop`: plays at `FlipbookFramerate` fps until `Lifetime` ends (great for ongoing fire/sparks/auras);
  - `OneShot` (`1:21.0`): **ignores `FlipbookFramerate`** and stretches all frames cleanly across the particle's `Lifetime` (`16 frames / 2s = 8 fps`) — ideal for explosions, slashes, and dissipating smoke puffs;
  - `PingPong` (`1:39.0`): plays forward then reverses (note: each forward+back pass uses 2x frame count, so double `Framerate` or `Lifetime` if you want a full bounce);
  - `Random` (`1:48.0`): picks random cells at `FlipbookFramerate` — great for electric arcs/lightning (`1:48–2:24`) and crackles! Plus `FlipbookStartRandom` to desync looping emitters.

## Technique (my words)
1. **Pick grid density by particle screen size:** `8x8` (64 frames, `128px`) for smooth 60fps hero bursts; `4x4` (`256px`) for crisp close-up fire/smoke; `2x2` (`512px`) for large sharp lightning/slashes.
2. **Use `OneShot` for single bursts/slashes** (automatically syncs animation end to `Lifetime` fade-out) and **`Random` for lightning/glitch sparks** so a 4-frame sheet looks infinitely varied.

## What I take / fix
- **`OneShot` ignoring `FlipbookFramerate` and scaling to `Lifetime`** is a key detail when exporting Krita/Blender VFX flipbook sheets (`1024x1024` transparent PNG, left-to-right, top-to-bottom).
- **`Random` mode on a 4x4 lightning sheet (`1:48`)** gives free non-repeating electricity out of 16 hand-drawn frames.
