---
tags: [research, 3d-generation, rigging, animation, audio, sfx]
status: findings
date: 2026-12-15
---
# AI tools for 3D, rigging, animation and sound (open and commercial, any engine)

## 3D generation: image or text to mesh
- **TRELLIS.2** (Microsoft, Dec 2025, **MIT**) is a 4B DiT with PBR output and pixel-aligned image-to-3D. It's the most permissive open model to run locally and has native ComfyUI nodes.
- **Hunyuan3D 2.x** (Tencent): [github Tencent/Hunyuan3D-2](https://github.com/Tencent/Hunyuan3D-2). 2.1 adds production PBR ([2506.15442](https://arxiv.org/html/2506.15442v1)). It's often ranked first for **topology** and mesh/texture quality, but it's **not** fully unrestricted; check the licence region and commercial terms.
- Commercial options: Tripo, Meshy, Rodin, Kaedim. Daniel's notes already list Meshy and Tripo results.
- **No generator gives game-ready topology.** Plan on retopology and UVs every time, using our blender-retopology-uv skill. Treat generated meshes as a **blockout or reference**, then rebuild clean.
- Comparisons: [3daistudio state of AI 3D 2026](https://3daistudio.com/state-of-ai-3d-generation-2026), [cinevva 2026 timeline](https://app.cinevva.com/guides/ai-3d-model-generation-timeline-2026), [scenario comparison](https://help.scenario.com/en/articles/comparing-generative-3d-models/).

### Blender agents (see note 02)
- VIGA has a render-compare loop and a skill library. LL3M uses Blender API retrieval. BlenderGym is a benchmark we could run to score our own Blender skills.

## Rigging and animation
- **UniRig** (ACM TOG 2025) is automatic skeletal rigging with an autoregressive bone-point model. The authors claim +215% rigging accuracy.
- **HY-Motion 1.0** (Tencent, Dec 2025, [2512.23464](https://arxiv.org/abs/2512.23464)) is a billion-parameter **text-to-motion** model that outputs skeletons. The community repo `luffy-yu/HMC` adds FBX export. Check the licences of its submodules.
- **UMO** ([2603.15975](https://arxiv.org/pdf/2603.15975)) is a motion foundation model that works in-context.
- How it fits our pipeline: generate a motion, retarget it onto the R6 or R15 rig in Blender, then clean up keys by hand. Our pet-animation rules (FK walk, ground lock) still apply after retargeting.

## Sound effects
- **ElevenLabs Sound Effects API** is text to SFX, 0.5–30 s, with loop, duration and prompt-influence controls. It gives 4 variations per call and is fastest to start with. Prices vary by source (about $0.06–0.12 per generation), so verify before use.
- **Stable Audio Open / Stable Audio 3** has open weights and needs a GPU (about 30 minutes to set up).
- **Meta AudioCraft (AudioGen/MusicGen)**: AudioGen weights are reportedly **CC BY-NC**, so not for commercial use. Verify.
- **MMAudio** generates audio from video (foley synced to a clip). Useful for matching SFX to recorded gameplay.
- Rule of thumb: below a few hundred SFX a week, API credits are fine; above that, local open weights pay off. What matters is the cost of an **accepted** take, including rejects and editing time.
- Pipeline: generate variations → trim and normalise loudness with ffmpeg (`loudnorm`) → pitch/volume randomisation in the engine (Roblox AudioPlayer; see best practices for the new Audio API).

Guides:
- [cinevva SFX for games 2026](https://app.cinevva.com/guides/ai-sound-effect-generators)
- [summerengine what works](https://www.summerengine.com/blog/ai-sound-effect-generator-for-games)
- [sorceress SFX pipeline](https://sorceress.games/blog/mix-a-sound-effects-ai-generator-game-sfx-pipeline)
