# GitHub & Open-Source 3D Resources Catalog
*Compiled 2026-12-04*

> Everything here is free/open-source unless noted. Check each repo's license before commercial use.

---

## 1. Curated Lists (Start Here)

| Repo / Link | Stars | What it is |
|---|---|---|
| [agmmnn/awesome-blender](https://github.com/agmmnn/awesome-blender) | ~7K | THE master list — add-ons, tutorials, assets, communities, everything Blender |

---

## 2. Modeling

| Repo / Link | What it does |
|---|---|
| Blender's built-in modeling tools | Box modeling, booleans, modifiers — the baseline |
| [Blender Game Tools](https://github.com/search?q=blender+game+tools) | Batch export, LOD generation, collision setup for game engines |
| [Folded Paper Engine](https://github.com/search?q=folded+paper+engine+blender) | Paper-craft style 3D models in Blender |

---

## 3. Sculpting

| Tool | License | Notes |
|---|---|---|
| [AIGODLIKE/Bbrush](https://github.com/AIGODLIKE/Bbrush) | GPL v3 | ZBrush-style sculpting in Blender — Blender 4.4+ |
| [Sculptools: Palette](https://github.com/ProjectArgo-dev/Sculptools_Palette) | Free | One-key brush palette popup — Blender 4.5 LTS+ |
| [Sculpt Subtools](https://github.com/danisolerdev/blender-sculpt-addons) | GPL v3 | Blender 5.0+ sculpting sub-tools |
| Blender Studio Brushstroke Tools | Free | Official brushstroke tools from Blender Studio (Nov 2024) |

---

## 4. Rigging & Animation

| Repo / Link | What it does |
|---|---|
| [Geppetto](https://github.com/search?q=geppetto+blender+rigging) | Auto-rigging for game characters |
| [GameRig](https://github.com/search?q=gamerig+blender) | Game-optimized rig generator (alternative to Rigify) |
| [Rigi All](https://github.com/search?q=rigi+all+blender) | Auto-rigging add-on |
| [Commotion](https://github.com/search?q=commotion+blender+animation) | Offset animation for shape keys and F-curves |
| [text2motion/blender-integration](https://github.com/search?q=text2motion+blender) | AI text-to-motion animation in Blender |
| Blender Studio — Stylized Character Workflow | Free course + .blend files for full character pipeline |
| Blender Studio — Low Poly Character Creation | Free course for game-ready low-poly characters |

---

## 5. Texturing & Materials

| Tool | License | What it does |
|---|---|---|
| [ArmorPaint](https://github.com/nicbarker/armorpaint) | zlib/libpng | Standalone 3D texture painter — the open-source Substance Painter (~4.4K stars). **v1.0 released Sept 2026** |
| [Ucupaint](https://github.com/ucupumar/ucupaint) | GPL v3 | Layer-based texture painting INSIDE Blender — v3.0 out Nov 2026 |
| [Material Maker](https://github.com/RodZill4/material-maker) | MIT | Procedural material authoring (like Substance Designer) |
| TextureCraft | Open-source | Pure Rust 3D texture painting |
| [LigidPainter](https://merttetik.itch.io/ligidpainter) | Free | Standalone 3D texture painting app |
| Blender built-in Texture Paint | — | Direct painting on meshes with stencils and brushes |

---

## 6. Geometry Nodes

| Repo / Link | What it does |
|---|---|
| T3D GN Presets | Pre-built geometry node setups for common operations |
| GN Presets Lite | Lightweight geometry node library |

---

## 7. Blender → Roblox Export Pipeline

| Tool | What it does |
|---|---|
| [Roblox Blender Plugin](https://create.roblox.com/docs/art/modeling/roblox-blender-plugin) | Official open-source add-on — links Roblox account, transfers models directly to Studio. Default scale: .01 (Blender Meters → Studs) |
| [NExport](https://devforum.roblox.com/t/nexport-an-alternative-to-robloxs-gltfobj-export/4603684) | Community alternative to Roblox's GLTF/OBJ export — Blender add-on + Studio plugin pair |
| [VBake](https://github.com/kirbymonk/VBake) | Merges Roblox models into single colored mesh, one-click FBX export — great for optimization |
| EasyMesh Batch Exporter | Blender extension for batch FBX/OBJ export |

**Pipeline caveat:** Blender can't know Roblox-specific MeshPart properties. Re-uploading a mesh can overwrite Studio-side property changes — plan for that.

---

## 8. AI-Powered 3D Tools

| Repo / Link | What it does |
|---|---|
| [HuggingFace meshgen](https://github.com/search?q=huggingface+meshgen) | AI mesh generation models |
| [Modly](https://github.com/search?q=modly+3d+ai) | AI-assisted 3D modeling |
| [3D-Agent](https://github.com/search?q=3d-agent+blender) | Agent-based 3D scene generation |
| [ComfyUI 3D Extension](https://github.com/search?q=comfyui+3d+extension) | 3D generation nodes for ComfyUI (our local setup) |
| [StableGen](https://github.com/search?q=stablegen+blender) | Free — textures via ComfyUI inside Blender |
| [UVgami](https://github.com/search?q=uvgami) | Free auto UV unwrapping |
| [Tripo](https://www.tripo3d.ai/) | AI 3D generation with hand-painted mode |

---

## 9. Free 3D Asset Sources

| Source | What you get |
|---|---|
| [Kenney.nl](https://kenney.nl/) | Hundreds of CC0 low-poly packs — all same art style, mix freely |
| [Quaternius](https://quaternius.com/) | 150+ nature models, characters, vehicles — CC0 |
| [KayKit](https://kaylousberg.itch.io/) | Dungeon packs, medieval, sci-fi — free tiers |
| [itch.io 3D Assets](https://itch.io/game-assets/tag-3d) | Massive collection of free game-ready 3D packs |
| [M3-org/retro3d-assets](https://github.com/M3-org/retro3d-assets) | Commercially usable retro-style game assets |
| [Sketchfab](https://sketchfab.com/) | Downloadable models with CC licenses |
| [Poly Haven](https://polyhaven.com/) | CC0 HDRIs, textures, and models |

---

## 10. Character Creation Pipelines

| Resource | Notes |
|---|---|
| Blender Studio — Stylized Character Workflow | Full free course: concept → sculpt → retopo → rig → animate. Includes .blend files |
| Blender Studio — Realistic Human Research | Photo-real character pipeline |
| Character Creator 5 → Blender | Generate base in CC5, export via free Blender plugin. Trial version available |
| Rigify (built-in) | Blender's built-in auto-rigger — generates game-ready control rigs |
| GameRig | Game-optimized alternative to Rigify |

---

## 11. Game Dev Specific

| Tool | What it does |
|---|---|
| [Blender Game Tools](https://github.com/search?q=blender+game+tools) | Batch export, LOD, collision for game engines |
| [EasyMesh](https://extensions.blender.org/add-ons/easymesh-batch-exporter/) | Batch mesh export |
| Blender's Decimate modifier | Quick LOD generation |
| Blender's Bake system | Texture baking for game-ready assets |

---

## What to Learn First (Priority Order for Daniel)

1. **Roblox export pipeline** — official plugin + VBake for optimization
2. **ArmorPaint or Ucupaint** — texture painting without Substance
3. **Sculpting basics** — Bbrush for ZBrush-style work inside Blender
4. **Rigging** — Rigify first, then GameRig for game-specific rigs
5. **AI tools** — ComfyUI 3D extension + StableGen for AI-assisted texturing
6. **Geometry nodes** — procedural generation for environments and props
7. **Character pipeline** — Blender Studio's stylized workflow course

---

*Tags: blender, 3d-modeling, rigging, animation, texturing, sculpting, roblox-export, ai-3d, game-dev, resources*
