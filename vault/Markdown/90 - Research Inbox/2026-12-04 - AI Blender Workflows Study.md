---
tags: [blender, ai, workflow, 3d-modeling, roblox, texturing, uv]
status: reviewed
date: 2026-12-04
---

# AI-Enhanced Blender Workflows for Roblox Game Dev

Research on every AI tool that can speed up Daniel's Blender → Roblox pipeline. Focused on solo dev, cartoony low-poly style, no AAA budget.

---

## TL;DR — The Practical Stack

For Daniel's workflow right now:

| Step | Best tool | Why |
|------|-----------|-----|
| **Blockout mesh** | Roblox Cube 3D (free, in Studio) | Zero-friction, already in Studio, free |
| **Detailed mesh from text/image** | Tripo (best geometry) or Meshy (best Roblox integration) | Generate, clean in Blender, export |
| **UV unwrapping** | UVgami (free) or EasyUV Pro ($8) | One-click UVs on AI-generated meshes |
| **Texturing** | StableGen (free, local) with ComfyUI | Texture entire scenes from camera views |
| **Hand-paint pass** | Blender texture paint + Ucupaint addon | AI base → hand-paint cartoony details |
| **Export** | blender-export-pipelines skill (already installed) | FBX Unit Scale, triangle budget check |

---

## 1. AI Mesh Generation

### Roblox Cube 3D (FREE — built into Studio)
- **What:** Text-to-3D mesh generation directly in Studio. Type `/generate` in the Assistant chat.
- **Setup:** Enable Editable Mesh + Editable Image APIs in Game Settings > Security, then enable "Assistant Mesh Generation" beta.
- **Cost:** Free. No charge for the Mesh Generation API.
- **Quality:** Good for blockouts, props, simple objects. Not detailed enough for hero characters.
- **CubePart (May 2026):** Newer system that generates part-controllable meshes — can split output into logical parts. Open-source on GitHub.
- **Roblox pipeline:** Instant — it's already in Studio. No export/import needed.
- **Verdict:** Use for quick props and blockouts. For anything that needs Blender refinement, generate here then export.

### Meshy (Freemium)
- **What:** Text/image-to-3D with PBR textures, auto-rigging, 600+ animation presets.
- **Roblox integration:** Claims native Roblox bridge — sends models directly to Creator Hub. Also exports FBX/OBJ/GLB for Blender.
- **Quality:** Good textured results, weaker raw geometry vs Tripo/Rodin. 
- **Poly budget:** Their guide says 2K-10K triangles for Roblox props, 10K per mesh (batch import), 21K (single import).
- **Cost:** Free tier exists, paid plans for volume. Per-generation credits.
- **Blender workflow:** Generate in Meshy → export FBX → open in Blender → clean topology → re-export to Studio.
- **Verdict:** Best all-in-one if you want rigging + animation + Roblox export. The Roblox bridge is the differentiator.

### Tripo (Freemium)
- **What:** Text/image-to-3D with built-in retopology, texturing, rigging. Has a Blender plugin (DCC Bridge).
- **Quality:** Best geometry of the three (cleanest quads, most sculptable output). Ranked #1 in independent comparisons.
- **Blender integration:** Native Blender plugin. Generate → auto-retopo → texture → export, all from Blender.
- **Cost:** Free tier, paid for higher quality and volume.
- **Stylized output:** Has a "hand-painted textures" mode specifically for stylized/cartoony assets.
- **Verdict:** Best for Daniel's style. Clean geometry + hand-painted texture mode + Blender plugin = fastest path to cartoony Roblox assets.

### Rodin / Hyper3D
- **What:** High-quality mesh generation, densest geometry.
- **Roblox integration:** None. No Roblox plugin, no one-click export.
- **Quality:** Best raw geometry for sculpting/retopology. Overkill for Roblox low-poly.
- **Verdict:** Skip. Too heavy for the pipeline, no Roblox path.

### Kretos Blender AI (Free addon, Windows only)
- **What:** Blender addon that wraps multiple AI backends (local: Shap-E, TripoSR; cloud: Meshy, Tripo).
- **Setup:** Blender 4.0+, Windows. Local mode needs GPU, cloud mode needs API keys.
- **Verdict:** Useful as a single interface to multiple generators without leaving Blender. Worth trying.

---

## 2. AI Texturing

