---
tags: [research, deep-dive, animation, 2d, 3d, roblox, blender, mocap, retargeting, procedural, ai-motion, self-verification]
status: findings
date: 2026-12-15
---

# Deep dive 01: Animation (2D and 3D, any rig)

How a Claude agent can reach 30-year-veteran level at animation for Roblox R6/R15 and custom rigs, realistic humanoids, creatures, 2D frame-by-frame, pixel art and cutout. The goal is an agent that can make the animation itself and also score its own work without a human.

**Method and limits.** About 40 web searches and 15 full-page reads, on 2026-12-15. The shared web-search budget ran out before I could cover YouTube channel rankings, Roblox combat-animator talks and VLM video judges, so those sections are thinner. They are marked **[unverified]** where I fell back on background knowledge. Star counts were read from the GitHub pages on the day.

Existing local skills this builds on: `C:\Users\Eriol\.claude\skills\blender-animation\SKILL.md` and `C:\Users\Eriol\.claude\skills\blender-r6-animation\SKILL.md`.

---

## 1. How an agent can teach itself and grade its own work

### 1.1 The main lesson from the literature: looking at renders is not enough

- **VibePrevisBench** (arXiv 2611.15789, Nov 2026, KlingAI and partners) ran 11 frontier coding agents on 242 tasks. Each agent had to write Blender Python that builds a 4D scene (3D plus time) and renders a proxy video. ([arXiv](https://arxiv.org/abs/2611.15789))
  - Scoring has two parts: a rule-based scene check that re-runs the code and compares the exported scene to hidden facts in 9 dimensions, and a VLM check of whether those facts can be seen in the video.
  - Key finding: **agents look at their own renders but do not fix the errors they see.** The authors recommend item-by-item checks of renders against the brief.
  - This is the most direct evidence for Daniel's setup. The fix is to read numbers from the scene data first and treat vision as a second check, not the only one.
- **Motion-Agent** (ICLR 2025): an LLM drives MotionLLM through multi-turn chat, but a later paper's comparison table marks it as having no automatic checking. ([arXiv](https://arxiv.org/html/2405.17013v3), [GitHub](https://github.com/szqwu/Motion-Agent), [Learn to Modify, arXiv 2610.28210](https://arxiv.org/pdf/2610.28210))
- Two papers close that loop:
  - **IRG-MotionLLM** (arXiv 2512.10730) couples generation with assessment and refinement in a loop. ([arXiv](https://arxiv.org/abs/2512.10730v1))
  - **Learn to Modify** (2610.28210) is a self-evolving multi-agent refinement framework. ([arXiv](https://arxiv.org/pdf/2610.28210))
  - I only read the abstracts of both **[full text unverified]**.
- **Cutscene Agent** (arXiv 2604.25318) and **EZBlender** (2601.07143) are LLM agent frameworks for 3D cutscenes and Blender editing. I could not read either in full **[unverified]**. ([Cutscene Agent](https://arxiv.org/pdf/2604.25318), [EZBlender](https://arxiv.org/pdf/2601.07143))

### 1.2 Automatic metrics an agent can compute from bone data

There is **no standard definition** for any of these. Thresholds differ from paper to paper, so pick one set, write it down and keep it fixed. ([survey 2507.05419](https://arxiv.org/pdf/2507.05419), [Human Motion Generation survey](https://arxiv.org/pdf/2307.10894))

| Metric | Definition to adopt (with source) | Good target for game animation |
|---|---|---|
| Foot sliding / skate | Horizontal speed of a toe or heel joint while its height is under a threshold: 1 cm in [UniMoGen](https://arxiv.org/pdf/2505.21837), 2.5 cm plus a speed tolerance in [MaMi-HOI](https://arxiv.org/pdf/2605.05756), τ_h = 0.05 m and τ_v = 0.075 m/s in [OmniMoGen](https://arxiv.org/pdf/2512.19159). [ManyBody](https://arxiv.org/pdf/2612.00865) gives a threshold-free version that tracks the sole point rather than the lowest point. | Under about 1 cm of drift per planted phase for in-place cycles. Root-motion clips should match stride to root speed (my own rule of thumb) |
| Ground penetration / float | Minimum foot (or mesh) height while in contact, below 0 or above the threshold ([survey](https://arxiv.org/pdf/2307.10894)) | Penetration ≤ 0.5 cm, float ≤ 1 cm (my own rule of thumb) |
| Jitter / smoothness | Mean jerk (third derivative of joint position). Lower is smoother ([OmniMoGen](https://arxiv.org/pdf/2512.19159)) | Compare against a mocap reference of the same action. Spikes flag pops |
| Physical foot contact (PFC) | Flags horizontal acceleration of the body while both feet slide ([Movens-Zero](https://arxiv.org/pdf/2610.41877)) | — |
| Loop seam | Position, velocity and ideally acceleration of every channel should match between the first and last frame. Idles should start and end on the same pose with the same velocity ([mocaponline idle guide](https://mocaponline.com/blogs/mocap-news/idle-animation-game-dev-guide)) | Velocity mismatch near zero. Check with an fcurve cyclic modifier |
| Arc quality | Trace the path of the nose, hands and feet. Measure curvature changes and direction reversals. Polish tracks arcs on the nose, hands and face ([Animation Mentor, De Lotto](https://www.animationmentor.com/?p=100828), [AnimSchool](https://blog.animschool.edu/tag/arcs/)) | Smooth curvature, with no zig-zags between keys |
| Timing / spectrum | NPSS (Normalized Power Spectrum Similarity), as used in the LAFAN1 benchmark ([LAFAN1 repo](https://github.com/ubisoft/ubisoft-laforge-animation-dataset)) | Compare against a reference clip |
| Blend safety | Outgoing clip must have more frames left than the blend length, or it freezes ([Delannoy, Game Developer](https://www.gamedeveloper.com/programming/common-mistakes-in-game-animation)) | — |

**Distribution and semantic metrics** (for AI-generated motion):
- FID, R-precision and diversity under the HumanML3D evaluator (Guo et al. 2022), which is the standard protocol. ([MotionGPT3 paper](https://arxiv.org/pdf/2506.24086))
- TMR retrieval for text-motion match. ([TMR arXiv](https://arxiv.org/abs/2305.00976), [OpenTMA](https://github.com/LinghaoChan/OpenTMA), [HF Space](https://huggingface.co/spaces/Mathux/TMR))
- These only work on SMPL / HumanML3D-format skeletons. To use them on Roblox or custom rigs, retarget the clip to SMPL first.

### 1.3 Learned critics

- **MotionCritic** (ICLR 2025) is the best ready-made "taste" model. ([paper](https://arxiv.org/abs/2407.02272), [site](https://motioncritic.github.io/), [code](https://github.com/ou524u/MotionCritic))
  - Trained on MotionPercept, about 52.5k human pairwise preference judgments.
  - Agrees with human judgment better than FID-style metrics.
  - The authors used it to fine-tune MDM in a few hundred iterations.
  - Code licence not stated on the site **[check repo]**.
- **VLM judge:** render a contact sheet and an onion-skin view, then ask Claude or Gemini to rate specific, named items. VibePrevisBench shows this works only as a narrow checklist, never as "does it look good?". ([arXiv](https://arxiv.org/abs/2611.15789))

### 1.4 A self-improvement loop for animation

1. **Brief to spec:** turn the brief into a timing chart (frame numbers for key poses, contacts and hit frames) before keying anything.
2. **Block:** key poses only, stepped interpolation. Render a pose sheet and check silhouette and readability with a VLM.
3. **Measure:** run the metric script on the baked bone data (slide, penetration, jerk, loop seam, arc traces, joint limits) and produce JSON pass/fail results.
4. **Reference comparison:** fetch a similar clip from a library (Mixamo, CMU or a generated HY-Motion clip), retarget it to the same rig and compare timing, root curve and NPSS.
5. **Critic:** retarget to SMPL, then score with MotionCritic and TMR text match.
6. **Fix and record:** fix only the failing items. Log the before and after numbers into a "lessons" file, so the skill gets better over time.
7. **Engine test:** in Roblox, play the clip in Studio and screen-capture a contact sheet. Check priority, the blend from idle, and the loop seam.

---

## 2. Tools, repos and models

### 2.1 Text-to-motion

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| HY-Motion 1.0 (Tencent) | [github](https://github.com/Tencent-Hunyuan/HY-Motion-1.0) | 2.8k | Custom "Tencent HY-Motion 1.0 Community" licence ([CGWorld](https://cgworld.jp/flashnews/01-202601-HY-Motion.html)) **[read terms]** | 1B-parameter DiT with flow matching, SMPL-H output ([arXiv](https://arxiv.org/html/2512.23464)). Needs 26 GB VRAM (Lite version: 24 GB). Last news item Oct 30, 2026 |
| MoMask | [github](https://github.com/EricGuo5513/momask-codes) | ~1.0–1.3k | MIT ([sourcepulse](https://www.sourcepulse.org/projects/1834288)) | CVPR 2024, masked tokens. Also does inpainting |
| MotionGPT | [github](https://github.com/OpenMotionLab/MotionGPT) | ~1.5–2k | MIT ([sourcepulse](https://www.sourcepulse.org/projects/1594954)) | MotionGPT3 also MIT |
| MDM | [github](https://github.com/guytevet/motion-diffusion-model) | n/a | MIT (per mirror) | Classic baseline. Fine-tuned by MotionCritic |
| Roblox `generate_animation` | [DevForum, Nov 5 2026](https://devforum.roblox.com/t/studio-beta-generate-r15-animations-from-a-prompt-plus-optional-r6-motion-rebuilder/4977709) | — | Free beta | See below |

Details of Roblox `generate_animation`:
- Available through the Studio MCP and Assistant.
- Generates R15 from a prompt, up to 10 s per action, in about 20–30 s.
- Includes an R6→R15 Motion Rebuilder.
- Humanoid rigs only. Not "Advanced R15". Rate limit: 4 per minute.
- Known issues: some knees and elbows bend the wrong way, and skinned meshes can stretch.

**Licence warning (SMPL):** SMPL, SMPL-H and SMPL-X model files are for academic use only. Commercial use needs a Meshcapade licence. Most video-mocap and text-to-motion pipelines need these files, whatever their code licence says. ([SMPL licence](https://smpl.is.tue.mpg.de/license.html), [Meshcapade](https://meshcapade.com/assets/body-models)) For shipped game assets, retarget to your own rig and confirm the terms first.

### 2.2 Video-to-motion and pose estimation

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| GVHMR | [github](https://github.com/zju3dv/GVHMR) | 2.4k | LICENSE file present, not named on the page **[check]** | SIGGRAPH Asia 2024, world-grounded. Last news 2025-03 |
| WHAM | [github](https://github.com/yohanshin/WHAM) | — | Code permissive, but needs SMPL ([discussion](https://dev.to/arkadiuss/a-3d-body-scan-for-nine-cents-without-smpl-4me1)) | — |
| 4D-Humans (HMR 2.0) | github shi-ft/4D-Humans **[URL unverified]** | — | MIT, quoted in [results](https://huggingface.co/spaces/Form-Fighter/FormFighterAIStack/discussions/6/files) | — |
| PromptHMR | [arXiv](https://arxiv.org/html/2504.06397v2) | — | — | Video version uses metric SLAM for world coordinates |
| SAM 3D Body + SAM-Body4D | [arXiv](https://arxiv.org/html/2512.08406v1) | — | — | Training-free temporal consistency |

### 2.3 Auto-rigging

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| UniRig | [github](https://github.com/VAST-AI-Research/UniRig) | 2.6k | MIT | SIGGRAPH 2025. Reads obj/fbx/glb/vrm, outputs FBX/GLB. Works on creatures too |
| SkinTokens | [github](https://github.com/VAST-AI-Research/SkinTokens) | — | — | Successor to UniRig. Claims +98–133% skinning accuracy ([arXiv](https://arxiv.org/html/2602.04805)) |
| Puppeteer (Seed3D) | [arXiv](https://arxiv.org/html/2508.10898v1) | — | Apache-2.0 (per mirror) | NeurIPS 2025. Rigs and animates, exports FBX |
| MagicArticulate | [README](https://raw.githubusercontent.com/Seed3D/MagicArticulate/main/README.md) | — | — | CVPR 2025 |
| RigAnything (Adobe) | [project](https://research.adobe.com/publication/riganything-template-free-autoregressive-rigging-for-diverse-3d-assets) | — | Code status unclear | — |
| Rigify | Built into Blender | — | GPL | The free standard |

### 2.4 Retargeting

| Tool | Notes |
|---|---|
| Blender "Retarget" extension | Free on extensions.blender.org, presets for Mixamo, UE, VRoid, MMD and ARP. Blender 5.0+ ([page](https://extensions.blender.org/add-ons/retarget/)) |
| Humanoid Remap Studio / Rig Bridge | Free extension with auto-detect and retarget ([page](https://extensions.blender.org/add-ons/humanoid-remap-studio/)) |
| Auto-Rig Pro Remap | Paid, widely recommended ([market](https://superhivemarket.com/products/auto-rig-pro/versions)) |
| Roblox Adaptive Animation | Full release. One animation plays on R6, R15 and custom rigs through a HumanoidRigDescription ([DevForum](https://devforum.roblox.com/t/full-release-adaptive-animation-use-one-animation-across-any-rig/4605672), [docs](https://create.roblox.com/docs/characters/adaptive-animation)) |
| ProtoMotions (NVIDIA) | Apache-2.0. Physics-sim retargeting and MaskedMimic and DeepMimic tracking ([github](https://github.com/NVlabs/ProtoMotions)) |

ProtoMotions can also serve as a physics plausibility filter: if a simulated character can track the clip, the clip is physically plausible.

### 2.5 Physics- and AI-assisted keyframing

- **Cascadeur:** AutoPosing and AutoPhysics. The free tier has no FBX export. Indie is capped at $100k/yr revenue. Pro adds retargeting and quadruped AutoPosing. 2026.1 shipped Apr 9 2026. ([plans](https://cascadeur.com/plans), [CG Channel](https://www.cgchannel.com/?p=175211))

### 2.6 Roblox-specific

- **Animation Graphs:** full release, a node-based state machine with Blend1D/2D, phase sync and an Over layer node. ([DevForum](https://devforum.roblox.com/t/full-release-animation-graphs-create-complex-character-motion-visually/4739840))
- **AnimatedImage:** beta, 2D spritesheet clips in UI. ([DevForum](https://devforum.roblox.com/t/studio-beta-animatedimage-bring-your-2d-animations-to-roblox/5012654))
- **AnimationTrack defaults:** `Play(fadeTime = 0.1, weight = 1, speed = 1)`.
- **Priority order:** Action4 > Action3 > Action2 > Action > Movement > Idle > Core.
  - Higher priority wins per joint. Equal priorities blend by weight.
  - Use `GetMarkerReachedSignal` for hit frames.
  - ([AnimationTrack docs](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack.md), [AnimationPriority](https://create.roblox.com/docs/reference/engine/enums/AnimationPriority))
- Roblox engineers advise moving stack-reliant animations up to Action2. ([DevForum runtime thread](https://devforum.roblox.com/t/animation-engine-runtime-changes-and-fixes/1320674?page=19))
- **Moon Animator 2:** the community standard for cutscenes and object animation. ([DevForum guide](https://devforum.roblox.com/t/getting-started-with-moon-animator-2-unofficial/476330))

### 2.7 2D tools

| Tool | Notes |
|---|---|
| ToonCrafter | [github](https://github.com/ToonCrafter/ToonCrafter), 6.1k stars, Apache-2.0. Up to 16 frames at 512×320, with sketch guidance. Last dated update 2024-05 |
| Newer in-betweening research | LayerInbetween (SIGGRAPH/TOG 2026, vector-based with layering, code on GitHub) ([PDF](https://cislab.hkust-gz.edu.cn/media/documents/_SIGGRAPH_2026__LayerInbetween.pdf)), ToonComposer ([arXiv](https://arxiv.org/abs/2508.10881)), TPS line in-betweening (AAAI 2025) ([arXiv](https://arxiv.org/html/2408.09131v1)) |
| Spine | Paid. Runtimes cannot be relicensed as GPL/BSD/MIT ([comparison](https://www.lafabriquedunet.fr/logiciels/alternatives/alternative-spine-2d)). Runtimes: [github](https://github.com/EsotericSoftware/spine-runtimes) |
| Rive | MIT runtimes ([rive vs spine](https://rive.app/rive-vs-spine)) |
| DragonBones | Free, but the editor has reportedly been stale since about 2021 ([Proscenio comparison](https://firebound.github.io/proscenio/project/comparison)) **[single source]** |
| Grease Pencil v3 | API rewritten in 4.3: `GREASEPENCIL` type, `bpy.ops.grease_pencil.*`, `frame.drawing` ([migration doc](https://developer.blender.org/docs/release_notes/4.3/grease_pencil_migration/)) |
| Aseprite CLI | `--batch --sheet --data --split-tags`, `--script` plus `app.params`. Its Lua ExportSpriteSheet can behave differently from the CLI ([forum](https://community.aseprite.org/t/batch-scripting-and-exportspritesheet/17395)) |
| Krita MCP | Installed locally. Has `animation_contact_sheet`, `keyframe` and `for_each_frame`, which are useful for 2D self-review |

### 2.8 Agent skills and MCPs for animation (community, not yet scanned)

All of these are listed on directory sites only. I did not open their repos, so scan each with SkillSpector before installing.
- **willy92wins "Blender Animation"**: about 16.6 KB SKILL.md, live MCP authoring. ([skillsdirectory](https://www.skillsdirectory.com/skills/willy92wins-blender-animation))
- **el4cteo blender-animation**: Mixamo/BVH retargeting, root-motion extraction, pop and hitch checks. ([skills-hub](https://skills-hub.ai/skills/el4cteo-blender-skills-blender-animation))
- **Blender Animation Inspector**: detects foot sliding by comparing planted-foot positions. ([skillshubmcp](https://skillshubmcp.com/en/skill/inspector-de-animacion-blender/))
- **arjun988 animation**: has a very small walk-cycle reference. ([skillsdirectory](https://www.skillsdirectory.com/skills/arjun988-animation))
- **pixel-art-animator**: gives frame timings. ([skills.sh](https://skills.sh/willibrandon/pixel-plugin/pixel-art-animator))

---

## 3. Veteran knowledge: workflows, rules and numbers

### 3.1 Workflow (applies to any rig)

1. **Reference first.** Film or find reference and make a timing chart before keying.
2. **Blocking.** Key poses (contacts, extremes, breakdowns) on stepped interpolation. Game animation is mostly pose-to-pose, because clips change during development. ([Cooper excerpt](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games))
3. **Fix timing before splining.** Change timing early, so you don't have to redo arcs later. (Alan Ostergar, Disney, via [videohighlight](https://videohighlight.com/v/ujo7aHa7DGQ))
4. **Spline, then polish.** Work from the hips outward, tracking arcs and fixing spacing. Edit one curve at a time. Nudge keys by single pixels. ([AnimSchool polish](https://blog.animschool.edu/?p=1121), [AnimSchool curves](https://blog.animschool.edu/tag/animation-curves/))
5. **Review at four speeds:** real time, half speed, frame by frame, and silhouette only. Assign each problem to one bucket: timing, spacing, arcs or contacts. ([cursa polish workflow](https://cursa.app/en/page/polish-workflow-evaluation-playblasts-and-targeted-fixes))
6. **Offsets.** Body parts should not move in unison. Avoid over-smoothing, which kills life. ([Animation Mentor](https://www.animationmentor.com/?p=100828))

### 3.2 The 12 principles in games (Jonathan Cooper, *Game Anim*)

Source for this section: [Game Developer excerpt](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games).

- **Anticipation vs responsiveness:**
  - Player actions get minimal anticipation, and enemy telegraphs get longer anticipation.
  - Bigger attacks get longer wind-ups, which creates risk against reward.
- **Return of control:** set a "regain control" frame before the clip ends, so follow-through can play without blocking input.
- **Timing** sells weight. The same punch over 2 frames reads far faster than over 5. Hold the pose after a swing so it reads.
- **Squash and stretch:** keep volume. Many engines can't scale bones, so fake it with posing.
- **Arcs:** deliberately breaking an arc can add realism. Remove mocap arc breaks that look wrong when repeated.
- **Secondary action:** use additive or partial layers.

### 3.3 Numbers

| Item | Value | Source |
|---|---|---|
| Walk step (film) | About 12 frames per step at 24 fps ("on 12s", 2 steps per second). Contacts on frames 1, 13 and 25 | [Williams, via blog](https://fullfrontal.moe/animation-fundamentals-timing-and-spacing/), [Monmouth](https://animation.monmouth.edu/instruct/?p=351) |
| Walk at 30 fps (game skill example) | 40-frame cycle with contact, down, passing and up keys | [Scenario skill](https://skills-hub.ai/skills/scenario-labs-skills-scenario-blender-animation) |
| Attack frame data example | 25-frame attack: anticipation frames 1–4, active hit 6–8, cancel window from frame 13 | [design doc](https://docs.google.com/document/d/1i2zTU-0btjdDaTJMucGcmAPAEwuJm_siPdPVMY1zgGY/export?format=pdf) (one studio's example) |
| Attack structure | Anticipation, then attack, then recovery | [Dark Souls 3 anatomy](https://www.gamedeveloper.com/game-platforms/anatomy-of-an-enemy-attack-in-dark-souls-3) |
| Cancel windows | On/off frame values per move. "Instant" cancels buffer input | [God of War article](https://www.gamedeveloper.com/game-platforms/combat-canceled-i-god-of-war-i-action-game-design) |
| Idle loop | 2–4 s (60–120 frames at 30 fps). First and last poses and velocities must match | [mocaponline](https://mocaponline.com/blogs/mocap-news/idle-animation-game-dev-guide) |
| Blend times | About 5 frames is a common quick blend. Long crossfades hide anticipation. Faster characters need faster blends | [UE forum](https://forums.unrealengine.com/t/blending-animations/307270.md), [Delannoy](https://www.gamedeveloper.com/programming/common-mistakes-in-game-animation) |
| Roblox default fade | 0.1 s | [docs](https://create.roblox.com/docs/reference/engine/classes/AnimationTrack.md) |
| Pixel walk | 8 frames (contact, down, passing, up, then mirrored). 6 frames for simpler styles, 4 for retro. About 100–120 ms per frame | [sprite-ai](https://www.sprite-ai.art/blog/sprite-animation-frames), [skills-hub](https://skills-hub.ai/showcase-projects/skills/studio-pixel-walk-cycle/SKILL.md) |
| Pixel run / idle | Run 6–8 frames at about 60–80 ms. Idle 2–4 frames at 150–500 ms | [pixel-art-animator](https://skills.sh/willibrandon/pixel-plugin/pixel-art-animator), [dev.to](https://dev.to/nitin_808a59e08de0d0385ab/how-many-frames-does-a-sprite-animation-need-24k9) |
| Classic sprite runs | Mega Man: 4 frames, 8 game frames each (133 ms). Super Metroid Samus: 10 frames, 2 game frames each (33 ms) | [gamedev.net](https://gamedev.net/forums/topic/642655-understanding-2d-walkingrun-animation-in-games/5059495/) |
| Film frame rates | "On 2s" = 12 drawings per second (full animation). Lower rates are limited animation | [Lynda](https://origin-www.lynda.com/Animation-tutorials/Timing-frame-rates/434462/475154-4.html) |

### 3.4 Common mistakes (Delannoy, Game Developer)

Source: [Delannoy, Game Developer](https://www.gamedeveloper.com/programming/common-mistakes-in-game-animation).

1. Triggering animations on unstable analog input. Use a windowed average.
2. Outgoing clip shorter than the blend, which freezes the pose.
3. Long crossfades that hide anticipation.
4. Adding extra displacement at a constant rate, which causes foot sliding. Scale the speed curve instead.
5. Fixing hundreds of assets by hand. **Write verification and fix-up scripts.** This is the veteran case for building the metric suite.

### 3.5 Procedural animation

- David Rosen, "An Indie Approach to Procedural Animation" (GDC 2014): a few key poses plus procedural blending, physics and ragdoll, as used in Overgrowth and Receiver. ([GDC Vault](https://gdcvault.com/play/1020049/Animation-Bootcamp-An-Indie-Approach))
  - There is a Unity implementation on GitHub. ([GitHub](https://www.github.com/elyshaffir/Procedural-Animation))
- This is the right model for an agent: author 2–4 strong poses per action, then let code drive interpolation, IK foot planting and overlap.

---

## 4. Learning resources

- **Books:**
  - Richard Williams, *The Animator's Survival Kit*. Walks are covered around pages 102–115. ([Wikipedia](https://en.wikipedia.org/wiki/The_Animator%27s_Survival_Kit))
  - Jonathan Cooper, *Game Anim: Video Game Animation Explained* (CRC Press). ([excerpt](https://www.gamedeveloper.com/production/the-12-principles-of-animation-in-video-games))
- **Schools and blogs:**
  - AnimSchool blog, tags arcs, curves and blocking. ([blog](https://blog.animschool.edu/tag/animation-blocking-tips/))
  - Animation Mentor blog. ([AM](https://www.animationmentor.com/?p=100828))
  - Sir Wade Neistadt's blocking-to-spline course for Blender. ([Skillshare](https://www.skillshare.com/en/classes/3d-animation-in-blender-use-blocking-for-simple-splining-and-refining/799675854))
- **Talks:** GDC Animation Bootcamp, for example Rosen 2014 above.
- **Pixel art:** Raymond Schlitter (Slynyrd), Pixelblog 50 "Human Walk Cycle". ([slynyrd](https://www.slynyrd.com/blog/2024/5/24/pixelblog-50-human-walk-cycle))
- **YouTube:** Alan Becker (12 principles series), Sir Wade Neistadt, and Jean-Denis Haas **[unverified, search budget ran out]**.

### Free mocap and licences

| Library | Licence | Commercial game use? |
|---|---|---|
| CMU Graphics Lab (2,605 sequences) | Free for research and commercial use. No direct resale of the data ([paperswithcode](https://paperswithcode.com/dataset/cmu-motion-capture)) | Yes. Note the 4TU FBX conversion is CC BY-NC ([4TU](https://data.4tu.nl/datasets/0448aab2-3332-449f-a8e2-d208cb58c7df)) |
| Mixamo | Free, royalty-free inside your game. Don't redistribute raw files ([Adobe community FAQ](https://community.adobe.com/t5/mixamo-discussions/mixamo-faq-licensing-royalties-ownership-eula-and-tos/td-p/13234775)) | Yes |
| ActorCore free packs | Commercial use. Mass-distribution licence may be needed for games ([CG Channel 2022](https://www.cgchannel.com/?p=121885)) **[re-check]** | Conditional |
| Bandai Namco Research Motion Dataset (BVH, 3.4k stars) | CC BY-NC 4.0 ([github](https://github.com/BandaiNamcoResearchInc/Bandai-Namco-Research-Motiondataset)) | No. Study and training only |
| Ubisoft LAFAN1 (4.6 h, BVH, 1.7k stars) | CC BY-NC-ND 4.0, with eval code: L2Q, L2P, NPSS ([github](https://github.com/ubisoft/ubisoft-laforge-animation-dataset)) | No |
| 100STYLE | 4M+ frames of stylized motion ([zenodo](https://zenodo.org/record/8127870)). Licence unconfirmed | Unknown |
| AMASS | Research-only **[unverified]** | No |
| Rokoko Motion Library | 5,000+ clips. Terms unconfirmed ([mocaponline](https://mocaponline.com/blogs/mocap-news/mixamo-alternatives)) | Check |

---

## 5. Top 10 actions, ranked by impact

1. **Build `anim-metrics.py`, a headless Blender scorer.**
   - For any armature action it reports foot slide (cm per contact, using a 2.5 cm height threshold plus a speed threshold, fixed and documented), ground penetration and float, mean and peak jerk, loop-seam position and velocity delta, joint-limit violations, and arc traces for nose, hands and feet (PNG plus curvature stats).
   - Output is JSON pass/fail.
   - *Verify:* run it on 5 known-good Mixamo or CMU clips (should pass) and on deliberately broken copies (offset loop, slid foot, a single popped key). Every injected fault must be caught.
2. **Make Roblox Studio checks mirror the Blender checks.**
   - A Luau harness plays a track on a rig in edit mode, samples the foot `CFrame` each step via `TimePosition` with `AdjustSpeed(0)`, and applies the same thresholds.
   - It also checks Priority, `Looped` and marker names.
   - *Verify:* scores must match within ±10% for the same clip exported to both tools.
3. **Use a checklist VLM review, not "does it look good?".**
   - Render a 1 fps contact sheet, an onion-skin image and a silhouette-only strip, which fits Daniel's 1 fps rule.
   - Ask yes/no questions per principle, for example: is there anticipation before frame N? Does the hand follow an arc? Is the silhouette readable at key 3?
   - VibePrevisBench shows open-ended self-review fails. ([arXiv](https://arxiv.org/abs/2611.15789))
   - *Verify:* inject 10 known flaws and measure how many the checklist catches. Target ≥ 8 out of 10.
4. **Write a timing-chart-first skill section.** Every action gets a frame chart before keying: key poses, contacts, hit frame, cancel frame and regain-control frame. Use the numbers table in §3.3 as defaults per action type (walk, run, idle, light attack, heavy attack, hit react, jump).
   - *Verify:* agent-made clips must hit their planned frames within ±1, checked by the metric script reading marker and key positions.
5. **Build a reference-retrieval and comparison loop.**
   - Keep a local, licence-clean reference library: CMU (commercial OK) and Mixamo (in-game OK), plus Bandai and LAFAN1 for study only, kept out of shipped assets.
   - Retarget the reference to the target rig and compare root curve, timing and NPSS.
   - *Verify:* NPSS of the agent's walk against the CMU walk improves across iterations.
6. **Add MotionCritic and TMR as a "taste" score for humanoids.** Needs an SMPL retarget step and an SMPL licence check for anything beyond internal evaluation.
   - *Verify:* MotionCritic ranks a polished clip above a blocked one, and both above a broken one, in at least 90% of pairs.
7. **Map out the AI motion generators for drafts.**
   - Roblox `generate_animation` for R15 drafts and the R6→R15 rebuilder.
   - HY-Motion (26 GB VRAM, so check the GPU first) and MoMask for humanoid drafts.
   - UniRig or SkinTokens for auto-rigging creatures.
   - GVHMR for video-to-motion.
   - All outputs go through the action 1 metrics before polish.
   - *Verify:* the drafts-then-metrics-then-polish loop beats keying from scratch on time and score for 3 test actions.
8. **Build a procedural layer kit** for Blender and Roblox: IK foot planting, spring-based overlap for tails, hair and capes, look-at, and Rosen-style pose blending.
   - This covers creatures and custom rigs, which text-to-motion models don't support.
   - *Verify:* foot slide on uneven terrain under 1 cm, and overlap lags its driver by 2–4 frames.
9. **Build a 2D pipeline skill.**
   - Krita MCP for frame-by-frame work, with `animation_contact_sheet` for review.
   - Aseprite CLI for sheet export.
   - Grease Pencil v3 API notes.
   - ToonCrafter for in-betweening tests (Apache-2.0, 16 frames at 512×320).
   - Roblox AnimatedImage for in-game playback.
   - Pixel timing defaults from §3.3.
   - *Verify:* sprite-sheet frame count, timing and loop seam checked by a script (pixel diff between the first and last frame of loops).
10. **Keep a lessons ledger and a benchmark set.**
    - A fixed set of about 12 briefs (R6 sword combo, R15 walk/run/idle, quadruped trot, custom rig emote, pixel 8-frame walk, cutout jump).
    - Re-run the set after every skill update and log metric deltas into the Obsidian vault. Push each lesson as it lands, per Daniel's push-progressively rule.
    - Scan the community animation skills from §2.8 with SkillSpector and merge anything good.
    - *Verify:* scores on the benchmark set rise across versions, and no regression is allowed.

---

## Gaps and follow-ups

- Search budget ran out before: VLM video-physics judges (VideoPhy and similar), Roblox top-animator workflows (battlegrounds combat), YouTube channel ranking, the official HumanML3D evaluator URL, and the MotionCritic and GVHMR licence files.
- HY-Motion's community licence terms should be read before any commercial use.
