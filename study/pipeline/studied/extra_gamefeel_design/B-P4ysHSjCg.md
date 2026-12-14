STUDIED 2026-12-14
# Hit Marks (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:19.3–01:07.4**: *Super Smash Bros. Ultimate* **Pierce / Shock / Guard / Comic Flash** hit effects tuned to match stylized vs grounded art styles.
- **01:26.7–03:51.6**: Seven explicit Hit Mark rules illustrated live in-engine: **1. Flashy proportional to impact** (`01:26.7`), **2. High-contrast balanced values** (`01:36.3–01:46.0` warning against blown-out pure Additive blending), **3. Accurate placement** (tougher as cameras zoom out and hitboxes widen), **4. Layered elements (`02:14.9–02:34.1`: directional shockwave behind + upward spark bursts + material-specific metal sparks)**, **5. Don't eclipse fighters** (`02:43.8–02:53.4`: lowering Z-priority cleanly fails because terrain clips it, so compose rings/sparks radially around or behind the contact point), **6. Short, sharp duration** (`03:03.0`, even shorter on multi-hits), and **7. Contrasting brightnesses (`03:22.2–03:51.6`: placing a DARK/black backing card behind bright additive flashes so hits remain equally readable over bright skies, snow, or dark caves!)**.
- **04:20.1–04:39.4**: Animating hit-mark sparks *during* hitstop ("free time" for visual impact), plus *Smash Ultimate*'s **DI indicator**: tilting the stick during hitstop spawns a **blue directional path (`Upward Path` vs `Sideways Path`, `04:29.8`)** giving players immediate feedback on knockback influence.

## Technique (my words)
A hit mark has to communicate damage strength, hit location, and attack type in a split second across any stage lighting without swallowing the characters. Layer a dark-alpha backing shape underneath bright additive sparks so white stages don't wash out the flash, keep core contact rings compact or offset behind characters instead of burying Z-order into floor geometry, and let particles/sparks stay alive *inside* hitstop freeze frames so the paused moment still crackles with energy.

## What I take / fix
- Always pair bright `LightEmission = 1` Roblox hit particles/billboards with a dark/black high-contrast core burst or smoke backing so bright daytime skyboxes never erase hit confirmation.
- Make hit VFX keep running (or step independently) during character hitstop freezes, and add directional spark trails pointing along knockback vector so combat reads effortlessly.
- Scale hit-mark lifetime strictly by attack cadence — multi-hit flurries need tiny, ultra-fast sparks so they don't blur into one unreadable blob.
