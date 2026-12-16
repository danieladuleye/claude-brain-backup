---
tags: [research, deep-dive, vfx, shaders, flipbooks, roblox, niagara, vfx-graph, godot, tech-art, self-teaching]
status: findings
date: 2026-12-15
---

# Deep dive 04: Real-time VFX and shaders, and how an agent can teach itself

Scope: Roblox ParticleEmitter, Beam, Trail and flipbooks; Unity VFX Graph and Shader Graph; Unreal Niagara; Godot; texture and flipbook authoring; stylized anime VFX; tech-art shaders.

Method note: about 25 web searches and 20 full-page reads. The shared web-search budget for this turn ran out partway through. Some areas are therefore thinner than planned: Godot specifics, a GitHub-wide MCP sweep, and free CC0 packs. Claims marked **[unverified]** come from my background knowledge or from a single weak source. Star counts were read from GitHub pages on 2026-12-15 unless noted.

---

## 0. The core idea, confirmed by the sources

Daniel's rule is "draw effects as layered textures, don't build 3D effects". The industry and the best agent skills already work this way:

- VFX Apprentice: stylized flipbooks are usually hand-drawn **in black and white**, and the particle system or shader supplies the colour. Flipbooks are layered with noise and erosion maps so repetition is hard to spot. https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games
- Riot's VFX style guide sets a **primary/secondary element** system. One focal element carries the read, and the others support it without adding noise. https://riotgames.com/en/news/dev-clarity-in-league (the PDF style guide's old URL now redirects to the LoL homepage, so the full PDF could not be re-read)
- KanzeroG/roblox-vfx-animation (MIT, 9 stars, 2026) is a Claude Code/Codex skill built on the same principle. It splits every texture into **white layers (hot core, body, rim, glow)**, builds 4x4 flipbooks, and gives each layer its own emitter and `Color`. Its README line is "don't ask for the finished picture. Ask for the parts." https://github.com/KanzeroG/roblox-vfx-animation

The layer stack the agent should use for every effect is core, glow, streaks/sparks, smoke, ring/shockwave, plus a ground decal and a flash if needed. Author each layer as a separate **greyscale** texture and recolour it in engine.

---

## 1. How an LLM agent can teach itself VFX and check its own output

### 1.1 The research says the loop works and has measurable gains

| Work | What it does | Takeaways for us |
|---|---|---|
| **ParticleGen** (arXiv 2608.00629, 2026) https://arxiv.org/html/2608.00629v1 | Multi-agent text-to-Niagara system: Planner, Parameterizer, then a **Critic and Refiner loop**. The Critic (GPT-5.4) watches a few frames of the rendered video, compares them with the prompt and the previous iteration, and outputs a 0–1 alignment score plus written fix notes. The Refiner applies **structured patches**, not full regeneration. A diagnostic RAG step matches *visual symptom* to *root-cause parameter*. The loop stops at score > 0.9 or after 4 iterations. **Selective rollback** undoes the parts of a patch that did not help, and the best-scoring iteration is kept. | VLM-judged semantic score went from 3.26 to 4.20 (out of 5). In a study with 20 technical artists, scores went from 3.26 to 4.42. CLIP4Clip barely moved (0.267 to 0.281), so **CLIP is a poor judge of VFX and a VLM checklist is better**. The limits are context size on large multi-emitter effects and a fixed material library. |
| **3AGameFactory-VFX** (arXiv 2612.03822) https://arxiv.org/abs/2612.03822, code at https://github.com/OpenDCAI/GameFactory-3A (1.9k stars, Apache-2.0, 2026) | Treats an effect as an "effect tree": a closed-vocabulary program of emitters, meshes, materials and timing curves, compiled by a deterministic executor for UE, Unity or Godot. The training data comes from a render-in-the-loop engine that recombines tutorial effects. Introduces **VFX-Bench**, which judges only the rendered video against **per-prompt checklists**. | Gains come from a typed intermediate representation plus render-checklist judging. The search snippet reported element-F1 rising from 0.15 to 0.67 for a 9B model, while the abstract says "several times more elements". The exact number is **[unverified]**. |
| **shader-spec-eval** https://github.com/Husienvora/shader-spec-eval (0 stars, MIT) | Renders LLM-written GLSL headlessly in Chromium/Playwright. The grader checks **measurable properties** (repetition, symmetry, radius, colour, edge sharpness, animation, stability) with no LLM judge, and a selftest renders deliberately broken shaders to prove the grader catches them. | Result: 90.8% compile rate but only 67.5% full compliance. Agents compile fine and still miss the spec, which is why property-based checks matter. |
| **AI Co-Artist** (arXiv 2512.08951) https://arxiv.org/html/2512.08951v1 | GPT-4 evolves GLSL shaders, and the user picks among renders. | Useful as a "generate N variants, keep the best" pattern. Here the selector can be a VLM. |
| **ShaderBench** https://www.shaderbench.xyz/benchmark | Gallery of 5,600+ shaders from 28 models, with voting. | Source of reference shaders and model comparisons. |
| Cutscene Agent (arXiv 2604.25318), PromptVFX (2506.01091), AutoVFX (2411.02394) | VLM-in-the-loop rendering for other domains. | Same pattern: render, VLM review, patch. |

