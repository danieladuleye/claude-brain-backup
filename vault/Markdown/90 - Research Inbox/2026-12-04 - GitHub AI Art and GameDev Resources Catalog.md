# GitHub AI Art & GameDev Resources Catalog
*Compiled 2026-12-04 — search GitHub, web, and curated awesome-lists*

---

## 1. ComfyUI Ecosystem (Local AI Image Generation)

| Repo | What it does | Stars |
|------|-------------|-------|
| **comfyanonymous/ComfyUI** | Node-based Stable Diffusion GUI, our local install | 70k+ |
| **ltdrdata/ComfyUI-Manager** | One-click install/update custom nodes from inside ComfyUI | 10k+ |
| **ltdrdata/ComfyUI-Impact-Pack** | Detector, detailer, upscaler, SAM nodes — the essential pack | 3k+ |
| **Fannovel16/comfyui_controlnet_aux** | All ControlNet preprocessors (Canny, Depth, OpenPose, Lineart, etc.) | 4.2k |
| **cubiq/ComfyUI_IPAdapter_plus** | IP-Adapter for style/character transfer via reference images | — |
| **WASasquatch/was-node-suite-comfyui** | 100+ utility nodes (image math, text, compositing) | — |
| **pythongosssss/ComfyUI-Custom-Scripts** | UI improvements: image feed, autocomplete, favourites | — |

