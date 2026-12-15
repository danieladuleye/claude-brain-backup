# Forensic Reverse-Engineering Study: CC0 Kenney Racing Kit Vehicles & Studio HDRI

- **Sources Downloaded (100% CC0, Zero Executables):**
  - `D:\Assets\04 Asset Library\CC0_Kenney_Racing_Kit\` (cloned from official `KenneyNL/Starter-Kit-Racing`: 5 `.glb` vehicles, modular track pieces, `colormap.png`, `smoke.png`).
  - `D:\Assets\04 Asset Library\CC0_HDRIs\studio_small_08_2k.hdr` (`5.93 MB` CC0 Poly Haven softbox studio HDRI).

## Forensic Mesh & Hierarchy Breakdown
| Vehicle | Objects | Verts | Faces | Materials | Hierarchy |
|---|---|---|---|---|---|
| `vehicle-truck-red.glb` | 6 | 1,664 | 946 | 1 (`colormap`) | `body`, `underside`, `wheel-front-left/right`, `wheel-back-left/right` |
| `vehicle-truck-yellow.glb` | 6 | 1,681 | 989 | 1 (`colormap`) | `body`, `underside`, `wheel-front-left/right`, `wheel-back-left/right` |
| `vehicle-truck-green.glb` | 6 | 1,890 | 1,104 | 1 (`colormap`) | `body`, `underside`, `wheel-front-left/right`, `wheel-back-left/right` |
| `vehicle-truck-purple.glb` | 6 | 1,392 | 814 | 1 (`colormap`) | `body`, `underside`, `wheel-front-left/right`, `wheel-back-left/right` |
| `vehicle-motorcycle.glb` | 5 | 1,786 | 960 | 1 (`colormap`) | `body`, `fork`, `wheel-front`, `wheel-back` |

## Key Production Takeaways Applied Immediately
1. **1-Draw-Call `10 KB` Palette Texture (`colormap.png`):** Every vehicle uses a single material and tiny color-swatch UV atlas (`814–1,104` faces) — ideal for Roblox traffic/racing/tycoon games.
2. **Modular Rig-Ready Wheel Separation:** Separating `body`, `underside`, and 4 wheel objects with origins at each axle center makes steering + wheel-spin + suspension rigging instant.
3. **Chunky Silhouette Readability:** Protruding 5-segment arched fender flares + thick beveled bumpers + swappable bed/roof accessories (wood rails, rollbar floodlights, roof planks, SUV shell) create distinct vehicles from one shared chassis language.
4. **Applied to Our Own Car Rig (`04_cggeek_sportscar.py`):** Built a full 60-frame looping driving rig (`CGG_Rig_Root` → `CGG_Body_Suspension` pitch/roll/bounce + `CGG_Steer_FL/FR` ±22° yaw + 4 continuously spinning wheels) and lit it with the CC0 Poly Haven `studio_small_08_2k.hdr`.
