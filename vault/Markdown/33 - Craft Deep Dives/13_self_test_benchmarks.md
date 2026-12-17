---
title: "Measuring whether an AI game-dev / creative agent actually got better: public benchmarks and 'Daniel-bench'"
id: 13_self_test_benchmarks
date: 2026-12-16
author: research subagent (web search only; nothing installed, downloaded or run)
status: draft v1
method: WebSearch snippets only (one pass per benchmark). Claims carry a source URL. Claims I could not confirm from two sources, or that rest on a single search excerpt, are tagged [unverified].
scope: BlenderGym, BlenderBench/VIGA, VibePrevisBench, OpenGameEval, VideoGameBench, GameDevBench, Luau evals, Design2Code/DesignBench/WebGen-Bench/UICrit, 3D Arena/GPTEval3D, motion and audio benchmarks, then a personal 20-task benchmark.
local_tools_assumed: Python, Blender headless, render_score.py (silhouette IoU), anim_score.py, vfx_score.py, audio_qa.py, art_judge.py, refboard.py
---

# 1. Bottom line

1. Public benchmarks in this space are mostly too heavy to re-run on a laptop in under an hour (GPU video models, whole game engines, hundreds of tasks, paid LLM judges). The ones worth borrowing are borrowed as **task shapes**, not as leaderboards: BlenderGym (start scene + goal render, edit code), OpenGameEval (executable checks inside a stateful engine), GameDevBench (tutorial-derived tasks with a reference repo).
2. A "did the agent get better" claim needs three things the public papers mostly lack for a single user: a fixed task list, a held-out set, and repeated runs with a decision rule that accounts for noise. Section 9 designs that ("Daniel-bench").
3. Hard numbers on how weak agents are today help calibrate expectations: GameDevBench best agent 53.8% on final ICML numbers (https://icml.cc/virtual/2026/poster/64919 via search excerpt); VideoGameBench best 0.48% completion (https://huggingface.co/papers/2505.18134); WebGen-Bench best 27.8% at publication (https://arxiv.org/abs/2505.03733v2). Public headroom is large, so saturation is not the first pitfall; leakage and judge bias are.
4. I found no published Luau-specific SWE-style benchmark with results. There is OpenGameEval (Roblox) and a site called LuauBench with no results seen. A small custom Luau unit-test set is the practical route (section 3.3).
5. Several details below (VibePrevisBench repo state, OpenGameEval task count, VideoGameBench game count) conflict between sources. Conflicts are flagged, not resolved.

Caveat on method: this report is built from search-result summaries, not from reading full papers or repos. Before relying on any number, open the cited page.

# 2. Evaluation-design principles that apply to all of it

These are my own reasoning, stated as design rules, not sourced claims.

- **Score with code where possible.** Silhouette IoU, frame-difference statistics, loudness and spectral checks are deterministic, so their run-to-run noise comes only from the agent. A VLM judge adds a second noise source and a bias source.
- **Separate agent noise from judge noise.** If a judge is needed, score each output at least twice with different seeds or prompt orderings and average, and swap A/B position (position bias is well documented for pairwise LLM judging; see GPTEval3D's pairwise design, https://arxiv.org/html/2401.04092v2).
- **Pin everything that is not the thing under test:** Blender version, model name and sampling settings, reference images, random seeds, tool list. Record them in every result row.
- **Change one thing per experiment** (one new skill, or one new tool).
- **Hold out tasks.** Any task you looked at while writing the skill under test is contaminated for that test.

# 3. Game-dev and code-agent benchmarks

## 3.1 OpenGameEval (Roblox)

- What it is: open-source benchmark and framework that runs LLMs as agents in reproducible, stateful Roblox Studio sessions. Source: https://arxiv.org/pdf/2610.02563 and the Roblox announcement https://about.roblox.com/newsroom/2025/12/opengameeval-benchmark-agentic-ai-assistants-roblox-studio.
- Task shape: a Roblox place file plus a natural-language instruction (game mechanics, environment building, character animation, interface design, sound design per the Roblox post). Pass or fail by executable unit tests at edit time and during play-time simulation. Source: same Roblox post.
- Size: one press write-up and the Chinese edition of the Roblox post cite 47 hand-curated cases (https://news.lavx.hu/article/roblox-unveils-opengameeval-a-breakthrough-framework-for-benchmarking-ai-development-assistants) [unverified, secondary source; the initial release count may have grown].
- Scoring: pass@k, cons@k, all@k over executable tests (Roblox post, localized version https://about.roblox.com/nl/newsroom/2025/12/opengameeval-benchmark-agentic-ai-assistants-roblox-studio).
- Licence: paper says the task suite, place files, annotations, plugin and leaderboard are MIT licensed on GitHub (https://arxiv.org/pdf/2610.02563). A separate repo https://github.com/Roblox/open-eval has scripts for Claude, Gemini and OpenAI runs and a leaderboard; relation to open-game-eval is unclear [unverified].
- Hardware: Roblox Studio on Windows plus API access for the model; no GPU needed beyond what Studio uses [unverified, inferred from design].
- Mini version (10 to 20 tasks) with only our tools: we are not supposed to install anything now, so this is a plan for later. (a) Pick 10 tasks from the released suite in categories we care about (mechanics, UI, sound). (b) Run each through our agent via the Roblox Studio MCP instead of Roblox's harness, then run the task's own unit test script. (c) Record pass/fail per task, repeat 3 times. This depends on the tests being runnable outside the official plugin [unverified].
- Pitfalls: Roblox itself reports leading models are near-perfect on syntax and basic API knowledge (Roblox post), so the easy tasks saturate. Public task text is likely to be in future training data (leakage). Agent harness differences (their tool set versus ours) change scores, so compare only to ourselves before and after.

## 3.2 GameDevBench

- What it is: 333 Godot 4 tasks derived from web and video tutorials with permissively licensed GitHub repos (https://arxiv.org/html/2602.11103). Published at ICML 2026 (https://proceedings.mlr.press/v306/chi26a.html).
- Task shape: instruction derived from a tutorial; the agent edits a Godot project; success by task-specific checks. Reference solutions average 4.7 files and 114 lines across 3.2 file types (search excerpt of the repo page https://github.com/waynchi/gamedevbench) [unverified specifics].
- Scoring and findings: final best result 53.8%; early v1 reported 47.0%. Multimodal gap: 51.4% on gameplay tasks falls to 33.0% on 2D graphics tasks. Visual feedback raised one model from 41.1% to 52.0% (https://icml.cc/virtual/2026/poster/64919).
- Licence: a Gitee mirror lists Apache-2.0 (https://gitee.com/ccran/gamedevbench) [unverified, mirror only].
- Hardware: Godot headless plus API access; CPU is probably enough [unverified].
- Mini version: choose 10 tasks, split gameplay vs 2D-graphics. The useful lesson is the visual-feedback result: it is a direct test of "does giving the agent screenshots/video help". Our equivalent: run the same 2D task with and without a render-back step.
- Pitfalls: tasks come from public tutorials, so leakage into model training is likely (the tutorial and repo are the training-data type). Godot is not our engine, so use it for method testing only.

## 3.3 SWE-style Luau tasks

- No standard Luau HumanEval or SWE-bench port found. LuauBench (https://luaubench.pages.dev/about) describes tasks on strict types, tables and metamethods; I saw no published results [unverified]. MultiPL-E style ports use LuaUnit for plain Lua, not Luau (https://hackernoon.com/inside-the-evaluation-pipeline-for-code-llms-with-luaunit).
- Mini version we can build ourselves in an hour: 12 pure-Luau functions (no engine APIs) from our own codebase, each with 5 to 10 asserts, run with a standalone Luau runtime or inside Studio via execute_luau. Score: fraction of asserts passed, plus a strict-mode type-check pass/fail. This is deterministic and cheap.
- Pitfalls: pure-Luau tasks miss engine-API hallucination, which is where agents actually fail. Add 4 tasks that must call real Roblox APIs and are checked in Studio.

## 3.4 VideoGameBench

- What it is: Princeton benchmark where VLMs play 1990s games from raw pixels with high-level goals (https://huggingface.co/papers/2505.18134). Game count is reported inconsistently: abstract says 10, PDF body says 23, Decrypt says 20 (search results above) [unverified which is final].
- Scoring: progress via checkpoint images scraped from YouTube walkthroughs matched with perceptual hashing. Best model 0.48% completion; Lite variant (game pauses during inference) 1.6% (same source).
- Licence/hardware: code at github.com/alexzhang13/VideoGameBench; needs emulators and game ROMs the user must supply, which raises legal questions [unverified].
- Relevance: this tests playing games, not making them. Low value for our goal. Floor effect: near-zero scores mean a change cannot be detected.
- Mini version: skip. If anything, use its idea (perceptual hash against checkpoint images) inside our own VFX and UI scorers.

## 3.5 Takeaway for code benchmarks

Reuse the structure: task text, starting project, deterministic checker, 3 repeats. Do not chase the public leaderboards.

# 4. Blender and 3D agent benchmarks

## 4.1 BlenderGym

- What it is: 245 handcrafted start-goal scene pairs across five tasks: object placement, lighting adjustment, procedural material editing, blend shape manipulation, procedural geometry editing. CVPR 2025 highlight. Source: https://arxiv.org/html/2504.01786v1 and https://blendergym.github.io.
- Task shape: given a start Blender Python program and a goal render, the VLM system edits the code so the render matches. Scored with automatic image and 3D metrics, no human or AI judge (https://arxiv.org/html/2504.01786v1).
- Finding: even the best systems struggle with tasks easy for humans; VLM verifiers also benefit from inference scaling (same source).
- Licence: not confirmed in my results [unverified]. Check the repo before reuse.
- Hardware: Blender plus renders; GPU speeds things up but CPU Eevee/Workbench is possible [unverified].
- Mini version (10 to 20 tasks): pick 2 to 4 per category (lighting and material edits are cheapest). Run Blender headless, apply the agent's edited script, render both with identical settings, score with render_score.py (silhouette IoU) for geometry and placement, and a pixel metric (MSE or perceptual) for lighting and material tasks. Budget: about 1 minute of render per task at 256 px, which is ok inside one hour.
- Pitfalls: published tasks are public (leakage). Procedural-material tasks are noisy because many node setups look alike. Note that follow-up VIGA reports a 35.32% average improvement on BlenderGym over one-shot baselines (https://arxiv.org/pdf/2601.11109), showing that loop design (write, render, compare, revise) matters as much as the model; that is exactly the "new skill/tool" effect we want to measure.

## 4.2 BlenderBench (introduced with VIGA)

- What it is: 30 challenging tasks covering camera adjustment, multi-step graphic editing and compositional editing, introduced in the VIGA paper arXiv 2601.11109 (https://arxiv.org/html/2601.11109v2). One secondary source says "three tasks", which conflicts; the paper's 30 is taken as authoritative (search result summary) [unverified].
- Claim: VIGA improves 124.70% on BlenderBench on average (same paper).
- Scoring and licence: not confirmed in snippets [unverified].
- Mini version: all 30 are already close to our 10 to 20 budget; take 10 that match our use (camera and multi-step editing).
- Pitfalls: a percentage "improvement" over a weak baseline says little about absolute quality; judge for it is partly VLM based [unverified]. A later paper "Thinking in Blender" (https://arxiv.org/html/2606.02580) builds on VIGA and may offer better tasks [unverified].

## 4.3 VibePrevisBench

- What it is: Kling AI and collaborators, arXiv 2611.15789. 242 tasks across four input kinds (scripts, photos, continuations, reference videos). The agent writes Blender code to build an executable 4D scene and render a graybox proxy video (https://www.opentrain.ai/papers/vibeprevisbench-evaluating-agentic-coding-for-4d-scene-generation-in-blender--arxiv-2611.15789/).
- Scoring: Scene Check, rule based, re-runs the code and compares the exported scene to hidden ground-truth facts in nine dimensions; Screen Check, a VLM judge, asks whether passing facts are recognizable in the video (same source).
- Findings: 11 coding agents tested; multimodal understanding, especially space and camera motion, separates them; agents look at their own renders but fail to correct errors (same source).
- Code: GitHub repository vibeprevisbench/vibeprevisbench reported with a one-command evaluator (https://explainx.ai/blog/vibeprevisbench-kling-blender-agent-4d-scene-benchmark-2026) [unverified]; another page says no verified maintained implementation exists. Publication date varies by source (Nov 16 to 18, 2026).
- Why it matters to us: it is the closest public analogue to our "3D from photos" tasks and animation checks, and its split of rule-based facts vs VLM recognition is a good scorer design: do both, trust the rule-based one.
- Mini version: since hidden ground truth is not published (by design) [unverified], build our own: for 6 photo tasks, write down 5 checkable facts each (object count, relative height ratio, camera elevation range, colour role, symmetry) and check them from the .blend with a Python script. Add a silhouette IoU score from render_score.py.
- Pitfalls: fresh benchmark with little independent replication; self-inspection failure is a measurable thing: count "agent rendered, then did not change anything after seeing a mismatch".

## 4.4 Other agent-side takeaway

The three Blender benchmarks agree on one pattern: the agent is mostly limited by perception of its own output, not by writing bpy code. A skill or tool that makes comparing render and reference cheaper (our refboard.py, art_judge.py) is the correct thing to test.

# 5. UI-generation benchmarks

## 5.1 Design2Code

- 484 real-world webpages (a harder 80 example set for comparing flagship models) from a screenshot to code task (https://arxiv.org/pdf/2403.03163). Scoring in the paper combines automatic visual/text/position metrics and human review [unverified details].
- Mini version: pick 10 pages, ask the agent to reproduce each from a screenshot, render the output at the same viewport with a headless browser (or Blender-free image diff in Python), and compare with SSIM or block-level colour match. Our art_judge.py can be a second opinion.
- Pitfalls: pages are public web, leaked in training sets; ok for method comparisons only.

## 5.2 DesignBench

- 900 webpage samples with generation, edit and repair tasks across React, Vue, Angular and vanilla HTML (https://arxiv.org/html/2506.06251v2). Useful for the "edit existing UI" task type, not needed for first runs.

## 5.3 WebGen-Bench

- 101 instructions, 647 test cases (4 to 11 per instruction), checked by a web-navigation agent that performs an operation and compares to the expected outcome (https://arxiv.org/html/2505.03733v1). Best result at publication was 27.8%; fine-tuned WebGen-LM-32B 38.2% (https://arxiv.org/abs/2505.03733v2). NeurIPS 2025.
- Pitfall: the tester is itself an LLM agent, so the score has judge noise. Our substitute for Roblox UI is deterministic: check the Instance tree (ScreenGui/UIListLayout/size scale) with a script and compare against requirements.

## 5.4 UICrit

- 3,059 critiques and ratings for 983 mobile UI screens by seven designers, with bounding boxes (https://arxiv.org/html/2407.08850v3). Authors report about 55% better LLM feedback with few-shot and visual prompting vs zero-shot (same source). That figure is the authors' own evaluation.
- Use: not a generator benchmark; it measures **critique quality**. Mini version: take 10 screens, have the agent critique each, and compare which issues it names vs the human critique list. This tests our art_judge.py-style reviewer rather than a generator. Useful as a calibration for the judge itself: if the judge cannot reproduce human critiques, do not trust it as a scorer.

## 5.5 UI-Bench and others

UI-Bench ranks 10 AI app tools with 4000+ expert judgments and a TrueSkill-style model (see summary in https://arxiv.org/pdf/2508.20410) [unverified]. Interesting for the ranking method (pairwise, rating system), not for local runs.

Common UI pitfalls: web-trained judges favour web aesthetics, which are not Roblox UI aesthetics; screenshot-to-code scores reward layout copying and ignore interactivity.

# 6. 3D generation arenas

## 6.1 3D Arena

- Open platform from Hugging Face's Dylan Ebert; large-scale human preference by pairwise comparisons for image-to-3D; claims to be the largest human-preference benchmark for generative 3D since June 2024 (https://arxiv.org/pdf/2506.18787).
- Not locally runnable as a benchmark: it needs human votes. We can borrow the protocol. Mini version: for 10 pairs of our own outputs (before vs after a change) show A/B in randomized order to ourselves, blind, and record the winner. That is a valid, cheap check of "did it get better to a human eye".
- Pitfall: single-rater preference is noisy and drifts; use fixed rubric and blind labels.

## 6.2 GPTEval3D

- Uses GPT-4V to compare two 3D shapes on criteria, assigns Elo ratings; 110 prompts and 5 criteria in later descriptions (https://arxiv.org/html/2401.04092v2). Later critiques note it ranks only outputs from the same prompt (https://arxiv.org/pdf/2503.21745v2).
- Mini version: render 4 turntable angles of each output, show the judge model the images in both orders, ask for a 1 to 5 score on fixed criteria, average the two orders. Use only as secondary evidence.
- Pitfalls: VLM judges have position and verbosity bias, prefer glossy textured models over clean blockouts, and do not judge topology. Our target is stylized Roblox-ready geometry, so the judge must be told the style. 3DGen-Bench (https://arxiv.org/html/2503.21745v2) is the broader suite built on arenas; skip for now.

# 7. Animation / motion benchmarks

- Text-to-motion standard: HumanML3D with 14,616 sequences and 44,970 descriptions; metrics FID, R-Precision (top-1/2/3), MM-Dist, Diversity; results depend on which evaluator network is used, so tables are not comparable across papers (https://arxiv.org/pdf/2411.16575 and search summary above).
- These need trained evaluators and SMPL-style skeletons, so they are not appropriate for our stylized R6/pet rigs and are not locally runnable in under an hour [unverified, my judgement].
- What to borrow: scorer-style checks that need no learned model. For a looping cycle: first/last pose difference (loop seam), foot-slide or root drift, joint-velocity spikes (jerk), range-of-motion bounds, and periodicity check (autocorrelation peak at the cycle length). anim_score.py presumably covers part of this [unverified; I did not read it]. Add anything missing.
- Pitfall: a flat static pose can score well on seam and jerk. Always add a minimum-motion floor (total joint travel above a threshold).

# 8. Audio benchmarks

- Text-to-audio standard: AudioCaps with FAD (VGGish based), FD/IS/KL (PANNs based) and CLAP score; example numbers FAD 1.49 for one model, MeanAudio FAD 2.59 and CLAP 0.339 (https://arxiv.org/pdf/2508.06098 and search summary).
- Pitfalls: metrics depend on the exact CLAP checkpoint and caption protocol; CLAP correlates weakly with an aggregate benchmark score (Spearman 0.26 across eleven models in one benchmark) and standard metrics can miss robustness (GASA, https://arxiv.org/pdf/2612.04530; TTA-Bench claim from the same search) [unverified].
- Local version needs no model: for SFX, use audio_qa.py checks (peak and loudness within a target, no clipping, duration within a window, silence ratio, spectral centroid in expected band, DC offset, onset time under N ms for an impact). Add a small pairing test: render the generated SFX and compare its envelope with a reference sound's attack/decay shape.
- Pitfall: FAD needs hundreds of clips to be meaningful; do not compute it on 4 sounds.

# 9. Daniel-bench (20 tasks)

## 9.1 Design goals

- Every task scorable by a script in under 3 minutes of compute, so one full pass is about 30 to 50 minutes of wall-clock for agent runs plus scoring. Agent time dominates; keep prompts short.
- 5 categories x 4 tasks. In each category, 3 are the "dev set" (used freely) and... see 9.4 for hold-out structure. To keep it simple: each category has 4 dev tasks (the 20), plus a separate **held-out set of 10 tasks** (2 per category) never used when writing skills.

## 9.2 Fixed seed and freezing

- Seed: integer 20261216 for any random choice (reference photo selection, task order, A/B order). Generate the task order once with Python `random.Random(20261216)` and store it in `tasks.json`; never regenerate.
- Freeze: Blender version, model name and parameters, tool list, skill list (hash of the SKILL.md files), reference assets (hash each), scorer scripts (git commit hash). Store in `run_manifest.json` per run.
- Order per repetition: shuffled with seed 20261216 + rep index, so ordering effects average out.

## 9.3 The 20 tasks

Task texts must be written once and frozen. Suggested definitions (reference assets taken from our own library; do not reuse assets that the skills under test were built from):

**A. 3D from photos (A1-A4)** - input: 3 to 4 views of an object (refboard.py layout).
- A1 simple prop (crate or barrel), A2 hard-surface prop (lantern), A3 stylized animal (pack-style pet), A4 vehicle-like (small cart).
- Scoring: silhouette IoU per view via render_score.py (mean over views); plus a QA gate (non-manifold, flipped normals, floating parts via the blender-asset-qa checks). Score = IoU if QA passes, else IoU x 0.5.
- Pass: mean IoU >= 0.80 (A1), >= 0.75 (A2, A3), >= 0.70 (A4) and QA pass. Thresholds are initial guesses; calibrate in the baseline phase (9.5) so that baseline pass rate is between 30% and 70%, which is where change is detectable.

**B. Animation cycle (B1-B4)** - input: a rig and a verbal spec.
- B1 R6 walk 24 frames, B2 idle breathing 48 frames, B3 pet hop 20 frames, B4 sword swing (non-looping, 18 frames).
- Scoring with anim_score.py plus checks from section 7: loop seam error below threshold (B1-B3), motion floor, no jerk spike above 3x median, range of motion within spec, correct frame count.
- Pass: all hard checks true and anim_score >= calibrated threshold.

**C. VFX flipbook (C1-C4)** - input: description plus reference frame.
- C1 fire puff, C2 hit spark, C3 smoke ring, C4 magic swirl; output a 4x4 or 8x8 sheet.
- Scoring with vfx_score.py: alpha coverage window, frame-to-frame difference (animation present), loop-friendliness, no clipped edges, palette match to reference (by refboard.py colour comparison).
- Pass: every hard check true and score >= threshold.

**D. UI (D1-D4)** - Roblox ScreenGui built in Studio or described as an Instance tree.
- D1 shop card grid, D2 HUD with health and currency, D3 daily rewards, D4 inventory with tabs.
- Scoring: script check of structure (UIAspectRatio/UIListLayout used, Scale-based sizing, names per the project rules, minimum touch target size in pixels at 3 viewports), plus art_judge.py on a screenshot with a fixed rubric (averaged over 2 passes with different order).
- Pass: all structural checks true and judge mean >= 3.5 of 5. Judge is secondary: if judge and structural disagree, record both and do not count the judge toward pass.

**E. Audio SFX (E1-E4)** - generated or synthesized as a WAV.
- E1 coin pickup, E2 heavy impact, E3 UI click, E4 whoosh.
- Scoring with audio_qa.py: duration window, peak between -6 and -1 dBFS, no clipping, silence ratio < 0.2, spectral centroid in band per sound, onset < 20 ms (E1, E2, E3).
- Pass: all checks true.

Held-out set H (10 tasks): 2 per category, same scoring form, different subjects (for example a bed, a staff, a rain loop, a toast notification, a door creak). Written now, sealed in a separate folder, opened only for final confirmation runs (9.6). Hash the folder so changes are detectable.

## 9.4 Score definitions

Per task: `s` in [0,1] (continuous) and `p` in {0,1} (pass). Per run: mean `s` (primary) and pass count (secondary). Per category: mean `s`. Report both; the decision rule uses mean `s`.

## 9.5 Baseline phase

1. Run the full bench 3 times with the current setup (agent version A). 
2. Check per-task variance. Drop or rewrite tasks with 0% or 100% pass in all runs (saturated/impossible; they carry no signal). Replace them from a reserve list before any change test, and then re-baseline.
3. Calibrate thresholds so baseline pass rate is about 30 to 70% overall. Freeze.

## 9.6 Before/after procedure for a change

1. Freeze everything but the change. Record manifest.
2. Run baseline A: 3 repetitions (use 5 if any category's baseline per-task standard deviation is above 0.1). Reuse the baseline if nothing else changed and it is less than a day old; otherwise rerun, since model-side changes can drift [my reasoning].
3. Apply the change (new skill or tool). Run B: same number of repetitions, same seed order logic.
4. Compute per-task paired difference d_t = mean_B(t) - mean_A(t) for 20 tasks.
5. Run the **held-out** tasks 3 times for each arm only if the dev result looks positive, to check generalization.
6. Log all runs, including failures and timeouts (a timeout is a score of 0, not a missing value).

## 9.7 Decision rule given noise

With 20 tasks and 3 repetitions the test is crude, so use a stack of conditions; all must hold to call a change "helped":

1. Effect size: mean of d_t >= +0.03 on the 0 to 1 scale (smaller is within what I expect to be noise; recalibrate after the baseline phase using the measured noise).
2. Noise gate: compute the standard deviation of run-level means for A (3 values). The improvement must exceed 2 x that SD, or 0.03, whichever is larger.
3. Paired sign test across tasks: at least 13 of 20 tasks improved (d_t > 0), ignoring ties; for a fair coin P(>=14 of 20) is about 0.058 and P(>=15 of 20) is about 0.021, so require 14 as a soft threshold and 15 as a strong threshold [binomial arithmetic, my calculation].
4. Bootstrap: resample tasks with replacement 10,000 times; the 90% interval of the mean d_t must exclude 0. Use Python's random with seed 20261216.
5. No regression: no category mean may drop by more than 0.05, and no previously passing hard-gate (QA, clipping, loop seam) may start failing in more than 1 task.
6. Held-out confirmation: held-out mean d must be >= 0 (same sign). If held-out is negative while dev is positive, label it "overfit to dev tasks".

Outcomes:
- Helped: conditions 1 to 6 hold.
- Probably helped: 1, 2, 5 hold but 3 or 4 fails; rerun with 5 repetitions.
- No evidence: otherwise. Do not ship the change on the strength of one run.
- Hurt: mean d <= -0.03 and condition 5 violated in a category.

Cost control: if a category shows no variance in baseline, run that category once rather than 3 times in later tests.

## 9.8 Pitfalls specific to Daniel-bench

- **Self-leak:** writing a skill after looking at bench tasks. Fix: tasks in the sealed hold-out, and no skill text may include task names or reference assets.
- **Scorer gaming:** the agent can see the scorer or optimize silhouette IoU with a flat plate. Keep QA gates and a multi-view score; never show the scorer source to the agent in the prompt.
- **Judge bias:** art_judge.py (a model judge) tends to favour polished-looking output; keep it secondary and average both orders.
- **Saturation:** when the baseline is above 85% on a category, retire or harden tasks (a "v2" set) instead of keeping them.
- **Drift:** the underlying model may change without notice; the baseline must be re-run when that happens. Record the model id in the manifest.
- **Time:** if one pass exceeds 60 minutes, cut to the cheapest 3 tasks per category for routine checks and keep the full set for releases.

## 9.9 Results table template

Copy into `results/YYYY-MM-DD_<change>.md`.

```
Change under test: ____________   Date: ______   Model id: ________   Blender: ____
Seed: 20261216   Reps: A=_  B=_   Tasks: dev 20 / held-out 10   Manifest hash: ______

| Task | A r1 | A r2 | A r3 | A mean | B r1 | B r2 | B r3 | B mean | d | pass A | pass B |
|------|------|------|------|--------|------|------|------|--------|---|--------|--------|
| A1 crate         |  |  |  |  |  |  |  |  |  |  |  |
| A2 lantern       |  |  |  |  |  |  |  |  |  |  |  |
| A3 pet           |  |  |  |  |  |  |  |  |  |  |  |
| A4 cart          |  |  |  |  |  |  |  |  |  |  |  |
| B1 walk          |  |  |  |  |  |  |  |  |  |  |  |
| B2 idle          |  |  |  |  |  |  |  |  |  |  |  |
| B3 hop           |  |  |  |  |  |  |  |  |  |  |  |
| B4 swing         |  |  |  |  |  |  |  |  |  |  |  |
| C1 fire puff     |  |  |  |  |  |  |  |  |  |  |  |
| C2 spark         |  |  |  |  |  |  |  |  |  |  |  |
| C3 smoke ring    |  |  |  |  |  |  |  |  |  |  |  |
| C4 swirl         |  |  |  |  |  |  |  |  |  |  |  |
| D1 shop grid     |  |  |  |  |  |  |  |  |  |  |  |
| D2 HUD           |  |  |  |  |  |  |  |  |  |  |  |
| D3 daily rewards |  |  |  |  |  |  |  |  |  |  |  |
| D4 inventory     |  |  |  |  |  |  |  |  |  |  |  |
| E1 coin          |  |  |  |  |  |  |  |  |  |  |  |
| E2 impact        |  |  |  |  |  |  |  |  |  |  |  |
| E3 UI click      |  |  |  |  |  |  |  |  |  |  |  |
| E4 whoosh        |  |  |  |  |  |  |  |  |  |  |  |
| RUN MEAN         |  |  |  |  |  |  |  |  |  |  |  |
| Held-out mean    |  |  |  |  |  |  |  |  |  |  |  |

Category means (A / B / d):  3D __/__/__   Anim __/__/__   VFX __/__/__   UI __/__/__   Audio __/__/__
Run-level SD of A: ____   Effect >= max(0.03, 2*SD)?  Y/N
Tasks improved: __ / 20   (>=14 soft, >=15 strong)
Bootstrap 90% CI of mean d: [____, ____]  excludes 0? Y/N
Regressions (hard gates newly failing): ____
Verdict: Helped / Probably helped / No evidence / Hurt
Notes (timeouts, tool errors, judge disagreements): ________
```

# 10. Five fastest tests to run first

Ordered by cost, each under an hour, none needs anything we do not already have:

1. **Scorer self-check (10 min).** Feed each scorer a known-good and a known-bad hand-made sample (a clean SFX and a clipped one; a looping and a non-looping walk; a good and a flat-plate silhouette). A scorer that cannot separate them invalidates everything downstream. This is the highest-value and cheapest test.
2. **Noise measurement (30 min).** Run 3 identical repetitions of 6 tasks (one per category plus one extra 3D) with the current setup and compute the per-task SD. This tells us whether the 0.03 threshold in 9.7 is sane.
3. **Mini BlenderGym-style edit set (45 min).** 10 start/goal lighting and material edits built from our own scenes (build start scene, change one parameter to make the goal, render both). The agent must fix the code from the render. Score with render difference. Compare with and without a render-back step (the GameDevBench visual-feedback test, https://icml.cc/virtual/2026/poster/64919).
4. **Pure-Luau unit-test set (30 min).** 12 functions with 5 to 10 asserts each plus 4 tasks needing real engine APIs, pass/fail only. Cheapest way to see whether Luau skills or docs lookups change anything.
5. **Blind A/B of 10 output pairs (20 min).** Before-and-after outputs from any change shown in randomized order with labels hidden (the 3D Arena protocol, https://arxiv.org/pdf/2506.18787). It catches the failure mode where the scores improve but the work looks worse.

After these, build out the full 20 plus the sealed hold-out of 10.

# 11. Source list (all consulted through search results only)

- BlenderGym: https://arxiv.org/html/2504.01786v1 ; https://blendergym.github.io ; https://openaccess.thecvf.com/content/CVPR2025/html/Gu_BlenderGym_Benchmarking_Foundational_Model_Systems_for_Graphics_Editing_CVPR_2025_paper.html
- VIGA / BlenderBench: https://arxiv.org/html/2601.11109v2 ; https://arxiv.org/pdf/2601.11109 ; https://www.alphaxiv.org/overview/2601.11109v3
- VibePrevisBench: https://www.opentrain.ai/papers/vibeprevisbench-evaluating-agentic-coding-for-4d-scene-generation-in-blender--arxiv-2611.15789/ ; https://explainx.ai/blog/vibeprevisbench-kling-blender-agent-4d-scene-benchmark-2026
- OpenGameEval: https://arxiv.org/pdf/2610.02563 ; https://about.roblox.com/newsroom/2025/12/opengameeval-benchmark-agentic-ai-assistants-roblox-studio ; https://github.com/Roblox/open-eval ; https://neurips.cc/virtual/2026/166905
- VideoGameBench: https://huggingface.co/papers/2505.18134 ; https://arxiv.org/abs/2505.18134v2
- GameDevBench: https://arxiv.org/html/2602.11103 ; https://icml.cc/virtual/2026/poster/64919 ; https://proceedings.mlr.press/v306/chi26a.html ; https://gitee.com/ccran/gamedevbench
- Luau: https://luaubench.pages.dev/about ; https://hackernoon.com/inside-the-evaluation-pipeline-for-code-llms-with-luaunit
- UI: https://arxiv.org/pdf/2403.03163 ; https://arxiv.org/html/2506.06251v2 ; https://arxiv.org/html/2505.03733v1 ; https://arxiv.org/abs/2505.03733v2 ; https://arxiv.org/html/2407.08850v3 ; https://arxiv.org/pdf/2508.20410
- 3D: https://arxiv.org/pdf/2506.18787 ; https://arxiv.org/html/2401.04092v2 ; https://arxiv.org/html/2503.21745v2
- Motion and audio: https://arxiv.org/pdf/2411.16575 ; https://arxiv.org/pdf/2508.06098 ; https://arxiv.org/pdf/2612.04530

# 12. Open questions to resolve before building

1. Licences of BlenderGym and VibePrevisBench task files (not confirmed).
2. Whether OpenGameEval tests run outside Roblox's plugin harness.
3. Whether VibePrevisBench's repo is real and maintained.
4. Which checks anim_score.py, vfx_score.py, audio_qa.py already implement (not read for this report).
5. Whether the scorer thresholds in 9.3 give a 30 to 70% baseline pass rate; they are guesses until measured.