**Curated list:** [awesome-comfyui](https://github.com/comfyanonymous/ComfyUI) — check the community wiki for node directories.

---

## 2. AI Upscaling

| Tool | Notes |
|------|-------|
| **xinntao/Real-ESRGAN** | The standard 4x upscaler; supports alpha channels for sprites |
| **upscale.wiki model database** | Community-trained ESRGAN/Real-ESRGAN models for game textures, pixel art, anime |
| **SWTOR Textures Upscaler** (GitHub) | 4x with six models, can swap textures into materials directly |
| **Upsampler.com** | Free web upscaler for game assets and pixel art (no sign-up) |

**Pixel art caveat:** Real-ESRGAN is trained on photorealistic degradation; for pixel art, use dedicated pixel-art ESRGAN models from upscale.wiki.

---

## 3. LoRA Training (Custom Style Models)

| Tool | What it does |
|------|-------------|
| **kohya-ss/sd-scripts** | THE core training toolkit for SD 1.5, SDXL, SD3, FLUX. Supports LoRA, LoHa, LoKr, DreamBooth |
| **bmaltais/kohya_ss** | Gradio GUI wrapper for sd-scripts — most documented option for SDXL |
| **ostris/ai-toolkit** | Covers Flux.1 and Flux.2 training |
| **OneTrainer** | Single GUI across all architectures |

**Key facts:**
- LoRA trains on 6–12 GB VRAM (our RTX 5060 has 8 GB — tight but doable with AdamW8bit + xformers + latent caching)
- Style LoRAs are the main use case for game art: train on 20-50 reference images of your target style
- sd-scripts v0.11.0 (2026-06) had a major refactor; v0.10.6 is the stable pre-refactor version

---

## 4. AI Texture & Sprite Generation

| Tool | Notes |
|------|-------|
| **SPhillips1337/spritemaker** | Uses Gemini + Imagen to generate sprite cells from text; includes pixel editor |
| **SpriteSheetGen** (MCP server + CLI) | AI sprite sheet generator; exports PNG + TexturePacker JSON + Godot SpriteFrames |
| **Sprite Sage** (itch.io, GPLv3) | AI-powered 2D sprite asset + animation tool for indie devs |
| **Unity AI Sprite Generator** | Built into Unity Editor (beta) — not standalone |

**Gap:** No strong open-source tool for tileable PBR material generation yet. ComfyUI with ControlNet tiling is the closest DIY approach.

---

## 5. Blender Addons & Resources

### Curated Lists
| Repo | Stars | Coverage |
|------|-------|----------|
| **agmmnn/awesome-blender** | 5,669 | Add-ons, tools, tutorials, resources — THE main list |
| **Gforcex/OpenGraphic** (Blender.md) | — | Rendering, shading, and graphics-focused Blender tools |
| **devanshutak25/3d-resources** | — | Broader 3D resources including game dev and Blender plugins |

### Key Addons for Game Dev
| Addon | Purpose |
|-------|---------|
| **BlenRig** | Film-quality rigging + advanced facial system |
| **Rig on the Fly** | Dynamic rigging to speed up animation workflow |
| **Spring Bones** | Spring/bouncy dynamics on bones (hair, clothes, tails) |
| **Blender Tools by Epic** | Unreal ↔ Blender workflow |
| **Armory3D** | Open-source 3D game engine with full Blender integration |
| **UPBGE** | Blender Game Engine fork, deployed inside Blender itself |
| **Sorcar** | Procedural modeling via node editor |

### AI Blender Workflows (from our earlier study)
- **StableGen** — SD generations direct in Blender viewport
- **UVgami** — AI-assisted UV unwrapping
- **Tripo** — text/image → 3D mesh, Blender plugin available

---

## 6. Game Math & Utility Libraries

| Repo | Language | Coverage |
|------|----------|----------|
| **pmndrs/math** | JavaScript | Noise (Perlin, simplex, Worley + fractals), easing, springs — flat and greppable |
| **nightcycle/luau-math** | Luau (Roblox) | N-dim Bezier, simplex/cellular/Voronoi noise — directly usable in our games |
| **Pomax/Bezier.js** | JS (ES Module) | Dedicated quadratic/cubic Bezier library |
| **vallentin/gamemath** | C (headers) | Single-header math libs for games and graphics |
| **JuDelCo/CoreMath** | C# (Unity) | Linear algebra, 2D/3D physics, noise, random, inverse kinematics |

---

## 7. Game UI/UX References

| Resource | What it is |
|----------|-----------|
| **Game UI Database** | Screenshot library with tagged/organized game interfaces |
| **GameUIVault** | Meticulously tagged living library of game UI screenshots |
| **Roblox UI/UX Design docs** | Official platform guide — covers our target platform |
| **Unity UI/UX basics guide** | HUDs, menus, feedback, accessibility |
| **Toptal game UI guide** | Four UI classes: non-diegetic, diegetic, meta, spatial |
| **Justinmind game UI guide** (Feb 2025) | UI levels, core elements, principles, platform considerations |
| GitHub `game-ui` topic | Code libraries (Dear ImGui bindings, skinnable GUI widgets) |

**Gap:** No single maintained GitHub design-system repo specifically for games. Best approach: screenshot + tag references from Game UI Database / GameUIVault, then build your own system.

---

## 8. Curated Awesome GameDev Lists

| Repo | Stars | Last Updated | Notes |
|------|-------|-------------|-------|
| **FronkonGames/Awesome-Gamedev** | 369 | Feb 2025 | Art, design, code, audio — MIT licensed |
| **Calinou/awesome-gamedev** | 2,571 | — | Broad coverage of engines, tools, assets |
| **Kavex/GameDev-Resources** | — | Mar 2025 | Audio, design, tile/level editors |
| **KolegaLiterat/awesome-gamedev** | — | — | Audio (Wwise, Steam Audio), design (Twine, Yarn), level design |
| **magictools** (multiple forks) | — | — | The original "Magic Tools" game dev resource list |
| **edddieee/awesome-indie-game-development** | — | — | Indie-focused subset |

### Highlighted Tools from These Lists
- **LDtk** — open-source 2D level editor, strong UX, indie-focused
- **Sprite Fusion** — free browser-based tilemap level design
- **Tiled** — the classic open-source tile map editor
- **Wwise** — pro audio engine, free under 250K budget
- **Steam Audio** — spatial audio, free
- **Audacity** — open-source audio editor
- **Kenney.nl** — CC0 game assets (audio, sprites, 3D models, UI)

---

## 9. GitHub Blog: 10 Open Source Game Dev Projects

From [GitHub's official blog post](https://github.blog/open-source/gaming/beyond-the-engine-10-open-source-projects-shaping-how-games-actually-get-made):
- Covers art, animation, levels, audio, dialogue, debug UIs, and engine-ready assets
- Worth reading for the specific project picks and how they fit into pipelines

---

## 10. What We Already Have Installed

| Tool | Location | Purpose |
|------|----------|---------|
| ComfyUI + SDXL models | D:\ComfyUI | Local image generation |
| Pixel Art XL + LCM LoRA | D:\ComfyUI\models\loras | Style LoRAs |
| Krita + KritaPilot | Installed | 2D art + AI painting |
| Blender + MCP | Installed | 3D modeling, rigging, animation |
| ffmpeg | PATH | Video/audio processing |
| Ollama (gemma4 models) | Installed | Local LLM for text tasks |
| PhotoCraft | Tools\PhotoCraft | PSD rendering |
| yt-dlp | Installed | Video downloading for study |

---

## Still Needed / Gaps

1. **Cartoony style LoRA** — CivitAI and gated HuggingFace both failed; try different open repos
2. **LoRA training setup** — Install kohya_ss GUI for training custom style models on our GPU
3. **Tileable PBR material generator** — No good open-source option; ComfyUI + ControlNet tiling is the DIY path
4. **Game economy design tools** — No dedicated tools found; this is a spreadsheet + formulas discipline (we have idle-economy-design.md)
5. **More BuiltByBit resources** — Vehicles, Weapons, Clothing, Audio categories still pending download
6. **Animation study** — 43/315 videos complete, queue needs restart
