STUDIED 2026-12-14
# CG Fast Track Part 2: `Quad View` sword modeling, `Proportional Editing`, `Object` vs `Generated` projection, and `IOR Level`
2:00:34 (7233.8s) long, 30 fps. Complete beginner-to-intermediate hard-surface sword modeling and procedural/image shading course (`CG Fast Track`).

## What the frames show
- **0:00–0:35 (Viewport setup, `Lazy Viewport`, & `Quad View`):** introduces `G/R/S` + axis snapping (`X/Y/Z`) and optional `Lazy Viewport 1.3+` (`0:11.1`, locking `W` accidental selection toggle), teaches `Ctrl+R` loop cuts (`0:20.1`), `Toggle Quad View` (`0:15.6`) for tracing ortho refs, and frequent **`Save Incremental`** (`0:31.3`).
- **0:40–1:20 (Blade, crossguard, star pommel & `Proportional Editing`):** extrudes beveled diamond blade sections (`0:26.8–0:47.0`), curves the crossguard gently using **`Proportional Editing` (`O`)** (`0:51.4–0:55.9`), adds ribbed cylinder grips + torus rings (`1:04.9–1:11.6`), and carves an inset star pommel emblem (`1:09.4–1:16.1`).
- **1:25–1:58 (Texture Coordinates, `AgX`, & `IOR Level`):** contrasts **`Generated`** (bounding-box normalized across whole object) vs **`Object`** (origin-centered tiling/scaling, `1:29.5`), verifies `AgX` View Transform (`1:40.7`), lowers `Principled BSDF -> Specular IOR Level` (`0.5 -> 0`, `1:49.0`) to kill plastic sheen on leather wraps/cloth, and adds glowing rune emission (`1:54.1–1:58.6`).

## Technique (my words)
1. **Drop `Principled BSDF -> Specular IOR Level` toward `0` (old `Specular`) for matte leather, cloth, and raw wood wraps:** stops default `0.5` dialectrics from looking like shiny plastic under strong rim lights.
2. **Pick `Texture Coordinate -> Generated` when fitting a custom emblem across a bounding box, `Object` when tiling seamlessly from object pivot without stretch.**
3. **Use `Proportional Editing (O)` + smooth scroll radius on crossguards/blades instead of nudging edge loops one-by-one:** keeps organic curves completely free of dents.

## What I take / fix
- **`IOR Level` (`0` for matte cloth/leather vs default `0.5`) + `AgX` color management** immediately upgrades lookdev realism on weapons and outfits.
- `Toggle Quad View` (`Ctrl+Alt+Q`) + orthographic background blueprint is still the fastest accuracy check for melee weapons and vehicles.
