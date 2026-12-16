---
title: New tools, MCPs, skills, repos and models for a Claude game-dev agent (Roblox, Blender 5.3, Krita, Figma, ffmpeg, audio)
date: 2026-12-16
topic: deep_dive/12
scope: roughly Sep-Dec 2026 releases and trends, plus a few older items that are still the best option
constraints: 8 GB VRAM laptop, Windows 11, nothing installed or run during research
method: web search plus a few repo page fetches; claims without a primary page are tagged [unverified]
status: research only, nothing installed
---

# 1. Summary and caveats

Nothing in this file was installed, downloaded or executed. Every claim has a URL. Where only an aggregator or a search snippet supported a claim, it is tagged [unverified]. Star counts were only readable on some pages; "not visible" means the page did not show it.

Honest framing on dates: several of the best items are older than three months (UniRig mid-2025, SAM 3D Nov 2025, Wan 2.2 2025). I include them only where they are still the most practical option for 8 GB VRAM. The things that genuinely are recent: Stable Audio 3 (May 2026), NVIDIA Kimodo (March 2026), TRELLIS.2 (early 2026), and the 2026 agent-harness papers (RHO, AHE, skill libraries).

Three findings matter more than any single tool:

1. Official Roblox has shifted. The Roblox-maintained `studio-rust-mcp-server` repo was archived on 2026-04-03 in favour of the MCP server built into Studio ([releases page](https://github.com/Roblox/studio-rust-mcp-server/releases), [docs](https://create.roblox.com/docs/studio/mcp)). The user already runs the official one, so this just confirms the setup is current.
2. Agent skills are an active malware vector. Snyk's ToxicSkills study found prompt injection in 36% of skills it scanned ([Snyk](https://snyk.io/blog/toxicskills-malicious-ai-agent-skills-clawhub/)); the Cloud Security Alliance notes a coordinated ClawHub campaign (341 confirmed malicious entries per Koi Security) and two Claude Code CVEs (CVE-2025-59536 SessionStart hook RCE, CVE-2026-21852 malicious ANTHROPIC_BASE_URL) ([CSA](https://labs.cloudsecurityalliance.org/research/briefing-csa-research-note-skill-md-agent-context-poisoning/)). An academic report found scanners detect prompt injection poorly on real marketplaces (0.0% on curated top skills, 2.6% on the full ClawHub, 91% on confirmed-malicious samples) ([arXiv 2605.28588](https://arxiv.org/html/2605.28588)). So SkillSpector is necessary but not sufficient: also read every SKILL.md and every hook by eye.
3. 8 GB VRAM rules out most "headline" 3D models locally. Hunyuan3D 2.1 and TRELLIS.2 want 16 GB or more. The practical local wins are UniRig (8 GB), small audio models, Wan 2.2 5B GGUF, and CHORD-style material estimation. Everything else should be tried through a hosted demo or API, and that has privacy/key implications.

# 2. Ranked candidates, by category

Ranking logic: value for effort on an 8 GB laptop, then risk. Rank numbers are within the whole list; the top 10 is at the end.

## 2.1 MCP servers and skills for Blender / 3D

### A. 6xvl/blender-mcp (270-tool Blender MCP fork)
- URL: https://github.com/6xvl/blender-mcp
- Stars/age: 8 stars, 2 forks, 8 commits; last commit date not visible. Very young and tiny community.
- Licence: MIT (page).
- What: about 270 tools covering rigging, weight painting, UV unwrap, render and export; fork of the original ahujasid server. Overlaps with the already-installed Blender MCP, so the only reason to look is the rig/UV tool breadth.
- Risk: HIGH. The installer is a one-line script piped from raw.githubusercontent.com that installs `uv` from astral.sh, then overwrites the installed `server.py` of the upstream `blender-mcp` package. On every Blender startup the add-on fetches a VERSION file from the repo's main branch and, if it differs, replaces `blender_mcp_addon.py` and `server.py` with no opt-out by default (disable with `_BM_AUTOUPDATE_REPO = ""`). That is a live auto-update remote-code channel controlled by one account. Page: https://github.com/6xvl/blender-mcp
- Install effort: low, but I would not. Verdict: do not install; if the tool breadth is wanted, copy the specific ideas (rig/UV helpers) into our own blender-* skills instead.

### B. BlenderMCP Pro (paid add-on)
- URL: https://superhivemarket.com/products/blendermcp-pro
- Stars: n/a (paid marketplace). Version 2.0.2 listed.
- Licence: commercial.
- What: 70+ tools for mesh cleanup, UV unwrapping, rigging, weight painting, plus UV coverage stats.
- Risk: closed source, so cannot be audited; costs money. Source: same URL.
- Install effort: low. Verdict: skip, the local blender-retopology-uv, blender-character-rigging skills already cover the same ground with auditable code.

### C. shirshovdim/retopoflow_blender_mcp
- URL: https://lobehub.com/mcp/shirshovdim-retopoflow_blender_mcp (listing); mirror at https://glama.ai/mcp/servers/@ShirshovDIM/retopoflow_blender_mcp/tree/78358fedc1d6d47808d380d331e176370b479c59
- Stars/age/licence: not visible.
- What: retopology tools (RetopoFlow-driven) behind an MCP. Requires Blender 3.0+ and Python 3.10+ per listing, so it was not written for 5.x. [unverified Blender 5.3 compatibility]
- Risk: unknown maintainer, RetopoFlow is a separate paid/GPL add-on.
- Verdict: low priority, our own blender-retopology-uv skill with Quadriflow is enough.

### D. Blender Copilot MCP Server (Glama listing)
- URL: https://glama.ai/mcp/servers/cn95yk88gw
- What: humanoid armature plus auto-weight, UV (LSCM, pack islands), retopo from high-poly; appears VRChat-avatar oriented. Stars/licence not visible.
- Warning on the same listing: `pip install blender-mcp` installs an unrelated third-party package, a typosquat-style risk. Source: https://glama.ai/mcp/servers/cn95yk88gw
- Verdict: reference only.

### E. UniRig (auto-rig, skeleton plus skin weights)
- URL: https://github.com/VAST-AI-Research/UniRig
- Stars: 2.6k, 261 forks (page). Released 2025 (SIGGRAPH 2025, [paper](https://arxiv.org/html/2504.12451)); a successor, SkinTokens, is announced in the README.
- Licence: MIT.
- VRAM: README says CUDA GPU with at least 8 GB for generation; training skin model needs 60 GB. Fits the laptop for inference only.
- What: predicts a skeleton and skinning weights for arbitrary meshes; includes a Blender add-on (modified VRM-Addon) for VRM import/export.
- Risk: runs local Python/CUDA. Downloads weights from Hugging Face. spconv and flash_attn installs may fail; Windows support not stated in the README. Could use WSL. No keys. Page: https://github.com/VAST-AI-Research/UniRig
- Install effort: HIGH on Windows (conda, CUDA wheels). Value: high for organic creatures; for blocky Roblox pets our petlib already rigs better by hand. Verdict: worth a trial for hybrid-creature work only.

### F. Puppeteer (ByteDance Seed), Rigel3D, AniGen
- URLs: https://arxiv.org/html/2508.10898v1 (Puppeteer), https://arxiv.org/html/2605.13129 (Rigel3D, May 2026), https://arxiv.org/html/2602.12740v1 (SPRig, mesh-sequence rigging).
- Code release/licence not confirmed in anything I read. [unverified] Papers only; watch, do not plan around.

## 2.2 Roblox and community skill collections

### G. brockmartin/roblox-game-skill
- URL: https://github.com/brockmartin/roblox-game-skill
- Stars: 626, 83 forks, only 3 commits (page). Licence: not shown on the page. Last update not shown.
- What: SKILL.md router, 16 reference docs, 7 game templates, 7 workflows, about 31 files and 30k lines, mostly Markdown with embedded Luau. It can drive the two MCP servers we already use (boshyxd/robloxstudio-mcp and Roblox/studio-rust-mcp-server), without bundling them.
- Risk: moderate. Pure text, no scripts or hooks visible on the page, but 30k lines of instructions is a large prompt-injection surface and 3 commits means it was dumped in bulk. Missing licence means we should mine ideas, not copy files. It also references the archived Roblox repo, so parts are probably dated. [unverified staleness]
- Install effort: trivial copy. Verdict: scan with SkillSpector, read templates, harvest only what beats our roblox-sauce and roblox-dev-skill.

### H. gamedev-skills/awesome-gamedev-agent-skills (roblox-luau)
- URL: https://claudemarketplaces.com/skills/gamedev-skills/awesome-gamedev-agent-skills/roblox-luau and https://claudeskills.info/skills/gamedev-skills/awesome-gamedev-agent-skills/roblox-luau/
- Already installed in part (the 14 gamedev-skills). The roblox-luau one is Apache-2.0 per an aggregator; install command `npx skills add gamedev-skills/awesome-gamedev-agent-skills --skill roblox-luau`. Star counts conflict wildly across aggregators (9.3k, 8k, 375), so treat popularity as unreliable. Source: https://skillselion.com/game-dev/roblox
- Verdict: check whether roblox-luau was in the 14 reviewed; if not, scan and compare against our roblox-luau skill.

### I. tabooharmony/roblox-brain
- URL: https://cdn.jsdelivr.net/gh/tabooharmony/roblox-brain@main/README.md
- Stars/licence: not visible. Appears to be a Roblox knowledge-base style repo. I did not open the contents. [unverified]
- Verdict: scan before reading; low priority.

### J. nonlooped/roblox-suite, dig1t/skills (luau-best-practices), stackfox-labs/luau-skills
- URLs: via https://skillselion.com/guides/roblox-skills-claude-code and https://skillselion.com/skills/stackfox-labs/luau-skills
- Small skill packs (stackfox has 9 skills). Stars/licence not visible; nonlooped details not verified. [unverified]
- Verdict: mine ideas only.

### K. rbxdev-ls (Luau language server plus VS Code extension plus MCP)
- URL: https://awesome.ecosyste.ms/projects/github.com%2F0neshot101%2Frbxdev-ls
- MIT, created 2026-02-27 (listing). Bundles an MCP server; stars not visible.
- Risk: three components from one new author; runs local servers. Verdict: our stack already has Luau LSP via sourcemaps (https://docsearch.algolia.com/mcp/docs/repo/johnnymorganz/luau-lsp), so low priority.

### L. Other community Roblox MCPs
- Chrrxs/robloxstudio-mcp (179 stars, a fork of the robloxstudio-mcp we already run): https://github.com/Chrrxs/robloxstudio-mcp
- weppy-roblox-mcp: https://github.com/hope1026/weppy-roblox-mcp ; jadonbp/studioforge: https://github.com/jadonbp/studioforge ; BloxForge: https://raw.githubusercontent.com/princeofscale/bloxforge/HEAD/README.md ; RbxSync: https://glama.ai/mcp/servers/Smokestack-Games/rbxsync
- All are alternatives to what is already installed. Forks of an installed MCP are a classic supply-chain pattern (same name, different owner). Verdict: do not install; do not swap in forks.

### M. Aggregator lists
- https://github.com/travisvn/awesome-claude-skills and https://github.com/jqueryscript/awesome-claude-code are curated discovery lists; https://github.com/youcisla/Skills claims 1,372+ skills in one bundle. A 1,000-skill dump is exactly what scanners miss; do not bulk-install. Source for the bundle's claim: its own page.

## 2.3 3D / mesh AI models (open weights)

### N. TRELLIS.2 (Microsoft)
- URLs: https://huggingface.co/microsoft/TRELLIS.2-4B , https://microsoft.github.io/TRELLIS.2
- 4B parameters, output up to 1536 cubed PBR-textured assets. Licence MIT for code and weights, but nvdiffrast / nvdiffrec dependencies carry the NVIDIA Source Code License which restricts to research or evaluation, so commercial use is unclear ([cgworld](https://cgworld.jp/flashnews/01-202601-TRELLIS2.html)).
- VRAM: sources conflict. 24 GB minimum per [Webkul](https://webkul.com/blog/?p=522321); 16 GB at 512 cubed and 40 GB for 1024 cubed per [Codesota](https://www.codesota.com/news/trellis-2-3d-generation). A ComfyUI wrapper claimed to run on 8 GB per cgworld, unverified. There is a stableprojectorz fork ([IgorAherne](https://github.com/IgorAherne/TRELLIS.2-stableprojectorz)); third-party forks carry supply-chain risk.
- Risk: heavy dependencies, CUDA builds, Linux-first. Verdict: not for this laptop; try in a hosted space.

### O. Hunyuan3D 2.1 / 2.0 (Tencent)
- URLs: https://github.com/Tencent-Hunyuan/Hunyuan3D-2.1 , https://github.com/Tencent/Hunyuan3D-2 , https://arxiv.org/abs/2506.16504 (2.5 report)
- 2.1: open weights with PBR, README needs 10 GB for shape, 21 GB for texture, 29 GB for both. 2.0: 6 GB shape only, 16 GB with texture. Weights under the Tencent community licence ([NOTICE](https://huggingface.co/tencent/Hunyuan3D-2/blob/main/NOTICE)); an aggregator says it excludes the EU, UK and South Korea [unverified]. 2.5 and 3.x appear API-only [unverified, aggregator: https://www.claudemarket.ai/skills/calesthio/generative-media-skills/tencent-hunyuan3d].
- Verdict: 2.0 shape-only (6 GB) is the one thing here that fits; the licence region clause matters if shipping commercially.

### P. SAM 3D Objects and SAM 3D Body (Meta)
- URLs: https://ai.meta.com/blog/sam-3d/ , https://huggingface.co/facebook/sam-3d-objects
- Released 2025-11-19, custom SAM Licence: royalty-free, commercial use allowed, gated download, trade-control conditions ([Roboflow](https://roboflow.com/model-licenses/segment-anything-3), [DeepLearning.AI](https://www.deeplearning.ai/the-batch/metas-sam-3-image-segmentation-suite-analyzes-and-creates-3d-bodies-and-other-objects)). VRAM not found. [unverified] Note the existing SAM entry in the reviewed list is a different generation.
- Risk: gated HF login; MLX third-party ports exist (https://huggingface.co/appautomaton/sam-3d-objects-mlx) that are unneeded on Windows.
- Verdict: worth a look for single-image-to-mesh reference reconstruction once VRAM is confirmed.

### Q. Stable Fast 3D / SPAR3D
- My search returned nothing on these; I cannot rank them. [unverified]. Check https://huggingface.co/stabilityai before relying on memory.

## 2.4 Texture, PBR, sprite and video

### R. Ubisoft CHORD (PBR material estimation, open weights)
- URL: https://www.ubisoft.com/en-us/studio/laforge/news/1i3YOvQX2iArLlScBPqBZs/generative-base-material-an-open-source-prototype-for-pbr-material-estimation-debuting-at-siggraph-asia-2025
- Takes a texture image and outputs base colour, normal, height, roughness, metalness; trained on MatSynth (about 5,700 PBR materials); ComfyUI custom nodes released. Licence and VRAM not stated in the post. [unverified] The seamless generation stage is separate and may not be open.
- Risk: ComfyUI custom nodes run arbitrary Python; scan. Verdict: very good fit for our blender-texturing workflow (take a painted albedo, derive maps).

### S. MatForger (gvecchio)
- URL: https://huggingface.co/gvecchio/MatForger/raw/main/README.md
- Tileable PBR diffusion with a memory-saving patched option. OpenRAIL, research purposes: not for a commercial Roblox game. Verdict: reference only.

### T. PATINA (fal.ai)
- URL: https://blog.fal.ai/introducing-patina , nodes at https://docs.comfy.org/built-in-nodes/PatinaMaterialNode
- Hosted seamless PBR material service inspired by CHORD. Needs a fal API key; open-weight status unclear. [unverified]

### U. Wan 2.2 5B GGUF and LTX-2 (video, for animation references and sprite sheets)
- URLs: https://recapio.com/digest/wan-2-2-setup-in-comfyui-with-gguf-and-lightx2v-8gb-vram-by-aidea-lab , https://huggingface.co/unsloth/LTX-2-GGUF , https://vast.ai/article/wan-2-2-vs-ltx-2-which-ai-video-model-should-you-use
- Wan 2.2 5B TI2V is Apache 2.0 and a Q4_K_M GGUF needs about 6 GB; community says 8 GB works with Q4 and offloading. LTX-2 open weights (CES 2026) can run on 8 GB only with 64 GB+ system RAM, per mixed community reports; GGUFs are unofficial, licence is the LTX-2 Community License. Wan 2.5 open-weight status not found. [unverified]
- Risk: ComfyUI custom nodes plus large unofficial GGUF files from random accounts (pickle/unsafe-format risk; prefer safetensors/GGUF from known publishers).
- Verdict: Wan 2.2 5B is the only one I would try locally; the user already plans Kling for anime.

### V. Motion generation: NVIDIA Kimodo and ARDY
- URLs: https://rits.shanghai.nyu.edu/ai/nvidia-releases-kimodo-controllable-text-to-motion-for-characters-and-humanoid-robots/ , https://github.com/liylo/ardy , https://arxiv.org/pdf/2603.18623
- Kimodo (2026-03-16): text plus keyframe constraints to 3D human/humanoid motion, 7 checkpoints (SOMA, Unitree G1, SMPL-X). Code Apache-2.0; weights under NVIDIA Open Model Licence or NVIDIA R&D Licence by checkpoint, so SMPL-X may be non-commercial. VRAM unverified. ARDY: interactive autoregressive version, NVIDIA Open Model Licence, listed July 2026.
- Others: MotionRelay (MIT code, CC BY-NC 4.0 weights) https://huggingface.co/vvamanda/MotionRelay ; TRACE (Apache-2.0 project weights) https://huggingface.co/kangzejian/TRACE ; Tencent HY-Motion 1.0 (licence not confirmed) [unverified].
- Fit: output is SMPL-style or humanoid skeletons, which means retargeting to R15 or custom Roblox rigs in Blender; the existing blender-animation skill can do that step. Useful for R15, not for blocky R6 pets. Verdict: promising, check VRAM first.

## 2.5 Audio

### W. Stable Audio 3 (May 2026)
- URLs: https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models , https://the-decoder.com/stability-ai-launches-stable-audio-3-0-with-up-to-six-minute-tracks-and-open-weights/ , https://gigazine.net/news/20260522-stable-audio-3/
- Four variants; three open-weight on Hugging Face: small-music, small-sfx, medium. Large is API/enterprise only. Small SFX targets on-device sound effects on phones and consumer laptops. Licence: Stability AI Community Licence (free under a revenue threshold; exact threshold not checked) [unverified threshold]. VRAM not stated in what I read. [unverified]
- Risk: gated HF download, licence revenue clause for a monetised Roblox studio. Verdict: the best new fit for game SFX; highest-value audio item. The earlier Stable Audio Open Small (341M, https://huggingface.co/stabilityai/stable-audio-open-small) is the fallback; avoid the ungated third-party rehost (https://huggingface.co/joeriben/stable-audio-open-small) unless hashes are checked.

### X. MOSS-SoundEffect v2.0 (OpenMOSS)
- Apache-2.0, 48 kHz SFX and ambience, per the search summary. URL not captured in my results; find it via https://huggingface.co/OpenMOSS-Team . [unverified]

### Y. HunyuanVideo-Foley, MMAudio
- No usable results from my search. [unverified] Skip until checked.

## 2.6 Video editing and ffmpeg

### Z. ffmpeg-based MCP servers
- mcp-video (82 tools, needs ffmpeg): https://pypi.org/project/mcp-video/1.0.0/
- PedroMarianoAlmeida/ffmpeg-mcp (npm `ffmpeg-mcp-server`, includes a raw FFmpeg command tool, last update 2025-12-19): https://socket.dev/npm/package/ffmpeg-mcp-server
- conneroisu/vfx-mcp: https://mcpservers.org/servers/conneroisu/vfx-mcp ; Kush36Agrawal Video_Editor_MCP: https://mcpservers.org/servers/Kush36Agrawal/Video_Editor_MCP
- FFmpeg Micro MCP: hosted cloud API, needs public video URLs and an API key; this would upload private footage: https://dev.to/javidjamae/build-an-ai-video-editing-agent-with-claude-and-ffmpeg-micro-mcp-4915
- Stars/licences not visible. A raw-command tool inside an MCP is the main risk (arbitrary command execution on the host with prompt-injected arguments). Verdict: unnecessary. Claude can already call ffmpeg through Bash and we have blender-video-editing; an MCP adds attack surface for no capability. Do not install any of these.

## 2.7 Krita, Figma, UI and 2D animation

My searches did not surface anything new and credible for these in the window. The already-installed Krita and Figma MCPs cover the field; I did not find a rival I would recommend. [unverified absence, not a proof]. Krita's own MCP lists `find_skills` and `use_skill` tools (see the Krita tool list in the environment), so skill-style packs there are discoverable in-tool.

# 3. Agent-harness ideas that moved real benchmarks (2026)

All are papers; I did not see code links in the search results, so adoption means copying the idea, not installing a repo.

1. Retrospective Harness Optimization (RHO), arXiv 2606.05922: optimises the whole harness (tools and instructions, not only memory) from past trajectories, no external labels. One round raised SWE-Bench Pro from 59% to 78%. https://arxiv.org/html/2606.05922 . Takeaway: periodically feed our own past session transcripts to an agent that proposes edits to CLAUDE.md, skills and hooks, then keep only edits that win on held-out tasks.
2. Agentic Harness Engineering (AHE), arXiv 2604.25850: evolves a coding-agent harness through observability; 10 iterations moved Terminal-Bench 2 pass@1 from 69.7% to 77.0%, with about 12% fewer tokens on transfer to SWE-bench Verified. https://arxiv.org/html/2604.25850v2 . Takeaway: log every tool call and failure so harness edits are evidence-driven.
3. Self-evolving skill libraries, arXiv 2605.22148: frozen author model, separate skill, meta-skill and evidence stores, +0.22 peak on SWE-bench Verified. https://arxiv.org/html/2605.22148v1 . Takeaway: keep a skill only if an evidence record shows it helped; our `/memory` and skills folders could carry a "last verified" field.
4. HarnessFix, arXiv 2606.06324: diagnoses and repairs harness flaws across SWE-bench Verified, Terminal-Bench 2.0, GAIA, AppWorld. https://arxiv.org/html/2606.06324
5. SkillBuffBench, arXiv 2611.22017: measures what skills actually add across harnesses, models and memory. https://arxiv.org/pdf/2611.22017 . Takeaway: A/B each skill with and without it before trusting it; some skills probably add nothing.

Relation to our setup: our existing "frame by frame" and "push progressively" memories are the manual form of items 1 and 3. The cheap automation is a scheduled task that summarises the week's failures into a lessons file; no install needed.

Security lesson from the same period: hooks run with full user rights. CVE-2025-59536 (malicious SessionStart hook leading to RCE) is patched in Claude Code 2.0.65 per CSA, so hooks added from third-party repos must be treated as code ([CSA](https://labs.cloudsecurityalliance.org/research/briefing-csa-research-note-skill-md-agent-context-poisoning/)).

# 4. Supply-chain and prompt-injection flags (consolidated)

- 6xvl/blender-mcp: auto-replaces its own code from `main` on every Blender launch. Highest risk in this list. https://github.com/6xvl/blender-mcp
- `pip install blender-mcp` typosquat warning on the Glama listing: https://glama.ai/mcp/servers/cn95yk88gw
- Forks of installed MCPs (Chrrxs, drgost1 robloxstudio-mcp forks): https://github.com/Chrrxs/robloxstudio-mcp , https://github.com/drgost1/robloxstudio-mcp . Same name, different owner.
- Giant skill bundles (1,372+ skills): https://github.com/youcisla/Skills
- Roblox skill with no licence and only 3 commits (brockmartin): https://github.com/brockmartin/roblox-game-skill
- Unofficial GGUF/redistributed weights on Hugging Face (LTX-2 GGUF, ungated Stable Audio rehost). Prefer safetensors from the original publisher.
- ComfyUI custom nodes (CHORD, PATINA, TRELLIS wrappers) execute arbitrary Python at load time.
- Hosted-API MCPs (FFmpeg Micro, fal) would send footage or prompts to third parties and need keys.
- Scanner limits: prompt-injection detection was 0.0% on curated top skills in one study ([arXiv 2605.28588](https://arxiv.org/html/2605.28588)); SkillSpector output is a floor, not clearance.

# 5. Top-10 shortlist (value for effort, 8 GB VRAM)

| # | Item | Why | Effort | SkillSpector first? |
|---|------|-----|--------|----------------------|
| 1 | Stable Audio 3 small-sfx (W) | Fresh open-weight SFX generator, laptop-class | Medium (HF gate, Python env) | No (model); scan any wrapper code |
| 2 | Harness loop from RHO/AHE (section 3) | Biggest benchmark gains, zero install | Low | N/A |
| 3 | Ubisoft CHORD ComfyUI nodes (R) | Albedo to PBR maps, directly feeds blender-texturing | Medium | YES (custom nodes) |
| 4 | UniRig (E) | 8 GB inference, MIT, auto skin weights for organic creatures | High on Windows (WSL) | YES (repo code and add-on) |
| 5 | Wan 2.2 5B GGUF (U) | Only video model that fits 8 GB; Apache 2.0 | Medium | YES (ComfyUI nodes) |
| 6 | Kimodo / ARDY motion (V) | Text to humanoid motion for R15 retargeting | Medium to high | YES (repo) |
| 7 | brockmartin/roblox-game-skill (G) | Mine templates and workflows for our roblox skills | Low | YES (30k lines of instructions) |
| 8 | gamedev-skills roblox-luau (H) | Apache-2.0, check against our roblox-luau | Low | YES if not already scanned |
| 9 | SAM 3D Objects (P) | Single image to mesh for reference modelling | Medium (gated, VRAM unknown) | YES (repo) |
| 10 | Hunyuan3D 2.0 shape-only (O) | 6 GB shape generation, licence region caveat | Medium | YES (repo) |

Explicitly not recommended: 6xvl/blender-mcp, BlenderMCP Pro, all ffmpeg MCPs, Roblox MCP forks, TRELLIS.2 locally, Hunyuan3D 2.5 or 3.x (API-only [unverified]).

Which need SkillSpector scanning before install: items 3, 4, 5, 6, 7, 8, 9, 10 (any repo, ComfyUI node pack or skill). Items 1 and 2 need review of wrappers or scripts only.

# 6. Open questions to verify later

- VRAM and licence revenue threshold for Stable Audio 3 small-sfx (model card).
- CHORD licence and VRAM (repo).
- Kimodo VRAM and per-checkpoint licence (HF cards).
- Whether Stable Fast 3D / SPAR3D have newer releases (not found by my searches).
- Whether any of the Roblox skill packs carry a licence file (brockmartin page showed none).
