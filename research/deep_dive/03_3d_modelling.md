---
tags: [research, deep-dive, 3d-modelling, blender, sculpting, texturing, uv, topology, retopology, agent-self-verification, roblox]
status: findings
date: 2026-12-15
---

# Deep dive 03: 3D modelling, sculpting, texturing, UVs and topology for an agent

Scope: stylized and realistic characters, props, vehicles, clothing, environments, and Roblox meshes, built by a Claude agent through headless bpy and a Blender MCP.
Problem being solved: the agent cannot follow a Blender tutorial accurately, its output looks like "a low-quality version" of the reference, and it grades itself by eye.

Method note: about 25 web searches and 35 page reads. The shared web-search budget ran out partway through. Veteran rules of thumb that I could not re-confirm from a live page are marked **[unverified]**. Polycount forum and the Polycount wiki refused automated fetches (403 / connection refused), so those rules come from secondary sources or are flagged.

---

## 1. How an agent can teach itself 3D and check its own work

### 1.1 What the research actually shows

| System | Year | What it does | Numbers that matter |
|---|---|---|---|
| **BlenderGym** (Gu et al., CVPR 2025) | 2025 | Benchmark: 245 start/goal scene pairs over 5 tasks (placement, lighting, procedural material, blend shape, procedural geometry). The agent edits bpy code to match a goal render. | Humans beat every VLM by a wide margin. Geometry: best VLM photometric loss 6.75 vs human 1.27; Chamfer 1.12 vs 0.33. Blend shape: CD 0.90 vs 0.40. VLM-as-judge agreement with humans is 0.66 (Claude 3.5 Sonnet, best) vs 0.79 human-to-human. Below ~30 queries, spend most compute on **generating** candidates; above ~100 queries, spend most on **verifying** (verification ratio 0.73 wins). Open-source models produced non-executable code on >75% of geometry tasks. Verifiers show **position bias**. ([arXiv 2504.01786](https://arxiv.org/html/2504.01786v1), [site](https://blendergym.github.io)) |
| **BlenderAlchemy** (Huang, Yang, Guibas, ECCV 2024) | 2024 | Edit generator + state evaluator loop over a Blender program; generates "imagined" reference images from text to ground vague goals. | Ablations: removing the **revert-to-earlier-hypothesis** ability or the visual imagination step lowers CLIP scores. Revert matters. ([arXiv 2404.17672](https://arxiv.org/abs/2404.17672)) |
| **VIGA** (Yin, Feng, Kanazawa, Darrell et al.) | Jan 2026 | Write, run, render, compare, revise from an empty scene. Generator tools: make_plan, execute_code, get_scene_info, get_better_assets. **Verifier tools: set_camera, investigate (zoom/move/focus), set_visibility, set_keyframe.** Sliding-window memory of the last L (program, feedback) pairs. Training-free. | +35% avg on BlenderGym, +125% on their BlenderBench; GPT-4o best-of-4 scored 159 vs 77 for BlenderAlchemy. Best-of-N picked by CLIP score. Limits: inspection tools miss fine geometry; GPT-4o was bad at moving the camera to see the whole scene. ([arXiv 2601.11109](https://arxiv.org/html/2601.11109v2)) |
| **SEIG, "Thinking in Blender"** (He, Luo, Ma, Averbuch-Elor) | Jun 2026 | Single image to Blender code in **stages**: geometry, then materials, then composition, then lighting, each stage rendered and verified before the next. | Staged beats monolithic and VLM-only ablations; reported PSNR 12.65 on Edit3D (from an aggregator, **[unverified]**). No code yet. ([arXiv 2606.02580](https://arxiv.org/abs/2606.02580)) |
| **LL3M** (U. Chicago) | Aug 2025 | Multi-agent: planner, retrieval (BlenderRAG over 1,729 Blender 4.4 doc pages), coder (Claude 3.7 Sonnet), **critic** that renders **5 views** framed from the bounding box, and a separate **verification agent** that checks each critique was really fixed. | RAG raised complex Blender ops per asset from ~1.2 to ~5.9 and cut execution errors 26%. Critic still missed disconnected handles; spatial edits needed 3-4 follow-ups; only ~59% of user edits succeeded first try. Coder must **edit the existing script, not rewrite**: without shared code context it regenerates a different asset. ([arXiv 2508.08228](https://arxiv.org/html/2508.08228v1), [GitHub threedle/ll3m](https://github.com/threedle/ll3m)) |
| **SceneCraft** (Hu et al., ICML 2024) | 2024 | Scene graph blueprint, then code; VLM reviews renders; **library learning** compiles repeated functions into a reusable skill library with no fine-tuning. | +45.1% / +40.9% CLIP score over BlenderGPT. ([arXiv 2403.01248](https://arxiv.org/html/2403.01248v1)) |
| **3D-GPT** | 2023 | LLM agents orchestrate Infinigen's procedural functions. | Limited by the fixed API: creative range is bounded by what Infinigen exposes. ([arXiv 2310.12945](https://arxiv.org/pdf/2310.12945)) |
| **3DCodeBench** | Jun 2026 | 212 Infinigen categories, text and 4-view image tracks, Blender 5.0, scripts averaging 531 lines. | **SigLIP-2 view similarity correlates r = 0.964 with human Elo; DINOv3 Spearman 0.972.** Error-feedback turns raise executability 0.70 to 0.97 (failures mostly Blender 5.0 API mismatches). Agent harnesses fix executability but **not shape quality**. Main remaining failure: **disconnected/floating geometry**. Top Elo: GPT-5.5 1163, Gemini 3.1 Pro 1147; Claude Opus 4.7 evaluated. ([HF paper 2606.01057](https://huggingface.co/papers/2606.01057)) |
| **Decompile to Learn** | Dec 2026 | Agent rebuilds a 3D program from an image/video/model, logs edits, feedback and verification criteria; a distiller turns trajectories into a **skill**; fresh agents test skill revisions with blind rankings. | Overall score 61.6 to 70.0 for GPT-6 Astra; distilling from decompile trajectories + trial feedback beats trial feedback alone by 4.7. No weights updated. ([arXiv 2612.11310](https://arxiv.org/abs/2612.11310)) |
| **BlenderFORGE** (SenseTime) | Nov 2026 | Sandbox with deterministic execution and state export gives **verifiable rewards**; SFT then multi-turn RL for Qwen3-VL-8B / Qwen3.5-9B. | "Substantially" better than base, competitive with proprietary zero-shot on some metrics (no numbers in abstract). ([arXiv 2611.10768](https://arxiv.org/abs/2611.10768)) |
| **MeshCoder** (NeurIPS 2025) | 2025 | Point cloud to structured, editable Blender Python. Llama-3.2-1B + LoRA trained on 1M objects / 10M parts. CC-BY-NC-SA. | ([arXiv 2508.14879](https://arxiv.org/html/2508.14879v1), [GitHub InternRobotics/MeshCoder](https://github.com/InternRobotics/MeshCoder)) |
| **CAD-Recode** (ICCV 2025) | 2024-25 | Point cloud to CadQuery code. Qwen2-1.5B. **Samples 10 candidates, executes all, keeps the lowest Chamfer distance.** | Mean CD on DeepCAD 3.43 to 0.30 (10x) vs prior best; Fusion360 IoU 87.8%. ([arXiv 2412.14042](https://arxiv.org/pdf/2412.14042), [GitHub filaPro/cad-recode](https://github.com/filaPro/cad-recode), 290 stars) |
| **BlenderLLM** | Dec 2024 | Qwen2.5-Coder-7B fine-tuned on 12k instruction/script pairs. | CADBench-Sim 0.748 vs GPT-4o 0.565; syntax errors 3.4% vs 21.4%. Basic modelling only. ([GitHub](https://github.com/FreedomIntelligence/BlenderLLM), Apache-2.0, 330 stars) |
| **LLaMA-Mesh** (NVIDIA) | Nov 2024 | Mesh vertices/faces as plain text for an LLM. Small meshes only. | ([GitHub nv-tlabs/LLaMA-Mesh](https://github.com/nv-tlabs/LLaMA-Mesh), 1.2k stars) |

### 1.2 Following video tutorials

- **BlenderLore** (FreedomIntelligence, 2026): aligns frames, narration, on-screen text and **interface changes** into ordered steps that record inputs, operations and **parameters**; grounds them in the creator's project file where available; generates bpy; renders; repairs discrepancies; stores each reviewed method with source, keywords, applicability, code excerpt and **checks**. ~22K project instances from 3K+ tutorials. Apache-2.0, 106 stars, paper "coming soon", no accuracy numbers published. Humans check every final asset. ([GitHub](https://github.com/FreedomIntelligence/BlenderLore), [site](https://blenderlore.github.io/))
- **Resource2Skill** (Microsoft, 2026): keyframes taken **where the screen changes**, plus transcript, go to Gemini 2.5 Flash, which writes a markdown skill (steps + code + reference images) into a wiki; BM25 retrieval at run time. **Blender success 29.5% to 44.1%**; removing the video frames drops the all-domain score 68.9% to 59.4%, so the screenshots carry state that the transcript misses. MIT. ([review](https://themenonlab.blog/blog/resource2skill-microsoft-tutorials-to-agent-skills/), [arXiv 2606.29538](https://arxiv.org/abs/2606.29538), [GitHub microsoft/resource2skill](https://github.com/microsoft/resource2skill))
- **Kubrick** (2024): tutorial subtitles as RAG cut visual review iterations from 20.25 to 11.90. ([arXiv 2408.10453](https://arxiv.org/pdf/2408.10453))
- **VideoCAD**: dataset of long-horizon CAD UI actions from video. ([arXiv 2505.24838](https://arxiv.org/pdf/2505.24838))

**Why the agent fails tutorials (synthesis):** tutorials are taught as UI actions with numbers visible only on screen (bevel width, segment count, modifier order, proportional-edit radius). A transcript alone loses them (Resource2Skill's 9-point drop). Daniel's 1 fps rule already addresses sampling; the missing piece is **turning each step into a numeric, checkable state** (vertex count, bounding box, modifier stack, a render from the tutor's camera) and comparing after every step, not at the end.

### 1.3 Verification signals, ranked by what the evidence supports

1. **Executability + error feedback with API docs retrieval** (3DCodeBench 0.70 to 0.97; LL3M RAG 5x more complex ops).
2. **Embedding similarity of renders from matched cameras**: SigLIP-2 / DINOv3 track human preference at r ~0.96-0.97 (3DCodeBench). DreamSim (CLIP+OpenCLIP+DINO ensemble tuned on 20k human triplets, 96.2% NIGHTS test accuracy, MIT, [GitHub](https://github.com/ssundaram21/dreamsim)) is a ready alternative. Plain CLIP is weaker and is what VIGA used for best-of-N.
3. **Geometric metrics when a 3D target exists**: Chamfer distance / IoU, used to pick the best of N candidates (CAD-Recode 10 samples; BlenderGym CD).
4. **Pixel metrics on silhouettes and normal renders**: photometric loss in BlenderGym; silhouette mask IoU and normal-pass comparisons follow the same logic and are robust to the lighting/material mismatch that ruins RGB comparisons **[my design inference, not from a paper]**.
5. **VLM critic on multi-view sheets**: helpful but only 0.66 aligned with humans, position-biased, misses fine geometry and detached parts (BlenderGym, LL3M, VIGA). Use it to **name** differences, not to **score** them. GPTEval3D's recipe for a VLM judge: RGB + **surface-normal** renders, many views, pairwise comparisons aggregated to Elo ([GitHub 3DTopia/GPTEval3D](https://github.com/3DTopia/GPTEval3D)).
6. **Deterministic mesh QA**: connected components / floating parts (3DCodeBench's main failure), non-manifold, n-gons, flipped normals, scale, UV stretch and texel density. Daniel already has `blender-asset-qa`; the EL4CTEO toolkit adds `qa_check --require-pass` with distinct exit codes and `check_export` re-import diffs ([GitHub](https://github.com/EL4CTEO/blender-skills)).

---

## 2. Tools, repos and models

Star counts are as read on 2026-12-15. "n/s" means the page did not show it.

### 2.1 Image/text to 3D

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| TRELLIS.2 (Microsoft, 4B) | [github.com/microsoft/TRELLIS.2](https://github.com/microsoft/TRELLIS.2) | 13.7k | MIT (nvdiffrast/nvdiffrec separate) | Image to GLB with base colour, roughness, metallic, opacity; up to 1536^3; **needs >=24 GB VRAM**. [project](https://microsoft.github.io/TRELLIS.2) |
| Hunyuan3D 2.1 (Tencent) | [github.com/Tencent-Hunyuan/Hunyuan3D-2.1](https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1) | 4.8k | tencent-hunyuan-community (custom; HF card flags EU restriction, **[verify LICENSE]**) | 3.3B shape + 2B PBR paint; 10 GB shape, 21 GB texture, 29 GB both. [arXiv 2506.15442](https://arxiv.org/abs/2506.15442) |
| TripoSG (VAST) | [github.com/VAST-AI-Research/TripoSG](https://github.com/VAST-AI-Research/TripoSG) | 2.0k | MIT | Shape only (no texture shown), >=8 GB VRAM, Apr 2025 last dated entry. TripoSF also MIT ([HF](https://huggingface.co/VAST-AI/TripoSF/raw/main/README.md)). |
| Stable Fast 3D (Stability) | [HF stabilityai/stable-fast-3d](https://huggingface.co/stabilityai/stable-fast-3d) | n/s | Stability Community (free under US$1M revenue) | Fast UV-unwrapped textured mesh. |
| Hyper3D Rodin / Hunyuan cloud API | via [blender-mcp](https://github.com/ahujasid/blender-mcp) | - | paid APIs | Callable from Blender MCP `generate_3d`. Meshy/Tripo commercial APIs not re-checked **[unverified]**. |
| Roblox `generate_mesh` / `generate_procedural_model` | Roblox Studio MCP (already installed) | - | Roblox | Native path for Roblox-ready meshes. |

How to use them: as **reference and blockout sources**, not final assets. Generated meshes are triangle soup with baked lighting risk; they are excellent 3D targets for Chamfer/silhouette scoring of the agent's hand-built clean mesh.

### 2.2 Retopology

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| QRemeshify (QuadWild + Bi-MDF) | [github.com/ksami/QRemeshify](https://github.com/ksami/QRemeshify) | 1.3k | GPL-3.0 | Free Blender 4.2+ add-on, closest free thing to Quad Remesher; Windows tested. |
| Instant Meshes | [github.com/wjakob/instant-meshes](https://github.com/wjakob/instant-meshes) | 6.3k | n/s (BSD-style **[unverified]**) | Field-aligned quad remesher; batch CLI not documented on README. |
| AutoRemesher + Blender bridge | [CGChannel Jul 2026](https://www.cgchannel.com/2026/07/get-free-retopology-tool-autoremesher-and-its-blender-bridge/) | - | GPL-3.0 | Free standalone, needs some cleanup. |
| QuadriFlow (built into Blender) | Blender | - | GPL | Deterministic, target face count, scriptable. |
| MeshAnything V2 | [github.com/buaacyw/MeshAnythingV2](https://github.com/buaacyw/MeshAnythingV2) | 1.1k | n/s | Artist-like triangle meshes up to **1,600 faces**: good for Roblox-scale low-poly. [arXiv](https://arxiv.org/abs/2408.02555) |
| FastMesh, QuadGPT, QuadLink, TriFlow | [FastMesh](https://arxiv.org/pdf/2508.19188), [QuadGPT](https://arxiv.org/pdf/2509.21420), [QuadLink](https://arxiv.org/html/2605.16813v3) | - | papers | Autoregressive artist-mesh/quad generators; code status not verified. |
| LCQRemesh (Dec 2026) | [arXiv 2612.14255](https://arxiv.org/abs/2612.14255) | - | - | VLM-predicted edge loops enforced in quad remeshing; reproduces 36% of ground-truth artist loops (+10 pts over best baseline), deforms closer to handmade topology. Watch this for character topology. |

### 2.3 Texturing and UV

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| MV-Adapter (ICCV 2025) | [github.com/huanngzh/MV-Adapter](https://github.com/huanngzh/MV-Adapter) | 1.3k | Apache-2.0 | Text/image-conditioned mesh texturing to GLB; SD2.1 variant under 10 GB. |
| Paint3D | [github.com/OpenTexture/Paint3D](https://github.com/OpenTexture/Paint3D) | 817 | Apache-2.0 | 2K **lighting-less** UV textures for an untextured mesh. |
| Hunyuan3D-Paint 2.1 | above | | | PBR albedo/metal/rough on any mesh. |
| TEXGen | not re-checked **[unverified]** | | | Feed-forward UV-space texture generation (SIGGRAPH Asia 2024). |

### 2.4 Blender control, skills, procedural libraries

| Tool | URL | Stars | Licence | Notes |
|---|---|---|---|---|
| Official Blender Lab MCP (Blender 5.1+) | [blender.org/lab/mcp-server](https://www.blender.org/?p=96198), [Claude connector](https://claude.com/connectors/blender) | - | Blender | Already connected here (render_viewport_to_path, render_thumbnail_to_path, bundled API/manual RST). Runs LLM code unguarded. |
| blender-mcp (ahujasid) | [github.com/ahujasid/blender-mcp](https://github.com/ahujasid/blender-mcp) | 39.3k | GPL-3.0 from v2.4 (MIT up to 2.3.4) | Poly Haven (~2,400 CC0 assets), Sketchfab, Hyper3D/Hunyuan generation, `look` multi-angle sheets. |
| EL4CTEO/blender-skills | [github.com/EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills) | 6.4k | MIT | 28 skills, 45 headless tools, `qa_check`, `check_export`. **Daniel's installed blender-* skills match this set.** |
| RobLe3/cc-blender-skill | [github.com/RobLe3/cc-blender-skill](https://github.com/RobLe3/cc-blender-skill) | n/s | n/s | 30 skills incl. "wireframe-to-3d" and atlas UV fitting; needs a Blender MCP. Scan with SkillSpector before installing. |
| LL3M add-on + server | [github.com/threedle/ll3m](https://github.com/threedle/ll3m) | n/s | n/s | Reference implementation of planner/critic/verifier. |
| Infinigen | [github.com/princeton-vl/infinigen](https://github.com/princeton-vl/infinigen) | 7.6k | BSD-3 | Huge procedural Blender library (nature, indoor, articulated); read its generators as worked examples of procedural modelling. |

### 2.5 Free references and scans

- **Poly Haven**: CC0 HDRIs, textures, models; no attribution needed; site ToS bans scraping, so use its API/MCP route ([licence](https://polyhaven.com/license)).
- **ambientCG**: CC0 PBR materials, HDRIs, models ([ambientcg.com](https://ambientcg.com/)).
- Smithsonian 3D, Sketchfab CC, Fab/Quixel free tier, Objaverse: not re-checked this session **[unverified]**.

---

## 3. Veteran knowledge

### 3.1 Roblox hard limits (official)
- 20,000 triangles per mesh (over that, Studio auto-decimates); watertight, no zero-thickness, quads preferred, no n-gons; one material per mesh; max 4 bone influences per vertex; root bone at origin with no influence ([Roblox specs](https://create.roblox.com/docs/art/modeling/specifications), [artist onboarding](https://create.roblox.com/docs/onboarding/artists)).
- Textures: png/jpg/tga/bmp; normal maps **OpenGL tangent-space only**; roughness/metal/emissive single-channel 8-bit; UVs one set, inside 0-1, overlap allowed; size to object: 256 px for a 5x5 stud object, 512 for 10x10, 1024 for 20x20. The page says both "up to 4096" and "texture maps support up to 1024x1024": treat 1024 as the safe ceiling ([texture specs](https://create.roblox.com/docs/art/modeling/texture-specifications)).
- SurfaceAppearance carries up to 4 PBR maps and overrides MaterialVariant ([meshes doc](https://create.roblox.com/docs/parts/meshes.md)).

### 3.2 Texel density
- No universal standard. Practitioners quote ~512 px/m third person and ~1024 px/m first person **[unverified forum claim]** ([Polycount thread](https://polycount.com/discussion/comment/2760145)); another FPS figure is 256 px/m ([Unreal forum](https://forums.unrealengine.com/t/texel-density-standards-for-aaa-first-person-shooter-games/1646118)). Camera distance decides ([Maxon docs](https://help.maxon.net/c4d/en-us/Content/html/Texel_Density.html)). Roblox's 1024 px per 20 studs implies ~51 px/stud as the house default (derived from the spec above). Rule: pick one density per project and **measure it**, never eyeball it.

### 3.3 Trim sheets
- Power-of-two strip heights (on a 1024 sheet: 512/256/128/64/32/16) so strips swap between material variants; size strips to the largest element they cover; UV shells straightened and upright; overlap and running past 0-1 in the tiling direction is fine; add loops or model straight and bend to avoid stretch on curves; unique details go to decals, not trims ([Beyond Extent](https://www.beyondextent.com/deep-dives/trimsheets)).

### 3.4 Shading, bevels and topology (practitioner consensus, **[unverified this session]** because Polycount refused fetches)
- Hard edges must sit on UV seams; every hard edge or seam splits vertices, so the GPU vertex count, draw calls and material count matter more than raw triangle count (Polycount "You're making me hard" and "Do polygon counts really matter" FAQs, not fetchable).
- Mid-poly hard-surface: chamfer/bevel visible edges (2-3 segments for hero props, 1 for background) and use **Weighted Normal (face area) + Keep Sharp** instead of baking a normal map; cheaper and crisper for stylized and Roblox work.
- Silhouette first: spend polygons where the outline changes; flat interior areas need almost none. Cylinder segment counts by screen size (8-12 small, 16-24 medium, 32+ hero).
- Deforming meshes: edge loops follow muscles and circle joints, mouth and eyes; 3 loops around elbows/knees; poles away from deforming areas; quads for anything that bends. LCQRemesh above shows edge-loop placement is the gap auto-retopo still has.
- Sculpt: primary forms, secondary, tertiary in that order; judge with a matcap and a silhouette pass; never detail before proportions are right.
- Common mistakes: wrong scale (unapplied transforms), uneven texel density, floating parts, z-fighting, n-gons on curved faces, mirrored UVs overlapping a baked normal map, DirectX normal maps in Roblox, detail with no readable silhouette.

---

## 4. Best learning resources

- **Papers to read in full, in order**: BlenderGym (failure modes and compute split), VIGA (verifier tools), LL3M (critic + verification agent), 3DCodeBench (metrics that match humans), Decompile to Learn (skill distillation), Resource2Skill (tutorial-to-skill). Links above.
- **Code to study**: LL3M, BlenderLore skill library, Resource2Skill, EL4CTEO `qa_check`, Infinigen generators.
- **Craft**: Blender Studio courses and production files (blender.org studio), Polycount wiki and forum (texel density, normals, hard edges), Beyond Extent deep dives (trim sheets), 80.lv breakdowns, Roblox Creator Hub art docs. (Blender Studio / 80.lv specifics not re-fetched **[unverified]**.)
- **Reference data**: Poly Haven and ambientCG (CC0), TRELLIS.2/Hunyuan3D outputs as 3D targets.

---

## 5. Top 10 actions, ranked by impact

**1. Build `render_score.py`, a headless render-and-score verifier, and make it the only way a model is called "done".**
- Input: a reference (images with known camera, a 3D target GLB, or tutorial frames) and the agent's .blend.
- Cameras: 8 fixed views (front, back, left, right, top, 3/4 x4), orthographic for blockout, perspective matched to the tutor's for tutorial steps. Frame from the bounding box (as LL3M does).
- Passes per view, Workbench or EEVEE, 512 px: (a) **silhouette mask** (flat white on black), (b) **world-normal pass**, (c) matcap shaded, (d) material preview.
- Scores: silhouette **IoU** per view (target >=0.92 for blockout match); normal-map mean angular error inside the shared mask; **DINOv3 or SigLIP-2 cosine** on shaded views (best human proxy in 3DCodeBench); DreamSim as a second opinion; if a 3D target exists, **Chamfer distance and F-score@1%** of bbox diagonal after normalising scale and aligning.
- Output: JSON + a side-by-side diff sheet (reference | agent | XOR of silhouettes in red/blue). The XOR image is what the agent reads to know **where** it is wrong.
- Verify: run on 10 known-good/known-bad pairs; good must beat bad on every metric. Track the numbers in git per asset.

**2. Best-of-N with a metric, not with eyes.** Generate 4-10 variants of each stage (as CAD-Recode and VIGA do), score them all with action 1, keep the best. Spend most compute on generating when the budget is small, on verifying when it is large (BlenderGym). Verify: score of picked variant vs first variant across 20 tasks.

**3. Staged pipeline with a gate per stage.** Proportions/silhouette, then primary forms, then secondary detail, then topology, then UVs, then materials, then lighting (SEIG, VIGA). Never pass a stage until its metric clears a threshold; keep a **revert** to the best earlier state (BlenderAlchemy ablation). Verify: fewer "low-quality version" results on a fixed 10-asset test set.

**4. Tutorial step-checker.** For each tutorial: 1 fps frames + transcript (Daniel's rule), plus extra frames where the screen changes (Resource2Skill). For every step, extract a **state contract**: operation, numeric parameters read off the UI (zoom the frame), expected vertex/face count, bbox, modifier stack, and a crop of the viewport. After executing the step, compare counts exactly and the viewport crop with silhouette IoU from the tutor's camera angle. Stop and fix at the first mismatching step. Verify: % of tutorial steps passing on the first try, measured across 5 tutorials.

**5. VLM critic used correctly.** Give the critic a contact sheet of RGB + normal renders, reference and output side by side, and the XOR diff; ask it to **list concrete differences with locations**, never for a 1-10 grade. Randomise left/right order and ask twice to cancel position bias (BlenderGym). Add a separate verifier pass that re-checks every listed issue after the fix (LL3M). Verify: count of issues the critic flags that the metric also confirms.

**6. Deterministic mesh QA as a hard gate.** Extend `blender-asset-qa` with: connected-component count vs expected part count and min distance between parts (catches floating geometry, the main 3DCodeBench failure), Roblox 20k tri cap, one material per mesh, OpenGL normal maps, UVs in 0-1, texel density spread (stdev/mean < 15%), applied scale, no n-gons on curved surfaces. Use exit codes like EL4CTEO's `--require-pass`. Verify: inject 10 known faults into a clean asset; all 10 caught.

**7. Retrieval-backed coding.** Index the Blender 5.x API and manual RST that the official MCP bundles; on any error, retrieve the fix rather than delete the line (LL3M: 5x more complex ops, -26% errors; 3DCodeBench: API mismatch is the top failure). Edit the existing script, never regenerate from scratch. Verify: execution-error count per asset before/after.

**8. A distilled skill library that grows from every finished asset.** After each asset, store the procedure, numeric parameters, the checks that passed, and the before/after scores (SceneCraft library learning, Decompile to Learn, BlenderLore entries). Test a skill revision by having a fresh agent redo 3 old tasks and comparing scores blind. Verify: the score on a fixed benchmark rises across revisions.

**9. Use generators as targets, not as deliverables.** For a reference image, generate a TRELLIS.2/Hunyuan3D/Roblox `generate_mesh` mesh, then hand-build a clean low-poly version and score it by Chamfer/silhouette against the generated one. For low-poly shells, MeshAnything V2 (<1,600 faces) and QRemeshify/QuadriFlow give retopo baselines to beat. Verify: Chamfer to generated target under a threshold while tri count stays within budget.

**10. A fixed personal benchmark.** 20 assets across Daniel's needs (pet, weapon, car, building kit piece, GPO-style clothing piece, stylized character head, rock, tree, prop, Roblox accessory), each with reference images, target metrics and a human-approved "good" version. Re-run after every skill change; publish the scoreboard in the vault. Verify: monotonic improvement; any regression blocks the change.

---

## Gaps and caveats
- Search budget ran out before checking TEXGen, Meshy/Tripo API terms, Smithsonian/Objaverse licences, Blender Studio and 80.lv specifics, and Polycount pages (403). Re-run a follow-up search to fill these.
- Several 2026 results (VIGA figures, SEIG PSNR, Resource2Skill table) come from abstracts, aggregators or a blog review, not the full tables; treat exact numbers as indicative.
- Licences for Instant Meshes, MeshAnything V2, LLaMA-Mesh and CAD-Recode were not shown on their pages; read the LICENSE files before use.
