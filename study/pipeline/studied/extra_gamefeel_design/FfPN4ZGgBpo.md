STUDIED 2026-12-14
# Emphasize Objects with Collision (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:29.8–01:09.5**: Highlights solid walkable platforms in red (`00:34.8` *Super Smash Bros. Ultimate* Battlefield) against layered waterfalls, drifting islands, and sky backdrops (`01:04.6–01:09.5`), demonstrating how 3D perspective makes stage depth harder to judge than 2D tilemaps.
- **01:14.5–01:49.3**: Compares vivid foreground/midground stonework and glowing runes (`01:14.5–01:19.5`) with distant mountains/ruins (`01:24.4–01:49.3`): Sakurai's rule to artists — *"Your backdrop is outshining your terrain!"* — stressing that background beauty must never steal visual priority from playable ledges.
- **01:39.3–02:19.1**: Evaluates pure **aerial perspective / haze (`01:39.3`)** to desaturate non-collision scenery: while it clarifies ledges instantly, pushing haze too far flattens visual richness (`01:49.3`). Closes on balancing game clarity with art polish so artists serve gameplay function (`02:14.1–02:19.1`).

## Technique (my words)
Whenever a 3D environment blends foreground gameplay geometry with detailed parallax backdrops, players lose split-second footing and edge reads. Establish a clear value, contrast, and saturation hierarchy between **collision meshes** (crisp silhouettes, higher local contrast, clear ledge trim) and **non-collision set dressing** (softer contrast, controlled aerial perspective, calmer detail density), dialing fog/desaturation just far enough that platforms pop naturally without starving the background of life.

## What I take / fix
- Audit every Roblox arena/obby map from gameplay camera angle in greyscale: walkable floors and climbable ledges must separate instantly from decorative walls, pillars, and distant skybox props.
- Use edge-trim highlights, value contrast, and selective atmosphere/DepthOfField on backdrops rather than noisy textures on non-playable walls.
- Never let VFX or ornate background architecture visually compete with active combat floor boundaries or hazard hitboxes.