### StableGen (FREE, open-source, GPL v3)
- **What:** Blender addon that textures meshes and entire scenes using Stable Diffusion through ComfyUI.
- **How it works:** Renders guidance images from scene cameras → sends to ComfyUI → projects AI-generated textures back onto meshes with visibility masking for consistency.
- **Latest (v0.4.0, Oct 2026):** Masked Edit, SkinTokens auto-rigging, Qwen Image 2.1 support, reworked projection pipeline.
- **Setup:** Install ComfyUI (local or remote server) → install Blender addon → point addon at ComfyUI server.
- **Blender compat:** 4.2–4.5 or 5.1+. **Blender 5.0 is NOT supported.**
- **Quality:** Can texture all visible meshes in a scene from set camera viewpoints in one pass. Uses inpainting and visibility masks for cross-surface consistency.
- **Cost:** Completely free. Runs locally on your GPU.
- **For Daniel:** This is the big one. Texture an entire Roblox scene's worth of props in one pass, then hand-paint the cartoony details on top. Needs ComfyUI running (Daniel has Krita AI backends which may already include ComfyUI).
- **Verdict:** INSTALL THIS. Free, local, powerful, works with our Blender MCP.

### Texture Diffusion V2 (Paid, Superhive)
- **What:** AI texturing inside Blender for concept texturing, quick lookdev, stylized assets, game props.
- **Verdict:** Skip — StableGen does the same thing for free.

### Texture Remix (Paid, Superhive)
- **What:** Re-texturing existing assets with optional AI generation.
- **Verdict:** Niche. Skip unless retexturing existing purchased assets.

### Neural Master (Paid, Blender Market)
- **What:** Commercial Stable Diffusion texturing with projection, baking, inpainting masks.
- **Verdict:** Skip — StableGen is free and more actively developed.

### Manual: Ucupaint (FREE Blender addon)
- **What:** Non-destructive layered texture painting system inside Blender. Not AI, but pairs perfectly with AI base textures.
- **Workflow:** AI-generate base texture with StableGen → hand-paint cartoony details with Ucupaint layers.
- **Verdict:** Worth installing alongside StableGen for the hand-paint pass.

---

## 3. AI UV Unwrapping

### UVgami (FREE, open-source)
- **What:** Automatic UV unwrapping for Blender 4.3+. Downloads an external engine.
- **Cost:** Free. Developer donates sales to Blender Development Fund.
- **Quality:** Best free option. Handles AI-generated meshes well (which often have messy topology).
- **Verdict:** Install this. Free, automatic, good for AI mesh cleanup.

### EasyUV Pro ($7.99)
- **What:** Fully offline automatic UV unwrapping. Analyzes model → plans seams → unwraps → optimizes → packs → validates.
- **Blender compat:** 4.5 LTS and newer.
- **Verdict:** Cheap backup if UVgami doesn't handle a mesh well. $8 is nothing.

### Auto Unwrap v2 (Paid, Superhive)
- **What:** AI-driven UV unwrapping, retrained model for v2. Splits mesh into parts before unwrapping.
- **Best for:** Organic models and AI-generated 3D meshes specifically.
- **Blender compat:** 4.1–5.2.
- **Verdict:** Consider if UVgami struggles with organic shapes.

---

## 4. The Complete AI Pipeline for Daniel

### Fast Props (5-10 minutes each)
1. **Cube 3D in Studio** → generate prop from text prompt (free)
2. If it needs cleanup → export to Blender
3. **UVgami** → one-click UV unwrap
4. **StableGen** → AI texture from a camera angle + style prompt
5. Hand-paint cartoony details if needed
6. Export FBX (FBX Unit Scale) → import to Studio

### Hero Assets (30-60 minutes each)
1. **Tripo Blender plugin** → generate from reference image
2. Clean topology in Blender (retopo if needed)
3. **UVgami** → automatic UVs
4. **StableGen** → base texture pass
5. **Ucupaint** → hand-paint cartoony style on top
6. **blender-asset-qa skill** → quality check
7. Export → Studio

### Full Scene Texturing (batch)
1. Build/place all meshes in Blender scene
2. UV unwrap everything with UVgami
3. Set up cameras at key angles
4. **StableGen** → texture entire scene in one pass
5. Touch up individual props
6. Export all → Studio

---

## 5. What Works With Our Blender MCP

We have the Blender MCP connected. These tools integrate:

