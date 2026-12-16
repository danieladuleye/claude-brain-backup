---
tags: [research, deep-dive, 2d-art, digital-painting, concept-art, pixel-art, ui-icons, hand-painted-textures, gfx, roblox-thumbnails, self-verification, agents]
status: findings
date: 2026-12-15
---

# Deep dive 02: 2D art and GFX for a Claude agent

Covers drawing, digital painting, concept art, pixel art, UI icons, hand-painted textures and GFX (Roblox thumbnails, icons and promo art).

**Method and limits.** I ran about 20 web searches and 15 full-page fetches before the shared search budget ran out. Stars and licences come from the GitHub page itself where I fetched it, marked (fetched). Counts that came from aggregators are marked (aggregator, approximate). Claims I could not confirm against a source are marked **[unverified]**. Further passes are still needed on Roblox GFX artists, Riot texture talks and Marco Bucci's exact wording; see section 6.

---

## 1. How an agent can teach itself this craft and check its own work

### 1.1 The main finding: no single judge is reliable, so stack them

- **Pairwise comparison beats absolute scores.** GenArena found that asking a VLM judge "which of these two is better?" consistently beats asking it for a 1-10 score, across generation, editing and video. https://arxiv.org/html/2602.06013
- **VLM judges are good on prompt match and overall look, weak on defects.** An ICLR 2026 paper found VLM judges track humans on relevance and aesthetics, but humans still beat them at tagging specific visual failures. https://proceedings.iclr.cc/paper_files/paper/2026/file/458fa8ee331566383d8e74bdb647f829-Paper-Conference.pdf
- **Typical agreement with humans** (Spearman rank correlation):
  - ImagenWorld: 0.57 on coherence and 0.70 on prompt relevance. https://arxiv.org/pdf/2603.27862
  - VIF-Bench: GPT-5 0.75, Gemini 2.5 0.71 and Qwen3-VL 0.70, against 0.78 between two humans. https://arxiv.org/pdf/2609.37709
  - MDMR-Bench: Gemini-3-Pro 0.862. https://arxiv.org/pdf/2610.32459
- **Scores from different judges are not comparable.** One audit found GPT-4o tracked degradation on only 6 of 12 dimensions, against 11 for Gemini. https://www.utupub.fi/server/api/core/bitstreams/1d05ddb9-1a81-49c9-9518-6c17c83a6ca0/content

**Implication.** Use two different VLM judges, judge in pairs (A vs B, or candidate vs reference), and make defect-hunting a separate, explicit checklist pass.

### 1.2 Learned aesthetic and preference scorers

| Model | What it measures | Notes |
|---|---|---|
| LAION Aesthetic Predictor (CLIP plus a linear head) | Pure visual appeal, ignores the prompt | Cannot tell whether the image follows the brief. Shows the most bias in a 2026 audit (penalised on all 4 of 4 operators tested). https://openreview.net/pdf/e8da1f05fae5b07b961dfc705ee7c21a3b472b93.pdf, https://arxiv.org/pdf/2608.23593 |
| **Aesthetic Predictor v2.5** (SigLIP so400m) | Aesthetics on a 1-10 scale | Its stated improvement is that it covers **illustrations**, not only photos. There is a ComfyUI node. AGPL-3.0 and about 200-350 stars (aggregator). Last push Dec 2024. https://github.com/discus0434/aesthetic-predictor-v2-5 |
| PickScore (CLIP trained on Pick-a-Pic) | Human preference given a prompt | Has been seen adding detail while distorting style and colour. https://openreview.net/pdf/e8da1f05fae5b07b961dfc705ee7c21a3b472b93.pdf |
| ImageReward (BLIP) | Human preference | 137k expert comparisons. 1.7k stars, Apache-2.0 (fetched). Successor is VisionReward. https://github.com/THUDM/ImageReward |
| HPSv2 to **HPSv3** (Qwen2-VL based) | Broad human preference | ICCV 2025. 1.08M text-image pairs and 1.17M annotated pairs. Code and weights released 2025-08-06. https://github.com/MizzenAI/HPSv3, https://arxiv.org/abs/2508.03789 |
| **Q-Align / OneAlign** (`q-future/one-align`) | Technical quality **and** aesthetics, from the logits of discrete rating words | `QAlignScorer` and `QAlignAestheticScorer` APIs. 643 stars. S-Lab licence file present (fetched). https://github.com/Q-Future/Q-Align |

