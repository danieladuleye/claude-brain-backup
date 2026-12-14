STUDIED 2026-12-14
# Realistic Roblox ParticleEmitter flipbook fire & smoke: tuning curves, size emitter, and performance
12:26 long, 30 fps. Practical deep-dive on turning Roblox's 8x8 flipbook textures into convincing fire-to-smoke plumes, explosions, and anime VFX while watching CPU budget.

## What the frames show
- **0:00–2:37 (flipbook basics & demo place):** reviews Roblox's Particle Flipbooks release (`2x2 / 4x4 / 8x8` transparent PNG contact sheets) and tests the `8x8` explosion/fire sprite sheet on a `1x1` part. Explains why **`FlipbookLayout = Grid8x8`** + **`FlipbookMode = OneShot`** is required so each puff plays once cleanly from ignition to smoke fade instead of looping fire mid-air (`2:37–3:54`).
- **4:21–7:21 (fire-to-smoke NumberSequence tuning):**
  - `Orientation = FacingCamera`;
  - **`Size` NumberSequence (`4:21`):** ramps up smoothly so fire expands into thick billowing smoke above;
  - **`Transparency` NumberSequence:** soft fade-in at birth (`0.2–0.5` -> `0`) and smooth fade-out at death (`0` -> `1`) so particles never pop in/out sharply;
  - **`Rotation = -30..30`**, **`RotSpeed = -10..10`** for organic asymmetry;
  - `Speed = 1..1.25`, `Acceleration = (0, 2, 0)` (buoyant lift), **`Drag = 5`** (tames runaway upward drift), `Lifetime = 4..5s`;
  - **`LightEmission`** (glowing fire bottom) + lowered **`LightInfluence`** + **`Brightness`** + `Color` gradient (`5:10–7:21`).
- **7:57–9:04 (emitter part size & CPU cost):** warns that emitting from a huge part scatters disconnected puffs (`8:15` — keep emitter small!), and notes **Roblox particle simulation runs on CPU**, causing ~20 FPS dips when spamming many high-res 8x8 emitters (`8:42–9:04`).
- **9:27–11:50 (demo place & pro showcases):** tours Roblox's flipbook demo world (`Ground Smash`, `Color Gradient Sparkles`, `Incompatible Texture` error when a PNG lacks alpha!) and breaks down pro multi-emitter stacks (`Fire` + `Ground Scorch` + `Dust` + `2x Smoke` layers).

## Technique (my words)
1. **Fire-to-smoke in one `8x8 OneShot` emitter:** let the sprite sheet carry the flame->smoke transition while `Size` expands, `Transparency` eases both ends, `Drag ~5` slows rise, and `LightEmission`/`Color` gradient cool from bright orange to dark grey.
2. **Keep emitter volume tight (`1x1` part or small attachment)** and **layer multiple specialized emitters** (fire + scorch + dust + smoke) rather than overloading one emitter.
3. **Flipbook PNGs MUST have a transparent alpha background** (`9:49` incompatible-texture warning).

## What I take / fix
- **Checklist for realistic flipbooks:** `Grid8x8` + `OneShot` + soft `Transparency` fade-in/out + `Drag` + small emitter bounds + alpha PNG.
- Remember flipbooks are **CPU-bound** — budget `Rate` and `Lifetime` carefully in combat-heavy Roblox games.
