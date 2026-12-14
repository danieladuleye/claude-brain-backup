STUDIED 2026-12-14
# Video Study: `uwIY2SN4zoI` — Make the best AI stylized 3D MAPS for Roblox or any game
- **URL:** https://www.youtube.com/watch?v=uwIY2SN4zoI
- **Channel:** YorusDevs (`@YorusDevs`, 5,310 subscribers)
- **Uploaded:** 2026-11-24 | **Views:** 40,428 | **Likes:** 897 | **Comments:** 55
- **Duration:** 626.1s (`10:26`) | 1280x720 | **Transcript:** `uwIY2SN4zoI.en-orig.vtt` | **Sheets:** 7 @ 1/10 fps
- **Tools & Links:** Codex (image concept art + **Fable 5.2** until weekly limit hit -> **Claude Opus 5.5** finished max pass), Blender (code-built solids), **YorusPhoto** (creator's Photocraft-style stroke engine, `youtu.be/u5ig8f1Nzyg`), Roblox Studio, `discord.gg/yorusdevs`

## What the frames show (Beat Table)
| Time | Beat | What is shown on screen |
|---|---|---|
| `0:00–0:45` | Hook & Concept Art | Finished anime-watercolor desert FPS town (`0:00–0:10`), Codex concept art (`0:20–0:30`), graphic: `NO 3D GENERATOR / EVERY MODEL: BUILT BY CODE / EVERY TEXTURE: PAINTED STROKE BY STROKE` (`0:40`) |
| `0:46–1:43` | Grid Plan & Bot Test | `40 x 32` grid @ `8 studs/sq` (`0:50`), 15 buildings + `51` cover blocks (`1:00`), 24 bots initially bottlenecking 1 lane (`1:10`) -> lane timing & sightline balancing (`1:20`), `FAIR FIRST, PRETTY AFTER` (`1:30`) |
| `1:44–2:19` | Parametric Recipes | `DESERT_WALL_PLAIN.PY` (`build()` + `paint()`, `1:50–2:00`); **183** closed-solid recipes (plus low-graphics LODs) |
| `2:20–3:52` | 3-Pass Town Build | Named building jobs (`Tea House` `2:20`, `Bathhouse`, `Oil Press` `2:40`, `Spice Hall`), varied footprints (`L / U / H / Ring / Broken Corner`, `2:50`), first try -> Fable 5.2 weekly limit 100% -> Opus 5.5 finish (`3:00–3:20`), **5,946 pieces (~2M tris) built in 7s**, **864 Studio uploads all approved** (`3:30–3:40`) |
| `3:53–6:18` | 5 Watercolor Look Rules | Measured palette (`#FBC599` / `#F8C8AO`, `4:00`), Rule 1–4 (`Peach/Apricot/Salmon`, flat base, angled `+1` step strokes, bottom turquoise band `4:10–4:50`), Rule 5 (`NO PAINTED SHADOWS` — **lavender** under ledges, pale edge glaze + dark crevice glaze, matte roughness = zero plastic shine `5:00–5:50`) |
| `6:19–7:23` | Stroke-as-Numbers | Pilot wall = **`6,256 strokes`** written as exact numbers (`where: -0.60, -0.20`, `length: 1.7 studs`, `angle: 38°`, `width: 0.5 studs`, `color: hot tone`, `6:30–6:40`); avoids camouflage & bricked-up windows (`6:50`) |
| `7:24–8:12` | Functional Dressing | Room-specific props in groups of 3–5 with clear run lanes; competitive cover identical for all, small props (`jars, cushions`) culled on low graphics (`8:00`) |
| `8:13–9:56` | Skybox, Edge & Destruction | Perimeter wall + custom 6-face painted skybox (fixed Roblox face flip/rotation `8:20–8:40`) + 12 flat theater-set backdrops + sliding painted sandstorm; destructible **underlying box map** (`NOTHING HOLDS A FLOOR UP? IT FALLS`, `9:20–9:40`) |

## Workflow & Technique (Highest-Signal Takeaways)
- **"Fair first, pretty after":** Validate FPS/arena maps on an `8-stud` grid with graybox bots *before* generating any art.
- **No 3D AI mesh generators:** Procedural Python `build()` recipes keep meshes watertight/manifold for destruction and cheap to iterate (`5,946` pieces assembled in `7s`).
- **Anti-slop painterly texturing:** Replace noisy AI textures with **one color family**, **1-step value shifts** (`+1` lighter/darker), **lavender AO** instead of gray/black, **matte roughness** (zero plastic shine), and per-wall mix variations (`Version A/B/C`) so streets don't tile identically.
- **Roblox skybox gotcha:** Roblox flips/rotates specific cubemap faces; account for that when slicing a single painted panorama into 6 skybox faces.

## Claims & Red Flags
- **Plausible & well-evidenced:** Shows actual Python code, Blender/Studio builds, upload count (`864`), triangle count (`~2M`), and failure modes (camouflage strokes, bricked-up windows, skybox seams). Note YorusPhoto is the creator's own tool (`youtu.be/u5ig8f1Nzyg`).

## What's worth stealing for Daniel
- **Adopt the 5 Watercolor/Stylized Paint Rules** (especially *no gray shadows — use lavender/cool tint*, *1-step value contrast*, *zero shine / matte roughness*, and *per-wall variation*) directly into Daniel's `photocraft` / `blender-texturing` workflows!
- **Graybox + bot/nav test on an 8-stud grid** before dressing any Roblox arena/map.
- **Keep gameplay cover identical across graphics tiers** while culling decorative small props on low graphics for mobile performance.