### 1.2 Procedural flipbook generation the agent can own end to end

1. **Python/numpy, no GPU.** Generate each layer as a greyscale array, then pack it into a grid.
   - Core: radial gradient raised to a power.
   - Glow: wide Gaussian falloff.
   - Streaks: polar coordinates plus angular noise, then threshold.
   - Smoke: fBm or Worley noise, eroded over time by threshold sweep `alpha = smoothstep(t, t+w, noise)`.
   - Ring: annulus whose radius eases out over time.

   This is the cheapest self-teaching path because every frame is deterministic and measurable. Grid packing and alpha rules come from VFX Apprentice: power-of-two frame counts, margins around each cell, B&W frames. https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games
2. **Shaders rendered headless.** Write GLSL, render a PNG sequence, pack it. glslViewer (5.4k stars, BSD-3) lists "headless rendering" and "PNG sequence export". https://github.com/patriciogonzalezvivo/glslViewer. The exact flags are in its ARGUMENTS.md **[unverified whether the two combine]**. The Playwright approach used by shader-spec-eval is a proven alternative.
3. **Blender.** Render EEVEE/Cycles smoke or Geometry Nodes sims to frames, then pack.
   - Blender-Flipbook-Maker (MIT, 0 stars) is a small add-on that packs frames or renders the timeline to a flipbook with OpenCV. https://github.com/Mohammad9760/Blender-Flipbook-Maker
   - Our local `blender-weather-fx`, `blender-simulation` and `blender-stylized-npr` skills already cover the sim side.
4. **Material Maker** (MIT, 6.5k stars, v1.8 Oct 2026) is a node-based procedural texture tool built on Godot, an open Substance Designer analogue. It is useful for noise, erosion and tiling masks. https://github.com/rodzill4/material-maker, https://www.cgchannel.com/2026/10/open-source-material-authoring-software-material-maker-1-8-is-out/
5. **EmberGen-class sims.** EmberGen is paid, with an indie tier for revenue under $1M and free temporary licences for laid-off artists. https://jangafx.com/software/pricing, https://www.cgchannel.com/2026/03/been-laid-off-jangafx-is-giving-you-its-tools-free-for-six-months/. The free alternative is Blender Mantaflow/EEVEE. Houdini Apprentice with SideFX Labs is free for non-commercial use **[unverified, from background knowledge]**.

### 1.3 Turning AI video into flipbooks

Standard trick: generate the effect **on a pure black background**, take alpha from luminance (or use additive blending so black disappears), pack with FFmpeg or a tool, and loop by crossfade. https://www.atlascloud.ai/blog/tips/video-to-sprite-sheet

