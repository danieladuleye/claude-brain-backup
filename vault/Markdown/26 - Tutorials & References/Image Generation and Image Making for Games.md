---
title: Image Generation and Image Making for Games
category: tutorials-references
tags: [roblox, image-generation, textures, pbr, ui-art, icons, thumbnails, vfx, flipbook, pixel-art, comfyui, codex, gemini, flux, numpy, pillow, blender, agent-skills, mcp]
date: 2026-11-15
status: research-verified-in-part
---

# Image Generation and Image Making for Games

Agent-facing reference for making every 2D asset a solo Roblox dev needs: textures (tileable, PBR, hand-painted, palette atlases), concept and orthographic sheets for modelling, UI art (icons, buttons, 9-slice frames, badges), thumbnails and icons, decals, VFX flipbooks.

**Labels.** **[T]** tested on this laptop on 2026-11-15. **[V]** checked against an official page or the source code of a cloned repo. **[U]** unverified: secondary source, conflicting sources, or my estimate. Prices are what the official page showed on 2026-11-15 and change often.

Related: [[Roblox Thumbnail Art Direction Playbook]], [[Roblox Thumbnail Studio Capture and Testing Pipeline]], [[Open Cloud Image Asset Upload Safety]], [[Roblox Interface Art Direction and Quality Gate]], [[Readable VFX Recipe]], [[Agent Skills and Roblox Workflow]].

---

## 0. Top recommendations

1. **Default AI generator = Codex built-in `image_gen` on Daniel's ChatGPT plan. No API key and no extra money.** [V] Codex's `imagegen` skill uses the built-in tool by default and needs no `OPENAI_API_KEY` (openai/skills `imagegen/SKILL.md`). This laptop already has 253 images in `C:\Users\Eriol\.codex\generated_images` [T]. It counts against Codex usage limits and drains them 3–5x faster than a normal turn [V, Codex pricing page]. From Claude Code there are two routes: hand the job to Codex, or install `KingGyuSuh/codex-image-in-cc`, which wraps `codex exec` as `/codex-image:generate` and `/codex-image:edit`. The plugin is cloned but **not installed**: installing a plugin needs Daniel's OK, and the `codex` CLI is not on PATH here (only the Codex app) [T].
2. **Anything deterministic gets made in code**, with no model and no cost: noise textures, palette atlases, 9-slice frames, outlined titles, flipbooks, keying, palette lock, normal maps, and icon renders from Blender. See §8; every recipe was run here [T].
3. **Roblox's own generators come first for in-engine surfaces** [V]. **Material Generator** makes tiling MaterialVariants (also `generate_material` on the built-in Studio MCP server). **Texture Generator** paints a selected mesh: Fast mode is a 1K diffuse, Quality mode is 4K PBR applied as a SurfaceAppearance. No separate price is published [U: believed free inside Studio].
4. **Local GPU is possible but not set up.** The RTX 5060 Laptop has 8 GB VRAM and is Blackwell `sm_120`, so it needs a PyTorch cu128+ build. Total RAM is 16 GB [T]. Worth installing: ComfyUI with SDXL (huge LoRA/IP-Adapter ecosystem), **FLUX.2 [klein] 4B** (Apache-2.0) and **Z-Image Turbo** (Apache-2.0) as FP8 or GGUF. **Needs Daniel's go-ahead**: it is several GB of downloads (§10).
5. **Needs an API key or money**, in rough order of value:
   - Gemini API Nano Banana 2.1: $0.034 per 1K image, half that in batch. It has the best multi-reference consistency (up to 10 object + 4 character refs). Key from AI Studio; no API free tier for image models [V].
   - fal.ai: FLUX.2 Flash or Z-Image Turbo at $0.005/MP, cheap bulk. FAL_KEY.
   - Recraft vector/SVG icons: $0.08 per image, and **a paid plan is required for commercial rights** [V].
   - Meshy: Retexture costs 10 credits [V]; plans start around $20/mo [U].
   - Scenario: custom style-model training from $15/mo [U].
6. **Background removal:** prompt a flat `#FF00FF` background and key it with `chroma_key()` [T]. When a matte is needed, use `rembg -m birefnet-general` (MIT). **Never use rembg's default model**: the default is `bria-rmbg` (RMBG-2.0, CC BY-NC, commercial use needs a paid BRIA deal) [V, rembg README].
7. **Never trust "tileable" in a prompt.** Always run `seam_ratio()` (about 1.0 means seamless, a visible seam scores roughly 10–100) and look at a 2x2 preview [T].

---

## 1. This machine [T]

| Item | Value |
|---|---|
| GPU | NVIDIA GeForce RTX 5060 Laptop, 8151 MiB, compute capability 12.0 (Blackwell), driver 621.14. A second GPU is the Intel iGPU. |
| System RAM | 15.6 GB, the real limit for Flux-class models (text encoders offload to RAM) |
| Python | 3.14.3, numpy 2.5.0, Pillow 12.2.0. **No scipy** (recipes avoid it). Pillow has FreeType but no RAQM, so no complex-script shaping. |
| Blender | 4.5 at `C:\Program Files\Blender Foundation\Blender 4.5\blender.exe`. Headless EEVEE icon render of 512² took about 25 s wall time including startup. 5.3 was not found under Program Files. |
| Codex | App installed and `~\.codex\skills\.system\imagegen` present. 253 generated images. `codex` CLI not on PATH. |
| Missing | ImageMagick, ffmpeg, ComfyUI, any diffusion weights |
| Fonts usable for titles | `ariblk.ttf` (Arial Black), `impact.ttf`, `GILLUBCD.TTF`, `bahnschrift.ttf`, `segoeuib.ttf`. Arial Black is Microsoft-licensed; for shipped UI text prefer the OFL fonts Roblox already exposes (Fredoka One, Luckiest Guy, etc. via `Font.new`) [U]. |

### What local models fit this GPU [U, estimates; nothing downloaded]

| Model | Fits 8 GB? | Expected speed, 1024² | Licence for commercial outputs |
|---|---|---|---|
| SD 1.5 + LoRA | Yes, ~2–3 GB FP16 | ~2–4 s at 512², 25 steps | CreativeML OpenRAIL-M, commercial OK with use restrictions |
| SDXL 1.0 (+ IP-Adapter, ControlNet, LoRA) | Yes, ~6–7 GB FP16, tight with ControlNet | ~12–20 s, 30 steps. A desktop 5060 Ti 16 GB measured 11.3 s; laptop power limits make it slower | OpenRAIL++-M, commercial OK with use restrictions |
| FLUX.1 [schnell] FP8/GGUF Q4–Q8 | Yes with GGUF or offload; T5 encoder offloads to RAM | ~10–25 s, 4 steps | Apache-2.0 [V-secondary] |
| FLUX.1 [dev] GGUF Q4 | Tight; one report says 38 s for 20 steps on a desktop 4060 | 40–70 s | **Weights are non-commercial.** The output clause is disputed, so do not ship dev outputs [U] |
| FLUX.2 [klein] 4B | BF16 needs ~13 GB (model card), so use FP8/GGUF plus offload | ~5–15 s, 4 steps | **Apache-2.0** [V, model card]. The 9B sibling is non-commercial [V] |
| Z-Image Turbo 6B | FP8 ~8 GB / GGUF ~6 GB; card says it is comfortable at 16 GB | ~15–30 s, 8 steps, CFG 0 | **Apache-2.0** [V]. Breaks under `--use-sage-attention`; use `--use-pytorch-cross-attention` [V, artokun skill] |
| Qwen-Image (orig) | Q4 GGUF ~12–13 GB, too big | — | Apache-2.0. Qwen-Image 2.1 is reportedly non-commercial [U] |
| SD 3.5 | Medium fits | — | Community licence, free under $1M annual revenue [V] |
| Illustrious / NoobAI / Pony (SDXL anime finetunes) | Yes | as SDXL | Fair-AI-Public / RAIL variants, share-alike and murky. Avoid for shipped assets [U] |

Blackwell note [V, artokun `comfyui-launch-flags`]: use torch with CUDA 12.8+ wheels. Pin torch, because a ComfyUI portable update can swap it [U]. NVFP4/FP8 are fast on RTX 50 cards. Add `--reserve-vram 2` if Windows starts spilling into shared VRAM.

