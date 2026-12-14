STUDIED 2026-12-14
# Video Study: `qB1KBbq8-tM` — How I Fixed Claude Opus 5.5's Generic 3D Models (Free Blender Skills) | Devlog #4
- **URL:** https://youtu.be/qB1KBbq8-tM
- **Channel:** Arthur P L S Santos (`@arthurplssantos`, 1,850 subscribers)
- **Uploaded:** 2026-11-27 | **Views:** 22,154 | **Likes:** 437 | **Comments:** 56
- **Duration:** 341.8s (`5:42`) | 1280x720 | **Transcript:** `qB1KBbq8-tM.en.vtt` | **Sheets:** 4 @ 1/10 fps
- **Tools & Links:** Claude Code (Opus 5.5), Blender + Blender MCP (`uvx blender-mcp`), Unity, ElevenLabs (AI narration/SFX), Google Street View refs, **`https://github.com/arthur-pedro/blender-object-bundle`** (MIT license — requires **SkillSpector** scan before installing), `https://www.vibegameflow.com/en/loja`

## What the frames show (Beat Table)
| Time | Beat | What is shown on screen |
|---|---|---|
| `0:00–0:20` | Hook / Setup | Stylized Brazilian-vibe low-poly village in Unity (car driving dirt road, corner house, glowing street lamps, `R$ 150` HUD) |
| `0:20–0:50` | Modeling Blind | Generic smooth cylindrical lamp Claude made alone (`0:30`) vs side-by-side `REFERENCE` (chunky faceted wood/stone lantern post) vs `CLAUDE ALONE` (`0:40`) |
| `0:50–1:39` | Teach Me | Modeling step-by-step from bottom up (`1:00–1:20`) with Claude coaching keys/extrusions; `1:30` 3-way compare (`REFERENCE` vs `CLAUDE ALONE` vs `WITH ME`) |
| `1:40–3:19` | Taste Into Skills | Codifying lamppost rules into a skill; wooden pier (`1:40`), camping backpack (`1:50`), roof racks (`2:00`), bench + lantern (`2:10`), car chassis (`2:20`), Google Street View concrete pole -> curved Blender arm (`2:30–2:40`), stylized 2-story house & `BODEGA` shop (`2:50–3:10`) |
| `3:20–4:14` | Trees / Vegetation | Icosphere blob trees (`3:20`) -> sculpted trunk (`3:30`) -> dense diamond-leaf tree (`3:40`) hitting **`113,000 VERTICES`** (`3:50`) -> simplified faceted tree (`4:00`) in Unity with wind + fade + dot shadows |
| `4:15–5:36` | In Game & Repo | Night headlights (`4:20`), hatchback (`4:30`), GitHub repo **`arthur-pedro/blender-object-bundle`** (`4:40`, `MIT`, `.claude-plugin`, `skills/`, `examples/`), README install commands (`5:00`), gas station pump (`5:10`), end card (`5:30`) |

## Workflow & Technique
1. **Calibrate style on 1 hero prop by hand first:** Build one asset ring-by-ring with AI guiding hotkeys so you can explicitly name your style rules (e.g., sharp 90-degree corners, no bevels, subtle intentional crookedness, faceted proportions).
2. **Script-rebuild instead of direct vertex nudging:** Don't have Claude move vertices interactively via MCP; have it write a deterministic Python script (`blender -b --factory-startup -P <script.py>`), check closed manifold geometry, render side-by-side against a single reference image, and regenerate cleanly from script on edits.
3. **3-skill split (`object-modeling`, `vegetation-modeling`, `vehicle-modeling`):** Separate skills prevent tree foliage (`113k` verts) or multi-part vehicle hierarchies from breaking prop topology rules.

## Claims & Red Flags
- **Repo verified visually:** `github.com/arthur-pedro/blender-object-bundle` appears clearly on screen (`4:40–5:00`, `5:30`) with MIT license and `.claude-plugin` layout. Narration uses ElevenLabs (openly disclosed in description & `5:20`).
- **Safety:** Do not install without running SkillSpector first.

## What's worth stealing for Daniel
- **Exact reinforcement of Daniel's Blender workflow:** Rebuild-from-script + side-by-side render comparison against a reference image + explicit vertex-budget sanity checks (`113k` vert catch on trees!).
- **Inspect `arthur-pedro/blender-object-bundle` (post-SkillSpector)** for its `SKILL.md` verification checklist and "tutorial mode" pattern.