- **FlipbookMaker** https://github.com/gabrieldestro56/FlipbookMaker (0 stars, no licence listed). Local web UI with alpha-from-luminance, green/blue keying, seamless loop by crossfade or optical-flow morph, PNG/TGA/EXR export, premultiply option, power-of-two output, grids up to 32x32, and a JSON sidecar.
- **TostAI Sprite Sheet Studio** https://github.com/camenduru/TostAI-Sprite-Sheet-Studio (92 stars, no licence listed). Uses VRMBG-3.0 matting (gated on HF, ~845 MB), matte repair, auto-crop, an "invariant gate", JSON sidecar, and a 44-op sheet editor. Use it for opaque subjects that cannot use luminance alpha.
- Browser converters: https://particlefx.studio/tools/video-to-sprite-sheet, https://ericvfxstudio.com/tools/flipbook/

Pitfall: video codecs smear black. A "black" pixel can decode as (3,5,2), which leaves alpha at 3 instead of 0 (reported in the search summary of a pipeline write-up; **[unverified]**). Always **clamp a black-point threshold** before deriving alpha, and check the sheet border is exactly 0.

Also: Krita MCP is installed locally and has `generate_video`, `import_video`, `for_each_frame`, `slice_sheet` and `animation_contact_sheet`, so the whole AI-video-to-sheet chain can run inside tools we already have.

### 1.4 Metrics a script can compute with no human (the self-grading kit)

Run these on the packed sheet and on Studio captures. The numbers are starting thresholds synthesised from the sources. Tune them against effects Daniel approves.

1. **Sheet hygiene.**
   - Every cell's 2-px border has alpha 0, so nothing bleeds when Roblox leaves spacing for mips (https://create.roblox.com/docs/effects/particle-emitters).
   - Texture is power-of-two with frame count = grid.
   - Content bbox stays inside about 90% of the cell.
2. **Timing phases.** Plot per-frame total alpha energy (sum of alpha times luminance). A good impact curve shows a short **wind-up**, a peak (**climax/spike**) early, then a long **fall-off**. These phases come from VFX Apprentice (https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx). Score it with:
   - peak frame index ≤ 25% of length for impacts
   - monotone-ish decay after the peak
   - last frame energy < 5% of peak, so the effect does not pop off
3. **Alpha falloff.** Radial profile of core versus glow: the core is hard-edged (steep gradient) and the glow is soft (wide Gaussian). Measure the edge-sharpness ratio. Riot and Blizzard both emphasise a value hierarchy, with the brightest value on the focal element only. https://riotgames.com/en/news/dev-clarity-in-league
4. **Silhouette readability.** Threshold the peak frame at 50% alpha and measure solidity and compactness. Downscale to 64 px and check the shape is still recognisable; a VLM can answer "what is this?" at thumbnail size.
5. **Overdraw proxy.** Count, per screen pixel, the overlapping translucent quads (in a capture, mean coverage × particle count). Roblox flags fill rate and overdraw as the main GPU costs, caps the rate at 400/s per emitter (100/s on mobile) and lifetime at 20 s. https://create.roblox.com/docs/effects/particle-emitters
6. **Loop seam.** For looping sheets, mean-abs-diff between the last and first frame should be about the same as between any two neighbours.
7. **Colour discipline.** Check hue count, and that the brightest pixels sit near white with saturation moved to the mid-values. The usual stylized "hot core" rule is **[unverified as a written source]**. Dark or void effects must not be additive: the KanzeroG repo notes that additive glow over black flames reads as "red candy floss".
8. **VLM checklist judge.** Follow VFX-Bench and ParticleGen: give the VLM 6–12 frames as a contact sheet plus a per-prompt checklist. Typical checklist items: anticipation present? single focal point? dissipates without popping? reads at 25% zoom? element count matches the plan? Score each item yes/no. Do not rely on CLIP similarity.

### 1.5 Capture-and-score loop in Roblox Studio (tools already installed)

