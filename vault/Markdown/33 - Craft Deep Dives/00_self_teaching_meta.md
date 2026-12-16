---
tags: [research, meta-skill, self-improvement, evals, llm-as-judge, vlm-judge, skills, hooks, memory, claude-code]
status: findings
date: 2026-12-15
---
# The meta-skill: how a Claude Code agent teaches itself and keeps improving

**Question:** How can Daniel's Claude Code setup (skills, memory, hooks, subagents, MCP, git) keep getting better at every craft, the way a 30-year veteran does? It also has to stop the known failure, where the agent grades its own visual work by eye, says "matches", and Daniel says it is low quality.

**One-line answer from the literature:** Agents improve only when each attempt is scored by something other than the agent that made it, and a lesson is kept only when it raises that outside score on held-out tasks. Every system below that works (Voyager, AWM, SkillWeaver, EvoSkill, DGM, AlphaEvolve, GEPA, ACE) follows this rule. The systems that lean on intrinsic self-critique do not hold up.

Method note: about 40 web searches and 30 page reads, on 2026-12-15. The shared web-search budget ran out partway through. A few items (TongUI, OS-Copilot/FRIDAY, UFO2, Kendall-tau numbers for GPTEval3D) could not be checked again and are marked **[unverified]**. Star counts are as shown on GitHub on 2026-12-15.

This note builds on `research/ai_self_learning/00_ACTION_PLAN.md` and the existing `concept-target-visual-gate` skill. It does not repeat them. It adds the evidence, the numbers and the harness wiring.

---

## 1. The methods (2023–2026): what they claim and what the evidence shows

### 1.1 Skill libraries and experience memory (no weight updates)

