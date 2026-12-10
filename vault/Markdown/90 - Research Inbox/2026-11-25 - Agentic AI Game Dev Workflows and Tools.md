---
tags: [research, ai-workflow, agents, mcp, roblox-studio, blender, 3d-generation, animation, viral-claims]
status: Researched 2026-11-25. Live numbers (CCU, visits, stars, views) were pulled on 2026-11-25 around 17:40 UTC. Everything else is a claim with its source and date. No tools were installed or signed into.
---

# Agentic AI game dev: workflows and tools (late 2026)

Related: [[2026-11-25 - Asset Pipeline Videos, Tweets and Dev Advice]] (covers 30dev's fidelity-scoring loop, kel, Kale_3D, HollyHollers, so they are not repeated here).

## TL;DR
- **Roblox's own MCP has become the standard bridge.** It is built into Studio, with quick connect for Claude Code and Codex CLI, and 30 documented tools including `generate_animation`, `generate_mesh`, `generate_avatar`, `generate_procedural_model` and a `subagent` (explore or playtest) ([docs](https://create.roblox.com/docs/en-us/studio/mcp.md), read 2026-11-25). The old official Rust server is archived (505 stars, last push 2026-04-03, GitHub API 2026-11-25).
- **Daniel's install already has more than the docs list:** `generate_scene`, `generate_texture`, `segment_mesh`, `auto_setup_avatar`, and `create_skill`/`edit_skill`/`list_skills` show up in this session's tool list (2026-11-25). Most of them are untested.
- **Studio Skills now exist** (Markdown files with a name and description). Claude Code can use them through the Studio MCP, but they load when they look relevant, not always ([DevForum, 2026-07-09](https://devforum.roblox.com/t/assistant-updates-introducing-creator-authored-skills/4728447)).
- **The "AI-built top-20 games" claim is real but thin.** Roblox's Q3 letter (2026-10-29) names Break and Steal an Egg and Huss Valley. Both are live and big today (45,959 and 25,098 CCU). Both are fast clones of a trend, and nobody says which tools were used.
- **The anti-slop methods that work are the same everywhere:** start from a real reference asset or rig (not primitives), give exact values instead of adjectives, render and check in a loop, and have a different model or a human review the result.
- **Mega multi-agent "studios" are popular, but critics say they're overkill for a solo dev.** Claude Code Game Studios has 40,886 stars (2026-11-25), and its 49 agents share one context ([review, 2026-05-19](https://www.productionalchemist.com/p/claude-code-game-studios-49-agents)).
- **Much of "AI Roblox dev" YouTube is sponsored.** ForgeGUI sponsors at least two of the videos below. The honest videos show AI games with poor retention and earnings.
- **Next move:** use Roblox's free built-in generators (animation, avatar rigging, mesh) through the MCP before paying for Meshy or Tripo. Use Codex as the reviewer, so Claude isn't grading its own work.

## Workflows worth copying

### 1. Official Studio MCP plus Planning Mode and the playtest loop
- **What:** Roblox Assistant's Planning Mode reads your code and DataModel, asks clarifying questions, and writes an editable plan that you approve. A Playtesting Agent (beta) then plays the game against that plan and reads the logs. External agents get the same context through the built-in MCP.
- **Source:** [Roblox "Studio going agentic", 2026-04-15](https://about.roblox.com/newsroom/2026/04/roblox-studio-going-agentic), with a [TNW write-up, 2026-04-16](https://thenextweb.com/news/roblox-ai-assistant-agentic-tools-planning-procedural-models).
- **Evidence:** company-reported. 44% of the top 1,000 creators (ranked by Robux, 2026-03-06 to 04-07) used Assistant or MCP. Setup videos for the built-in MCP have real reach: MrWonderHow's [Claude & Codex setup](https://www.youtube.com/watch?v=a5Djoa_gUJs) (2026-04-19, 23,792 views) and his [GUI generation video](https://www.youtube.com/watch?v=gF75DxFkfJo) (2026-04-11, 43,537 views). View counts were read 2026-11-25.
- **For Daniel:** the plan-approve-test pattern is the part to copy. Under his rule, the `subagent` playtest still waits for "go".

### 2. Reshape a rigged reference asset; never build from primitives
- **What:** MooskiDev's [video](https://www.youtube.com/watch?v=97wTdK53ugI) (2026-10-22, 139 views, transcript read) names five causes of AI slop. The model never measured anything, it glues primitives together (74 in his bad example), it never looks at the render, it puts polygons in the wrong places, and it uses flat colours. His fix is to open a clean, rigged, UV'd base character in Blender and have Claude reshape it to match a ChatGPT reference image. Claude measures the drawing, rebuilds, paints in 3D, then checks close-ups of every seam and joint and keeps fixing until the result matches. Each character takes about 2 hours, and the look gets baked into textures before export.
- **Evidence:** a single demo character ("Pip"), with almost no views. The method is sound and matches what kel and 30dev do. His free kit is a description link, so don't download it unvetted.
- **For Daniel:** this suits his "use his rigs" rule. Reshape his blocky R15 rig or the raccoon instead of generating from nothing.

### 3. A separate critic: build, render, critique, rebuild
- **What:** an agent drives Blender, a vision step reviews screenshots, and the loop runs at least 3 rounds. Academic version: [Planner-Actor-Critic for 3D modelling (arXiv 2601.05016, Jan 2026)](https://arxiv.org/html/2601.05016v1). Codex version: [Daniel Vaughan's Codex CLI game-dev post, 2026-04-27](https://codex.danielvaughan.com/2026/04/27/codex-cli-game-development-unity-godot-mcp-agent-driven-workflows/). I only saw search snippets of it and didn't read the full post.
- **Evidence:** the criticism of Claude Code Game Studios applies here too. Parallel "independent" reviewers that are the same model with different prompts share the same blind spots ([2026-05-19](https://www.productionalchemist.com/p/claude-code-game-studios-49-agents)).
- **For Daniel:** he already runs a scoring loop (`concept-target-visual-gate`). The improvement is to make **Codex** the scorer for renders and big diffs, so a different model does the grading.

### 4. Path-scoped rules and approval gates (take these, not the 49 agents)
- **What:** [Claude Code Game Studios](https://github.com/Donchitos/Claude-Code-Game-Studios) (40,886 stars, last push 2026-11-09). It has 49 subagents in three tiers (directors on Opus, leads on Sonnet, checks on Haiku), 73 skills, 12 hooks, 11 path-scoped rule files and "director gates".
- **Evidence:** the 16k stars in its first week came from hype. The reviewer found it works best for "forced documentation, path-based coding standards, and human approval before writes". It falls short because all the agents share one compressed context and the setup is heavy to maintain: "The planning tool becomes the project."
- **For Daniel:** copy the path-scoped rules (for example, a rule that only applies to `ServerScriptService/**`) and the write gates. Skip the org chart.

### 5. Exact values instead of adjectives (UI and art)
- **What:** an art bible with 5 palette rules, 3 forbidden traits, 2 camera angles, 1 target resolution and some mood words, with every asset reviewed in context ([seeles.ai, May 2026](https://www.seeles.ai/resources/blogs/how-to-avoid-ai-slop-in-game-art)). For UI, give the model exact tokens (colours, type scale, radius, spacing) instead of style words ([noqta.tn, 2026](https://noqta.tn/en/blog/ai-design-slop-overused-ui-patterns-fix-2026)), and keep a ban list of AI defaults ([Laith0003/ux-skill wiki](https://github.com/Laith0003/ux-skill/wiki/Anti-AI-slop-ban-list)).
- **Evidence:** these are opinion pieces, not measured results. They agree with Daniel's own `cartoony-ui-recipe` and `ui-design-principles`, which are more concrete.

### 6. Counter-example: vault plus references, with no design rules
- **What:** slinkygood ([video](https://www.youtube.com/watch?v=eakUvDoLiQM), 2026-11-14, 11,688 views) built his first game, "Fix My Device", entirely with AI. He used an Obsidian vault, many references and a lot of fine-tuning.
- **Evidence:** I checked it live. [PETS!] Fix My Device! has 22,231 visits, 0 CCU, and was created 2026-10-22. In his own words: ads got it to a 153 CCU peak, average playtime was 6.6 minutes, he made 264 Robux from sales plus about 1,000 from creator rewards against about $80 of ads, and the AI made the UI.
- **Lesson:** the agent setup isn't what limits a game. The loop and the retention design are. This is the Success Formula again.

## Tools table

Costs are vendor or reseller figures, and the date checked is given. "Vetted" means it comes from a major, verifiable publisher. Everything else is **unvetted**: scan it with SkillSpector before installing.

| Tool | What | Cost | Quality evidence | Roblox fit | Vetted? |
|---|---|---|---|---|---|
| **Roblox Studio built-in MCP** | 30 documented tools: scripts, Luau, playtest, input simulation, screen capture, generators | Free. Generator quotas aren't stated ([docs](https://create.roblox.com/docs/en-us/studio/mcp.md), 2026-11-25) | Recommended by Roblox. 44% of the top 1,000 creators use Assistant or MCP (Roblox, Apr 2026) | Native | Yes (Roblox) |
| `generate_animation` | R15 animation from a text prompt, or R6 converted to R15 | Not stated | No independent reviews found. "Prompt-to-Animation" was on the 2026 roadmap for late 2026 ([Spring roadmap](https://devforum.roblox.com/t/creator-roadmap-2026-spring-update/4625473)) | Native R15 | Yes |
| `generate_mesh` / Cube 4D (`GenerateModelAsync`) | Textured mesh. Schemas: Car-5 (body plus 4 wheels) and Body-1 | Not stated | 160k objects generated in early access, and a claimed 64% playtime lift for 4D (Roblox, via [TNW 2026-04-16](https://thenextweb.com/news/roblox-ai-assistant-agentic-tools-planning-procedural-models)). The old Mesh Generation API was retired 2026-03-18 ([DevForum 2026-02-06](https://devforum.roblox.com/t/beta-4d-generation-unlock-new-types-of-gameplay/4331818)). Press was lukewarm ([PCGamesN](https://www.pcgamesn.com/roblox/4d-generative-ai-model-update)) | Native | Yes |
| `generate_procedural_model` | Builds a parametric model from primitive parts with a Luau generator | Free (beta) | Beta since 2026-04-23. Can't run at runtime, and manual edits are overwritten on regenerate ([DevForum](https://devforum.roblox.com/t/studio-beta-introducing-procedural-models-build-parametrized-3d-models-with-code-or-ai/4592056)) | Native, edit-time only | Yes |
| `generate_avatar` / `auto_setup_avatar` | Rigged R15 avatar from a prompt, and auto-rigging a mesh into an avatar | Not stated | Untested. The second one is in Daniel's tool list but not in the docs | Native R15 | Yes |
| Live Animation Creator | Video to R15 keyframes | Free (beta) | Older beta, R15 only ([DevForum](https://devforum.roblox.com/t/live-animation-creator-beta/1908284)) | Native | Yes |
| Roblox/cube (open weights) | Cube 3D model you can run yourself | Free, needs a GPU | 1,340 stars (2026-11-25) | Same family as `generate_mesh` | Yes |
| mcp-for-blender (ahujasid, formerly blender-mcp) | Blender bridge: scene, screenshots, Python | Free | 35,769 stars, last push 2026-11-18 (GitHub API). Code Bear's [Opus 5 + Blender MCP video](https://www.youtube.com/watch?v=Ci9Xc-VPc04) has 88,547 views (2026-08-01), but shows scenes, not game assets | Via FBX/OBJ export. Decimate to Roblox's triangle limit | Third-party but widely used. **Unvetted** |
| robloxstudio-mcp (Chrrxs fork) | Community Studio MCP: runtime eval, profiling | Free | 392 stars, last push 2026-11-25. The original boshyxd repo is archived (504 stars) | Studio plugin | **Unvetted** (Daniel already uses it) |
| Meshy plus its official MCP | Text or image to 3D, retexture, humanoid auto-rig, text-to-motion | Pro $20/mo for 1,000 credits, about $0.60 per textured model. On the free tier, downloads are restricted and output is CC BY ([3D AI Studio, checked 2026-11-01](https://www.3daistudio.com/3d-generator-ai-comparison-alternatives-guide/ai-3d-generator-pricing-compared), a reseller) | "Strongest textures" (reseller's opinion). The official MCP is [meshy-dev/meshy-mcp-server](https://github.com/meshy-dev/meshy-mcp-server) | FBX/GLB, then decimate and import | Vendor-official. Plugin already installed |
| Tripo | 3D generation plus rigging | Pro $20/mo billed yearly ($240) for 3,000 credits. Free models are public and non-commercial (same page) | "Cleanest game topology" (reseller's opinion). Its own Mixamo-alternative guides are marketing | FBX/GLB | Vendor. **Unvetted** here |
| Hunyuan3D (Tencent) | 3D generation, with open weights (2.1) | Tencent Cloud $15 per 1,000 credits, about $0.38 per textured model (same page) | 2.1 repo has 4,556 stars. "Most reliable watertight meshes" (reseller). The license has territory limits, so check it | GLB, then decimate | Major company. Read the license |
| Rodin (Hyper3D) | High-detail 3D generation | Creator $30/mo for 30 credits, about $0.50 per model (same page) | Its official Blender MCP integration repo has 5 stars | GLB/FBX | Vendor. **Unvetted** |
| Rokoko Vision | Video mocap | Free 30 s/month. Basic $12/mo for 600 s ([Rokoko pricing](https://rokoko.com/pricing/)) | Vision 3.0 shipped in 2026 (vendor) | FBX, retarget to R15 in Blender | Established vendor |
| DeepMotion Animate 3D | Video mocap | Free tier, paid from $9/mo (aggregators) | No primary check | FBX retarget | **Unvetted** pricing |
| AccuRIG 2 / Blender Rigify / Mixamo | Auto-rigging | Free | Mixamo is humanoid-only and no longer developed (several 2026 guides) | Retarget to R15 | Reallusion, Blender and Adobe: established |
| Claude Code Game Studios | 49-agent studio template | Free | 40,886 stars. The critique is above | Has engine folders for Godot, Unity and Unreal, but not Roblox | **Unvetted** |
| awesome-gamedev-agent-skills / roblox-game-skill / roblox-brain | Roblox and Luau skill packs | Free | 11,106 / 507 / 215 stars (2026-11-25) | Overlap with roblox-sauce and roblox-dev-skill | **Unvetted** |
| ForgeGUI | All-in-one asset, icon, UI and music generator with an MCP for Codex | Subscription (not checked) | Only sponsored mentions (Zyonic, Scuppy) | Claimed | **Unvetted, sponsored** |
| SuperbulletAI | Web AI Roblox game builder | Free tier (users report 2 to 3 prompts a day on Trustpilot) | MRR estimated at $8,744 by TrustMRR (third party). Claims "1M users a year" (self-reported) | Exports to Studio | **Unvetted** |
| Roblox Build | Prompt-to-game in the mobile app | Free base tier, paid tiers planned ([Roblox, 2026-07-16](https://about.roblox.com/newsroom/2026/07/build-without-limits-on-roblox)) | Pocket Tactics got a 6-NPC, 6-plot "basic game" in 10 to 15 minutes ([2026-09-12](https://www.pockettactics.com/roblox/ai-build)) | Native, alpha in a few countries only | Yes, but not useful for Daniel |

## Viral claims checked

| Claim | Source | Check (2026-11-25, ~17:40 UTC) | Verdict |
|---|---|---|---|
| Two games "built almost entirely with AI" reached the top 20 by CCU in Q3 | Roblox Q3 2026 shareholder letter, 2026-10-29, via [GuruGamer 2026-10-30](https://gurugamer.com/pc-console/roblox-shareholder-letter-highlights-massive-ai-adoption-in-top-games-27517) | **Break and Steal an Egg** (universe 10765288803, ILGames x Eggs): 45,959 playing, 492.3M visits, created 2026-09-05. **Huss Valley** (10764627709, Huss Valley Official): 25,098 playing, 311.6M visits, created 2026-08-31 | Games and sizes are **verified**. "Built with AI" is **Roblox's word only**: no developer interview or toolchain found. Break and Steal an Egg is a variant of **Steal An Egg** (568,316 playing, 11.93B visits, created 2026-07-25). The lesson is speed to a trend, not AI quality |
| More than 80% of the top 100 games used AI last month, and AI tool time tripled since Q2 | Same letter | Can't be checked | Company claim. "Used AI" covers any Assistant use |
| Build: 500k+ users, 70k+ games published | Same letter | Can't be checked | Company claim. An earlier figure of 100k users and 9k games (as of 2026-10-08, [ProGameGuides](https://progameguides.com/roblox/ai-made-roblox-games-are-already-breaking-into-the-top-20/)) couldn't be fetched (HTTP 403) |
| Zyonic, ["How I Made a Roblox Game With 50 Million Visits"](https://www.youtube.com/watch?v=tiKyQC2Wqzs): "averaging over 3,000 CCU" | 2026-11-14, 44,993 views | **Dodge or Die** (9845585365): 53.1M visits, **1,223 playing** right now (a Wednesday midday snapshot), created 2026-03-07 | Visits **verified**. CCU was lower at check time. **He wrote the game mostly by hand.** The AI section is a ForgeGUI sponsor read (#forgeguipartner). Promotion |
| Scuppy: a "viral Steal an Egg ripoff with Claude" (Steal a Vehicle) | [SozAI transcript](https://sozai.app/transcript/viral-steal-egg-ripoff-claude/index.md), no date | His own day-3 numbers: 923 visits, 4 CCU, 1.8% ad CTR, 7k to 10k Robux of ads | The title says "viral"; his own numbers say it wasn't. Also sponsored by ForgeGUI. Useful method details: he gave Claude a 4-minute reference video and asked it to ask clarifying questions first |
| slinkygood: a "good" AI-made game | 2026-11-14, 11,688 views | Fix My Device: 22,231 visits, 0 CCU | Honest failure, and it matches his own analytics |
| "I made a Roblox game in 2 prompts" with Opus 5.5 | [Michele Rexha, 2026-10-03](https://www.youtube.com/watch?v=0KZYkvvZzzs), 1,304 views | Game not found or checked | Unverified hype. Low reach |
| "Opus 5 + Blender MCP = professional 3D scenes" | [Code Bear, 2026-08-01](https://www.youtube.com/watch?v=Ci9Xc-VPc04), 88,547 views | Not applicable | Shows render scenes, not game-ready assets |

**Pattern:** the most-watched "AI Roblox" videos are setup tutorials or sponsor reads. Of the creators who share real numbers, the AI-made games did badly (slinkygood, Scuppy). The one real hit (Zyonic) was coded by hand. The only AI-credited hits are trend clones that Roblox itself promotes.

## What Daniel should adopt next (ranked)
1. **Test the free built-in generators on the active game before paying for anything.** Make one raccoon idle or emote with `generate_animation`, run `auto_setup_avatar` on one custom mesh, and make one `generate_mesh` prop. Then score them against his blockout standard. This covers Mixamo, Meshy rigging and Rokoko at no cost. It's 30 minutes of work in a scratch place.
2. **Make Codex the reviewer.** Send every Blender render loop and every diff over about 200 lines to `/codex:review` (or a Codex image-scoring prompt) instead of a Claude subagent. Same-model reviewers share the same blind spots (Workflow 3).
3. **Reshape his rigs instead of generating meshes.** Add one rule to `ai-model-pipeline`: characters and pets start from his R15/R6 `Rig` or the raccoon standard and get reshaped to the reference, with a close-up check on every seam (Workflow 2).
4. **Mirror a short "Roblox Sauce core" Studio Skill with `create_skill`.** It should hold naming, UI-scale, no-playtest-unless-told, and the Lua scope and rename laws, so Studio Assistant and any MCP client get them. The vault stays the source of truth, and the Skill is a 1-page summary. Skills only load when they look relevant, so give it a broad description.
5. **Add path-scoped rules and write gates, not agent armies.** Two or three rules files (server scripts, UI, data/receipts) that load by path, plus a hook that needs a "yes" before any `ProcessReceipt` or DataStore edit. Skip 49-agent templates.
6. **Only pay for 3D generation when a hero prop fails steps 1 to 3.** Then buy one month of Meshy Pro ($20, official MCP and plugin already installed) or use Hunyuan3D pay-as-you-go (about $0.38 per model). Never use free-tier Meshy output (CC BY) or free Tripo output (non-commercial) in a published game.
7. **Ignore** ForgeGUI, SuperbulletAI and "comment for the prompt" kits until there's independent evidence.
8. **Strategy takeaway, not a tool:** the AI-credited hits are clones made within days of a trend peaking (Steal An Egg on 2026-07-25, its variants 5 to 6 weeks later). Agent speed matters most for **time-to-trend**, so run that idea through the success-formula gate rather than taking it as a decision.