1. Build the emitters with `execute_luau` or `multi_edit` in a **test place**.
2. Trigger with `:Emit(n)` from an edit-mode script. Capture with the official `Roblox_Studio__video_capture`/`screen_capture` or `robloxstudio__capture_video`, or use a `capture_screenshot` contact sheet with a frame grid.
3. Score frames with the scripts above plus a VLM checklist.
4. Patch only the parameters named in the critique (ParticleGen-style), keep the best version, and roll back what got worse.
5. Run at both **lowest and highest graphics quality**, which Roblox says changes particle appearance (https://create.roblox.com/docs/effects/particle-emitters). Daniel's rule: never start a playtest unless told.

---

## 2. Tools, repos, models

| Tool | URL | Stars / licence / date | Use |
|---|---|---|---|
| Material Maker | https://github.com/rodzill4/material-maker | 6.5k, MIT, v1.8 Oct 2026 | procedural noise, erosion and mask textures |
| glslViewer | https://github.com/patriciogonzalezvivo/glslViewer | 5.4k, BSD-3 | headless shader to PNG sequence |
| Effekseer | https://github.com/effekseer/Effekseer | 2.7k, MIT | free particle editor; study authoring patterns, runs in many engines |
| GameFactory-3A (VFX trees, VFX-Bench) | https://github.com/OpenDCAI/GameFactory-3A | 1.9k, Apache-2.0, 2026 | effect-tree IR and render-checklist eval for UE, Unity, Godot |
| Unity VFXToolbox (Image Sequencer) | https://github.com/Unity-Technologies/VFXToolbox | 1.3k, Unity Companion Licence, lightly maintained | retime, loop and assemble flipbooks; Unity's free CC0 smoke/fire/explosion sequences https://unity.com/en/blog/engine-platform/free-vfx-image-sequences-flipbooks |
| TostAI Sprite Sheet Studio | https://github.com/camenduru/TostAI-Sprite-Sheet-Studio | 92, no licence listed | AI video to matted sheet |
| KanzeroG roblox-vfx-animation | https://github.com/KanzeroG/roblox-vfx-animation | 9, MIT, 2026 | Claude skill: layered Roblox VFX, screenshot loop, self-breaking tests. **Scan with SkillSpector before installing** |
| FlipbookMaker | https://github.com/gabrieldestro56/FlipbookMaker | 0, no licence | video to looping sheet, luminance alpha |
| Blender-Flipbook-Maker | https://github.com/Mohammad9760/Blender-Flipbook-Maker | 0, MIT | Blender timeline to flipbook |
| shader-spec-eval | https://github.com/Husienvora/shader-spec-eval | 0, MIT | template for a property-based shader grader |
| EmberGen / IlluGen (JangaFX) | https://jangafx.com/software/pricing | paid; indie tier for under $1M revenue | real-time volumetric sims to flipbooks; IlluGen is node-based VFX textures |

**Roblox plugins**
- **VFX Forge v3**, Aug 2025, $24.99 one-time. Covers particles, beams, trails, mesh VFX, decal flipbooks, lightning, Béziers, shockwaves, camera shake, screen FX and an Asset Lab. Its **Plus plan ($7.99/mo) adds an MCP server for AI agent control**. The runtime module `zilibobi/forge-vfx` (Wally/npm) uses `.init()` and `.emit()`. https://devforum.roblox.com/t/plugin-vfx-forge-an-advanced-custom-vfx-system/3867553, https://zilibobi.itch.io/vfx-forge
- **Arc**, free, Sep/Oct 2026. Timeline VFX animation: keyframe parts, particles and beams, emit keys, screen FX (flash, impact frames, shake), and named events such as `Hit` exported as functions. It converts VFX Forge projects. https://devforum.roblox.com/t/arc-a-vfx-animation-plugin/4903133
- VFX Suite https://devforum.roblox.com/t/introducing-the-vfx-suite-plugin/2545686, VFX Designer (curve editor) https://devforum.roblox.com/t/vfx-designer-plugin/2092568, SteakParticles https://devforum.roblox.com/t/steakparticles-plugin-for-creating-vfx-and-particle-emitters/2908779, VFX Editor https://devforum.roblox.com/t/vfx-editor-all-your-vfx-needs-in-one/3103467

**Roblox engine facts that matter**
- Layouts are Grid2x2, 4x4, 8x8 and **Custom**. Custom uses `FlipbookSizeX/Y` from 1 to 64, and the square-texture requirement was removed. The beta was posted 13 Oct 2025, e.g. 4096² as a 32x8 grid of 128x512 frames. https://devforum.roblox.com/t/client-beta-optimize-your-particle-animations-with-custom-flipbook-layouts/4005128
- The older docs still say flipbooks need 1024². Check live behaviour in Studio before relying on Custom. https://create.roblox.com/docs/reference/engine/enums/ParticleFlipbookTextureCompatible.md
- `FlipbookFramerate` maxes at **30 fps**. Flipbooks can be **disabled on low-memory devices**, so every effect needs to read without its flipbook. Reusing textures is cheaper than unique ones. https://create.roblox.com/docs/effects/particle-emitters
- `LightEmission`: 0 is alpha blend, 1 is additive. `Brightness` only works when `LightInfluence` = 0. Use `ZOffset` to layer emitters. `Squash` is useful for streaks. `VelocityParallel` aligns quads to motion for sparks. (same doc)

**Gaps.** I could not verify, because the search budget ran out:
- Unity, Unreal and Godot MCP servers that expose VFX Graph or Niagara
- Kenney and other CC0 particle packs
- Godot-specific shader repos

Known but unverified starting points:
- The installed `unreal-mcp` server (it was offline this session)
- godotshaders.com
- LYGIA shader library (github.com/patriciogonzalezvivo/lygia)
- Kenney Particle Pack (CC0)

---

## 3. Veteran knowledge: rules of thumb and common mistakes

### Principles (Riot, Blizzard, Keyser)
- **Visual weight follows gameplay weight.** A big ultimate gets a loud effect and a basic attack gets a quiet one. Restraint is the job. https://riotgames.com/en/news/dev-clarity-in-league, https://www.riotgames.com/en/artedu/visual-effects
- The five levers are **gameplay, value, colour, shape, timing**. The four goals are clarity, minimal clutter, theme, and surprise/delight (Riot VFX style guide, as summarised in the search results; the PDF itself was unreachable).
- **Hitbox must match the visual.** Mismatches are a top player frustration. (Riot clarity post, same URL)
- Every effect has a clear **owner/identity**, and the whole game shares one cohesive style. https://www.riotgames.com/en/artedu/visual-effects
- Blizzard (WoW, Luis Aguas) uses three components: **shape language/silhouette, motion/timing, colour/value**. https://80.lv/articles/world-of-warcraft-vfx-overview-from-luis-aguas/. The GDC 2017 talk "Artistic Principles of VFX" was given by Hadidjah Chamberlin (Blizzard) and Jason Keyser (Riot). https://www.gdcvault.com/play/1024439/Visual-Effects-Bootcamp-Artistic-Principles

### Timing
- Phases are **wind-up, climax/crescendo, follow-through, dissipation**. "Focus on the feeling first; textures and shaders are just tools." https://www.vfxapprentice.com/blog/learn-timing-for-vfx-with-jason-keyser
- Block in timing with plain circles before making final art, and retime on simple shapes because it is cheap there. https://www.vfxapprentice.com/blog/the-soul-of-effects-what-is-timing-in-vfx, Simon Trümpler barrel sketch https://realtimevfx.com/t/simon-trumpler-sketch-22-barrel-explosion/8799
- Tempo faster than a heartbeat (above 60 BPM) reads as aggressive, which suits attacks. Slower tempo reads as inviting, which suits heals. (VFX Apprentice, same URL)
- **Anticipation:** add 1–2 frames of distortion or a "prime" force field before an explosion, or a blink before ignition. https://realtimevfx.com/t/simon-trumpler-sketch-22-barrel-explosion/8799, https://realtimevfx.com/t/simon-trumpler-vfx-sketchbook/4177
- Mix fast and slow. A fast flash with slow billowing smoke gives texture. Anime impact flashes last 1–3 frames. https://yelzkizi.org/anime-fx-blender-after-effects-tutorial/ (low-authority source, **[treat as heuristic]**)
- Delay secondary elements. Simon's impact fire "does not go up immediately", and the scorch decal aligns to the impact direction. https://realtimevfx.com/t/simon-trumpler-vfx-sketchbook/4177

### Shape language
- For shockwaves, use **radial streaks** (radial-blur-like) instead of a plain circle so energy reads as projected outward. (Trümpler sketchbook thread, URL above)
- Familiar primitives carry meaning: circles feel safe or heal, triangles and spikes feel aggressive **[general shape-language theory; Blizzard concept-art framing at https://overwatch.blizzard.com/en-gb/news/23537427]**.

### Flipbook and texture numbers
- Power-of-two frame counts and sizes from 128 to 4096. 512² is typical for top-down/MOBA games and 1024²+ for fighters and side-scrollers. **Stylized games should stop around 4x4 (16 frames).** Non-square grids are fine, e.g. 8x2 for a slash. https://www.vfxapprentice.com/blog/what-are-flipbooks-in-games
- Keep grids at 8x8 or below. Stagger-pack frames across RGBA channels for long sequences, which gives fewer artifacts than super-packing. Use BC7 compression and a random start frame per particle. https://realtimevfx.com/t/flipbook-texture-packing-atlas-super-pack-and-stagger-pack/5609
- Cost is roughly the texture size. Dropping the fps a little is the normal compromise. Store smoke greyscale and tint it in the material. https://realtimevfx.com/t/sprite-sheet-length-vs-cost/1595
- Roblox: 30 fps cap, so a 16-frame one-shot is about 0.53 s at max rate. Use `FlipbookStartRandom` on loops, and leave margins between frames.

### Common mistakes (each one becomes an automated check)
1. Particles that **pop**: no fade-in or fade-out on Transparency. (Roblox docs)
2. Everything additive and white-hot, so no focal hierarchy. Riot's primary/secondary rule. Dark or void effects made additive.
3. High `Rate` instead of fewer, bigger, better-timed particles, which costs overdraw and mobile caps. (Roblox docs)
4. Hard frame edges or no cell margins, which bleed under mip filtering. (Roblox docs, VFX Apprentice)
5. Visual not matching the hitbox or damage frame. (Riot)
6. Timing built after the art. It should be built first. (Keyser)
7. Unity: import Max Size below the sheet size softens frames. https://cgheven.com/blog/flipbook-unity
8. Relying on the flipbook even though Roblox can disable it on low-memory phones.

---

## 4. Best learning resources
- **Real-Time VFX forum and Discord**: sketchbooks (Simon Trümpler's is a masterclass), monthly sketch challenges, feedback threads. https://realtimevfx.com/t/simon-trumpler-vfx-sketchbook/4177
- **VFX Apprentice** (Jason Keyser, Chris Graf): FX Timing Principles, Animating Small 2D FX, flipbook articles, timing workshop. https://www.vfxapprentice.com/courses/fx-timing-principles, https://www.vfxapprentice.com/courses/animating-small-2d-fx
- **Riot Art Education, VFX**: recommends *Elemental Magic* (Joseph Gilland), Kevin Leroy's shared LoL VFX source files and Unity tutorials, and Keyser's YouTube breakdowns. https://www.riotgames.com/en/artedu/visual-effects
- **Riot "Clarity in League"** and the VFX style guide. https://www.leagueoflegends.com/en-us/news/dev/clarity-in-league/
- **GDC Vault**: Artistic Principles of VFX (2017). https://www.gdcvault.com/play/1024439/
- **RTVFX podcast, ep. 34 with Jason Keyser.** https://www.buzzsprout.com/931801/8249473-ep-34-jason-keyser
- Unity free CC0 flipbooks, for reverse-engineering timing curves. https://unity.com/en/blog/engine-platform/free-vfx-image-sequences-flipbooks
- **[unverified, background knowledge]** Shader study:
  - The Book of Shaders (thebookofshaders.com)
  - Inigo Quilez articles and SDF functions (iquilezles.org)
  - Ben Cloward's Shader Graph/UE material YouTube series
  - Simon Trümpler's "Game Art Tricks" site (simonschreibt.de)
  - Godot Shaders (godotshaders.com)

---

## 5. Top 10 actions to make a Claude agent better at VFX (ranked by impact)

1. **Build the self-grading kit (Section 1.4) as a Python tool, `vfxscore.py`.** It reads a sheet or capture frames and outputs JSON covering border alpha, energy curve and phase timing, pop-off, core/glow edge ratio, loop seam and hue count. Then add **self-breaking tests** in the style of KanzeroG and shader-spec-eval: feed it deliberately bad sheets (no fade, bleeding edges, late peak) and require it to fail them.
   *Verify:* known-bad fixtures fail, and 5 Daniel-approved effects pass.
2. **Procedural layer library (numpy).** One generator per layer (core, glow, streak, smoke-erode, ring, spark, slash arc), each greyscale and packed to Grid4x4, 8x8 or Custom.
   *Verify:* every output passes vfxscore, and a VLM correctly names each layer from a thumbnail.
3. **Roblox capture-score-patch loop, copying ParticleGen.** Run build, `:Emit`, video_capture, then a contact sheet. The VLM checklist gives a 0–1 score plus notes, then the agent makes a **parameter-only patch**. Stop at 0.9 or after 4 iterations, keep the best iteration, and roll back regressions.
   *Verify:* the logged score rises over iterations on 10 test prompts, and the final pick equals the max-score iteration.
4. **Symptom-to-cause table** (ParticleGen's DRAG). It maps a visual problem to the Roblox property that fixes it, for example:
   - "pops at end" → Transparency NumberSequence end
   - "too uniform" → FlipbookStartRandom or SpreadAngle
   - "glows in the dark when it shouldn't" → LightEmission or LightInfluence
   - "streaks point wrong" → Orientation VelocityParallel
   *Verify:* seed 20 broken effects, and the agent fixes at least 80% with one patch.
5. **Typed effect spec (an "effect tree" IR)** in JSON. It lists layers, emitters, curves and timing phases, and a deterministic Luau builder compiles it, as in GameFactory-3A. This keeps refinements small and diffable.
   *Verify:* round-trip spec → Studio → re-read properties → same spec.
6. **VLM checklist rubric file** built from Riot/Keyser principles: focal point, value hierarchy, anticipation, dissipation, matches the hitbox, reads at 25% size, matches the owner's theme. Score each item as a binary.
   *Verify:* rubric scores agree with Daniel's pass/fail on 10 effects, at least 8 of 10.
7. **AI-video-to-flipbook pipeline** using Krita MCP or FlipbookMaker: generate on black, clamp the black point, take luminance alpha, crossfade the loop, and pack to POT.
   *Verify:* border alpha is exactly 0, seam diff is about the same as the neighbour-frame diff, and the sheet passes vfxscore.
8. **Reverse-engineer reference effects**: Unity CC0 flipbooks and top anime battleground games captured with reel-study at 1 fps. Extract energy curves and layer counts into a "timing bank" of real numbers (frames to peak, decay length, layer count).
   *Verify:* the bank has at least 30 annotated effects, and new effects land inside the bank's distribution.
9. **Headless shader lane** (glslViewer or Playwright) for dissolve, erosion, fresnel, UV-scroll and noise flipbooks. Check them against shader-spec-eval-style properties, then port to Roblox textures, Unity Shader Graph, Niagara or Godot.
   *Verify:* compile rate is 100%, and the property checks pass.
10. **Evaluate VFX Forge Plus (MCP) and Arc** as authoring back-ends. Arc's named timeline events (`Hit`) let the agent tie the visual peak to the damage frame. Note: this is a purchase, so it needs Daniel's decision; scan any skill or MCP with SkillSpector first.
    *Verify:* the effect's peak frame lands within ±1 frame of the `Hit` event in captures.

---

### Source caveats
- Riot's 2017 style-guide PDF URL now redirects, so its principles are cited from the search-result summary and Riot's clarity posts.
- Several repo licences are missing (FlipbookMaker, TostAI). Do not vendor their code until a licence is confirmed.
- Dates for 2026 arXiv papers and plugins are as shown on the fetched pages. 3AGameFactory's exact F1 numbers are **[unverified]**.