Training a style LoRA here: SD 1.5 is fine. SDXL is possible at 8 GB with fp16, AdamW8bit, rank 8–16 and 512–768 px buckets [U]. Flux LoRA needs 12 GB+ (fluxgym's floor) [V], so rent a GPU or use Scenario.

---

## 2. Decision table by job

| Job | First choice (free) | Local GPU option | Paid / key option | Must-do after |
|---|---|---|---|---|
| Tileable stylised ground or wall | Roblox **Material Generator** (MaterialVariant) | SDXL/Z-Image with circular-padding tiling (`spinagon/ComfyUI-seamless-tiling`) | Gemini, gpt-image, StableMaterials (5 maps) | `seam_ratio` ≤ ~1.3 plus 2x2 look; `make_seamless()` if not |
| Procedural texture (noise, stone, grass, wood) | `fbm()` + `ramp()` + `height_to_normal()` (§8) | — | — | test at 1:1 on a part |
| PBR set from one image | `height_to_normal()` for normals; roughness = inverted, levelled luminance | DeepBump (colour→normal→height, GPL-3, onnx), PBRFusion4 (Apache), StableMaterials (OpenRAIL), Ubisoft CHORD (**research-only**) | Meshy retexture PBR | Normal must be **OpenGL** (Y+). Roughness and metalness are single-channel 8-bit |
| Texture painted onto a specific mesh | Roblox **Texture Generator** (Quality = 4K PBR SurfaceAppearance) | `diffused-texture-addon` (Blender + SD, GPL) | Meshy retexture (10 credits), Tripo | check seams at UV islands |
| Hand-painted prop or block skin | `painted_block()` style code, or bake in Blender | SDXL + style LoRA | Codex imagegen | palette lock to the scene palette (colour law) |
| Palette atlas for low-poly | `palette_atlas()` + `ramp_row()` [T] | — | — | UV islands shrunk to cell centres |
| Concept art / mood | Codex imagegen | SDXL / Z-Image | Gemini NB 2.1 / Pro | — |
| Orthographic turnaround for modelling | Codex imagegen, front master first (§5.4) | FLUX.2 klein multi-ref, MV-Adapter [U] | Gemini (up to 4 character refs), Tripo/Meshy image→3D | each view a separate file; check heights line up |
| Inventory or shop icon (3D item exists) | **Blender render** `blender_icon_render.py` + `icon_outline()` [T] | — | — | fixed camera and ortho scale for the whole set |
| Icon (no model yet) | Codex imagegen on `#FF00FF`, then `chroma_key()` | SDXL + IP-Adapter from the anchor icon | Recraft (vector), Gemini | palette lock, outline, same canvas margin |
| Button / panel / frame (9-slice) | `nine_slice_panel()` [T] or Figma | — | — | SliceCenter from the returned rect |
| Title / logo text | `title_text()` [T]; Figma for layout | — | Ideogram / Recraft / gpt-image for stylised logos | exact spelling check |
| Game thumbnail 1920x1080 | Studio capture + compositing (vault pipeline) | — | Codex/Gemini edit **on a real screenshot** | must show real gameplay; keep the bottom clear |
| Game icon 512x512 | Blender/Studio render + `title_text` | — | Codex/Gemini | readable at 150 px |
| Decal / sticker | Codex imagegen on key colour → `chroma_key()` → `alpha_bleed()` | — | — | moderation; universe permission grant |
| VFX flipbook (smoke, slash, sparkle) | `smoke_puff_frames()` + `flipbook()` [T]; Blender sim renders | — | — | ≤ 30 fps, spacing between cells |
| Pixel art | codixel pipeline / `pixelate()` | PixelOE (Apache) | — | palette lock, hard alpha |
| Upscale (rarely needed; Roblox caps at 1024) | Generate at target size | Real-ESRGAN ncnn-vulkan (BSD), Upscayl app (AGPL app; outputs fine) | fal SeedVR2 $0.001/MP | never upscale pixel art with AI |
| Background removal | key colour + `chroma_key()` [T] | rembg `-m birefnet-general` / `isnet-general-use`, `-dc` for halos | fal BiRefNet v2 | alpha_bleed before upload |
| Vector icon (SVG) | hand-write SVG / Figma | unfake.js vectoriser (MIT) | Recraft V4 vector $0.08, gpt-image-2.6 `output_format: svg` [V] | render to PNG before upload (Roblox takes raster) |

---

## 3. Services and models: cost, licence, commercial use

### 3.1 Hosted generators

| Service / model | Price (2026-11-15) | Commercial use | Notes |
|---|---|---|---|
| **Codex built-in `image_gen`** (gpt-image family) | Included in the ChatGPT plan; drains Codex limits 3–5x faster; then credits | Yes, per OpenAI terms (you own output) [U, not re-read] | Not on ChatGPT Free [V-secondary]. `/status` shows limits |
| OpenAI API gpt-image-2 | low $0.006, med $0.053, high $0.211 per 1024² [V] | Yes | Batch is half price. Per-token for 2.5/2.6 ($30/M image-out tokens) |
| gpt-image-1.5 | low $0.009, med $0.034, high $0.133 per 1024² [V] | Yes | |
| gpt-image-1-mini | low $0.005, med $0.011, high $0.036 per 1024² [V] | Yes | cheapest OpenAI drafts |
| gpt-image-2.6 Sunburst/Flare | token-priced [V] | Yes | `background:"transparent"` (png/webp), **SVG output**, **GIF output** (2–16 frames). Sizes multiple of 16, up to 3840 edge. `moderation: low` option [V]. gpt-image-1 shut down 2026-10-23 [V] |
| Gemini API Nano Banana 2.1 `gemini-nano-banana-2.1` | 1K $0.0336 · 2K $0.0504 · 4K $0.113; batch half [V] | Yes per Google terms [U] | All outputs carry a **SynthID** watermark [V, via banana-claude citing Google]. No API free tier for image models [V]. **No native transparency** (key colour instead) [V-secondary] |
| Nano Banana 2 Lite | 1K $0.0336 (batch $0.0168) [V] | as above | quick edits, not long edit chains |
| Nano Banana Pro `gemini-3-pro-image` | 1K/2K $0.134, 4K $0.24 [V] | as above | up to 6 object + 5 character + 3 style refs [V-secondary] |
| Gemini app / AI Studio UI | free with daily caps (numbers unclear) [U] | Personal app terms differ from API [U] | manual only |
| BFL FLUX API (FLUX 3, FLUX.2) | see bfl.ai/pricing | Yes (API outputs) | official MCP `black-forest-labs/flux-mcp` with OAuth, no key pasted [V] |
| fal.ai | FLUX.1 schnell $0.003/MP, FLUX.2 Flash $0.005/MP, FLUX.2 $0.012/MP, Z-Image Turbo $0.005/MP, Nano Banana 2 $0.08, Pro $0.15, Seedream 4.5 $0.04, BiRefNet v2 listed $0 per compute-second, Bria RMBG $0.018, SeedVR2 upscale $0.001/MP, Trellis 2 $0.05, Hunyuan3D $0.015/unit [V] | per model licence | cheapest bulk route; one key for everything |
| Replicate | per model (FLUX schnell, Recraft SVG) [U] | per model | `awkoy/replicate-flux-mcp` |
| Recraft V4 vector / Pro vector | $0.08 / $0.30 per image [V-secondary from Recraft docs] | **Paid plan only.** Free-plan images are public and owned by Recraft. No training on outputs [V] | real SVG |
| Scenario | Free 50 credits/day; Starter $15, Pro $45, Max $75 /mo [V, help centre] | Yes on paid plans [U] | train a custom style model on Daniel's own art; `?dryRun=true` shows training cost |
| Meshy | Retexture 10 credits (15 at 8K); textured mesh 15–30 [V]; Pro ~$20/mo [U] | Free tier outputs reportedly CC BY 4.0 [U] | official MCP `meshy-dev/meshy-mcp-server`, MESHY_API_KEY |
| Tripo | ~$19.90/mo for 3000 credits [U] | check terms | official MCP `Tripo-Developer/tripo-mcp` |
| Adobe Firefly | credits per CC plan [U] | IP indemnity only on eligible enterprise plans, not betas [V-secondary] | the `adobe-for-creativity` plugin here needs auth |
| **Roblox Material Generator / Texture Generator** | no price published [U, believed free] | made for Roblox use | Texture Gen: 3 previews in ~10 s, Fast 1K diffuse in < 30 s, Quality 4K PBR in minutes. Don't edit the mesh while it runs. Prompts must not ask for geometry changes, transparency or reflectivity [V] |

### 3.2 Copyright reality [V]
US Copyright Office, Part 2 report (Jan 2025): output generated purely from a prompt **is not copyrightable**, and choosing one output from several does not make it so. Human selection, arrangement and modification can be protected. In practice:
- Anyone can reuse a raw AI image.
- The protectable part is the composite (UI layout, edited art, the game).
- Do substantial human edits on hero art.
- Never prompt with another game's name or style ("in the style of Hollow Knight"). Describe the traits instead.

### 3.3 Post-processing models: licence traps

| Tool | Licence | Use it? |
|---|---|---|
| rembg (code) | MIT | yes, but **pass `-m`** |
| rembg default `bria-rmbg` (RMBG-2.0) | CC BY-NC 4.0, paid deal for commercial | **no** |
| BiRefNet (`birefnet-general`, `-lite`, `-dis`, `-hrsod`) | MIT [V] | yes |
| isnet-general-use, u2net, silueta | Apache/MIT family [U] | yes (blockier edges) |
| Real-ESRGAN | BSD-3 [V] | yes |
| DeepBump | GPL-3 tool; outputs are yours [U] | yes, as a tool |
| Ubisoft CHORD (image→PBR) | Research-only [V-secondary] | **no** for shipped assets |
| StableMaterials | OpenRAIL [V, node README] | yes |
| PBRFusion4 | Apache-2.0 nodes; weights auto-download 4.1 GB | yes after checking the weights card |
| EmbarkStudios texture-synthesis | Apache/MIT [V] | yes; Rust CLI, inpaint+tiling mode tiles a photo, and `repeat_transform` re-applies the same synthesis to the other PBR maps so they stay aligned |
| Material Maker | MIT [V-secondary] | yes; node-based Substance Designer alternative |
| PixelOE | Apache-2.0 [V] | yes |
| unfake.js | MIT [V] | yes (pixel cleanup + vectoriser) |

---

## 4. Agent tooling: what exists and what to wire

All repos are cloned to `C:\Users\Eriol\skills-library\image\`. Nothing was installed or run.

| Purpose | Repo | Key needed | Worth it |
|---|---|---|---|
| Codex image gen inside Claude Code | `KingGyuSuh/codex-image-in-cc` | none (Codex login) | **yes, best free route.** Up to 5 refs per call [V] |
| OpenAI imagegen skill + prompt schema | `openai/skills` `.system/imagegen`, `.curated/hatch-pet` | none (built-in) / OPENAI_API_KEY for CLI | read: prompt schema, chroma-key sprite pipeline |
| Gemini MCP | `zhongweili/nanobanana-mcp-server` (408★), `gemini-cli-extensions/nanobanana` (icon/pattern commands) | GEMINI_API_KEY | yes if a key is added |
| Gemini creative-director skill | `AgriciDaniel/banana-claude` (1.2k★) | GEMINI_API_KEY | **read its method**: brief JSON, locks/freedoms, reference roles, P0/P1 review |
| FLUX official | `black-forest-labs/flux-mcp`, `black-forest-labs/skills` | BFL OAuth | prompt rules are the best public FLUX guide |
| Local ComfyUI from agents | `artokun/comfyui-mcp` (929★, 40 skills incl. launch flags and model compatibility), `joenorton/comfyui-mcp-server` (workflow JSON with `PARAM_*` placeholders become tools), `ATH-MaaS/Pixelle-MCP` | none | yes once ComfyUI exists |
| fal / Replicate | `luminarylane/fal-mcp-server`, `awkoy/replicate-flux-mcp` (FLUX schnell + Recraft SVG) | FAL_KEY / REPLICATE_API_TOKEN | bulk drafts |
| Recraft | `BartWaardenburg/recraft-mcp-server` | Recraft key + paid plan | vector icons |
| 3D + textures | `meshy-dev/meshy-mcp-server` (28 tools), `Tripo-Developer/tripo-mcp` | MESHY_API_KEY / Tripo key | retexture, image→3D |
| Game-art recipes | `cyprianashford8/gpt-image-2-game-art-skill` | defaults to a **third-party reseller endpoint** (argolink.io), so do not use its script; read `asset-recipes.md` | recipes + tilecheck idea |
| Pixel art | `mankidev/codixel` (reference→pixelate→rig→animate, Node core), `KohakuBlueleaf/PixelOE`, `jenissimo/unfake.js` | none | yes |
| Turnarounds | `lid59681-lang/character-3d-turnaround-lite` (modelling-friendly ortho rules, Chinese), `talvanes/character-turnaround-sheets` (failure-mode table), `ShinChven/nano-banana-skills` (character-reference-sheet) | — | rules adopted in §5.4 |
| Seamless / tiles | `spinagon/ComfyUI-seamless-tiling` (circular VAE), `SparknightLLC/ComfyUI-MakeSeamlessTexture` (ported in §8), `samsartor/content_aware_tiles` (Wang tile sets via SD2 inpainting, Apache) | none | yes |
| PBR from image | `HugoTini/DeepBump`, `Night1099/COMFYUI-PBRFusion4`, `P5ina/comfyui-stable-materials` | none | yes |
| Background removal | `danielgatis/rembg`, `ZhengPeng7/BiRefNet` | none | yes |
| Style consistency | `tencent-ailab/IP-Adapter`, `cocktailpeanut/fluxgym` (Flux LoRA, 12 GB+) | none | IP-Adapter yes; fluxgym needs more VRAM |
| Sprites from 3D | `dbarton-uk/blender-sprite-render` (fixed world-to-pixel scale, 4-dir), `chrishayesmu/Blender-Spritesheet-Renderer` | none | ideas reused in §8 |
| Packing / flipbooks | `wo1fsea/PyTexturePacker`, `pelengami/image-sequence-packer` | none | `flipbook()` in §8 covers Roblox grids |
| Procedural tools | `njbrown/texturelab` (node texture app), `EmbarkStudios/texture-synthesis`, `pvigier/perlin-numpy` (tileable Perlin), `MomentsInGraphics/BlueNoise` (CC0 blue noise) | none | yes |
| Upscale | `xinntao/Real-ESRGAN`, `xinntao/Real-ESRGAN-ncnn-vulkan` (portable exe, no Python) | none | rarely needed |
| Generative-art skill | `anthropics/skills` algorithmic-art, canvas-design, slack-gif-creator (GIF builder) | none | p5.js generative patterns |

**ComfyUI from an agent with no MCP at all** [V, joenorton client]:
1. Export the graph with "Save (API format)".
2. `POST http://127.0.0.1:8188/prompt` with `{"prompt": <graph>}`.
3. Poll `GET /history/<prompt_id>`.
4. Fetch `GET /view?filename=…&subfolder=…&type=output`.

Minimal SDXL graph node IDs: 4 `CheckpointLoaderSimple` → 6/7 `CLIPTextEncode` (pos/neg) → 5 `EmptyLatentImage` → 3 `KSampler` → 8 `VAEDecode` → 9 `SaveImage`. See `joenorton_comfyui-mcp-server/workflows/generate_image.json`.

---

## 5. Prompt patterns

### 5.1 Universal spec (OpenAI imagegen schema, works for every model) [V]
```text
Use case: stylized-concept
Asset type: <game UI icon | tileable game texture | game character concept | ...>
Primary request: <one line>
Input images: Image 1: style reference; Image 2: edit target   (only if any)
Subject: <main subject>
Style/medium: <from STYLE block below>
Composition/framing: <centered, generous padding, 3/4 view, orthographic ...>
Lighting/mood: <light from top-left, soft>
Color palette: <3-5 hex codes WITH names>
Text (verbatim): "<exact text>"   (only if needed)
Constraints: no text; no logos or trademarks; no watermark; <must keep>
Avoid: <specific failure seen last round>
```
Rules [V, OpenAI and BFL guides]:
- Order the prompt scene → subject → details → constraints.
- Iterate **one change at a time**.
- On edits, repeat the invariants every round ("change only X; keep Y unchanged").
- Name reference images by index and job.
- Quote exact text and spell hard words letter by letter.

### 5.2 STYLE block (paste into every prompt of a set) [V, game-art skill]
```text
View: front 3/4, orthographic-looking, no perspective distortion
Target size in engine: 128x128 icons, shown at 64-150 px
Palette: #1b1b2f (ink) #ff9d1c (orange) #fff27a (cream) #3498db (blue) #2ecc71 (green)
Outline: thick dark outline #1a1030 around the silhouette
Shading: two-tone cel with one soft highlight, brightest at the top
Light: from the top-left
Background for keying: flat #FF00FF, no shadow, no gradient, no floor
Never: text, watermarks, UI frames, cast shadows on the background
```

### 5.3 Model quirks
- **FLUX** [V, BFL rules]:
  - No negative prompts. Rewrite every "no X" as the positive state ("deserted", "clean background").
  - Hex colours work when paired with a name, e.g. `#2C3E50 (dark blue-gray)`. Keep to 3–5 per prompt.
  - JSON-structured prompts work well for multi-subject scenes.
  - FLUX.2 klein takes up to 4 reference images; pro/max/flex take 8.
- **Z-Image Turbo**: CFG 0–1, 8–10 steps, and negatives do nothing. Put avoidances in positive form [V].
- **SD 1.5 / SDXL**:
  - Negatives matter. Weight syntax `(word:1.2)`; above about 1.5 it breaks.
  - The 77-token CLIP chunk limit means anything later is dropped. Use `BREAK` [V, artokun prompt-engineering].
- **Gemini**: give each reference a role (object / character / style) and one job ("keep the exact bottle shape from reference 1; use only the palette of reference 2") [V, banana-claude].
- **All models**:
  - Ask for the background as a flat key colour (`#FF00FF`, or `#00FF00` when the subject has pink). Real alpha is only native on gpt-image-2.6 `background:"transparent"`.
  - Keep the key colour out of the subject. `hatch-pet` auto-picks the key that is furthest from the reference's colours [V].

### 5.4 Recipes per Roblox asset
**Inventory icon (anchor, then the set)**
```text
{STYLE} Inventory icon of <item>, centered, filling about 70% of the frame, clear silhouette,
3/4 front view, light from the top-left. Flat #FF00FF background. Square 1:1 composition.
```
Then, for each further icon, attach the anchor plus 2–4 approved icons:
```text
Same outline, lighting, palette and rendering as the reference icons. New subject: <item>.
```

**Tileable material** [V-adapted]
```text
Seamless tileable texture of <material>, top-down orthographic view, even flat lighting,
no vignette, no perspective, no large unique features, details continue across all four edges,
stylised hand-painted, palette <hexes>. Square 1:1.
```
Then `seam_ratio()`, `make_seamless()` if needed, then upload as a MaterialVariant ColorMap and build its normal with `height_to_normal(luminance)`.

**9-slice panel (AI version)**
```text
A game UI panel, front-on and perfectly flat, <material>, uniform 24 px border on all four sides,
plain center with no texture or text, centered. Flat #FF00FF background. Square 1:1.
```
Key it, then measure the border in pixels and use that as SliceCenter. The code version in §8 is cleaner.

**Orthographic modelling sheet**. Rules from `character-3d-turnaround-lite`, the talvanes lessons, and banana-claude:
1. Generate the **front master first**. Do not continue until identity and proportions pass.
2. Generate **right side (true 90°)** and **back (true 180°)** as **separate images**. Each attaches the original reference (identity) **plus the approved front master** (proportion and colour). A combined sheet is a preview only.
3. Use T-pose or A-pose, neutral flat studio light, a plain background, and no ground or shadow. Leave gaps between arms and torso and between the legs.
4. Hold the same height, head size, shoulder height and belt height in every view. Name side-specific items ("watch on her LEFT wrist") in every prompt.
5. Ban 3/4 "fake side" views, wide-angle perspective, cloth wrinkles, fur strands and surface noise. The modeller only needs big shapes plus albedo colour blocks.
6. Do at most 2 targeted fix rounds per failed view, then deliver the best version and say what failed.
7. In Blender, load the views as reference images. Check head-to-total ratio and shoulder line with a ruler before modelling.

**Thumbnail**: start from a real Studio capture. The AI step is limited to edits that keep the gameplay true; see [[Roblox Thumbnail Art Direction Playbook]]. Policy is in §7.

**Flipbook frames from AI**: generate frames one at a time as edits of an anchor ("frame 3 of 8: …"). One-shot sheets drift [V, game-art skill]. Slice, then pack with `flipbook()`.

---

## 6. Style-consistency playbook

1. **Write the brief first.** The brief is the source of truth, not the prompt [V, banana-claude]:
   - goal, facts, **locks** (must not drift), **freedoms** (may vary)
   - one signature trait
   - one "avoid generic X"
   - visible review tests written *before* generating
2. **Palette lock.**
   - Fix 5–16 hex colours in the STYLE block, taken from the scene's own palette (colour law).
   - After generation, run `lock_to_palette()` on icons and pixel art, or a ±10% hue/value check on painted art.
   - `ramp_row()` builds hue-shifted ramps (shadows lean blue, highlights lean yellow) so ramps read as painted.
3. **Anchor + references.**
   - Approve one anchor asset per family (icon, character, material).
   - Every further asset references the anchor plus 2–4 approved siblings.
   - Label each reference's job. Do not let one image supply identity, palette and composition at once.
4. **Seed lock (local models).**
   - Same seed, sampler, steps, CFG and model for the whole set. Change one token per variant.
   - Write the settings into the filename or a sidecar JSON.
   - Hosted models ignore seeds or are non-deterministic, so rely on references instead.
5. **IP-Adapter (SDXL/SD1.5).**
   - Weight around 0.6–0.8, held constant across the set.
   - Good for overall look, composition and palette; weak for exact rendering [U].
   - The "plus" variants carry finer detail [V, repo].
6. **LoRA** when a set exceeds about 30 assets, or the look must survive months:
   - 15–40 curated images of Daniel's own approved style.
   - Rare trigger word.
   - Captions describe what *varies*.
   - SDXL rank 8–16.
   - Overtraining shows up as a plasticky look [V, artokun train-character-lora].
7. **Deterministic finishing makes a set match even when generation drifts.** Use the same `icon_outline()` thickness, the same canvas margin, the same light direction, the same key → bleed pipeline, and the same downscale filter.
8. **Contact-sheet review.**
   - Never approve assets one by one. Put the whole set on one sheet at display size (64–150 px) and on dark and light backgrounds.
   - Reject outliers in silhouette weight, value range and saturation.
9. **3D-first consistency.** For icons of things that exist as meshes, render from Blender with one fixed camera and **one fixed ortho scale for the family** (consistent world-to-pixel, as in dbarton-uk). Per-item fit only for hero icons.

---

## 7. Roblox rules, limits and specs

### Textures [V unless marked]
- Upload formats: png, jpg, tga, bmp.
- Max size: the docs say both **4096×4096 general** and **1024×1024 for texture maps**. Community reports say larger uploads get downscaled to 1024 on the long axis. Texture Generator Quality mode outputs 4K PBR. **Treat 1024 as the safe ceiling and test before relying on more** [U on 4K].
- Default materials show 1024² across an 8×8-stud part face; terrain is 512² per 8×8 studs.
- Size guide: 5×5 studs → 256², 10×10 → 512², 20×20 → 1024².
- PBR budget:
  - 256² per 2×2×2 studs of asset; 1024² maximum for full-body or humanoid.
  - Rigid accessories: non-albedo maps max 256².
  - Roblox may downsample when many textures render at once.
- SurfaceAppearance maps:
  - ColorMap: RGB 24-bit
  - NormalMap: RGB, **OpenGL tangent space only**
  - RoughnessMap, MetalnessMap: 8-bit grayscale
  - Emissive mask: 8-bit grayscale
- A mesh has one material. A SurfaceAppearance overrides `MeshPart.TextureID`. One UV set, inside 0–1; overlaps are allowed.
- Flip the normal's green channel if a tool outputs DirectX (PBRFusion4 has an OpenGL toggle; DeepBump is OpenGL [U]).
- Run `alpha_bleed()` on every transparent texture so mips don't pull black or white halos [T].

### UI images [V]
- **9-slice**: set `ScaleType = Slice` and `SliceCenter = Rect.new(minX, minY, maxX, maxY)` in **source-image pixels** (the doc example is `Rect.new(30, 30, 34, 34)`).
  - Corners never scale. Top and bottom edges stretch horizontally, left and right edges vertically, the centre both ways.
  - `SliceScale` multiplies the corner size. The 9-Slice Editor offsets are not the same numbers as SliceCenter.
  - Keep the corner curve, outline and lip entirely inside the corner cells (`nine_slice_panel` returns a safe rect) [T].
- **Tile**: `ScaleType = Tile`, `TileSize = UDim2.new(0, 64, 0, 64)`.
- **Atlas sprites**: `ImageRectOffset` / `ImageRectSize` in pixels. Leave 2–4 px padding between cells, because bilinear filtering bleeds neighbours.
- Pixel art: `ResampleMode = Pixelated`.

### Particles and flipbooks [V]
- `FlipbookLayout` options:
  - Grid2x2 (4 frames), Grid4x4 (16), Grid8x8 (64)
  - Custom with `FlipbookSizeX/Y`. A DevForum beta post says Custom also lifts the square-texture rule [U on GA status].
- Framerate is at most **30 fps**, with a min/max range. Modes are Loop / OneShot / PingPong / Random [U, names from memory of the API].
- Docs example: 1024² at 8×8 = 128 px cells. Leave **spacing between frames**, more if mip filtering bleeds.
- Use a transparent PNG. A greyscale texture with no alpha needs `LightEmission = 1` to hide the dark parts.
- Flipbooks cost memory and may be auto-disabled on low-memory phones. Reuse textures across effects.

### Thumbnails and icons [V]
- **Thumbnails**:
  - 16:9, ideally 1920×1080; non-16:9 is stretched. jpg/gif/png/tga/bmp, **≤ 3 MB** for personalization.
  - Up to 10 images or videos. Personalization A/B needs **2–5 active**: it serves random groups, then favours the winner per segment. Roblox reports an average +8.5% qualified play-through.
  - Keep key elements off the **bottom edge**, where player-count metadata covers it.
  - **Must represent real gameplay.** Banned: artificial visuals beyond what players see, features not in the game, ads, "free"/discount claims. Text overlays sparing and descriptive only. These rules are stated for video, and the image rules say the same in spirit.
- **Icons**:
  - Square, at least 512×512, readable when scaled to about 150×150.
  - No tiny corner symbols. Colour signals mood (bright and saturated for fun, low saturation for somber, high contrast for horror).
  - All are moderated. One icon per locale.
- **AI disclosure**: none found for static AI-made assets. Everything must meet Community Standards, and the creator is responsible for third-party AI output [V]. Runtime AI features need disclosure and a Content Rating answer [V]. Players dislike obvious AI thumbnails (petitions) [V-secondary], so polish them past the "AI slop" look.

### Upload [V, vault note]
- A Decal upload returns a Decal ID. The **Image ID** for ImageLabels comes from the loaded Decal's `Texture`.
- New images can fail with ContentProvider until **Use** is granted to the universe through the asset-permissions API.
- Wait for `moderationState` Approved. Never retry moderated art from another account.
- The Studio MCP here exposes `upload_asset`.

---

## 8. Code recipes [T]

The runnable copies live in `C:\Users\Eriol\skills-library\image\_recipes\`:
- `imgkit.py`: the library
- `test_all.py`: smoke test, writes `out/`
- `blender_icon_render.py`
- `sample_output\contact.png`: contact sheet of every recipe

Measured results of `python test_all.py` (1.6 s total):
- fbm seam 0.14; normal map seam 0.96
- a non-tiling, gradient-lit texture went from seam 95.2 to **0.97** after `make_seamless`
- keyed soft edge mean RGB (40.4, 199.6, 90.3) against the true (40, 200, 90), so no magenta fringe
- 9-slice safe rect `Rect.new(50, 50, 206, 206)` for a 256² panel with radius 40 and lip 10

Known limits:
- `chroma_key` treats features thinner than about 13 px (`2*edge_px+1`) as all-edge. Lower `edge_px` to 2–3 for thin lines.
- `make_seamless` leaves a soft circular blend and repeats big blobs. Prefer textures generated tileable, and use it to fix the rest.
- `painted_block` is a starting look, not final art.

### 8.1 `imgkit.py` (numpy + Pillow; no scipy)
```python
"""Small numpy + Pillow kit for game textures and UI art. Every function returns
PIL Images or float arrays in 0..1. Tested on Python 3.14, numpy 2.5, Pillow 12.2."""
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter


def to_img(a):
    """float array (H,W) or (H,W,3/4) in 0..1 -> PIL image"""
    a = np.clip(a, 0, 1)
    return Image.fromarray((a * 255 + 0.5).astype(np.uint8))


def hex_rgb(h):
    h = h.lstrip("#")
    return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], dtype=np.float32) / 255