| Method | Mechanism | Evidence | What Daniel's setup should take from it |
|---|---|---|---|
| **Voyager** (2023) | Automatic curriculum + **skill library of executable code**, indexed by embedding, + iterative prompting with environment feedback and **self-verification by a separate critic prompt** | Reuses learned skills in a new Minecraft world to solve novel tasks; GPT-4 by prompting only ([arXiv 2305.16291](https://arxiv.org/html/2305.16291), [repo](https://github.com/minedojo/voyager)). The paper's headline multipliers (≈3.3x items, 15.3x faster tech tree) come from memory **[unverified this session]** | Skills should be **runnable code plus a description**, not prose. A skill enters the library only after the environment check passes. |
| **ExpeL** (AAAI-24) | Collects success and failure trajectories, then keeps a list of **insights** with ADD / UPVOTE / DOWNVOTE / EDIT operations | Performance improves as experience accumulates, with no fine-tuning ([arXiv 2308.10144](https://arxiv.org/abs/2308.10144), [AAAI](https://ojs.aaai.org/index.php/AAAI/article/view/29936)) | A lessons file needs **votes and edits**, not only appends. Lessons that keep getting downvoted are deleted. |
| **Agent Workflow Memory** (ICML 2025) | Induces reusable **workflows** from past trajectories, offline or online | +24.6% relative step success on Mind2Web; +51.1% relative success on WebArena; ≈2 fewer steps per task; beats human-written workflows (SteP) by 7.6–7.9% ([arXiv 2409.07429](https://arxiv.org/pdf/2409.07429)) | After every successful job, distil the **step sequence** (not the story) into the skill's workflow section. |
| **SkillWeaver** (2025) | Explore → propose skills → synthesise as **Python APIs** → **hone** by testing and debugging against environment and reward model | WebArena GPT-4o 22.6 → 29.8 (+31.8% relative); +39.8% on real sites; strong-agent APIs lift weak agents by up to 54.3% ([arXiv 2504.07079](https://arxiv.org/abs/2504.07079), [project](https://osu-nlp-group.github.io/SkillWeaver)). A 2026 survey warns that passing tests may only show a function **doesn't error**, not that it is semantically right ([arXiv 2605.07358](https://arxiv.org/pdf/2605.07358)) | Skills written by Opus can be handed to Sonnet or Haiku subagents. Tests must check **what the output is**, not just that the script ran. |
| **Alita** (2025) | Minimal core + agent **writes its own MCP servers** into an "MCP Box" | GAIA validation 75.15% pass@1 / 87.27% pass@3; Alita-G 83.03% / 89.09% ([arXiv 2505.20286](https://arxiv.org/abs/2505.20286), [arXiv 2510.23601](https://arxiv.org/abs/2510.23601)) | When a craft needs a repeated measurement (silhouette IoU, LUFS, foot slide), build it **once as a tool or MCP**, not as ad-hoc code each session. |
| **EvoSkill** (Mar 2026) | Skills discovered and refined through **failure analysis**. A **Pareto frontier** keeps only skills that improve **held-out validation**. Model is frozen. Targets Claude Code-style harnesses | OfficeQA and search-QA gains ([arXiv 2603.02766](https://arxiv.org/abs/2603.02766)) | **The gating rule to copy:** a skill edit is merged only if the held-out score goes up. |
| **CoEvoSkills** (Apr 2026) | Co-evolves multi-file skill packages with a **surrogate verifier** when there is no ground truth | Evolved skills transfer to 6 other LLMs from 5 vendors ([arXiv 2604.01687](https://arxiv.org/abs/2604.01687)) | For taste-driven crafts with no ground truth, the verifier itself has to be evolved and calibrated alongside the skill. |
| **ACE: Agentic Context Engineering** (ICLR 2026) | Context as an **evolving playbook**: Generator → Reflector → Curator, with **incremental delta updates**. Names two failures: *brevity bias* (summaries lose domain detail) and *context collapse* (rewrites erode detail) | +10.6% on agent benchmarks, +8.6% on finance; matches the top AppWorld production agent with a smaller open model ([arXiv 2510.04618](https://arxiv.org/abs/2510.04618)) | **Never let the agent rewrite a whole skill.** Only append, edit or delete itemised bullets, each with an id and a counter. |

### 1.2 Evolutionary and self-modifying loops

- **Darwin Gödel Machine** (2025–26): the agent rewrites its own code and keeps an **archive** of variants (open-ended, not just the latest). SWE-bench 20.0% → 50.0%; Polyglot 14.2% → 30.7%. Ablations without the archive make "very little progress" ([arXiv 2505.22954](https://arxiv.org/abs/2505.22954), [IEEE Spectrum](https://spectrum.ieee.org/evolutionary-ai)). Lesson: **keep old skill versions in git and branch from good ones.** Don't always mutate the newest.
- **AlphaEvolve** (DeepMind, May 2025): Gemini plus **automated evaluators** that run and score every program. It recovered 0.7% of Google's fleet compute, found a 48-multiplication 4×4 complex matrix algorithm, and sped up a Gemini kernel by 23%. On 50+ open maths problems it matched the state of the art in ≈75% and improved it in ≈20% ([DeepMind blog](https://deepmind.google/discover/blog/alphaevolve-a-gemini-powered-coding-agent-for-designing-advanced-algorithms/)). DeepMind states the approach works where progress **can be measured systematically**. That is the whole point: build the measurement first. Open version: **OpenEvolve**, ≈8.0k stars, Apache-2.0 ([repo](https://github.com/algorithmicsuperintelligence/openevolve)).
- **GEPA** (ICLR 2026 oral): reflective prompt evolution with a Pareto front. It beats GRPO by 6% on average (up to 20%) with up to 35x fewer rollouts, and beats MIPROv2 by >10% ([arXiv 2507.19457](https://arxiv.org/abs/2507.19457)). Repo ≈7.9k stars, MIT. It ships a Claude Code skill, `gepa-optimize-anything`, which takes **any text artifact plus an evaluator** ([repo](https://github.com/gepa-ai/gepa)). This is the most direct off-the-shelf way to evolve a SKILL.md once it has a scored test set.

### 1.3 Self-critique loops, and where they break

- **Reflexion** (2023): verbal self-reflection stored in memory; 91% pass@1 on HumanEval versus GPT-4's 80% ([arXiv 2303.11366](https://arxiv.org/abs/2303.11366)). Note that the reflection is triggered by **unit-test results**, an external signal.
- **Self-Refine** (2023): about 20% absolute average gain over 7 tasks from self-feedback ([arXiv 2303.17651](https://arxiv.org/abs/2303.17651)).
- **STaR** (2022): keep only rationales that reached the **correct** answer, then fine-tune and repeat; matches a 30x larger model on CommonsenseQA ([arXiv 2203.14465](https://arxiv.org/abs/2203.14465)). Again, filtering is done against ground truth.
- **Counter-evidence:** "LLMs Cannot Self-Correct Reasoning Yet". Without external feedback, models struggle to self-correct and sometimes get **worse** ([arXiv 2310.01798](https://arxiv.org/abs/2310.01798)).
- **The theory: generation–verification gap.** Self-improvement is governed by how much better the model is at *verifying* than at *generating*. That gap grows with pre-training compute, and diversity collapses over repeated self-training rounds ([Song et al., ICLR 2025, arXiv 2412.02674](https://arxiv.org/abs/2412.02674)). **For visual crafts, Claude's verification of fine visual detail is weak (§4), so the gap is small or negative.** That explains Daniel's failure exactly: the agent can't verify better than it generates, so its "matches" carries no information.

### 1.4 Why self-judging fails, and LLM-as-judge calibration

- **Self-preference bias:** LLM evaluators recognise their own outputs and favour them, and self-recognition strength tracks self-preference linearly ([Panickssery et al., arXiv 2404.13076](https://arxiv.org/abs/2404.13076)). Later work argues part of the measured effect is an artifact of evaluator uncertainty ([arXiv 2601.22548](https://arxiv.org/html/2601.22548v2)). It also finds *harmful* self-preference is worst precisely when the model was **wrong as the generator**, and that reasoning before the verdict reduces it ([arXiv 2504.03846](https://arxiv.org/html/2504.03846v3)).
- **Anthropic's own finding** (harness-design post, 24 Mar 2026): agents "reliably skew positive when grading their own work". Out of the box Claude was a weak QA agent. It found real issues and then talked itself out of them. The fix was a **separate evaluator**, tuned with **few-shot examples carrying detailed score breakdowns**, which "reduced score drift" ([Anthropic Engineering](https://www.anthropic.com/engineering/harness-design-long-running-apps)).
- **Criteria drift:** you cannot fully write the rubric before you have graded real outputs. Criteria emerge from grading ([Shankar et al., "Who Validates the Validators?", UIST 2024, arXiv 2404.12272](https://arxiv.org/abs/2404.12272)). So the rubric must be **grown from Daniel's actual verdicts**, not written up front.
- **Judge validation metrics:** measure a judge against expert labels with **TPR and TNR**, not raw accuracy, aiming above 90% on both. Label 100–500 examples and split them into train, dev and test ([Pragmatic Engineer, co-written by Hamel Husain](https://newsletter.pragmaticengineer.com/p/evals); [Splunk SME-in-the-loop](https://www.splunk.com/en_us/blog/learn/sme-in-the-loop-evals.html); attribution of the >90% target to Husain is **[unverified]**). For Daniel the key number is **TNR on bad work**: how often the judge rejects what Daniel rejected.
- **Anthropic's eval guidance** (9 Jan 2026): prefer code graders; use model graders for nuance; humans are the gold standard and calibrate the others. Give the judge an **"Unknown"** option. Use **one isolated judge per rubric dimension**. Start with **20–50 tasks drawn from real failures**. Separate capability evals (low pass rate) from regression evals (≈100%). Use pass^k for consistency; 75% per trial gives ≈42% pass^3. Read transcripts ([Anthropic Engineering](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)).

### 1.5 Anthropic guidance on skills and long-running agents

- **Skills best practices:** "Build evaluations first". Run without the skill, record failures, write **3+ evals**, measure a baseline, then write minimal instructions. Use **Claude A** (author) and **Claude B** (fresh tester). Keep SKILL.md under 500 lines with references one level deep. Add **validator feedback loops** and the **plan → validate → execute** pattern ([platform docs](https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices)). Progressive disclosure is the core design principle ([Anthropic Engineering, Agent Skills](https://www.anthropic.com/engineering/equipping-agents-for-the-real-world-with-agent-skills)).
- **Long-running harness** (26 Nov 2025): an initializer writes `init.sh`, `claude-progress.txt` and a **feature-list JSON with every item `passes:false`**. Coding agents may only flip `passes`. JSON was chosen because the model is less likely to tamper with it than with Markdown. Agents kept marking features done without real end-to-end tests until told to test **as a user with browser automation** ([Anthropic Engineering](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
- **Harness design** (Mar 2026): planner → generator → evaluator. **Sprint contracts** agree "what done means and how it will be verified" *before* building. Each criterion has a **hard threshold**. Weight the dimensions where the model is weak (design quality, originality) above those it already passes (craft). The wording of criteria steers the output. Every harness part encodes an assumption about the model and should be removed when the model outgrows it ([Anthropic Engineering](https://www.anthropic.com/engineering/harness-design-long-running-apps)).

### 1.6 Learning from video tutorials and demonstrations

- **Watch & Learn** (CVPR 2026): an inverse-dynamics model turns **53,125 YouTube tutorials** into UI trajectories. Used in-context, they add up to ~3 points on OSWorld ([arXiv 2510.04673](https://arxiv.org/pdf/2510.04673), [CVF](https://openaccess.thecvf.com/content/CVPR2026/papers/Song_Watch_and_Learn_Learning_to_Use_Computers_from_Online_Videos_CVPR_2026_paper.pdf)).
- **VideoAgentTrek:** 39k tutorials → 1.52M interaction steps through Video2Action inverse dynamics, then pretraining and SFT ([project](https://videoagenttrek.github.io/)).
- **Learning from Online Videos at Inference Time:** retrieves tutorials and segments them into demo trajectories at test time. It beats text-only tutorials and transcripts ([arXiv 2511.04137](https://arxiv.org/abs/2511.04137)).
- **Video-as-Experience** (Nov 2026): audio-visual tutorial understanding (AGGO) for computer use ([arXiv 2611.18747](https://arxiv.org/pdf/2611.18747)).
- **Takeaway for Daniel:** the gains are real but **modest (~3 points)** when videos are used only as in-context text. The value comes from turning video into **structured, checkable steps** with an expected result frame per step, which is the "1 fps sheets → JSON step list" protocol already in the action plan. Video is the *reference* for the verifier, not just reading material.

### 1.7 Computer-use agents that learn software

- **Agent S2** (COLM 2025): generalist–specialist split, Mixture-of-Grounding, proactive hierarchical planning. OSWorld 27.0% (15 steps) / 34.5% (50 steps); **Agent S2.5 56.0% on OSWorld-Verified** ([arXiv 2504.00906](https://arxiv.org/abs/2504.00906), repo `simular-ai/Agent-S`, stars not checked).
- **OpenCUA** (NeurIPS 2025): AgentNet dataset of 22.6k human-annotated tasks over 100+ apps on Windows, macOS and Ubuntu; OpenCUA-72B 45.0% on OSWorld-Verified ([arXiv 2508.09123](https://arxiv.org/abs/2508.09123), [repo](https://github.com/xlang-ai/OpenCUA)).
- **OS-Copilot/FRIDAY** (self-improving via a tool library) and **UFO2** (Windows AgentOS): known from earlier work; **[unverified this session]** because the search budget was exhausted.
- **Takeaway:** for Blender, Studio, Krita and Photoshop, Daniel already has **API-level MCPs**. Pixel-level computer use is the slow path. The CUA research matters mainly for its **grounding and verification** ideas (screenshot → check state), not as a replacement for the MCPs.

### 1.8 Curriculum

- **Voyager's automatic curriculum** proposes the next task from current skills and state ([arXiv 2305.16291](https://arxiv.org/html/2305.16291)).
- **WebRL** (ICLR 2025) creates new tasks **from failed attempts** in the previous phase and adds an outcome reward model. Llama-3.1-8B rose from 4.8% to 42.4% on WebArena-Lite ([arXiv 2411.02337](https://arxiv.org/abs/2411.02337)).
- **Takeaway:** the curriculum for each craft should be generated from its **failure log**: every rejected asset spawns 2–3 easier, targeted drills (for example "coat collar only, match silhouette IoU ≥ 0.9").

### 1.9 Safety of self-evolving skills

**Skill misevolution** (Aug 2026): all 21 agent and evolution-method combinations wrote unsafe skills, and 15 carried harm into new sessions. Ranking by utility alone hides this. **SafeEvolve**, which checks skills at write time and at retrieval time, cut unsafe retrieval from 35.3% to 8.7% and harm from 21.3% to 4.0% at under 0.4 points of utility cost ([arXiv 2608.12851](https://arxiv.org/abs/2608.12851)). Daniel's SkillSpector scan for third-party skills should also run on **self-written skill diffs**.

---

## 2. Harness patterns for Claude Code

### 2.1 skill-creator's built-in eval loop (use it; it already exists)

Anthropic's `skill-creator` already implements most of what's needed ([SKILL.md](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)):
- `evals/evals.json` holds test prompts. Each case runs **with the skill and with a baseline** (no skill, or the **previous version** of the skill) in the same turn. Outputs go to `<skill>-workspace/iteration-N/`.
- `agents/grader.md` writes `grading.json`, and `aggregate_benchmark` writes `benchmark.json/.md` with pass rate, time and tokens. `agents/analyzer.md` flags **assertions that always pass** and flaky evals.
- `agents/comparator.md` runs a **blind A/B** between versions. This is the pairwise pattern from §4.
- `eval-viewer/generate_review.py` lets a **human** review the outputs, with feedback saved to `feedback.json`.
- Description tuning: 20 should-trigger and should-not-trigger queries, a 60/40 train/test split, 3 runs each, best description chosen on the **held-out** set.

### 2.2 TDD for skills (obra/superpowers `writing-skills`)

The rule is "no skill, and no skill edit, without a failing test first" ([writing-skills](https://raw.githubusercontent.com/obra/superpowers/main/skills/writing-skills/SKILL.md); repo ≈339k stars, MIT, [github](https://github.com/obra/superpowers)).
- RED: run pressure scenarios in subagents without the skill and record the rationalisations verbatim.
- GREEN: write the minimal skill.
- REFACTOR: add a rationalisation table and red flags.
- Run at least 5 repetitions per variant, always with a no-guidance control.

This is the right tool for **discipline skills** such as "never say matches without a score".

### 2.3 Hooks that force verification before "done"

Facts from the docs ([Claude Code hooks](https://code.claude.com/docs/en/hooks)):
- `Stop` and `SubagentStop` can **block stopping** with exit 2 (stderr is fed back to Claude) or with JSON `{"decision":"block","reason":...}`. The JSON form is safer when a script might be missing. `stop_hook_active` is used to avoid loops.
- `last_assistant_message` exposes the final text, so a hook can grep for "matches", "done", "1:1" or "looks good".
- `type: "prompt"` hooks run a single-turn LLM check (Haiku is possible). `type: "agent"` hooks (experimental) spawn a verifier with Read, Grep and Glob.
- `TaskCompleted` exit 2 **prevents a task being marked complete**. This is ideal for "no `passes:true` without a score file".
- There are 35 events, including `PostToolUse` (auto-render after a Blender edit) and `PreCompact` (save lessons before compaction).
- Memory and CLAUDE.md are **context, not enforcement**. To block something regardless of Claude's judgement, use a hook ([memory docs](https://code.claude.com/docs/en/memory)).

### 2.4 Critic subagents with fresh context, pairwise against the reference

- The critic must **not** see the builder's reasoning or self-assessment. It gets the reference frame, the candidate render at the **same camera**, the rubric, and 3–5 calibrated examples of Daniel's verdicts. The existing `concept-target-visual-gate` already states this. What's missing is **wiring** (a hook) and **calibration data**.
- **Pairwise beats absolute.** In MLLM-as-a-Judge, GPT-4V reached ≈78–79% human agreement on pair comparison but diverged from humans on scoring and batch ranking ([arXiv 2402.04788](https://arxiv.org/abs/2402.04788)). Ask "which of A and B is closer to the reference, and why", not "score 1–10". Run both orders (A/B and B/A) to cancel position bias, and treat disagreement between the orders as "Unknown".
- **One judge per dimension** (silhouette, proportion, colour, detail density, construction method), each isolated, following Anthropic's eval post. Gate them in order: a failed silhouette caps the verdict, as in the existing ladder.

### 2.5 Calibrated example bank of human verdicts

Store every Daniel verdict as `{reference_img, candidate_img, verdict, scores_per_dimension, his_words}`. Use 3–5 of them as few-shot examples, with full score breakdowns, the way Anthropic calibrated its evaluator ([harness-design](https://www.anthropic.com/engineering/harness-design-long-running-apps)). Hold out the rest to **measure the judge's TPR and TNR**. As criteria drift, grow the rubric from his comments ([EvalGen](https://arxiv.org/abs/2404.12272)).

### 2.6 Regression suites for skills

Following Anthropic's guidance: capability evals (low pass rate, the frontier) versus regression evals (≈100%, guarding against backsliding). Capability evals graduate into regression once they pass reliably. Track pass^3, not pass@1 ([demystifying evals](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)).

### 2.7 Memory hygiene and lessons gating

- `MEMORY.md` loads only its first **200 lines or 25KB**. CLAUDE.md should stay under 200 lines, and imports don't reduce context cost ([memory docs](https://code.claude.com/docs/en/memory)). Treat `MEMORY.md` as an index only.
- Use ACE-style **delta updates**: itemised bullets with id, helpful and harmful counters, and source. Never rewrite a whole file, to avoid context collapse ([ACE](https://arxiv.org/abs/2510.04618)). Use ExpeL-style votes: a lesson that is downvoted twice gets deleted ([ExpeL](https://arxiv.org/abs/2308.10144)).
- **Gate:** a lesson is promoted from `lessons/inbox.md` into a SKILL.md only if (a) it came from a scored attempt, (b) re-running the relevant eval with the lesson improves the score versus without it (EvoSkill's held-out rule), and (c) a safety scan of the diff passes (SafeEvolve).

---

## 3. Tools, repos and frameworks

Star counts as shown on GitHub on 2026-12-15. "n/c" means not checked this session.

| Tool | URL | Stars | Licence | Use for Daniel |
|---|---|---|---|---|
| promptfoo | https://github.com/promptfoo/promptfoo | 28.5k | MIT | YAML eval suites with `llm-rubric` model-graded assertions (feature known from the docs; not shown on the repo page **[unverified]**). Good for skill regression in CI. |
| inspect_ai (UK AISI) | https://github.com/UKGovernmentBEIS/inspect_ai | 3.5k | MIT | Rigorous agentic evals with sandboxes and multi-turn tool use |
| DeepEval | https://github.com/confident-ai/deepeval | 20.3k | Apache-2.0 | Pytest-style; **G-Eval** custom-criteria judge; multimodal metrics (Image Coherence, Image Reference, Text-to-Image) |
| Braintrust autoevals | https://github.com/braintrustdata/autoevals | 1.1k | MIT | Lightweight scorer library |
| anthropics/skills (incl. skill-creator) | https://github.com/anthropics/skills | 208.5k | Apache-2.0 for many skills (per README) | The eval and benchmark loop in §2.1 |
| obra/superpowers | https://github.com/obra/superpowers | ≈339k | MIT | `writing-skills` TDD for skills; skill evals via the "Quorum" harness (superpowers-evals) |
| GEPA | https://github.com/gepa-ai/gepa | 7.9k | MIT | `optimize_anything` + Claude Code plugin to evolve SKILL.md text against an evaluator |
| OpenEvolve | https://github.com/algorithmicsuperintelligence/openevolve | ≈8.0k | Apache-2.0 | AlphaEvolve-style evolution of scorer code or procedural generators |
| Voyager | https://github.com/minedojo/voyager | n/c | n/c | Reference design for a code skill library + curriculum |
| OpenCUA | https://github.com/xlang-ai/OpenCUA | n/c | n/c | CUA data, tools and models |
| Agent S | `simular-ai/Agent-S` (per [arXiv 2504.00906](https://arxiv.org/abs/2504.00906)) | n/c | n/c | Grounding and hierarchical planning ideas |
| GPTEval3D | https://github.com/3dtopia/gpteval3d | n/c | n/c | Pairwise VLM judge → Elo for 3D assets |
| DreamSim | https://github.com/ssnl/dreamsim (the page showed 1 star; possibly a mirror, so confirm the canonical repo **[unverified]**) | ? | ? | Perceptual similarity metric (§4) |
| HPSv3 | https://huggingface.co/MizzenAI/HPSv3 | – | – | Human-preference scorer for images |
| Awesome-Self-Evolving-Agents | https://github.com/EvoAgentX/Awesome-Self-Evolving-Agents | 2.5k | MIT | Paper list for survey arXiv 2508.07407 |
| awesome-claude-code | https://github.com/hesreallyhim/awesome-claude-code | 60.1k | n/c | Skills, hooks and agents catalogue |
| awesome-claude-skills | https://github.com/travisvn/awesome-claude-skills | 16.1k | n/c | Skills catalogue |

All third-party skills and plugins need a SkillSpector scan before install (Daniel's rule). Nothing was installed for this note.

---

## 4. Visual crafts: metrics, VLM judges, reliability, calibration

### 4.1 Reference-based similarity (render versus tutorial frame)

On the NIGHTS benchmark, 2AFC agreement with human similarity judgements was ([DreamSim, NeurIPS 2023, arXiv 2306.09344 Table 5](https://arxiv.org/html/2306.09344v3)):

| Metric | Agreement |
|---|---|
| PSNR | 57.1 |
| SSIM | 57.3 |
| LPIPS | 70.7 |
| CLIP | 81.8–83.1 |
| DISTS | 86.0 |
| DINO | 88.6–90.1 |
| **DreamSim** | **96.2** |

Takeaways:
- **PSNR and SSIM are close to chance** for human-perceived similarity, so don't use them as a "match" score.
- **DreamSim**, or DINO cosine as a fallback, is the best single off-the-shelf "does it look like the reference" number. An independent study also ranked DreamSim first ([arXiv 2406.08482](https://arxiv.org/pdf/2406.08482)).
- Caveat: these metrics are holistic and not adversarially robust ([arXiv 2502.11725](https://arxiv.org/pdf/2502.11725)). Combine them with **structural** checks.

The structural checks for modelling and clothing follows are:
- silhouette IoU and per-colour-region IoU at a matched camera;
- edge and contour Chamfer distance;
- palette ΔE2000 share;
- part count and proportion ratios. These are deterministic code graders, which is what Anthropic recommends first.

### 4.2 Preference and quality scorers with no reference

On HPDv3, preference accuracy was ImageReward 58.6%, PickScore 65.6%, HPSv2 65.3% and **HPSv3 76.9%**. These numbers are self-reported by the HPSv3 authors ([HPSv3 README](https://huggingface.co/MizzenAI/HPSv3/blob/main/README.md), [arXiv 2508.03789](https://arxiv.org/pdf/2508.03789)). An independent 2026 study found ImageReward the least reliable optimisation target ([arXiv 2606.05478](https://arxiv.org/pdf/2606.05478)). These scorers are trained on photoreal and illustrative T2I output. **They are not calibrated for stylised Roblox low-poly**, so use them only as weak signals.

### 4.3 VLM judges: how reliable

| Benchmark | Result |
|---|---|
| MLLM-as-a-Judge | GPT-4V **≈78–79%** human agreement on *pairwise*; worse on absolute scores and ranking; prefers longer answers ([arXiv 2402.04788](https://arxiv.org/abs/2402.04788)) |
| VL-RewardBench | GPT-4o **65.4%**; Claude 3.5 Sonnet ≈55% (secondary source, **[verify]**) ([arXiv 2411.17451](https://arxiv.org/abs/2411.17451)) |
| Multimodal RewardBench | best models (Gemini 1.5 Pro, Claude 3.5 Sonnet) **≈72%** ([arXiv 2502.14191](https://arxiv.org/abs/2502.14191)) |
| GPTEval3D (CVPR 2024) | pairwise GPT-4V comparisons of 3D assets → Elo; "strongly aligns" with humans. Kendall τ not retrieved **[unverified]** ([arXiv 2401.04092](https://arxiv.org/abs/2401.04092)) |
| 3DGen-Bench | trained 3DGen-Score/Eval match or beat GPT-4V ([arXiv 2503.21745](https://arxiv.org/html/2503.21745v2)) |

Known weaknesses of VLM judges:
- They miss fine detail and aesthetics. GPT-4o overrated a blurred image ([AUTORATER, WACVW 2026](https://openaccess.thecvf.com/content/WACV2026W/WVAQ/papers/V._Vision_Language_Models_Learn_to_Assess_Images_with_Specialists_WACVW_2026_paper.pdf)).
- Small-target perception is poor ([FineSightBench](https://www.alphaxiv.org/abs/2606.07861)).
- Spatial and multi-view reasoning is poor ([arXiv 2503.19707](https://arxiv.org/pdf/2503.19707)).

**Practical reading:** an uncalibrated VLM judge is right roughly 55–80% of the time on pairwise visual preference, and worse on absolute scores. That is why "looks like it matches" from the builder is nearly worthless. The fixes:
1. Code metrics first.
2. A pairwise, fresh-context, per-dimension judge.
3. **Crops and zooms** of the detail regions, so the judge isn't asked to spot small things in a full frame.
4. Calibration on Daniel's labels.
5. Daniel stays the final gate until the judge's measured TNR is high.

### 4.4 Calibrating a judge on a small set of Daniel's ratings (recipe)

1. **Collect 40–60 labelled items per craft.** Start with the existing rejections: GPO coat, M8 car, the Studio cars, UI and VFX attempts. Make them pairwise (candidate versus reference, or v1 versus v2) with Daniel's verdict and his words. Include passes too; a one-sided set trains a judge that always says fail.
2. **Split** them 30% few-shot pool, 70% test. Write the rubric from his words (criteria drift means it is *discovered*, not invented).
3. **Run the judge** on the test set in both A/B orders, with an "Unknown" option. Compute TPR (good work passed), **TNR (bad work failed)**, Cohen's κ against Daniel, and order consistency.
4. **Tune** the rubric wording, the few-shot examples, the crop strategy and the per-dimension split. Re-measure on the **same** test set and stop when TNR ≥ 0.85 and κ ≥ 0.6. These are suggested thresholds; κ 0.6 is conventionally "substantial" agreement.
5. **Freeze** the judge version (git tag). Each new Daniel verdict is appended to the test set. Re-measure monthly. If agreement drops, the judge is stale (criteria drift), so re-tune.
6. **Combine:** final pass = all code gates pass, AND the judge prefers the candidate (or rates it ≥ threshold) on every gated dimension, AND, until the judge is proven, Daniel's thumbs-up.

---

## 5. TOP 15 actions, ranked by impact

Each action says what to build and how to tell whether it worked. Paths are proposals.

**1. "No-claim-without-score" Stop hook.**
- Build: a `Stop` and `SubagentStop` command hook (`~/.claude/hooks/require_score.py`). If `last_assistant_message` contains matches, 1:1, done, looks good, finished, or similar, *and* the turn touched Blender, Krita, Studio or render files, the hook requires a fresh `scores/<task>/<step>.json` newer than the last edit. Otherwise it returns `decision:block` with the reason "attach a scorer result and critic verdict". Respect `stop_hook_active` ([hooks](https://code.claude.com/docs/en/hooks)).
- Measure: count Daniel's "this is trash after you said it matches" incidents per week (from transcripts). Target 0. Also log how often the hook blocks.

**2. Per-craft code scorers ("verifier first").**
- Build: `tools/scorers/render_score.py`, covering camera solve, silhouette IoU, per-colour-region IoU, DreamSim or DINO cosine, palette ΔE2000 share, and proportion ratios. Add `anim_score.py` (foot slide, ground contact, loop seam, joint limits), `vfx_score.py` (alpha falloff, loop seam) and `audio_score.py` (LUFS, true peak, spectral centroid against the reference). Expose them as one MCP server (the Alita pattern) so every session calls the same tool.
- Measure: on Daniel's labelled set, a scorer threshold should separate his pass and fail items (report AUC; target ≥ 0.8). DreamSim/DINO should beat SSIM there, as on NIGHTS.

**3. Daniel verdict bank.**
- Build: `brain/verdicts/<craft>/<id>/{ref.png, cand.png, verdict.json}`, holding verdict, dimension scores, his quote, date and skill version. Add a `/verdict` slash command so he can log one in five seconds from a screenshot. Backfill from the GPO coat, M8 and car-lot history.
- Measure: number of labelled items per craft. At least 40 is needed before step 5 can be trusted.

**4. Fresh-context critic subagent, pairwise, one judge per dimension.**
- Build: `.claude/agents/visual-critic.md`. It has no access to the builder transcript. Inputs are the reference, the candidate, crops of the detail regions and the rubric. It runs both A/B orders, may answer "Unknown", and uses 3–5 few-shot examples from the verdict bank. Wire it into `concept-target-visual-gate` and into hook 1 as the required second signal.
- Measure: TPR, TNR and κ against the held-out verdicts. Target TNR ≥ 0.85.

**5. Judge calibration script and monthly re-check.**
- Build: `tools/judge_calibrate.py`, which runs the critic over the verdict test split, prints TPR, TNR, κ and order consistency, and writes `judges/<craft>/vN.json`. Git-tag frozen judge versions.
- Measure: the metrics stay above threshold month over month. A drop triggers a re-tune.

**6. JSON step list + `passes` contract for every tutorial follow and build.**
- Build: following Anthropic's feature-list pattern, `follow/<tutorial>/steps.json` with time range, expected frame, scorer thresholds and `passes:false`. A `TaskCompleted` and `PreToolUse` hook rejects any edit to the thresholds or the step text and allows only `passes` flips that have a matching score file ([long-running harness](https://anthropic.com/engineering/effective-harnesses-for-long-running-agents)).
- Measure: the share of steps whose `passes:true` survives Daniel's spot-check (target ≥ 90%). Zero threshold edits in git history.

**7. Sprint contract before every build.**
- Build: a `contract.md` that the planner writes and the critic approves *before* generation. It holds the deliverable, the camera angles, the metrics and thresholds, and the Avoid list ([harness design](https://www.anthropic.com/engineering/harness-design-long-running-apps)). It lives in the existing visual-gate skill.
- Measure: fewer rework rounds per asset and less scope argument afterwards.

**8. skill-creator evals for the top 8 craft skills.**
- Build: `evals/evals.json` with 5–10 real prompts each for blender-clothing, blender-hardsurface, blender-animation/r6, roblox-vfx, roblox-ui-styles, roblox-pet-modelling, roblox-build-polished-structures and audio-design. Assertions are code-checkable, using the scorers from action 2. Run each with the skill against the previous version, plus a blind comparator ([skill-creator](https://raw.githubusercontent.com/anthropics/skills/main/skills/skill-creator/SKILL.md)).
- Measure: `benchmark.json` pass rate per skill version, kept in git. No version is merged if it scores lower.

**9. Lessons gate (ACE + ExpeL + EvoSkill).**
- Build: `brain/lessons/inbox.md` holds itemised bullets with id, source task, helpful and harmful counts, and the evidence score delta. A Reflector subagent proposes deltas after each scored job. A Curator promotes a bullet into a SKILL.md only if the skill's eval improves with the bullet compared with without it. Delta edits only; whole-file rewrites are forbidden.
- Measure: skill eval scores rise monotonically across versions. SKILL.md stays under 500 lines. Lessons with harmful counts of 2 or more are removed.

**10. Failure-driven curriculum.**
- Build: every rejected asset auto-generates 2–3 narrow drills, for example "collar silhouette only, IoU ≥ 0.9" (the WebRL pattern, [arXiv 2411.02337](https://arxiv.org/abs/2411.02337)). They go into `curriculum/<craft>.json` and run nightly or on `/goal`.
- Measure: drill pass rate over time, and transfer, meaning full-asset scores rise after drills.

**11. Regression suite plus pass^3.**
- Build: capability evals that pass reliably graduate into `evals/regression/`. A weekly scheduled task runs all regression evals 3 times each and reports pass^3 ([demystifying evals](https://anthropic.com/engineering/demystifying-evals-for-ai-agents)).
- Measure: regression pass^3 ≥ 95%. Any drop is bisected to a skill commit.

**12. Evolve the best-instrumented skill with GEPA.**
- Build: once a skill has 20 or more scored evals, run `gepa-optimize-anything` on its SKILL.md text with the eval as the evaluator, keeping an archive of variants (the DGM lesson: don't only mutate the latest). Scan first.
- Measure: held-out eval improvement compared with the hand-written version, at equal tokens.

**13. Safety and quality scan on self-written skill diffs.**
- Build: a `PostToolUse` hook on writes under `~/.claude/skills/**` runs SkillSpector plus a "would this step be harmful if replayed in another context?" prompt hook, following SafeEvolve ([arXiv 2608.12851](https://arxiv.org/abs/2608.12851)).
- Measure: unsafe or garbage additions caught, and zero destructive commands in skills.

**14. Memory hygiene pass.**
- Build: `MEMORY.md` as an index only, kept well under 200 lines and 25KB. Topic files hold the detail. A monthly `consolidate-memory` run. A `PreCompact` hook writes pending lessons to the inbox so they survive compaction ([memory docs](https://code.claude.com/docs/en/memory)).
- Measure: MEMORY.md line count, and the number of repeated corrections from Daniel for the same issue (target: none twice).

**15. Video → structured reference pipeline.**
- Build: extend `vidqueue.py` to emit, per tutorial step, the **reference frame + camera estimate + expected-state description**, which feed the step list (action 6) and the scorer (action 2). This uses video the way Watch & Learn and VideoAgentTrek do, as **trajectory and verification data**, not just text ([arXiv 2510.04673](https://arxiv.org/pdf/2510.04673), [VideoAgentTrek](https://videoagenttrek.github.io/)).
- Measure: the share of tutorial steps with an auto-extracted reference frame and the scorer able to run (target ≥ 80%).

### What "it worked" looks like overall

| Measure | Target |
|---|---|
| Daniel's rejection rate on work the agent reported as done | trending down month over month |
| Calibrated judge TNR against Daniel | ≥ 0.85 |
| Skill benchmark scores in git | monotonic up |
| Same correction from Daniel twice | zero |

If the judge's agreement with Daniel never reaches the threshold for a craft, the honest outcome is to keep Daniel as the gate for that craft and say so. Don't lower the bar.

---

### Gaps and follow-ups
- Not re-checked because the search budget ran out: TongUI, OS-Copilot/FRIDAY, UFO2, the GPTEval3D Kendall τ, VL-RewardBench Claude figures, and the canonical DreamSim repo and stars.
- No published human-agreement data exists for VLM judges on **stylised low-poly or Roblox** assets. Daniel's verdict bank would be the first such dataset, so calibrate locally and don't trust general benchmarks.
