STUDIED 2026-12-14
# Flipbook sprite sheets for Jujutsu Shenanigans `Particle Emitter` (`spritesheetgenerator.online`)
0:51 (51.2s) long, 25 fps. Rapid walkthrough creating custom flipbook sprite sheets for Roblox / Jujutsu Shenanigans particle emitters.

## What the frames show
- **0:00–0:13 (Opening emitter node):** opens the `JJ's Particle Emitter` panel in-game (`0:04.5–0:13.5`) showing `Timeline`, `Conditions`, and `Properties`.
- **0:18–0:40 (`spritesheetgenerator.online` pack settings):** uploads frame PNGs into `spritesheetgenerator.online` (`0:18.0`), configures **`Columns: 4`** with **`Padding: 0 x 0`** (`0:40.5`), and exports the combined grid texture.
- **0:22–0:49 (Uploading & wiring `Flipbook Size`):** uploads the sprite sheet as a Roblox Decal, pastes the texture ID into `TEXTURE` (`0:27.0`), enables flipbook playback (`0:31.5`), and sets `Flipbook Size` (`4x4` etc.) to play the animated particle sequence cleanly (`0:45.0–0:49.5`).

## Technique (my words)
1. **Zero-pad sprite grids (`Padding: 0 x 0`) for Roblox flipbooks:** Roblox `ParticleEmitter` flipbooks assume tight uniform grid cells (`2x2`, `4x4`, `8x8`); padding shifts frames off-center.
2. **Match `Columns` (`4` for `4x4`) directly to Roblox `FlipbookLayout` (`Grid4x4`):** prevents sliced or drifting frames during playback.

## What I take / fix
- Quick browser tool (`spritesheetgenerator.online`, `Columns=4`, `Padding=0x0`) works cleanly when turning rendered Blender/Krita 2D FX frames into Roblox `Grid4x4` flipbooks.
- Always test resulting Decal sheets in Studio with `FlipbookMode` (`OneShot` vs `Loop`) and check alpha fringe.