# ---------- tileable noise ----------

def periodic_value_noise(size, cells, rng):
    """Value noise on a lattice that wraps, so the result tiles. size must be a multiple of cells."""
    lattice = rng.random((cells, cells)).astype(np.float32)
    t = np.arange(size, dtype=np.float32) * cells / size
    i0 = np.floor(t).astype(int)
    f = t - i0
    f = f * f * f * (f * (f * 6 - 15) + 10)  # smootherstep
    i1 = (i0 + 1) % cells
    i0 = i0 % cells
    a = lattice[np.ix_(i0, i0)]
    b = lattice[np.ix_(i0, i1)]
    c = lattice[np.ix_(i1, i0)]
    d = lattice[np.ix_(i1, i1)]
    fy, fx = f[:, None], f[None, :]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def fbm(size=512, base_cells=4, octaves=5, gain=0.5, seed=1):
    """Fractal sum of wrapping value noise. Cells double each octave so every octave still tiles."""
    rng = np.random.default_rng(seed)
    out = np.zeros((size, size), np.float32)
    amp, total = 1.0, 0.0
    cells = base_cells
    for _ in range(octaves):
        if size % cells:
            break
        out += amp * periodic_value_noise(size, cells, rng)
        total += amp
        amp *= gain
        cells *= 2
    out /= total
    return (out - out.min()) / (out.max() - out.min() + 1e-8)


