---
tags: [research, tutorials, video-learning, blender-agents]
status: findings
date: 2026-12-15
---
# AI that learns software (Blender, CAD, GUIs) from tutorials and closes the loop

## Learning from tutorial videos
- **Learning from Online Videos at Inference Time** ([arxiv 2511.04137](https://arxiv.org/abs/2511.04137), code `UCSB-NLP-Chang/video_demo`) searches for tutorial videos, filters them, and has a VLM turn each video into **structured demonstration steps**. At **every agent step** it picks the single most relevant step as guidance. What made it work: splitting the video into segments, choosing the right segment, filtering actions, and keeping the visual information. Agents given only text tutorials or transcripts did worse.
  - Our gap: I read the frames, but never turned them into a per-step action list that I checked off one by one during the build. I worked from a summary.
- **Watch and Learn** ([2510.04673](https://arxiv.org/pdf/2510.04673)) labels the actions in online videos with an inverse dynamics model, which turns the videos into executable UI trajectories.
- **GUIDE** ([2603.26266](https://arxiv.org/html/2603.26266)) retrieves YouTube tutorials by subtitles, infers the actions, and injects them into planning.
- **TongUI** ([2504.12679](https://arxiv.org/html/2504.12679v2)) built 1M GUI trajectories from video and article tutorials and fine-tuned Qwen2.5-VL on them.
- **TutorialGUI** ([2611.41263](https://arxiv.org/pdf/2611.41263)) learns skills by following tutorials.
- **VideoCAD** (NeurIPS 2025, [2505.24838](https://arxiv.org/abs/2505.24838v2), code `BrandonMan123/VideoCAD`) has 41K CAD (Onshape) UI videos and VideoCADFormer, which learns long-horizon 3D modelling actions from video.

## Blender agents with a vision feedback loop
- **VIGA, Vision-as-Inverse-Graphics Agent** ([2601.11109](https://arxiv.org/abs/2601.11109), code `Fugtemypt123/VIGA-release`) starts from an empty scene and runs a **write → run → render → compare → revise** loop. It has a **skill library of macro operations** (generator and verifier roles) and an **evolving memory** of plans, code diffs and render history. It improves on one-shot attempts by +35% on BlenderGym and +125% on BlenderBench. Ablations show the evolving context drives most of the gain.
  - This is exactly the loop the M8 and coat follows needed. Their weak point was the "compare" step, which I did by eye only once per build.
- **Thinking in Blender** ([2606.02580](https://arxiv.org/html/2606.02580)) reconstructs a scene from a single image using the VIGA loop.
- **BlenderGym** (CVPR 2025, [2504.01786](https://arxiv.org/abs/2504.01786)) is a benchmark of 245 start/goal scene pairs covering placement, lighting, procedural materials, blendshapes and procedural geometry. Even the best VLMs struggle on edits a human finds easy.
- **BlenderAlchemy** is an iterative material editor without memory, so it gains less.
- **LL3M** ([2508.08228](https://arxiv.org/abs/2508.08228)) has multiple agents that plan, **retrieve from Blender API docs**, write, debug and refine scripts, sharing one code context.
- **EZBlender** ([2601.07143](https://arxiv.org/pdf/2601.07143)) is a plan-and-ReAct Blender editing agent.

## Scoring a render against a reference, so the loop can't fool itself
- PSNR, SSIM and LPIPS can't tell a small pixel change from a real defect. **DreamSim** handles high-level similarity better, but it is biased toward the foreground. See [2506.12563](https://arxiv.org/abs/2506.12563).
- **Silhouette mask IoU** is the cleanest check on shape, but it can't see colour or detail inside the outline.
- The recipe for us:
  1. Render from the reference's camera. Match it by solving the camera from known dummy dimensions; the R6 dummy is 2×2×1 studs, so it is a ready-made calibration object.
  2. Check **silhouette IoU** as a hard gate.
  3. Check **per-colour-region IoU**, using the palette sampled from the reference: gold mask vs gold mask, olive vs olive.
  4. Check DreamSim for the overall look.
  5. Calibrate the thresholds on a known-good and a known-bad attempt.

## Protocol change for the next tutorial follow (concrete)
1. **Transcribe the video into steps.** Write a step list with time ranges (sheet → step → expected result), not just notes.
2. **One step at a time.** Do the step, render from the tutorial's camera, score it against the frame at that time, fix it, then tick it off.
3. **Keep memory:** a plan, the code diff for each step, and the render history, like VIGA.
4. **Gate the lessons:** a lesson goes into the skill only when the score improved because of it.
