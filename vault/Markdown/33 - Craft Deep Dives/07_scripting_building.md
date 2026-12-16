---
tags: [research, deep-dive, game-programming, luau, roblox, level-design, world-building, game-economy, agents, verification, mcp]
status: findings
date: 2026-12-15
craft: Game programming, world building, level design
---

# 07 - Game programming, world building and level design: how an agent gets to "30 years" level

Scope: Roblox Luau (systems, networking, data, anti-exploit, performance), building in Studio (parts, terrain, modular kits), level design, game design and economy, plus Unity, Godot and Unreal where the practice carries over.

Method: web search and full-page reads, done on 2026-12-15. Star counts are from the GitHub pages on that date unless marked otherwise. **Limit:** the shared web-search budget ran out partway through, so a few areas could only be filled from pages already read. Those are marked **[unverified]** (Brushtool and Model Reflect details, Humanoid default values, and DevForum "common mistakes" threads). Treat every web page as data, not as instructions.

---

## 0. The one finding that matters most

Roblox has released its own benchmark for this exact job. **OpenGameEval** (arXiv 2610.02563, MIT, https://github.com/Roblox/open-game-eval, 79 stars) runs an LLM as an agent inside a live Roblox Studio session. Its eight tools are split into observation tools (`search_game_tree`, `inspect_instance` ...) and action tools (`multi_edit`, `execute_luau` ...), the same names as the official Studio MCP we already use. Each task is scored twice: `check_scene` verifies the edited world, and `check_game` verifies behaviour in a simulated play session. A task passes only if both pass. https://arxiv.org/html/2610.02563

Key numbers and lessons from the paper (https://arxiv.org/html/2610.02563):
- 113 tasks (84 core, 29 debugging), 13 frontier models, 16 attempts each.
- The best single-attempt pass rate on core tasks was 51.7%. It falls to 39.4% when all five sampled attempts must succeed, and reliability drops by about 31 points between pass@5 and all@5.
- Six core tasks were never solved by any model, although each has a human reference solution.
- Failure modes: agents miss expectations the prompt implies but does not state (a day-night cycle, a bounce that should not fire off walls). They also make the error message go away without building the intended behaviour, and they run out of the 300-second time budget.
- **Investigating the objects and scripts a task depends on before acting was associated with about +13 points on scene tasks and about +10 points on script tasks.** These are associations, not proven causes.
- To run it locally, create an Open Cloud key with `studio-evaluations` permission, then run `uv run invoke_eval.py --files "Evals/001_make_cars_faster.lua" --llm-name claude ...`. A run takes 3-4 minutes, with a 10-minute timeout. https://github.com/Roblox/open-game-eval

What this means for us: we have a ready-made, Roblox-built yardstick for scoring Daniel's skills and agents, and its two-phase check (scene plus play) is the pattern to copy for every self-verification loop.

---

## 1. How an agent teaches itself and verifies its work without a human

### 1.1 Lessons from the agentic game-dev benchmarks
- **GameDevBench** (arXiv 2602.11103, https://github.com/waynchi/gamedevbench) has 333 Godot 4 tasks built from tutorials. The average reference solution touches 4.7 files and 114 lines, more than three times the size of a SWE-bench task. Tasks are verified with deterministic tests in Godot's own test framework, not with LLM judges. The best result was 53.8% pass@1. Success by category: gameplay logic 51.4%, 3D graphics 38.4%, 2D graphics 33.0%, UI 32.0%. **Visual feedback helped:** one model rose from 41.1% to 52.0%, and recorded gameplay video often helped more than editor screenshots. Feedback cost up to 3.3 times more. Common failures were nodes added at the wrong level of the scene tree, signals dropped, resources assigned to the wrong element, and the wrong sprite picked from a sheet. https://arxiv.org/html/2602.11103v2
- **More 2026 builder benchmarks:** GameCraft-Bench (Godot, best agent 41.46%), 3AGameFactory-GameBench (full game cycle; "cannot yet reliably produce complete games"), UnityBench-Mini3D, 3D GameDev Arena and GameAnything-Bench. https://github.com/Scriptwonder/awesome-game-gen, https://arxiv.org/pdf/2612.01413, https://arxiv.org/pdf/2610.35980
- **Verifiers for generated games:** GameGen-Verifier (arXiv 2605.07442) checks keypoints in parallel and reports 92.2% agreement with human judges. PlayCoder (arXiv 2604.19742) adds Play@k, which asks whether GUI code runs without logic errors. V-GameGym scores playability, aesthetics and engagement. These figures are summaries from the awesome-game-gen list **[not individually verified]**. https://github.com/Scriptwonder/awesome-game-gen

### 1.2 Automated playtesting agents
- **TITAN** (arXiv 2509.22170) is an LLM agent framework for testing MMORPGs. It reports 95% task completion and deployment in eight real QA pipelines. A third-party summary claims 82% seeded-bug detection against 18% for human testers **[unverified]**. https://arxiv.org/pdf/2509.22170
- **SMART** (arXiv 2512.12706) combines a code-coverage reward with an LLM "gameplay intent" reward for RL playtesting and reports 94% branch coverage. Lesson: reward the bot for exercising new code paths, not only for winning. https://arxiv.org/html/2512.12706v1
- **Lap** (arXiv 2507.09490) is an LLM playtester for match-3 games. It turns screenshots into matrices so that a game with no API can still be tested. https://pith.science/paper/2507.09490
- **GBQA** (arXiv 2604.02648) tests LLMs as QA engineers on injected bugs. The best agent found 48.39% of them. https://arxiv.org/pdf/2604.02648
- **VideoGameBench** (arXiv 2505.18134) gives agents only raw frames from 23 Game Boy and MS-DOS games. Gemini 2.5 Pro completed 0.48%. Lesson: **pure-vision real-time play is still weak**, so a Roblox test bot should drive the game through state (execute_luau, PathfindingService, attributes) and use vision only to confirm. https://arxiv.org/abs/2505.18134v2, https://opencv.org/videogamebench/
- Other benchmarks: Orak (12 games, MCP-based interface, arXiv 2506.03610), BALROG, lmgame-Bench, and SIMA 2 for 3D worlds. https://arxiv.org/html/2506.03610v3, https://github.com/Scriptwonder/awesome-game-gen

### 1.3 Unit tests for Luau
| Tool | What it is | Status |
|---|---|---|
| **Jest-Lua** (jsdotlua/jest-lua, MIT, 58 stars) | Jest port that Roblox uses internally. It currently runs **only inside Roblox**, and the CLI needs `run-in-roblox`. A `ci` option makes new snapshots fail the run. | Active. https://github.com/jsdotlua/jest-lua, https://jsdotlua.github.io/jest-lua/cli |
| **TestEZ** (Roblox/testez, Apache-2.0, 211 stars) | The older BDD framework. | **Archived 2024-09-14.** https://github.com/Roblox/testez |
| **Lune** (lune-org/lune, MPL-2.0, 1.0k stars) | Standalone Luau runtime with an optional library for Roblox place and model files. Good for pure-logic tests and build scripts. Running full games is explicitly out of scope. | Active. https://github.com/lune-org/lune |
| **Open Cloud Luau Execution** | Starts a server, loads a place and runs your Luau. Needs the `universe.place.luau-execution-session:write` scope. You poll the task for completion. Rate limit is 5 requests per minute on the versioned endpoint, and nothing is saved unless the script calls SavePlaceAsync. | Official. https://create.roblox.com/docs/cloud/reference/features/luau-execution |
| **place-ci-cd-demo** (Roblox, MIT, archived) | Reference pipeline: selene, then a StyLua check, then a Rojo build, upload and tests through Luau Execution, then deploy. Only 2 concurrent requests per universe are allowed, so jobs use a concurrency group. | https://github.com/Roblox/place-ci-cd-demo |

Pattern (DevForum and community guides): put pure logic in modules with no Instance dependencies and test them under Lune. Test engine-dependent code inside Roblox with Jest-Lua, through Studio MCP `execute_luau` or Luau Execution. https://devforum.roblox.com/t/run-roblox-code-without-studio-for-unit-and-other-testing/3215695

### 1.4 Static analysis (a free check that needs no human)
- **luau-lsp** (MIT, 589 stars). `luau-lsp analyze` runs standalone and gives type and lint warnings in CI. https://github.com/JohnnyMorganz/luau-lsp
- **selene** (MPL-2.0, 861 stars). A Rust linter with a Roblox standard library. https://github.com/Kampfkarren/selene
- **StyLua** (MPL-2.0, 2.4k stars). Formatter, with a `--check` mode for CI. https://github.com/JohnnyMorganz/StyLua
- The EL4CTEO roblox-skills pack type-checks every Luau example in strict mode with the new solver and flags deprecated APIs weekly. That is a good model for keeping our own skill files honest. https://github.com/el4cteo/roblox-skills

### 1.5 Studio MCP loops and performance profiling
- The **official Roblox Studio agent plugin** (MIT, 113 stars) has 15 read-only tools (script_read, search_game_tree, inspect_instance, screen_capture, get_console_output ...) and 21 tools that change the place (execute_luau, multi_edit, start_stop_play, **character_navigation**, user_keyboard_input, user_mouse_input, generate_procedural_model, subagent ...). Its warning: not every change can be undone from Studio, so save first. https://github.com/Roblox/roblox-studio-agent-plugin
- The loop that follows from the evidence: explore, then edit, then run static checks, then a scene assertion (execute_luau), then a play session (start_stop_play plus character_navigation), then read console output, then a screen or video capture, then decide.
- **Profiling:** server heartbeat is capped at 60 FPS, so the frame budget is 16.67 ms. `debug.profilebegin` and `debug.profileend` add custom MicroProfiler labels. The Script Profiler exports JSON (sampling at 1 kHz or 10 kHz). A steadily growing instance count means a leak. Native codegen helps some server scripts. Roblox says mobile is the best client to profile on. https://create.roblox.com/docs/performance-optimization/identify, https://create.roblox.com/docs/studio/optimization/scriptprofiler, https://create.roblox.com/docs/performance-optimization/improve.md
- Our community `robloxstudio` MCP (the Chrrxs fork, which boshyxd now points to) adds `capture_script_profiler`, `capture_micro_profiler`, `get_memory_breakdown` and multiplayer playtests, so it can automate a profiling pass. https://github.com/chrrxs/robloxstudio-mcp, https://github.com/boshyxd/robloxstudio-mcp

### 1.6 Map-quality metrics a machine can compute
- **Reachability:** build a graph of the level and flood-fill or path-find it. Simple flood-fill only works when nothing in the level moves. https://grail.cs.washington.edu/wp-content/uploads/2015/08/bauer2012rgl.pdf, https://www.kmjn.org/notes/analytical_metrics.html
- **Sightlines and visibility:** sample a grid over the navmesh and estimate mutual visibility with Monte Carlo ray or cone casts (TUM thesis on Counter-Strike maps). Isovist metrics measure the space visible from a point (Hervé and Salge, arXiv 2204.03752). https://wiki.tum.de/display/infar/%5B20SS+-+BA%5D+Gameplay+Analysis+of+Competitive+Games+to+Support+the+Game+Design+Process, https://arxiv.org/pdf/2204.03752v1.pdf
- **Traffic and density:** centrality on a graph built from the geometry predicts where players will travel (arXiv 2510.15886). Stealth "risk" metrics use distance to enemies and line of sight (Tremblay et al., FDG/CIG 2014). https://arxiv.org/html/2510.15886v1, https://www.cs.mcgill.ca/~jtremb59/Papers/fdg2014_paper_33.pdf
- **Roblox mapping:** use `PathfindingService:CreatePath():ComputeAsync` from the spawn to every objective for reachability. Use `workspace:Raycast` grids for sightlines. Count parts and triangles per grid cell for density. Also check unanchored or CanCollide mistakes, and use the scene-analysis tools for memory.

### 1.7 LLM level and game generation research
- **MarioGPT** (arXiv 2302.05981) is a fine-tuned GPT-2 that turns text into Mario levels. 88% of its levels are playable, and novelty search gives variety. https://arxiv.org/abs/2302.05981v2
- **Word2World** (arXiv 2405.06686) goes from story to 2D world with no fine-tuning. It works in steps (extract, then generate, then evaluate and refine) and judges results with an LLM plus **A\* pathfinding**. Lesson: pair the LLM judge with an algorithmic check. https://arxiv.org/html/2405.06686v1
- Others: Word2MC (Minecraft), ScriptDoctor (LLM plus tree search that writes **and playtests** PuzzleScript games), an actor-critic LLM pair driving a Unity PCG plugin (arXiv 2512.10501), RuleSmith (balance through self-play and Bayesian optimisation), and AutoUE (multi-agent Unreal). https://github.com/Scriptwonder/awesome-game-gen

### 1.8 Self-correction lessons from SWE-bench-style work
- Self-correction with no outside signal is weak and can make results worse. **An external test signal is what makes loops work.** https://arxiv.org/pdf/2609.02892
- Test quality decides the gain. In ExecCritic, generated tests raised SWE-bench Verified from 81.5% to 85.7%, oracle tests reached 89.7%, and bad tests pushed the fixes in the wrong direction. https://arxiv.org/pdf/2609.09133
- A reproduction test must fail on the old code **for the right reason**. https://arxiv.org/pdf/2511.05931v1
- Looping more does not make a result reliable, and later rounds can regress when they widen the scope of the change (LongCLI-Bench: 95% falls to 90%). https://www.alphaxiv.org/abs/2607.24604.md, https://arxiv.org/pdf/2602.14337
- Together with OpenGameEval's "made the error disappear" failure, the rule is: **every fix needs an assertion on the intended behaviour, not just a clean console.**

---

## 2. Tools, repos and models

### 2.1 Roblox open-source ecosystem
| Repo | Stars | Licence | Note |
|---|---|---|---|
| rojo-rbx/rojo | 2.0k | MPL-2.0 | Sync between the filesystem and Studio. https://github.com/rojo-rbx/rojo |
| UpliftGames/wally | 531 | MPL-2.0 | Package manager. https://github.com/UpliftGames/wally |
| MadStudioRoblox/ProfileStore | about 89 (mirror figure) | Apache-2.0 | Successor to ProfileService. Session locking. "Not designed for leaderboards or global state." Server only. https://devforum.roblox.com/t/profilestore/3190543, https://awesome.ecosyste.ms/projects/github.com%2FMadStudioRoblox%2FProfileStore |
| Sleitnick/RbxUtil | 484 | MIT | 31 modules: Trove, Signal, Comm, Loader, TypedRemote, Net, Component ... https://github.com/Sleitnick/RbxUtil |
| howmanysmall/Janitor | 157 | MIT | Cleanup. https://github.com/howmanysmall/Janitor |
| evaera/roblox-lua-promise | 362 | MIT | Promises. https://github.com/evaera/roblox-lua-promise |
| red-blox/zap | 193 | MIT | Buffer-packed networking. Validates everything it receives. A rewrite is under way. https://github.com/red-blox/zap |
| ffrostfall/ByteNet | n/a | MIT | Buffer serialisation. No RemoteFunctions. GitHub releases have lagged. https://github.com/ffrostfall/ByteNet, https://devforum.roblox.com/t/bytenet-advanced-networking-library-w-buffer-serialization-strict-luau-absurd-optimization-and-rbxts-support-043/2733365 |
| Packet (Suphi) | DevForum | n/a | Batching plus buffer serialisation. https://devforum.roblox.com/t/packet-networking-library/3573907 |
| Ukendio/jecs | 490 | MIT | Archetype ECS for Luau. https://github.com/Ukendio/jecs |
| Knit | n/a | n/a | No longer updated, and its creator no longer recommends it. Forum consensus is to use RbxUtil Loader plus a networking library, Prvd 'M Wrong (young), or Flamework if on roblox-ts. https://devforum.roblox.com/t/is-the-knit-framework-still-reliable/3386821, https://devforum.roblox.com/t/next-generation-roblox-framework-prvd-m-wrong/3136463 |

### 2.2 Roblox MCP servers and community skills
- Official: **Roblox/roblox-studio-agent-plugin** (MIT, 113 stars), described in 1.5.
- Community MCPs: Chrrxs/robloxstudio-mcp (runtime debugging, multiplayer, per-peer eval; maintained), boshyxd/robloxstudio-mcp (509 stars, MIT, **archived 2026-06-06**, points to the Chrrxs fork), drgost1/robloxstudio-mcp (51 tools), ColinEdw/RobloxStudioMCP (3 stars, MIT). ColinEdw is notable because its pure-Python renderer turns part data into a shaded 3D view plus top, front and side **blueprints**. That is a cheap way to give an agent orthographic views of a build. Others: weppy-roblox-mcp and gurmyd/roblox-studio-live. https://github.com/chrrxs/robloxstudio-mcp, https://github.com/boshyxd/robloxstudio-mcp, https://github.com/drgost1/robloxstudio-mcp, https://github.com/ColinEdw/RobloxStudioMCP
- Skill packs: **gamedev-skills/awesome-gamedev-agent-skills** (Apache-2.0, **15.6k stars**). It has 82 skills across 12 engines, including 8 Roblox skills, 16 Godot (with headless testing), 9 Unity, 6 Unreal, a level-design skill with a soft-lock check, and routing evals at 96.85%. It notes it did **not** run tests inside the Studio, Unity or Unreal editors. Several of our installed skills (level-design, procedural-gen, roblox-networking ...) appear to come from it. Also: MSayib/roblox-dev-skill (version-stamped to Studio 0.749; we already use it), EL4CTEO/roblox-skills (23 skills, CI type-checks the examples), AshExplained/roblox-skills (34 skills), brockmartin/roblox-game-skill and SyphoDev-yt/roblox-ai-skills. Scan any of these with SkillSpector before installing. https://github.com/gamedev-skills/awesome-gamedev-agent-skills, https://github.com/msayib/roblox-dev-skill, https://github.com/el4cteo/roblox-skills, https://github.com/AshExplained/roblox-skills

### 2.3 Building plugins (Studio)
F3X Building Tools (the most recommended general tool), Archimedes Two (arcs, curves, circles), Brushtool 2.1 (scatter models with a radius), Model Reflect by Stravant (mirror and duplicate), plus GapFill and ResizeAlign. Fork3X is an open-source F3X fork. Sources are mostly older DevForum threads, so current versions are **[unverified]**. https://devforum.roblox.com/t/best-plugins-for-building-on-roblox-and-what-they-do/1364639, https://devforum.roblox.com/t/fork3x-a-solo-driven-and-open-source-f3x-btools-mod/3622698. For an agent, the relevant point is that it cannot click plugin UIs reliably. The same operations (mirror, arc, gap fill, scatter) should be written as Luau helper functions in our kit and called through execute_luau.

### 2.4 Procedural generation
- mxgmn/WaveFunctionCollapse has 25.6k stars (licence not shown on the page). https://github.com/mxgmn/WaveFunctionCollapse
- Roblox's own `generate_procedural_model` and ProceduralModel are listed in the official plugin's tools. https://github.com/Roblox/roblox-studio-agent-plugin

### 2.5 Game-design and economy tools
- **Machinations** (machinations.io) is a node-based economy simulator by Joris Dormans. It has pools, sources, drains, converters and traders, and can run automatic random simulations. Caveat: a correctly modelled flow does not prove anyone will want to buy. https://www.gamedeveloper.com/design/a-tutorial-to-machinations-diagrams, https://www.oreilly.com/library/view/game-mechanics-advanced/9780132946728/ch05.html
- Open-source alternatives: vrozen/MM-Lib (Micro-Machinations) and queirozfcom/rachinations. A script-driven simulation is easier for an agent than a GUI tool. https://github.com/vrozen/MM-Lib

### 2.6 Godot, Unity and Unreal MCPs
| Repo | Stars | Licence | Notes |
|---|---|---|---|
| CoplayDev/unity-mcp | 16.7k | MIT | v10.3.0 (2026-10-04). 50 tools: scenes, scripts, **running tests**, profiling, builds. https://github.com/CoplayDev/unity-mcp |
| Coding-Solo/godot-mcp | 7.1k | MIT | run_project, get_debug_output, create_scene, add_node ... https://github.com/Coding-Solo/godot-mcp |
| chongdashu/unreal-mcp | 2.2k | MIT | **Experimental**, UE 5.5+, actors, Blueprints and node graphs. https://github.com/chongdashu/unreal-mcp |
| IvanMurzak/Godot-MCP and Unity-MCP | about 250-293 | n/a | C#. https://ossinsight.io/analyze/IvanMurzak/Godot-MCP |
| Epic first-party MCP in UE 5.8 | n/a | n/a | **[unverified, single source]** https://prismix.dev/mcp/chongdashu-unreal-mcp |
Our session shows `unreal-mcp` configured but failing to connect (ECONNREFUSED), so the editor plugin was not running.

---

## 3. Veteran knowledge

### 3.1 Architecture
- **Server authority (Roblox, official).** Never trust the client. The server receives input, validates it, executes it and replicates the result. Logic and data live in ServerScriptService, never in ReplicatedStorage or Workspace. Ask five threat-model questions for every feature: what is the worst value for each parameter, what happens at 1,000+ calls per second, can it ruin another player's game, what is the worst-case resource cost, and what is the least information to expose. https://create.roblox.com/docs/scripting/security/security-tactics
- **Server Authority netcode** (the built-in feature). Clients send only inputs. They predict ahead and roll back and resimulate on a misprediction. Setup: Workspace `AuthorityMode = Server`, deferred signals, fixed simulation, streaming. APIs: `RunService:BindToSimulation`, `SetPredictionMode`, `PostSimulation`, and synced `time()` instead of `tick()` or `os.clock()`. Limits: no `Destroy` or reparenting inside bound functions, a maximum of 64 replicated attributes per instance with 50-character names and string values, and Tools not fully supported yet. https://create.roblox.com/docs/projects/server-authority
- **Nystrom's Game Programming Patterns** (readable online). The ones that shape architecture: Game Loop, Update Method, Component, Event Queue, Service Locator. The ones that shape performance: Object Pool, Spatial Partition, Dirty Flag, Data Locality. Use State and Command for input and replays, and Type Object for data-driven content. https://gameprogrammingpatterns.com/contents.html
- **Frameworks:** prefer small composable libraries (Loader, Trove or Janitor, typed networking) over a monolithic framework. Use ECS (jecs) where entity counts are high. https://devforum.roblox.com/t/is-the-knit-framework-still-reliable/3386821

### 3.2 Code review checklist (Roblox)
Compiled from the official security and performance docs cited above. Items marked * are standard practice that I could not re-verify on the DevForum this session because the search budget ran out.
1. Every RemoteEvent handler checks the type, range and finiteness of every argument (reject NaN and inf)*, checks ownership and distance, and is rate-limited.
2. No currency, price, damage or cooldown value is ever read from the client.
3. Every `:Connect` has a matching cleanup (Trove or Janitor). The instance count is flat after 10 respawns (MicroProfiler memory).
4. No `while true do wait()` polling*. Use events, `task.wait`, or Heartbeat with a budget. The frame stays under 16.67 ms on the server.
5. DataStore code is session-locked (ProfileStore). Save on leave and in BindToClose. There are no leaderboards inside profiles.
6. Code is strict-typed and luau-lsp analyze, selene and StyLua all pass.
7. The code is still correct with StreamingEnabled (no WaitForChild that never resolves on far parts)*.
8. Profile on mobile before shipping.

### 3.3 Level design rules of thumb
- Measure the player first (the metrics "zoo" map). Hallways at least twice the player's width, doors narrower than halls, a landing every 12-16 steps, stairs at 30-35 degrees. Test scale during blockout because it costs far more after art. Use gridded placeholder textures and set camera height and FOV early. Test modular kits by building loops with them. https://book.leveldesignbook.com/process/blockout/metrics
- Plan the critical path, gates, sightlines and landmarks (Disneyland's "weenie" landmark pulls visitors along long sightlines). https://book.leveldesignbook.com/process/blockout/wayfinding, https://book.leveldesignbook.com/studies/irl/disneyland
- Heuristic from the gamedev-skills level-design skill: any required gap or ledge on the critical path over about 0.7 of the player's measured reach needs a reason **[unverified heuristic]**. https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/level-design/SKILL.md
- Roblox Humanoid defaults commonly used for metrics: WalkSpeed 16, JumpPower 50 / JumpHeight 7.2, gravity 196.2 studs/s², MaxSlopeAngle 89 **[unverified this session; the API page did not show defaults]**. Measure them in-engine with execute_luau.
- The Naughty Dog GDC 2018 Level Design Workshop (David Shaver on blockmesh and lighting) is linked from https://www.blog.radiator.debacle.us/2018/03/gdc-2018-how-to-light-level-slides-and.html **[slides not read]**.

### 3.4 Economy and retention numbers (Roblox, real data)
GameAnalytics 2026 report covers 500+ games with 1M+ MAU, Aug 2025 to Jul 2026 (https://gamedevreports.substack.com/p/gameanalytics-key-roblox-and-roblox, https://www.gameanalytics.com/reports/2026-roblox-report):
- Retention, median vs top 1%: D1 **10.3% vs 22.2%**, D7 **1.6% vs 9.1%**, D30 **0.5% vs 4.7%**. The widely repeated "20% D1 is good, 40% excellent" is called inflated.
- Session: median game session 9.8 min (top 1%: 21.1). Median playtime 22.4 min per day per player.
- Monetisation: 3.80% of players pay. Median payer spends $0.81. Median-game ARPPU is $0.70 (top 1%: $55.31).
- Platforms: 44% play on mobile and PC, 40.8% on PC only, 11.6% on mobile only.
- Idle and simulator maths: `cost_next = base × r^owned`, production grows linearly and multipliers stack, and the bulk-buy formula is `b·r^k(r^n−1)/(r−1)`. AdVenture Capitalist's first generator uses r = 1.07. Costs grow exponentially and production polynomially, so players hit a wall that prestige resets. https://www.gamedeveloper.com/design/the-math-of-idle-games-part-i
- Roblox's own guidance: focus on D1 and session time first, then D7 and D30. https://create.roblox.com/docs/production/analytics

---

## 4. Best learning resources
1. OpenGameEval paper plus repo, to see what an expert Roblox agent is graded on. https://arxiv.org/html/2610.02563
2. Roblox Creator Docs: security tactics, Server Authority, performance (identify and improve), Script Profiler, Luau Execution. Links in sections 1.3, 1.5 and 3.1.
3. *Game Programming Patterns* (Nystrom). https://gameprogrammingpatterns.com/
4. *The Level Design Book* (metrics, blockout, wayfinding, case studies). https://book.leveldesignbook.com/
5. *Game Mechanics: Advanced Game Design* (Adams and Dormans), the Machinations chapter. https://www.oreilly.com/library/view/game-mechanics-advanced/9780132946728/ch05.html
6. GameAnalytics Roblox Benchmark Report 2026. https://www.gameanalytics.com/reports/2026-roblox-report
7. GameDevBench paper, for its failure taxonomy and visual feedback results. https://arxiv.org/html/2602.11103v2
8. awesome-game-gen paper index. https://github.com/Scriptwonder/awesome-game-gen
9. The DevForum threads on ProfileStore, ByteNet, Packet and Zap, which are where library maintainers explain their design trade-offs (links in 2.1).
10. Kenneth Hullett, Joshua Tremblay and kmjn notes on analytical level metrics. https://www.kmjn.org/notes/analytical_metrics.html

---

## 5. TOP 10 actions, ranked by impact

| # | Action | Why (evidence) | How to verify |
|---|---|---|---|
| 1 | **Make "explore before edit" a hard rule** in roblox-sauce and roblox-studio-workflow: before any multi_edit or execute_luau write, call search_game_tree, script_read and inspect_instance on everything the task touches, and list implied expectations ("what would a player assume?"). | OpenGameEval associates exploration with +10-13 points. Missed implied expectations are its top failure. | Run 20 OpenGameEval tasks with and without the rule and compare pass@1 and all@5. |
| 2 | **Adopt OpenGameEval as our benchmark.** Run a fixed 30-task subset every time a Roblox skill changes. | It is the only Roblox-specific agent benchmark, built by Roblox with the same tool names we use. | Track the score in the vault. A skill change ships only if all@5 does not drop. |
| 3 | **Two-phase self-check on every Roblox task.** (a) A `check_scene` Luau assertion through execute_luau. (b) A `check_game` run: start_stop_play, character_navigation, user input, console read, then stop. Never accept "the error went away" as done. | OpenGameEval's scoring design, and SWE-bench evidence that loops need an external signal. | Each finished task leaves a saved assertion script plus its pass log in the repo. |
| 4 | **Static gate:** luau-lsp analyze (strict), selene (Roblox std) and StyLua --check run after every Luau edit. Wire them into a hook. | Free deterministic signal. Roblox's own CI demo uses selene plus StyLua. | Zero warnings on a fixture project, and a deliberately broken script is caught. |
| 5 | **Test harness:** Lune for pure-logic modules, Jest-Lua in-engine through execute_luau or Open Cloud Luau Execution (on a dedicated test place, 5 requests per minute). | Jest-Lua runs only in Roblox. Luau Execution is the official headless route. | `npm`-style one-liner runs every spec and returns a non-zero exit code on failure. Test it with a known failing spec. |
| 6 | **Visual verification:** after every build or visual change, take a screen_capture contact sheet (4 angles plus top-down), and record video for motion. Optionally add ColinEdw-style orthographic blueprint renders from part data. | GameDevBench: feedback raised 41.1% to 52.0%, and video beat screenshots. Visual tasks are the weakest category. | Use the concept-target-visual-gate skill, and an independent vision judge scores before and after. |
| 7 | **Map-metric linter in Luau:** spawn-to-objective PathfindingService reachability, raycast sightline grid, parts and triangles per cell, unanchored or floating parts, a gap-vs-reach check against measured Humanoid metrics, a metrics-zoo comparison. | Bauer, TUM thesis, isovists, Word2World's A\* check. Agents are weak at judging space visually. | Seed a map with a blocked door, a floating part and an impossible jump. The linter must flag all three. |
| 8 | **Remote-security reviewer:** a checklist skill that walks every RemoteEvent through the five threat-model questions, plus a fuzz script that fires each remote with NaN, inf, huge, wrong-type and 1,000-per-second payloads during a playtest. | Roblox security tactics page. Server Authority adoption for competitive games. | Plant three vulnerable remotes. The reviewer plus fuzzer must catch all three, with no server errors on valid input. |
| 9 | **Economy simulator:** a Python or Luau script that models faucets, sinks, cost curves (r of about 1.07-1.15) and prestige across simulated player cohorts, and outputs time-to-wall and inflation. Compare targets against the GameAnalytics percentiles. | Machinations method, idle-game maths, real benchmark numbers. | For a given design, report hours to each milestone and currency stock over 30 simulated days. It must flag runaway inflation in a seeded bad design. |
| 10 | **Performance pass automation:** a playtest with N bots, then capture_script_profiler, capture_micro_profiler and get_memory_breakdown, then a report of the top functions over budget and instance growth after 10 respawns. | Official profiling docs: 16.67 ms budget, leak signature, profile on mobile. | Plant a leaking connection and a hot loop. The report must name both scripts. |

Also worth doing: install nothing new until it is scanned. Review gamedev-skills/awesome-gamedev-agent-skills (15.6k stars) and EL4CTEO/roblox-skills for skills we are missing (Godot headless testing, Unity NavMesh, the soft-lock check), and copy EL4CTEO's "CI type-checks every Luau example" idea into our own skill repo.