def ramp(t, stops):
    """Map 0..1 to a colour ramp. stops = [(pos, '#hex'), ...] sorted by pos."""
    pos = np.array([p for p, _ in stops], np.float32)
    cols = np.stack([hex_rgb(c) for _, c in stops])
    out = np.empty(t.shape + (3,), np.float32)
    for ch in range(3):
        out[..., ch] = np.interp(t, pos, cols[:, ch])
    return out


def seam_ratio(img):
    """About 1.0 = seamless. Wrap-edge difference vs ordinary neighbour difference (idea from
    cyprianashford8/gpt-image-2-game-art-skill tilecheck)."""
    a = np.asarray(img.convert("RGB"), np.float32)
    ratios = []
    for arr in (a, a.transpose(1, 0, 2)):
        w = arr.shape[1]
        seam = np.abs(arr[:, -1] - arr[:, 0]).mean()
        inside = np.mean([np.abs(arr[:, x] - arr[:, x + 1]).mean() for x in (w // 4, w // 2, 3 * w // 4)])
        ratios.append(seam / max(inside, 0.5))
    return round(float(max(ratios)), 2)


def tile_preview(img, n=2):
    w, h = img.size
    out = Image.new(img.mode, (w * n, h * n))
    for x in range(n):
        for y in range(n):
            out.paste(img, (x * w, y * h))
    return out


# ---------- make any image seamless (offset + radial blend) ----------

def make_seamless(img, inner=0.6, outer=1.0, flatten_light=0.6):
    """Port of SparknightLLC ComfyUI-MakeSeamlessTexture radial-mask method plus its lighting
    flattening. Edges come from the half-shifted copy, centre from the original."""
    a = np.asarray(img.convert("RGB"), np.float32) / 255
    h, w, _ = a.shape
    if flatten_light > 0:
        lum = a @ np.array([0.2126, 0.7152, 0.0722], np.float32)
        small = Image.fromarray((lum * 255).astype(np.uint8)).resize((max(1, w // 16), max(1, h // 16)), Image.BILINEAR)
        blur = np.asarray(small.resize((w, h), Image.BILINEAR), np.float32) / 255
        scale = np.clip(lum.mean() / (blur + 1e-4), 0.25, 4.0)[..., None]
        a = a * (1 - flatten_light) + np.clip(a * scale, 0, 1) * flatten_light
    shifted = np.roll(a, (h // 2, w // 2), axis=(0, 1))
    ny = (np.arange(h) - h / 2) / (h / 2)
    nx = (np.arange(w) - w / 2) / (w / 2)
    d = np.sqrt(ny[:, None] ** 2 + nx[None, :] ** 2)
    t = np.clip((d - inner) / max(1e-3, outer - inner), 0, 1)
    m = (0.5 - 0.5 * np.cos(np.pi * t))[..., None]
    return to_img(a * (1 - m) + shifted * m)


# ---------- hand-painted plank / block with edge wear ----------

def painted_block(size=512, base="#c8843f", dark="#6b3a1a", light="#f2c27a", border=28, seed=3):
    """Cartoony hand-painted look: top-lit vertical gradient, broad paint blotches, lighter bevel
    on the top/left edge, darker on bottom/right, chipped edge wear cut by noise."""
    n_big = fbm(size, 2, 3, 0.5, seed)
    n_fine = fbm(size, 16, 3, 0.5, seed + 7)
    y = np.linspace(0, 1, size, dtype=np.float32)[:, None] * np.ones((1, size), np.float32)
    shade = 0.65 * (1 - y) + 0.35 * n_big            # brightest at the top
    col = ramp(np.clip(shade, 0, 1), [(0, dark), (0.55, base), (1, light)])
    # distance to the nearest border, per side
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    top, left = yy, xx
    bottom, right = size - 1 - yy, size - 1 - xx
    edge = np.minimum(np.minimum(top, left), np.minimum(bottom, right))
    bevel = np.clip(1 - edge / border, 0, 1)
    lit_side = (np.minimum(top, left) < np.minimum(bottom, right)).astype(np.float32)
    col = col + (bevel * lit_side * 0.25)[..., None] * (hex_rgb(light) - col)
    col = col * (1 - (bevel * (1 - lit_side) * 0.45)[..., None])
    # chipped wear: near the edge, where fine noise is high, paint is knocked back to the dark base
    wear = (edge < border * 1.4) & (n_fine > 0.62 + edge / (border * 6))
    col[wear] = col[wear] * 0.35 + hex_rgb(dark) * 0.65
    # 3 px dark outline keeps it readable at a distance
    col[edge < 3] = hex_rgb(dark) * 0.6
    return to_img(col)


# ---------- palette atlas ----------

def palette_atlas(rows, cell=32, pad=4):
    """rows = list of lists of '#hex'. Solid swatches with pad pixels of the SAME colour around each
    cell (bleed) so mip-mapping and bilinear sampling never mix neighbours. UV the mesh to the cell centres."""
    cols = max(len(r) for r in rows)
    step = cell + pad * 2
    w, h = cols * step, len(rows) * step
    W = 1 << (max(w, h) - 1).bit_length()   # power-of-two canvas
    img = Image.new("RGB", (W, W), (255, 0, 255))
    d = ImageDraw.Draw(img)
    uv = {}
    for r, row in enumerate(rows):
        for c, hx in enumerate(row):
            x0, y0 = c * step, r * step
            d.rectangle([x0, y0, x0 + step - 1, y0 + step - 1], fill=hx)
            cx, cy = x0 + step / 2, y0 + step / 2
            uv[hx] = (cx / W, 1 - cy / W)   # Blender UV (origin bottom-left)
    return img, uv


def ramp_row(base_hex, n=5, hue_shift=18):
    """n shades of one colour, shadows shifted toward blue/purple and highlights toward yellow,
    which reads as painted rather than greyed."""
    import colorsys
    r, g, b = hex_rgb(base_hex)
    h, l, s = colorsys.rgb_to_hls(r, g, b)

    def toward(h0, target, deg):
        diff = ((target - h0 + 0.5) % 1) - 0.5          # shortest way round the wheel
        step = min(abs(diff), deg / 360)
        return (h0 + math.copysign(step, diff)) % 1

    out = []
    for i in range(n):
        t = i / (n - 1) - 0.5        # -0.5 dark .. +0.5 light
        hh = toward(h, 1 / 6, abs(t) * 2 * hue_shift) if t > 0 else toward(h, 2 / 3, abs(t) * 2 * hue_shift)
        ll = min(0.95, max(0.06, l + t * 0.55))
        ss = min(1, s * (1.0 + abs(t) * 0.2))
        rr, gg, bb = colorsys.hls_to_rgb(hh, ll, ss)
        out.append("#%02x%02x%02x" % (int(rr * 255), int(gg * 255), int(bb * 255)))
    return out


# ---------- 9-slice cartoony panel ----------

def nine_slice_panel(size=256, radius=40, face_top="#5fd3ff", face_bottom="#1f8fe0",
                     lip="#0b4f8a", outline="#06243f", lip_px=10, outline_px=6, scale=4):
    """Cartoony button/panel: dark outline, a lip (second rect offset down, darker) for depth,
    brightest colour at the top, a soft inner highlight band. Drawn at 4x then downsampled for
    clean anti-aliasing. Returns (image, slice_center_rect) for ImageLabel.SliceCenter."""
    S = size * scale
    R, L, O = radius * scale, lip_px * scale, outline_px * scale
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([0, 0, S - 1, S - 1], R, fill=outline)                     # outline
    d.rounded_rectangle([O, O + L, S - 1 - O, S - 1 - O], R - O, fill=lip)         # lip, shifted down
    face = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    grad = np.linspace(0, 1, S, dtype=np.float32)[:, None, None]
    g = hex_rgb(face_top) * (1 - grad) + hex_rgb(face_bottom) * grad
    face_rgb = np.broadcast_to(g, (S, S, 3))
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle([O, O, S - 1 - O, S - 1 - O - L], R - O, fill=255)
    face = Image.fromarray((face_rgb * 255).astype(np.uint8)).convert("RGBA")
    face.putalpha(mask)
    img.alpha_composite(face)
    hl = Image.new("L", (S, S), 0)                                                   # highlight band
    ImageDraw.Draw(hl).rounded_rectangle([O + R // 3, O + R // 4, S - 1 - O - R // 3, O + R],
                                         R // 2, fill=70)
    white = Image.new("RGBA", (S, S), (255, 255, 255, 0))
    white.putalpha(hl.filter(ImageFilter.GaussianBlur(scale * 2)))
    img.alpha_composite(white)
    img = img.resize((size, size), Image.LANCZOS)
    m = radius + lip_px  # keep the corner curve and the lip inside the fixed corner cells
    return img, (m, m, size - m, size - m)


# ---------- outlined title text ----------

def title_text(text, font_path=r"C:\Windows\Fonts\ariblk.ttf", px=160, top="#fff27a",
               bottom="#ff9d1c", stroke="#3a1a00", stroke_px=14, lip_px=10, pad=40):
    """Roblox-style title: gradient fill (bright top), thick dark stroke, dark lip under it.
    Transparent PNG, trimmed."""
    font = ImageFont.truetype(font_path, px)
    tmp = ImageDraw.Draw(Image.new("L", (1, 1)))
    x0, y0, x1, y1 = tmp.textbbox((0, 0), text, font=font, stroke_width=stroke_px)
    W, H = x1 - x0 + pad * 2, y1 - y0 + pad * 2 + lip_px
    org = (pad - x0, pad - y0)
    out = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    # lip: stroke-coloured copy shifted down
    lip = Image.new("L", (W, H), 0)
    ImageDraw.Draw(lip).text((org[0], org[1] + lip_px), text, font=font, fill=255,
                             stroke_width=stroke_px, stroke_fill=255)
    out.paste(Image.new("RGBA", (W, H), stroke), (0, 0), lip)
    st = Image.new("L", (W, H), 0)
    ImageDraw.Draw(st).text(org, text, font=font, fill=255, stroke_width=stroke_px, stroke_fill=255)
    out.paste(Image.new("RGBA", (W, H), stroke), (0, 0), st)
    fill = Image.new("L", (W, H), 0)
    ImageDraw.Draw(fill).text(org, text, font=font, fill=255)
    g = np.linspace(0, 1, H, dtype=np.float32)[:, None, None]
    grad = hex_rgb(top) * (1 - g) + hex_rgb(bottom) * g
    grad_img = Image.fromarray((np.broadcast_to(grad, (H, W, 3)) * 255).astype(np.uint8)).convert("RGBA")
    out.paste(grad_img, (0, 0), fill)
    return out.crop(out.getbbox())


# ---------- chroma key with despill ----------

def chroma_key(img, key="#ff00ff", lo=40, edge_px=6):
    """Key out a flat background and unmix the soft edge.
    1. bg = pixels within `lo` of the key colour.  2. core = everything else, eroded by edge_px.
    3. Spread core colours outward to guess the true foreground colour behind each edge pixel.
    4. Edge alpha = how far the pixel sits from key toward that foreground colour (projection),
       and its RGB becomes the foreground colour, so no pink/green fringe survives.
    Fully transparent pixels get RGB zeroed (hatch-pet rule: no hidden colour residue)."""
    a = np.asarray(img.convert("RGB"), np.float32)
    k = hex_rgb(key) * 255
    dist = np.sqrt(((a - k) ** 2).sum(-1))
    bg = dist < lo
    core_img = Image.fromarray(((~bg) * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(edge_px * 2 + 1))
    core = np.asarray(core_img) > 0
    seed = np.dstack([a, core * 255.0]).astype(np.uint8)
    fg = np.asarray(alpha_bleed(Image.fromarray(seed, "RGBA"), iters=edge_px * 3), np.float32)[..., :3]
    kf = fg - k
    proj = ((a - k) * kf).sum(-1) / np.maximum((kf * kf).sum(-1), 1.0)
    alpha = np.clip(proj, 0, 1)
    alpha[core] = 1.0
    alpha[bg] = 0.0
    rgb = np.where(core[..., None], a, fg)
    rgb[alpha == 0] = 0
    return Image.fromarray(np.dstack([rgb, alpha * 255]).astype(np.uint8), "RGBA")


def alpha_bleed(img, iters=8):
    """Grow edge colours into transparent pixels (RGB only, alpha untouched) so bilinear filtering
    and mips do not drag in black/white halos. Run on every transparent PNG before upload."""
    a = np.asarray(img.convert("RGBA"), np.float32)
    rgb, al = a[..., :3].copy(), a[..., 3] > 0
    filled = al.copy()
    for _ in range(iters):
        acc = np.zeros_like(rgb)
        cnt = np.zeros(al.shape, np.float32)
        for dy, dx in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            r = np.roll(rgb, (dy, dx), (0, 1))
            f = np.roll(filled, (dy, dx), (0, 1))
            acc += r * f[..., None]
            cnt += f
        new = (~filled) & (cnt > 0)
        rgb[new] = acc[new] / cnt[new][:, None]
        filled |= new
    return Image.fromarray(np.dstack([rgb, a[..., 3]]).astype(np.uint8), "RGBA")


# ---------- palette lock / pixelate ----------

def lock_to_palette(img, hexes, dither=False):
    """Snap every pixel to the nearest palette colour (keeps a set consistent). Alpha preserved."""
    pal = Image.new("P", (1, 1))
    flat = []
    for hx in hexes:
        flat += [int(v * 255) for v in hex_rgb(hx)]
    flat += flat[:3] * (256 - len(hexes))
    pal.putpalette(flat)
    rgba = img.convert("RGBA")
    q = rgba.convert("RGB").quantize(palette=pal, dither=Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE)
    out = q.convert("RGBA")
    out.putalpha(rgba.getchannel("A"))
    return out


def pixelate(img, longest=32, hexes=None, colors=16):
    """Downscale with box filter (average), snap palette, enlarge nearest for preview."""
    w, h = img.size
    s = longest / max(w, h)
    small = img.convert("RGBA").resize((max(1, round(w * s)), max(1, round(h * s))), Image.BOX)
    al = small.getchannel("A").point(lambda v: 255 if v > 127 else 0)   # hard pixel edges
    if hexes:
        small = lock_to_palette(small, hexes)
    else:
        small = small.convert("RGB").quantize(colors, method=Image.Quantize.MEDIANCUT).convert("RGBA")
    small.putalpha(al)
    return small


# ---------- normal map from height (Roblox wants OpenGL, green = up) ----------

def height_to_normal(h, strength=4.0):
    """h: float (H,W) 0..1 that tiles. Central differences with wrap so the normal map tiles too."""
    dx = (np.roll(h, -1, 1) - np.roll(h, 1, 1)) * strength
    dy = (np.roll(h, -1, 0) - np.roll(h, 1, 0)) * strength
    n = np.dstack([-dx, dy, np.ones_like(h)])     # +dy because image rows go down; OpenGL Y up
    n /= np.linalg.norm(n, axis=2, keepdims=True)
    return to_img(n * 0.5 + 0.5)


# ---------- flipbook ----------

def flipbook(frames, grid=4, size=1024, pad=4):
    """Pack N=grid*grid RGBA frames into a square sheet, row-major from top-left (Roblox
    ParticleEmitter Grid4x4/Grid8x8 order). Each frame is fitted inside its cell minus pad."""
    cell = size // grid
    sheet = Image.new("RGBA", (size, size), (0, 0, 0, 0))
    for i, f in enumerate(frames[:grid * grid]):
        f = f.copy()
        f.thumbnail((cell - pad * 2, cell - pad * 2), Image.LANCZOS)
        x = (i % grid) * cell + (cell - f.width) // 2
        y = (i // grid) * cell + (cell - f.height) // 2
        sheet.alpha_composite(f, (x, y))
    return sheet


def smoke_puff_frames(n=16, size=256, seed=5):
    """Procedural puff: noisy disc that grows, softens and fades. White RGB, shape in alpha, so
    the emitter's Color/Transparency sequences tint it."""
    noise = fbm(size, 4, 4, 0.55, seed)
    yy, xx = np.mgrid[0:size, 0:size].astype(np.float32)
    r = np.sqrt((xx - size / 2) ** 2 + (yy - size / 2) ** 2) / (size / 2)
    frames = []
    for i in range(n):
        t = i / (n - 1)
        radius = 0.35 + 0.55 * t
        edge = radius + (noise - 0.5) * 0.35
        a = np.clip((edge - r) / 0.18, 0, 1) * (1 - t) ** 1.3
        rgb = np.ones((size, size, 3), np.float32) * (0.85 + 0.15 * noise[..., None])
        frames.append(to_img(np.dstack([rgb, a])))
    return frames


# ---------- icon post: outline from alpha, trim, fit ----------

def icon_outline(img, px=8, color="#1a1030", canvas=512, margin=0.06):
    """Thick sticker outline grown from the alpha (MaxFilter = dilation), then trim and centre on a
    square transparent canvas with a fixed margin so a whole icon set lines up."""
    img = img.convert("RGBA")
    pad = px * 2
    big = Image.new("RGBA", (img.width + pad * 2, img.height + pad * 2), (0, 0, 0, 0))
    big.alpha_composite(img, (pad, pad))
    a = big.getchannel("A").point(lambda v: 255 if v > 8 else 0)
    grown = a.filter(ImageFilter.MaxFilter(px * 2 + 1)).filter(ImageFilter.GaussianBlur(0.8))
    out = Image.new("RGBA", big.size, color)
    out.putalpha(grown)
    out.alpha_composite(big)
    out = out.crop(out.getbbox())
    inner = int(canvas * (1 - margin * 2))
    out.thumbnail((inner, inner), Image.LANCZOS)
    final = Image.new("RGBA", (canvas, canvas), (0, 0, 0, 0))
    final.alpha_composite(out, ((canvas - out.width) // 2, (canvas - out.height) // 2))
    return alpha_bleed(final)
```

### 8.2 Usage snippets
```python
import imgkit as K
from PIL import Image

# tileable ground + normal (OpenGL) for a MaterialVariant
h = K.fbm(1024, base_cells=4, octaves=6, gain=0.5, seed=7)
K.to_img(K.ramp(h, [(0, "#2f6b1f"), (0.5, "#4f9a2c"), (1, "#9fd65a")])).save("grass_color.png")
K.height_to_normal(h, strength=6).save("grass_normal.png")
K.to_img(0.55 + 0.35 * (1 - h)).save("grass_rough.png")         # bumps = shinier tops
assert K.seam_ratio(Image.open("grass_color.png")) < 1.3

# AI texture -> seamless -> check
img = Image.open("ai_stone.png").convert("RGB").resize((1024, 1024), Image.LANCZOS)
fixed = K.make_seamless(img, inner=0.6, outer=1.0, flatten_light=0.6)
print(K.seam_ratio(img), "->", K.seam_ratio(fixed)); K.tile_preview(fixed).save("check_2x2.png")

# AI icon on #FF00FF -> transparent, outlined, centred, bled
icon = K.icon_outline(K.chroma_key(Image.open("potion_raw.png")), px=10, canvas=512, margin=0.06)
K.lock_to_palette(icon, ["#1a1030", "#ff9d1c", "#fff27a", "#3498db", "#e74c3c", "#ffffff"]).save("potion.png")

# 9-slice button + its SliceCenter
img, rect = K.nine_slice_panel(256, radius=40, face_top="#7dff6a", face_bottom="#22b33a", lip="#11702a")
img.save("btn_green.png"); print("SliceCenter = Rect.new(%d, %d, %d, %d)" % rect)

# title
K.title_text("SPLIT A SLIME", px=180).save("title.png")

# flipbook: 16 frames -> Grid4x4 1024
K.flipbook(K.smoke_puff_frames(16), grid=4, size=1024, pad=6).save("smoke_4x4.png")
```

### 8.3 Icon render from Blender (transparent background) [T on Blender 4.5]
Run headless:
```text
"C:\Program Files\Blender Foundation\Blender 4.5\blender.exe" -b item.blend --python blender_icon_render.py -- C:\out\item.png ItemName 512
```
Then post-process:
```python
K.icon_outline(Image.open(r"C:\out\item.png"), px=8, canvas=512)
```
```python
"""Render a transparent-background icon of an object (or the whole scene) from Blender.
Run:  blender -b file.blend --python blender_icon_render.py -- C:\out\icon.png [ObjectName] [size]
No ObjectName = frame every mesh. Test without a .blend:
      blender -b --factory-startup --python blender_icon_render.py -- C:\out\icon.png DEMO 512
Tested headless on Blender 4.5 (Windows)."""
import sys, math
import bpy
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
out_path = argv[0] if argv else "//icon.png"
target_name = (argv[1] or None) if len(argv) > 1 else None
size = int(argv[2]) if len(argv) > 2 else 512

scene = bpy.context.scene

if target_name == "DEMO":
    # demo subject for testing: a faceted gem. Only with --factory-startup (removes the stock cube).
    for o in list(scene.objects):
        if o.type == "MESH":
            bpy.data.objects.remove(o)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=1, radius=1)
    gem = bpy.context.active_object
    gem.scale = (1, 1, 1.4)
    mat = bpy.data.materials.new("Gem")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.1, 0.55, 1.0, 1)
    bsdf.inputs["Roughness"].default_value = 0.25
    gem.data.materials.append(mat)
    target_name = gem.name

targets = [scene.objects[target_name]] if target_name else [o for o in scene.objects if o.type == "MESH"]

# world-space bounding box of everything we frame
pts = [o.matrix_world @ Vector(c) for o in targets for c in o.bound_box]
lo = Vector((min(p.x for p in pts), min(p.y for p in pts), min(p.z for p in pts)))
hi = Vector((max(p.x for p in pts), max(p.y for p in pts), max(p.z for p in pts)))
center, radius = (lo + hi) / 2, (hi - lo).length / 2

# hide everything else from render (lights we add are kept)
for o in scene.objects:
    if o.type in {"MESH", "CURVE", "FONT"} and o not in targets:
        o.hide_render = True

# camera: orthographic, 3/4 view from front-right-above (the classic inventory angle)
cam_data = bpy.data.cameras.new("IconCam")
cam_data.type = "ORTHO"
cam_data.ortho_scale = radius * 2 * 1.08          # ~4% margin each side; trim later
cam = bpy.data.objects.new("IconCam", cam_data)
scene.collection.objects.link(cam)
direction = Vector((1.0, -1.2, 0.8)).normalized()
cam.location = center + direction * radius * 4
cam.rotation_euler = (center - cam.location).to_track_quat("-Z", "Y").to_euler()
cam_data.clip_end = radius * 10
scene.camera = cam

# three-point light rig parented to nothing, aimed at the centre
def add_light(name, kind, energy, loc, color=(1, 1, 1), size=None):
    ld = bpy.data.lights.new(name, kind)
    ld.energy = energy
    ld.color = color
    if size is not None and hasattr(ld, "size"):
        ld.size = size
    lo_ = bpy.data.objects.new(name, ld)
    scene.collection.objects.link(lo_)
    lo_.location = center + Vector(loc) * radius
    lo_.rotation_euler = (center - lo_.location).to_track_quat("-Z", "Y").to_euler()
    return lo_

add_light("Key", "AREA", 400 * radius ** 2, (-2.5, -3, 4), size=radius * 3)          # top-left key
add_light("Fill", "AREA", 120 * radius ** 2, (3, -2, 1), (0.85, 0.9, 1.0), radius * 3)
add_light("Rim", "AREA", 500 * radius ** 2, (0.5, 3, 2.5), (1.0, 0.95, 0.85), radius * 2)

# render settings: EEVEE (named BLENDER_EEVEE_NEXT in 4.2-4.x, BLENDER_EEVEE in 5.x)
engines = {e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items}
scene.render.engine = "BLENDER_EEVEE_NEXT" if "BLENDER_EEVEE_NEXT" in engines else "BLENDER_EEVEE"
scene.render.film_transparent = True               # alpha background
scene.render.resolution_x = scene.render.resolution_y = size
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.image_settings.color_mode = "RGBA"
scene.render.image_settings.color_depth = "8"
scene.view_settings.view_transform = "Standard"     # AgX/Filmic desaturate UI colours; Standard keeps them punchy
scene.view_settings.look = "None"
scene.render.filepath = out_path
bpy.ops.render.render(write_still=True)
print("ICON_WRITTEN", bpy.path.abspath(out_path), scene.render.engine)
```
Notes:
- `film_transparent=True` gives the alpha.
- **Standard** view transform keeps UI colours punchy; AgX and Filmic wash them out.
- The engine id is `BLENDER_EEVEE_NEXT` in 4.2–4.5 and `BLENDER_EEVEE` again in 5.x; the script picks whichever exists.
- For a set, replace the per-object `ortho_scale` with one constant so all icons share a world-to-pixel scale.

### 8.4 Hand-written SVG → PNG
Roblox needs raster images. Write the SVG (agent-friendly, exact geometry), then rasterise it one of three ways:
- import into Figma through the bridge (`import_svg` → `export_image`);
- Blender (`bpy.ops.wm.svg_import`, then an ortho render);
- or draw the same shapes with Pillow `ImageDraw` at 4x and downsample, as in `nine_slice_panel`.

---

## 9. Checklists

**Every image before upload**
- [ ] Target size ≤ 1024 on the long side (icons 512, UI 256–512), power of two for textures.
- [ ] Transparent PNGs: key → `alpha_bleed` → no fully transparent pixel keeps colour. Check the edges on both dark and light backgrounds.
- [ ] No text, logo or watermark unless intended. Exact spelling checked letter by letter.
- [ ] Licence of every model and tool in the chain allows commercial use (§3).
- [ ] Palette within the scene palette; contrast readable at display size.
- [ ] Saved with source prompt, model, seed and refs in a sidecar or the filename.

**Tileable texture**
- [ ] `seam_ratio` ≤ ~1.3 on colour **and** normal maps.
- [ ] 2x2 and 4x4 preview: no grid, no repeating hero blob, no baked lighting gradient.
- [ ] Normal map is OpenGL (bumps lit from the top look raised in Studio).
- [ ] Tested on a part at real stud scale, near and far.

**Icon set**
- [ ] One camera, one light rig, one outline thickness, one canvas margin.
- [ ] Contact sheet at 64, 100 and 150 px, on the actual UI panel colour.
- [ ] Silhouettes distinguishable in pure black.

**9-slice**
- [ ] Corner art (curve, outline, lip, highlight) fully inside SliceCenter's corner cells.
- [ ] Centre and edges are flat or vertically uniform, so stretching doesn't smear details.
- [ ] Tested at 3 aspect ratios and with UIScale on phone size.

**Flipbook**
- [ ] 4/16/64 frames (or Custom), row-major from the top-left, with even spacing.
- [ ] First and last frames loop (or OneShot fades to 0 alpha).
- [ ] ≤ 1024² total; reuse across emitters.

**Thumbnail**
- [ ] 1920×1080, ≤ 3 MB, real gameplay, bottom strip clear, no claims or ad text.
- [ ] 2–5 variants active for personalization.

**Turnaround sheet**
- [ ] Separate front, right and back files. True 90° and 180°, same height lines, side-specific items correct, gaps between limbs.

---

## 10. Local setup plan (needs Daniel's go-ahead; nothing done)

1. ComfyUI portable or desktop with a torch cu128+ build. Pin torch. Launch with `--use-pytorch-cross-attention` (Z-Image safe) and `--reserve-vram 2`.
2. Models, about 25 GB total [U]: SDXL base or a permissive stylised SDXL finetune; FLUX.2 klein 4B FP8; Z-Image Turbo FP8 or GGUF; SDXL IP-Adapter plus; `spinagon` seamless-tiling nodes; rembg/BiRefNet node.
3. Wire `joenorton/comfyui-mcp-server` or `artokun/comfyui-mcp`. Drop API-format graphs with `PARAM_*` into `workflows/`.
4. Benchmark: fixed seed and prompt, 1024², plugged in, laptop performance mode. Record s/image here to replace the [U] speed table in §1.

---

## Sources

Official / primary:
- https://developers.openai.com/api/docs/pricing
- https://developers.openai.com/api/docs/guides/image-generation
- https://aistudio.google.com/docs/pricing (redirect from ai.google.dev/gemini-api/docs/pricing)
- https://huggingface.co/black-forest-labs/FLUX.2-klein-4B
- https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
- https://fal.ai/pricing
- https://docs.meshy.ai/api/pricing
- https://help.scenario.com/en/articles/pricing-plans/
- https://help.scenario.com/en/articles/frequently-asked-questions-faq/
- https://www.recraft.ai/docs/plans-and-billing/commercial-rights-and-ownership
- https://recraft.ai/docs/trust-and-security/ownership
- https://stability.ai/news/license-update
- https://stability.ai/license
- https://huggingface.co/briaai/rmbg-2.0
- https://create.roblox.com/docs/art/modeling/texture-specifications
- https://create.roblox.com/docs/production/promotion/game-icons
- https://create.roblox.com/docs/production/publishing/thumbnails
- https://create.roblox.com/docs/studio/material-generator
- https://create.roblox.com/docs/studio/texture-generator
- https://create.roblox.com/docs/studio/mcp
- https://create.roblox.com/docs/ui/9-slice
- https://create.roblox.com/docs/reference/engine/classes/ImageLabel
- https://create.roblox.com/docs/effects/particle-emitters
- https://create.roblox.com/docs/reference/engine/enums/ParticleFlipbookLayout
- https://create.roblox.com/docs/generative-AI
- https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128
- https://devforum.roblox.com/t/assistant-updates-mesh-generation-new-mcp-server-tools-screenshot-tool-and-more/4527258
- https://about.roblox.com/newsroom/2026/02/accelerating-creation-powered-roblox-cube-foundation-model
- https://developers.openai.com/codex/pricing/
- https://blog.comfy.org/p/ubisoft-open-sources-the-chord-model
- https://helpx.adobe.com/legal/product-descriptions/adobe-firefly.html
- https://github.com/Comfy-Org/ComfyUI/discussions/6643

Secondary (used for [U] items):
- https://datamatters.sidley.com/2025/02/07/u-s-copyright-office-issues-report-on-artificial-intelligence-and-copyrightability/
- https://www.jonesday.com/de/insights/2025/02/copyrightability-of-ai-outputs-us-copyright-office-analyzes-human-authorship-requirement
- https://localaimaster.com/blog/local-image-model-licenses-commercial-use
- https://localaimaster.com/blog/run-flux-on-low-vram-gpu
- https://willitrunai.com/gpus/rtx-4060-laptop-8gb
- https://willitrunai.com/blog/image-generation-vram-guide-2026
- https://www.tutorial3d.it/en/ai-artificial-intelligence/comfyui-image-models-guide/
- https://www.codeastar.com/even-more-text-to-image-choices-for-comfyui-with-8gb-vram/
- https://gigagpu.com/rtx-5060-ti-16gb-comfyui-setup/
- https://lilting.ch/articles/comfyui-blackwell-gpu-compatibility
- https://sloyd.ai/blog/3d-ai-price-comparison
- https://www.promptzone.com/zuzanna_choi/flux-ai-license-key-insights-2g8d
- https://civitai.com/articles/18619
- https://devforum.roblox.com/t/roblox-doesnt-take-2048-x-2048-textures/1159617
- https://devforum.roblox.com/t/how-to-upload-4k-textures/2043600
- https://www.change.org/ban_roblox_ai
- https://www.myarchitectai.com/blog/nano-banana-api-pricing
- https://codex.danielvaughan.com/2026/04/27/codex-cli-image-generation-gpt-image-2-visual-development-workflows/
- https://dev.to/kinggyusuh/bridging-codexs-imagegen-tool-into-claude-code-as-codex-image-skills-5d72
- https://9to5google.com/2026/04/20/google-ai-studio-limits/
- https://www.cgchannel.com/2025/10/material-maker-1-4/
- https://www.mintlify.com/kohya-ss/sd-scripts/training/lora-sdxl
- https://www.pixellab.ai/docs/tools/consistent-style
- https://dev.to/jenissimo/how-to-tame-your-ai-pixel-art-3pk5

## Cloned repos

All live in `C:\Users\Eriol\skills-library\image\<owner>_<repo>` (depth 1, `.git` removed, nothing executed). One line each:
- `ATH-MaaS_Pixelle-MCP`: turns ComfyUI workflows (local or RunningHub cloud) into MCP tools, MIT.
- `AgriciDaniel_banana-claude`: Gemini creative-director skill; its brief contract, reference roles, review gates and green-screen pipeline are the parts worth reading.
- `BartWaardenburg_recraft-mcp-server`: Recraft API MCP (generate, vectorise, style); needs a paid Recraft plan for commercial use.
- `EmbarkStudios_texture-synthesis`: example-based synthesis in Rust; inpaint+tiling makes any image tile, and repeat_transform keeps PBR maps aligned.
- `FrederikHasecke_diffused-texture-addon`: Blender add-on that projects Stable Diffusion textures onto meshes (GPL-3).
- `HugoTini_DeepBump`: colour→normal→height→curvature with ONNX, as a Blender add-on or CLI (GPL-3).
- `KingGyuSuh_codex-image-in-cc`: Claude Code plugin calling Codex's built-in imagegen on a ChatGPT login; the best free route.
- `KohakuBlueleaf_PixelOE`: contrast-aware pixelisation with outline expansion (Apache-2.0).
- `Leonxlnx_imagegen-skills`: image-gen skills for web, mobile and brand-kit comps; light relevance.
- `MomentsInGraphics_BlueNoise`: void-and-cluster blue-noise generator (CC0) for dithering and scatter.
- `Night1099_COMFYUI-PBRFusion4`: ComfyUI depth+normal from albedo, with an OpenGL/DirectX toggle (Apache-2.0).
- `P5ina_comfyui-stable-materials`: StableMaterials text/image → 5 tileable PBR maps.
- `ShinChven_nano-banana-skills`: Gemini skills, including a 3-column character reference sheet prompt.
- `SparknightLLC_ComfyUI-MakeSeamlessTexture`: radial-mask, half-shift and collage seamless methods plus lighting flattening (ported in imgkit).
- `Tripo-Developer_tripo-mcp`: official Tripo 3D MCP.
- `ZhengPeng7_BiRefNet`: MIT background-segmentation model code; the safe rembg model family.
- `anthropics_skills`: algorithmic-art (p5.js), canvas-design, slack-gif-creator (GIF frame builder).
- `artokun_comfyui-mcp`: ComfyUI MCP with 40 skills (model compatibility, launch flags, Blackwell notes, LoRA training, prompt syntax).
- `awkoy_replicate-flux-mcp`: Replicate MCP, FLUX schnell raster plus Recraft V3 SVG.
- `black-forest-labs_flux-mcp`: official FLUX MCP (OAuth, FLUX 3/FLUX.2, variations, history).
- `black-forest-labs_skills`: official FLUX prompting rules (hex colours, no negatives, JSON prompts, multi-reference).
- `chrishayesmu_Blender-Spritesheet-Renderer`: Blender add-on rendering animations into sprite sheets.
- `cocktailpeanut_fluxgym`: FLUX LoRA training UI, 12 GB VRAM minimum, so not usable on this laptop.
- `cyprianashford8_gpt-image-2-game-art-skill`: game-asset recipes, STYLE.md template and tile seam ratio (its script targets a third-party reseller; read only).
- `danielgatis_rembg`: background-removal CLI/lib; always pass `-m birefnet-general` (the default model is non-commercial).
- `dbarton-uk_blender-sprite-render`: batch 3D→sprite renderer with a fixed world-to-pixel scale and 4 directions.
- `gemini-cli-extensions_nanobanana`: Gemini CLI extension with icon, pattern, diagram, edit and restore commands.
- `jenissimo_unfake.js`: cleans AI "fake pixel art" (scale detection, grid snap, palette) and vectorises to SVG (MIT).
- `joenorton_comfyui-mcp-server`: minimal ComfyUI MCP; workflow JSON with PARAM_* placeholders becomes tools (Apache-2.0).
- `lid59681-lang_character-3d-turnaround-lite`: Codex skill for modelling-friendly front, 90° and 180° ortho views (Chinese; rules in §5.4).
- `luminarylane_fal-mcp-server`: fal.ai MCP (18 media tools).
- `mankidev_codixel`: pixel-art skill: reference → pixelate → rig → animate, with selout outline and rim-light rules.
- `meet30997_codex-openai-image-mcp`: MCP that makes matching image sets through Codex CLI or the OpenAI API.
- `meshy-dev_meshy-mcp-server`: official Meshy MCP, 28 tools including retexture and multi-view texture.
- `njbrown_texturelab`: free GPU node-based procedural texture app (Substance Designer-like).
- `openai_skills`: imagegen skill (prompt schema, sample prompts) and hatch-pet (chroma-key sprite atlas pipeline with QA).
- `pelengami_image-sequence-packer`: packs image sequences into flipbook sheets (MIT).
- `pvigier_perlin-numpy`: tileable Perlin and fractal noise in numpy.
- `samsartor_content_aware_tiles`: diffusion inpainting for self-tiling and Wang tile sets (Apache-2.0).
- `spinagon_ComfyUI-seamless-tiling`: circular-padding model and VAE nodes for seamless generation in ComfyUI.
- `talvanes_character-turnaround-sheets`: turnaround skill with a useful failure-mode table (lighting drift, side-specific items).
- `tencent-ailab_IP-Adapter`: image-prompt adapter for SD1.5 and SDXL style/identity consistency (Apache-2.0).
- `wo1fsea_PyTexturePacker`: MaxRects texture atlas packer in Python (MIT).
- `xinntao_Real-ESRGAN`: general and anime upscaler (BSD-3).
- `xinntao_Real-ESRGAN-ncnn-vulkan`: portable Vulkan exe build of Real-ESRGAN, no Python needed.
- `zhongweili_nanobanana-mcp-server`: Gemini image MCP (NB2 default, Pro, aspect ratios, Files API).

Plus `_recipes/`: Daniel's own tested `imgkit.py`, `blender_icon_render.py`, `test_all.py` and sample output (written for this note, not cloned).