| Tool | MCP compatible? | Notes |
|------|----------------|-------|
| StableGen | Yes — install addon, run ComfyUI, use `execute_blender_code` to trigger | Can script texture generation |
| UVgami | Yes — addon installs normally, can invoke via `execute_blender_code` | Scriptable unwrapping |
| Tripo plugin | Yes — DCC Bridge addon, scriptable | Can automate generation from MCP |
| Kretos | Yes — addon, Windows | Can script model generation |
| Ucupaint | Yes — addon, non-destructive layers | Layer management scriptable |
| Roblox Cube 3D | N/A — runs in Studio, not Blender | Use Roblox Studio MCP instead |

The Blender MCP can orchestrate: generate mesh (Tripo/Kretos) → unwrap (UVgami) → texture (StableGen) → QA (blender-asset-qa) → export (blender-export-pipelines) — all scriptable.

---

## 6. What to Install Next

Priority order:
1. **StableGen** — free, biggest time save (scene-wide texturing)
2. **UVgami** — free, eliminates UV busywork
3. **Tripo Blender plugin** — free tier, best mesh quality for cartoony style
4. **Ucupaint** — free, pairs with StableGen for hand-paint pass
5. **Kretos** — free, nice to have as a multi-backend wrapper
6. **EasyUV Pro** — $8 backup UV tool

**Prerequisites:**
- ComfyUI running (for StableGen). Check if Daniel's Krita AI setup already has it.
- Tripo account (free tier).
- Blender 4.3+ (for UVgami) or 4.5+ (for EasyUV Pro).

---

## 7. Speed Modeling Tips (from research)

- **AI mesh → bake → hand-paint:** Generate detailed AI mesh, bake normals onto clean low-poly, hand-paint on the flat version. Keeps triangle count low for Roblox.
- **Brush falloff matters:** Default Blender texture paint brush falloff is weak. Adjust curves for cartoony flat-color style.
- **Blocky paint strokes:** For low-poly, paint in straight blocky shapes that follow the edge flow, not smooth gradients.
- **Camera-based texturing:** StableGen's approach (render from cameras → project back) means you can art-direct the look by setting up cameras at the angles players will actually see.
- **Bloxender plugin:** A community Blender-style modeling plugin that runs inside Roblox Studio. Can skip the Blender roundtrip for simple edits.

---

## Sources

- [StableGen GitHub](https://github.com/sakalond/StableGen)
- [StableGen 0.4.0 release](https://comfyui-wiki.com/en/news/2026-10-28-stablegen-0-4-0)
- [Tripo 3D — Roblox tools comparison](https://www.tripo3d.ai/blog/best-ai-3d-tools-for-roblox)
- [Tripo — hand-painted texture mode](https://www.tripo3d.ai/blog/explore/ai-3d-model-generator-stylized-shading-and-hand-painted-textures)
- [Meshy — Roblox dev workflow](https://www.meshy.ai/use-cases/ai-tools-for-roblox-game-dev)
- [Meshy — 3D model for Roblox tutorial](https://www.meshy.ai/tutorials/3d-model-for-roblox-workflow)
- [Roblox Cube 3D announcement](https://corp.roblox.com/newsroom/2025/03/introducing-roblox-cube)
- [CubePart (May 2026)](https://about.roblox.com/newsroom/2026/05/cubepart-roblox-open-vocabulary-part-controllable-3d-generator)
- [Cube 3D DevForum beta](https://devforum.roblox.com/t/beta-cube-3d-generation-tools-and-apis-for-creators/3558947)
- [Roblox Blender export docs](https://create.roblox.com/docs/en-us/art/blender)
- [UVgami](https://superhivemarket.com/products/uvgami)
- [EasyUV Pro](https://superhivemarket.com/products/easyuv-pro)
- [Auto Unwrap v2](https://superhivemarket.com/products/auto-unwrap)
- [Kretos Blender AI](https://superhivemarket.com/products/kretos-blender-ai/docs)
- [Ucupaint tutorial (80.lv)](https://80.lv/articles/tutorial-texturing-stylized-game-assets-with-ucupaint-for-blender)
- [Best AI tools for Blender 2026](https://www.3daistudio.com/blog/best-ai-tools-for-blender-2026)
- [AI low-poly workflow (Tripo)](https://www.tripo3d.ai/blog/how-to-make-low-poly-game-assets)
- [Nilo — AI Roblox asset workflow](https://www.nilo.io/articles/ai-generated-roblox-assets-workflow)
- [Bloxender (80.lv)](https://80.lv/articles/modeler-creates-a-blender-style-modeling-plugin-for-roblox-studio)
- [Cube GitHub repo](https://github.com/Roblox/cube)
