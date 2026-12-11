STUDIED 2026-12-10
# Hand-drawn explosion to a game-engine flipbook (an FX artist's pipeline)
7:47 long, 30 fps. A 2D animation program, then an image editor, then a game engine.

## What the frames show (every ~14 s)
- **0:00–0:30:** the finished explosion: an orange and yellow burst with dark smoke lobes, a spark streak, and a brown cookie-like debris disc.
- **1:00–2:30:**
  - canvas set to a **1080 square**; the dark background hidden;
  - all frames selected (edit multiple frames) and scaled to fit the square.
- **2:30–3:30, two exports:**
  - **a 25-frame version**;
  - **a 16-frame version** (duplicate held frames deleted, since the engine would otherwise store duplicate images);
  - PNG sequence named with a trailing underscore for the frame numbers.
- **3:30–4:40:**
  - each frame scaled to **512×512 (bicubic sharper)**;
  - packed into a **4×4 flipbook = 2048×2048**;
  - the sheet shows 16 explosion frames in a grid.
- **4:40–6:30, in the engine:**
  - sliced 4×4 (grid by cell count, pivot centre), 16 sprites dragged into the scene to create the animation clip;
  - **set to 24 fps**;
  - **from frame 5 onward, keys stretched to 2 frames each** to recreate the 25-frame timing (fast start, slower end);
  - loop disabled; the last frame hidden.
- **6:30–7:40:** the effect playing in the scene at 2× scale.

## Technique (my words)
1. **Fit the effect to a square canvas** before export.
2. **Remove duplicate held frames for the sheet,** then **re-create the holds in the engine timing.** It saves texture memory.
3. **512 px per frame × 4×4 = 2048 sheet.** Use a sharp resample.
4. **Timing in the engine:** the first frames on ones (burst), later frames held 2 (settle). This matches the exposure ramp in mmKOizI73PM.

## What I take (Roblox)
- **ParticleEmitter flipbooks** support 2×2, 4×4 and 8×8 layouts. Same pipeline:
  1. draw the explosion;
  2. remove holds;
  3. pack 4×4 at 1024 or 2048;
  4. set the emitter FlipbookMode to OneShot and use lifetime and framerate to approximate the ramp. Ones then twos isn't directly settable, so bake the holds as duplicate cells if it matters.
