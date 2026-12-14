STUDIED 2026-12-14
# Screen Shake (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:14.6–01:20.3**: Compares *Kirby's Adventure* and *Super Smash Bros.* while breaking down two camera-shake implementations: **1. Move 3D Camera** (distant sky/horizon stays calm, but you must also shift the camera's **"Center Point" / look-at target** in sync or larger than the camera position — *Zelda: Breath of the Wild* diagram at `01:13.0–01:20.3`) vs **2. Offset Rendered Screen** (`00:51.1` shakes everything including HUD, risking **"Empty Space" black gaps around viewport borders** unless scaled up slightly).
- **01:34.9–02:11.4**: *Smash* separates shake into distinct directional **`L / M / S` patterns**, not just amplitude scaling: **`Small`** = vertical-only (`01:49.5`), **`Medium`** = vertical + horizontal (`01:56.8`), **`Large`** = adds Z/depth shake, and **`Sustained` terrain quake** (`02:04.1–02:11.4` keeping lateral shift minimal and predominantly vertical so it doesn't nauseate).
- **02:26.0–02:55.2**: Stage/FOV compensation (`02:26.0–02:40.6` *Flat Zone*'s narrower FOV reduces shake strength so perceived jolt matches normal stages) and **organic decay curves** (`02:47.9–02:55.2` *Game & Watch* reticle crosshairs showing natural damped scatter — Sakurai mentions literally recording mouse scribbles to avoid mechanical spiral math).
- **03:09.8–03:17.1**: Side-by-side **No Screen Shake vs Screen Shake** A/B proof on heavy attacks.

## Technique (my words)
Good screen shake isn't random jitter scaled by a single float — it uses axis-specific patterns (`Small` vertical-only, `Medium` X+Y, `Large` X+Y+Z, `Sustained` vertical rumble), adapts to camera FOV/distance so tight zoom doesn't violently whip the screen, and decays organically from an initial sharp impulse rather than looping symmetrically. When shaking a 3D camera, shifting only camera `Position` while pinning `LookAt` creates unnatural angular wobble; move the look-at target too, or offset the final frame buffer with overscan margin if you want snappy 2D-style punch.

## What I take / fix
- Stop using pure `math.sin` / symmetrical spiral offsets for Roblox camera shake; drive shake with damped organic/noise samples or recorded decay curves starting strong on frame 1.
- Separate shake presets by axis (`Light = Y only`, `Medium = X+Y`, `Heavy = X+Y+Z`, `Quake = damped Y`) and normalize intensity against current camera FOV/zoom distance.
- Whenever offsetting a 3D `Camera.CFrame`, shift both position and focal target cleanly (or apply subtle post-offset shake) so foreground vs horizon stays believable.