**Caveat.** These scorers were trained on photos and on Stable Diffusion-era outputs. None is tuned for pixel art, flat UI icons or Roblox GFX. Use them to **rank** variants of the same image, never as an absolute bar.

### 1.3 Matching against a reference

- **DreamSim.** Built from CLIP, OpenCLIP and DINO features, fine-tuned on about 20k human similarity triplets. It captures layout, pose and semantics, the middle ground between LPIPS (low-level, pixels and patches) and CLIP (high-level meaning). It can also serve as an optimisation loss. MIT, about 640 stars (fetched). The `dino_vitb16` variant is roughly 3x faster. https://github.com/ssundaram21/dreamsim
- **When to use which:**
  - **LPIPS or SSIM**: an exact repaint or palette swap should stay close to its source.
  - **DreamSim**: "does my version read like the reference?"
  - **CLIP similarity**: "is this still a sword?"

### 1.4 Hard metrics an agent can compute without any model

These checks are standard practice. The exact thresholds are my own synthesis **[unverified as industry standard]**.

1. **Value read (squint test).** Convert to grayscale with luminance L*, blur heavily (about 2-3% of image width), then posterize to 3 levels. Check:
   - One value family should cover about two thirds or more of the area (three-value advice: https://artstudiolife.com/three-color-values/).
   - The focal point should sit in the highest local contrast.
2. **Thumbnail-size test.** Downscale to the real display size (Roblox icons appear as small as about 150 px: https://forgegui.co/blog/roblox-thumbnail-size-and-ctr-guide) and run the VLM judge on that, not on the full-size file.
3. **Palette discipline.**
   - k-means colour count.
   - Hue-shift check along each ramp (see Slynyrd, section 3.3).
   - Gamut footprint on the hue/chroma wheel (Gurney's gamut mask: https://gurneyjourney.blogspot.com/2008/01/color-wheel-masking-part-1.html).
4. **Silhouette test.** Fill the alpha mask with black and ask the judge to name the object. This applies to characters, icons and props.
5. **Pixel-art lint.**
   - Colours per sprite.
   - No off-grid or partial-alpha pixels.
   - Orphan pixels.
   - Banding: parallel same-length steps of adjacent colours (https://pixelparmesan.com/anti-aliasing-fundamentals-for-pixel-artists).
   - Jaggies (https://www.androidarts.com/pixtut/pixelart.htm).

### 1.5 Papers on agents that draw step by step

- **SketchAgent** (CVPR 2025). A frozen multimodal LLM draws with a string-based stroke language on a numbered grid, then curves are fitted as Béziers. No training is needed. https://arxiv.org/html/2411.17673, https://sketch-agent.csail.mit.edu/
- **EASEL, "Paint What You See"** (Aug 2026). Agents get the reference plus the current canvas and emit `brush_stroke` JSON actions. Results:
  - 25 models tested, and reconstruction similarity stays at only **0.40-0.54**.
  - Main failure: **closed-loop instability**. Agents plateau early, or get **worse after reaching a peak**.
  - A 440k trajectory dataset and EASEL-9B are released.
  - Lesson for us: keep a snapshot of the best canvas so far, and stop or roll back when the score drops.
  - https://arxiv.org/abs/2608.25417
- **Idea2Img.** GPT-4V critiques and revises its own text-to-image prompts in a loop; the template for "generate, judge, revise the prompt". https://arxiv.org/pdf/2310.08541
- **Painter** (an autoregressive LLM that draws strokes, with canvas feedback): https://arxiv.org/pdf/2308.08520
- **Paint Transformer** (feed-forward stroke prediction): https://arxiv.org/abs/2108.03798, https://github.com/Huage001/PaintTransformer
- **AttentionPainter**: https://arxiv.org/pdf/2410.16418
- **AnimatePainter** (reconstructs a plausible painting order): https://arxiv.org/pdf/2503.17029
- **PaintCopilot** (2026, predicts the next strokes): https://arxiv.org/html/2605.20941v1
- **SVG and code drawing:**
  - **StarVector** (CVPR 2025): 1B and 8B image-to-SVG models, Apache-2.0, 4.7k stars (fetched). Its README says it does **not** work on natural images or illustrations, **only icons, logos and diagrams**. RLRF (NeurIPS 2025) is the RL follow-up. https://github.com/joanrod/star-vector
  - **LLM4SVG** (CVPR 2025): SVGX-SFT 580k samples, MIT, about 659 stars (search snippet). https://github.com/ximinng/LLM4SVG
  - **OmniSVG** (Qwen2.5-VL based): handles SVGs over 30k tokens. 4B and 8B v1.1 weights (Dec 2025). Apache-2.0, 2.7k stars (fetched). The MMSVG data is CC-BY-NC-SA. https://github.com/OmniSVG/OmniSVG

**Recommended self-critique loop for an agent**, combining EASEL, Idea2Img and GenArena:

1. Plan: write a brief stating the read goal, value plan and palette.
2. Make 3-4 variants: values first, then colour.
3. Run the hard metrics (1.4).
4. Run a pairwise VLM judge at real display size.
5. Keep the best result and log why it won.
6. Revise only the losing dimension.
7. Stop on plateau, or when the score falls below the best so far.

---

## 2. Tools, repos and models

### 2.1 Painting software you can drive

- **Krita AI Diffusion** (Acly). 11.0k stars, GPL-3.0 (fetched).
  - Uses ComfyUI as its backend.
  - Models: Flux 2, Z-Image, SD1.5, SDXL and Illustrious, plus edit models.
  - Features: live painting, regional prompts by layer, and control layers (scribble, line art, canny, pose, depth, normals, segmentation).
  - https://github.com/Acly/krita-ai-diffusion
- **Krita MCPs:**
  - krita-codex-mcp (Windows-first, MIT): https://github.com/cyyprezz/krita-codex-mcp
  - halby24/KritaMCP (has `execute_python`): https://github.com/halby24/KritaMCP **[URL inferred from a mirror]**
  - Daniel's own install already exposes richer tools: `analyze_image`, `read_pixels`, `quantize_layer`, `ask_vision`, `generate_image` and `match_colors`.
- **GIMP 3.2 MCPs:**
  - maorcc/gimp-mcp (a plugin bridged over localhost:9877): https://pypi.org/project/iflow-mcp_maorcc-gimp-mcp/
  - abelduarte/gimp-mcp (headless): https://glama.ai/mcp/servers/abelduarte/gimp-mcp
- **Aseprite MCPs:**
  - diivi/aseprite-mcp: https://github.com/diivi/aseprite-mcp
  - willibrandon/aseprite-mcp (Go; needs Aseprite 1.3.10+): https://pkg.go.dev/github.com/willibrandon/pixel-mcp
  - rkdfx/aseprite-mcp (Lua): https://github.com/rkdfx/aseprite-mcp
- **Photoshop:**
  - loonghao MCP (Windows COM): https://github.com/loonghao/photoshop-python-api-mcp-server
  - mikechambers/adb-mcp (UXP, PS 26+): https://docsearch.algolia.com/mcp/docs/repo/mikechambers/adb-mcp
  - Adobe announced an official local MCP for PS, AI, PR and AE at MAX 2026. Its scope is not yet defined. https://www.tweaktown.com/news/114648/adobe-takes-on-open-source-tools-by-letting-ai-agents-control-photoshop-itself/index.html

### 2.2 Generation stack

- **ComfyUI**: 151.5k stars, GPL-3.0 (fetched). https://github.com/comfyanonymous/ComfyUI
- **IP-Adapter** (style and subject transfer from a reference image):
  - About 6.2k stars (aggregator).
  - The code licence is not stated; the weights are Apache-2.0 on Hugging Face.
  - https://github.com/tencent-ailab/IP-Adapter, https://huggingface.co/h94/IP-Adapter
- **ControlNet** (lllyasviel): https://github.com/lllyasviel/ControlNet **[stars and licence not verified this pass]**
- **Style LoRAs.** Train on 20-40 of Daniel's own approved images, then use them with Illustrious or SDXL in Krita AI Diffusion **[unverified best-practice numbers]**.

### 2.3 Pixel-art generators

Vendor claims below come from Retro Diffusion's own comparison page: https://retrodiffusion.ai/compare/retro-diffusion-vs-pixellab

- **Retro Diffusion**
  - Sizes from 12 to 512 px.
  - **Palette lock** and up to 9 references.
  - REST API v2 and an **MCP server with 41 tools**.
  - $0.05, $0.10 or $0.18 per image.
  - Glama listing: https://glama.ai/mcp/servers/Retro-Diffusion/retro-diffusion-mcp
- **PixelLab**
  - Strongest at rotations, animation and tilesets.
  - Has an MCP for Claude Code.
  - From about $12/month. https://www.pixellab.ai/, https://oryn.dev/blog/pixellab-vs-retro-diffusion
- **PalettePainter**: generates Slynyrd-style hue-shifted ramps. https://github.com/chickensoft-games/PalettePainter

### 2.4 Utilities

- **Vectorizer: vtracer** (Rust and Python). MIT, about 5.2k stars (aggregator). `pip install vtracer`. https://github.com/visioncortex/vtracer
- **Background removal: rembg** (MIT), with BiRefNet variants such as `birefnet-general`.
  - Watch out: **BRIA RMBG-2.0 is CC BY-NC**.
  - https://github.com/danielgatis/rembg, https://huggingface.co/briaai/RMBG-2.0
- **Upscaler: Real-ESRGAN.** BSD-3, 28k+ stars (2024 aggregator). Use `realesrgan-x4plus-anime` for painted and cel art **[variant name unverified]**. Never use it on pixel art; use nearest-neighbour integer scaling instead. https://github.com/xinntao/Real-ESRGAN

### 2.5 Claude skills

- **anthropics/skills `canvas-design`** (PNG or PDF; writes a design philosophy, then renders it): https://github.com/anthropics/skills/tree/main/skills/canvas-design
- **anthropics/skills `algorithmic-art`** (seeded p5.js): https://github.com/anthropics/skills/tree/main/skills/algorithmic-art
- Both are Apache-2.0. https://mcpservers.org/agent-skills/anthropic/canvas-design
- Daniel already has `roblox-thumbnail`, `roblox-thumbnails`, `walroo-freakify` and `concept-target-visual-gate`. These should consume the metrics in section 1.4.

### 2.6 Thumbnail tooling

- No dedicated open-source "thumbnail maker" stood out in this pass.
- The practical stack:
  1. Stage the pose and lighting in Studio, or render it in Blender.
  2. Composite and paint over in Krita or Photoshop.
  3. Use rembg for cut-outs.
  4. Upload 2-5 variants to Roblox thumbnail personalization and let it run the A/B test (section 3.6).

---

## 3. Veteran knowledge

### 3.1 Values before colour (all schools)

- **Sargent's rule, via Gurney:** "You must classify the values." Start with the middle tones, then work toward the lights and darks, and put the highest light and darkest dark in **last** to avoid false accents. https://jamesgurney.substack.com/p/grouping-values
- **Marco Bucci:** break the value scale into groups and pick an average for each. His exercise is to photograph your face under one light, convert it to grayscale and simplify with filters. https://community.wacom.com/en-ca/?p=811327. The exact "light family / shadow family" wording was **[not verified this pass]**.
- **Three-value plan:** light, middle and dark. One family covers about two thirds or more of the area. https://artstudiolife.com/three-color-values/
- **Proko:** values are "the main thing we need to get right when painting." The detail of his system is behind a paywall. https://www.proko.com/course-lesson/value-control

### 3.2 Concept art (FZD and Proko)

- Work in **small, fast thumbnails**. Settle silhouette, proportion and composition before any detail, and develop only the strongest few. https://proko.com/920, https://www.clipstudio.net/en/conceptart/beginners-guide/
- **Feng Zhu:** add detail in a logical order on a 3/4 room construction. Concept art has two jobs: selling a pitch and guiding production. https://3dart.it/cyberpunk-painting-comps-by-feng-zhu, https://www.premiumbeat.com/blog/art-pre-production-concept-art
- Feng Zhu's primary tip lists are in the Design Cinema YouTube episodes, which were not transcribed in this pass.

### 3.3 Colour

**Gurney's gamut mask** (https://gurneyjourney.blogspot.com/2008/01/color-wheel-masking-part-1.html):
- Map the picture's colours onto a hue/chroma wheel, then cut a shape that shows only those colours.
- A **long diamond** gives a complementary scheme. A **small triangle** gives a limited mood such as a swamp.
- What you leave out defines the scheme.
- For an agent, this is a computable constraint: reject any pixel cluster that falls outside the mask.

**Slynyrd ramps** (https://www.slynyrd.com/blog/2018/1/10/pixelblog-1-color-palettes):
- 9 swatches per ramp, with a hue shift of **+20° per step at most**. Warmer as it gets lighter is usually more natural.
- 8 ramps spaced 45° apart make a 128-colour master palette.
- Saturation peaks mid-ramp and never reaches 0 or 100. Brightness steps get smaller near the top.
- **Never combine high saturation with high brightness.** Darks can carry more saturation.
- Ramps with no hue shift look flat.

### 3.4 Pixel art (saint11 / Pedro Medeiros, and others)

- Pedro Medeiros (Celeste and TowerFall art) wrote a series of 256×256 GIF tutorials. His written guides are now on saint11.org. https://80.lv/articles/an-ultimate-collection-of-pixel-art-guides, https://medium.com/@saintjust/how-to-start-making-pixel-art-2d1e31a5ceab
- Rules that recur across his work and others:
  - **Banding** (adjacent colour bands that run parallel) makes forms flat and blurry. Check for it after finishing. https://medium.com/pixel-grimoire/how-to-start-making-pixel-art-4-ff4bfcd2d085
  - Anti-aliasing is done **by hand and sparingly**. Automatic AA creates banding. https://pixelparmesan.com/anti-aliasing-fundamentals-for-pixel-artists, https://repository.tudelft.nl/file/File_65d43acd-9779-4eab-999b-9bcd4f0a96a9
  - Avoid jaggies, pillow shading and too many colours. https://www.androidarts.com/pixtut/pixelart.htm
- Scaling: integer nearest-neighbour only **[standard practice]**.

### 3.5 Hand-painted textures (WoW, LoL, Arcane style)

- **Bake light into the albedo.** This deliberately breaks the PBR rule. Valid only for stylized work. https://www.kaanzorlu.com/insights/breaking-pbr-rule-3-baking-light-into-color-e79d9
- **Top-down gradient.** Darken the feet and lighten the torso so the eye goes to the face. Bake AO into the crevices and paint specular glints into the colour map. The test is "Does this read clearly?", not "is it physically correct?" (same source).
- **Texture build order:** flat base colours, then gradient maps through masks, then a top-down gradient. https://80.lv/articles/creating-world-of-warcraft-inspired-environment-for-blizzard-contest
- **Top-light mask:** use the green channel of a world-space normal map as the top-light mask; invert it for bounce light. https://polycount.com/discussion/125737/texturing-siege-of-orgrimmar-wow
- Put more contrast on the upper body and head, less below. https://twizzfizz.wordpress.com/2016/08/26/research-blog-3-hand-painted-textures/
- Keep engine lighting subtle so it does not fight the painted light. https://80.lv/articles/creating-world-of-warcraft-like-diorama-in-maya-marmoset-toolbag
- Riot and Blizzard GDC talks were **not covered** this pass.

### 3.6 Roblox thumbnails and icons (official)

Source for all of the following: https://create.roblox.com/docs/production/publishing/thumbnails
- **Size:** 16:9, ideally **1920×1080**. Uploads are stretched to 16:9 whatever their ratio. Personalization uploads must be under 3 MB.
- **Limits:** up to 10 images or videos per game page, and 3 video uploads per month.
- **Keep text and key elements away from the bottom edge**, because the player-count overlay covers it.
- Signal genre with theme and palette. Be distinctive, sharp and **accurate to real gameplay**.
- **Banned in thumbnails:**
  - Gore.
  - Guns pointed at the viewer, or crosshairs.
  - Horror disfigurement.
  - Toilets.
  - Gambling.
  - "Free" or discount claims.
- **Thumbnail personalization:**
  - Needs **2-5 active thumbnails**.
  - Average gain is **+8.5% qualified play-through, with some games reaching +50%**.
  - Leave several thumbnails running, and refresh them with each major update.
- **Unofficial guidance:**
  - Icons are 512×512 and can display at about 150 px.
  - Keep key content in the central 75% × 70%.
  - Keep faces out of the outer 12% corners.
  - https://forgegui.co/blog/roblox-thumbnail-size-and-ctr-guide

### 3.7 Common mistakes, merged from the sources above

1. Rendering detail before the value and silhouette read is solved.
2. Too many mid-values (mud) and no clear value family.
3. Saturated **and** bright everywhere, so nothing reads as the focus.
4. Hue ramps with no shift, so colours look flat.
5. Automatic anti-aliasing or blur on pixel art.
6. Judging a thumbnail at full size instead of at 150-300 px.
7. Text or a face in the bottom band where Roblox overlays sit.
8. Thumbnails that oversell the gameplay; this breaks moderation rules and hurts retention.
9. Relying on a single scorer, or accepting the last iteration rather than the best one (EASEL).

---

## 4. Best learning resources

- **James Gurney:** *Color and Light* (book), *Imaginative Realism*, the Gurney Journey blog (gamut masks) and his Substack. https://gurneyjourney.blogspot.com, https://jamesgurney.substack.com
- **Marco Bucci:** his YouTube channel and Proko courses. https://www.proko.com
- **Feng Zhu:** FZD Design Cinema on YouTube (start with the thumbnailing and 3/4 room episodes).
- **Pixel art:**
  - saint11.org.
  - Slynyrd Pixelblog (all 50+ posts): https://www.slynyrd.com/blog
  - Lospec palette list (hue-shift tag): https://lospec.com/palette-list/tag/hue%20shift
  - Androidarts: https://www.androidarts.com/pixtut/pixelart.htm
  - Pixel Parmesan: https://pixelparmesan.com
- **Hand-painted textures:**
  - 80.lv write-ups: https://80.lv/articles/001agt-hand-painted-texture-guide-from-vsquad
  - The Polycount WoW threads.
- **Roblox:** the Creator Hub thumbnail docs, plus Daniel's own `roblox-thumbnails` research skill.
- **Metrics and papers:**
  - DreamSim: https://dreamsim-nights.github.io **[URL not verified]**
  - EASEL, SketchAgent, GenArena and HPSv3 (links above).

---

## 5. Top 10 actions for a Claude agent, ranked by impact

1. **Build an `art-judge` gate script** that runs on every 2D output.
   - It computes the hard metrics from 1.4 (grayscale squint at 3 levels, value-family coverage, colour count, gamut footprint, silhouette fill, banding and orphan-pixel lint).
   - It also runs **Aesthetic v2.5 plus Q-Align** for ranking only.
   - *Verify:* feed it 10 known-good and 10 known-bad images from Daniel's archive. The gate must separate them at 90% or better.
2. **Judge in pairs, at real display size, with two VLMs.**
   - Use Claude plus Gemini or GPT through Krita's `ask_vision`.
   - Ask "A or B for [criterion]?" at 150, 300 and 1080 px, swapping the A/B order to cancel position bias.
   - *Verify:* the agent's picks agree with Daniel's picks on 20 past pairs at 75% or better (the human-human ceiling is about 0.78: https://arxiv.org/pdf/2609.37709).
3. **Keep the best iteration and roll back on a score drop** (the EASEL failure mode).
   - *Verify:* logs show `best_so_far` was kept, and the final output scores no lower than the best intermediate.
4. **Work in a fixed order: values, then colour, then detail.**
   - Write a 3-value plan and paint the grayscale first. Add colour via a gradient map or colour layer only after the grayscale passes the squint test.
   - *Verify:* the grayscale file is saved, and its 3-level posterize keeps the focal point at peak contrast.
5. **Constrain colour.**
   - Write a gamut mask (Gurney) or Slynyrd ramps (9 steps, ≤20° hue shift, saturation peaking mid-ramp) as JSON. Enforce it with `quantize_layer` or `match_colors`.
   - *Verify:* 100% of the palette clusters fall inside the mask, and the hue delta along every ramp is greater than 0.
6. **Write a pixel-art mode skill.**
   - Use Retro Diffusion's palette lock or PixelLab for the base, then hand-clean in Aseprite or Krita.
   - Run the lint: integer scale, no partial alpha, colour cap, banding and orphans.
   - *Verify:* the lint passes with zero errors, and a nearest-neighbour 4x preview is judged clean.
7. **Write a Roblox thumbnail and icon spec gate.**
   - Size 1920×1080 or 512×512, under 3 MB.
   - Nothing important in the bottom band or the outer 12% corners.
   - Moderation blacklist check.
   - The VLM is asked "what is this game and who is it for?" at 150 px.
   - Ship 3-5 variants for personalization.
   - *Verify:* run Roblox's personalization test and read the Qualified Play-Through Rate per variant after a few hours (https://create.roblox.com/docs/production/publishing/thumbnails).
8. **Reference-match with DreamSim, not "looks similar to me".**
   - For style-follow studies, gate on DreamSim distance to the reference and track it over the course of practice.
   - *Verify:* the distance falls across sessions on a fixed set of 5 reference studies.
9. **Set up style control with LoRA and IP-Adapter in Krita AI Diffusion**, with control layers (line art, pose, depth) taken from the agent's own block-ins, so generation follows its composition.
   - *Verify:* DreamSim from the block-in to the output stays under a set threshold, so the composition is kept.
10. **Use SVG for icons and UI.**
    - Draw icons as SVG code, which is exact, editable and cheap to iterate. Use StarVector or vtracer only to vectorize **icons and logos**, not illustrations (StarVector's own README says so).
    - Rasterize at 16, 32, 64 and 512 px and judge each size.
    - *Verify:* the silhouette test passes at 32 px, and the SVG is under its node budget.

Tie the loop together with Daniel's existing `concept-target-visual-gate` skill. Every accepted piece and its scores goes into an Obsidian "art log" so the agent can learn from its own history.

---

## 6. Open gaps for the next pass

The search budget was used up mid-research. Still to do:
- Riot and Blizzard GDC texture talks.
- Top Roblox GFX artists' workflows (DevForum and X).
- Marco Bucci's and Feng Zhu's primary tip lists (YouTube transcripts).
- Current stars and dates for ControlNet, PickScore and HPSv2.
- Whether a pixel-art-specific aesthetic scorer exists.
