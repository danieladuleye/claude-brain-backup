---
tags: [backlog, queue, rodeo, research, assets]
status: Queue written 2026-11-28 from Daniel's messages sent while usage was out. Work top-down. Tick items off with the note they produced.
---

# Daniel's backlog, in order

## The plan from Wednesday 2026-12-02 (the usage reset)
Daniel's call (2026-11-28): **work on both games**, the word ladder and Rodeo Royale. Nothing gets analysed before Wednesday; until then everything is just saved.

**Rules for every day**
- Urgent work first.
- Each finished item gets a vault note and a tick here.
- Use the lightest tool that works, so the usage lasts the week.
- Start a fresh chat or session when a block of work finishes (context stays fresh).
- Never playtest without Daniel's OK.

**Day 1 (Wed): finish where we stopped**
1. **Re-run the four unfinished chart teardowns:** incremental/ASMR, survival/story, new formats, combat/PvP. Their game lists are saved in `charts1126/*.json`.
   - One agent each, and each returns its report as text (agents can't write files).
   - Re-pull the charts first, since six days will have moved them.
   - Merge the results into [[2026-11-26 - Live Chart Study (The New Wave)]].
2. **Study the two word-game videos:** QPriDcFUGMk (MmiiGames on Last Letter) and dgMlDAYesQw.
3. **Write the word ladder's game design doc** in Daniel's pitch template, scored against the ranking signals:
   - the table layout (the seat count tells you the mode)
   - turn rules and a move timer
   - puzzle generation from a word graph (always solvable, with a par)
   - bots for empty seats
   - the first 60 seconds
   - monetisation (hints, skips, cosmetics, table themes)
   - the title, and a thumbnail using the meme trick

**Day 2: Rodeo rework research**
4. **How games that need more than one player keep people:**
   - empty-server fixes and bots
   - co-op stakes and rivalry
   - the party/casual retention numbers
5. **Audit Rodeo against the Success Formula and the new-wave formulas** (title as the loop, hidden luck rolls, Server Luck, offline income, Christmas update).
6. **Write the Rodeo rework design doc:** the new loop, the cuts, what's broken or clunky and how to fix it, an update cadence, and a Christmas release date.

**Day 3 onward: build both, alternating**
7. **Word ladder:** a prototype in a fresh saved place, starting with the dictionary and word graph, then tables and bots, then UI (stud or cartoony, per Daniel).
8. **Rodeo:** the rework from the design doc. Pets and eggs once Daniel has bought Kash's pack: learn hatching, rigging and animating.

**In the gaps (light work)**
9. **The ~40 saved videos and the tweets,** batched by topic with reel-study and tweet-study. Order: word-game and Rodeo-relevant ones first, then UI (the phoxik shorts with the UI MAKER method), then VFX and animation, then YouTube channel growth.
10. **Tools:** check kalo.gg and devstack.works. Scan the SyphoDev roblox-ai-skills repo with SkillSpector before installing anything. Find @ooStarwa… (big-bang.studio) for the thumbnail method.
11. **Animation:** learn Roblox animation from tutorials, frame by frame.
12. **BuiltByBit:** collect the free Roblox resources category by category. Scan every one before it goes into `D:\Assets\04 Asset Library`. Daniel does any human verification.

**Only when Daniel says go:** the Discord resource sweep, and playing Roblox on his laptop.

## 1. Urgent: the next game
- [x] **Decision: Rodeo Royale vs the word-ladder game.** My call is Rodeo first (reasons are in the chat, 2026-11-28).
  - **Pets:** the chart study shows the animal and pet wave is the biggest new money on Roblox right now.
  - **Word games:** they top out around 5k CCU (BASTA/STOP 5.2k, Finish The Word 4.3k, Last Letter 522 now) and they're party/casual, which his own rule avoids.
- [ ] **Word ladder (Daniel's counterpoint, 2026-11-28).**
  - **His case:** ladder reels are all over Instagram, and Last Letter was itself a TikTok loop brought to Roblox.
  - **Last Letter's numbers:** MmiiGames, released 2025-06-23, about 131M visits, a peak of 8k-18.5k CCU depending on the tracker (RoWatcher, RoTrends). It's at about 520 now.
  - **What that means:** a trend import can spike to about 10k+, then fade over months.
  - **Cost:** cheap (tables, a dictionary, a word graph for puzzle generation, bots for empty seats). It could ship while the pet pack is pending.
- [ ] **Rodeo rework research.** How games that need more than one player keep people (party and casual retention, empty-server fixes, bots, co-op stakes), and how to rework Rodeo's loop to be fun, fast and polished. Use [[2026-11-26 - Live Chart Study (The New Wave)]] (the throw and steal formulas, Server Luck, co-op throw).
- [ ] **Rodeo pets.** Daniel is buying either Kash's 100 Stud Pets or 100 Stud Eggs (kashtheking.com). Then: learn egg hatching, rig and animate them, and wire them in.
- [ ] **Rodeo updates plan,** so players don't get bored (cadence, events, a Christmas update).
- [ ] **Christmas release target** for Rodeo, measured against the Success Formula.
- [ ] Finish the four unfinished chart clusters (incremental/ASMR, survival/story, new formats, combat/PvP).

## 2. Learn from what he sent
- [ ] **Videos to study with reel-study** (game ideas, design, UI, VFX, building, YouTube):
  - dqQJ17MD3MM, PYqv7ge9EqU, SoHupQjWUTQ, nLuxSFg5viw, kg_h09_x7no, hNKlyjF91xo, gc7K98RlOik, 17DGro3FUlM, BNdHkeKRUdE, 8q6kdFVL_fY, mNIV-kOU20w, WWDQa8J4WpM, wo-gtWQWPrk
  - dUmh6GAvJ-E, FnsIL4zPCQg, ahJMTw-Zai0, _JyiKfNNqls, 59tHOudTZdw, H6XPzbRKjqM, ntjVykMw0As, IBt7nGXE3hk, 3CgvKc9DqLw, mLMXeMWmTwU, LZOohZHsJus, Ty0IVOpNtik, 5rSW0m-2EnY
  - lrubtajkaeI, HFcegpPPvpI, tzsvOXX031E, YfkeCv16mzw, p0OVrQBkdYE (sent 2026-11-30)
  - **Sent 2026-12-03:** tphZAmAzNbg, 6bOnylegC0A, YZxuy0jx_eQ, AE9h4cXEawU. Also the tweet x.com/JeffBezos/status/2127828099622695164 and two repos (scan with SkillSpector before installing): github.com/Jessdevzz/ROBLOX-Dynamic-Npc-Animations, github.com/VynoxGames/claude-roblox-blender-skill-uiverse.
  - **Word ladder game:** dgMlDAYesQw (sent 2026-11-28), QPriDcFUGMk, MmiiGames on how he made Last Letter (a TikTok loop brought to Roblox). Study this one first if the word game goes ahead.
  - **Daniel, 2026-11-28:** save the videos only, and study them when there's more usage.
  - **YouTube channel:** gxuE9X47nV8, DiEJJLDwgf4, 6rNer7ybunU, LcWhjsNVm8Q, KoGT6LokHBE, EZzztgpSaTU, -PoyiiGhoNo, zoz3PSMqets, plus the best results for "how to monetize a youtube channel". Tie this to the recap channel (memory `manhwa-larper-new-era`) and the faceless-niche RPM chart (anime recaps about $4.12 RPM, easy to make).
  - **The phoxik UI shorts:** UMFd-I0jDcs (stud shop button) and H3KeeuUxFAY (animated shop). Follow the "UI MAKER" prompt he pasted: frames every 0.5 s, exact values, a rebuild, side-by-side comparisons, and wait for his approval.
- [ ] **Tweets with tweet-study:** samiYT13/2126514412584644612, KinderDev/2126372158087614961, 0xKense1/2126782790440030653, 0xKense1/2116639754598903932. Also find **@ooStarwa…** (Star, big-bang.studio, thumbnails: "meme inside a winning thumbnail = 33x impressions").
- [ ] **Reddit:** r/robloxgamedev "how do y'all get your game ideas" (1relr7l).
- [ ] **Repo (sent 2026-12-03):** github.com/VynoxGames/claude-roblox-blender-skill-uiverse. Scan it with SkillSpector before installing anything.
- [ ] **Tools to evaluate:** kalo.gg, devstack.works (free trackers, early trends, creator revenue estimates, title checker), and the github.com/SyphoDev-yt/roblox-ai-skills repo (**scan with SkillSpector before installing**).
- [ ] **The "How to make games with AI" sheet** (patch, kalo):
  - Already adopted: one look per game, never fake an asset, wind-up and freeze-on-hit in VFX, make the game test itself, measure what feels off.
  - New: AI-video flipbook VFX (film the effect alone on black, cut a flipbook, layer it in code).
- [ ] **Learn Roblox animation** frame by frame (the Animation Editor, keyframes, easing), from tutorials.

## 3. Assets (when there's time)
- [ ] **builtbybit.com/resources/roblox/** (every category, starting with graphics-ui): download every FREE resource into `D:\Assets\04 Asset Library`. Scan each one first. Daniel does any human verification himself.
  - Also study the paid listings' pictures and rebuild their UI and effects for practice.
  - Note cheap rigged packs worth buying to learn from, like the 50 Studs Animal Pack.
- [ ] Fortnite (UEFN) resources, only if needed.
- [ ] Later goal: get good enough to **sell our own assets**.

## 4. Later, when Daniel says go
- [ ] **Discord sweep:** go through his servers' resource channels with computer use and download open-source files we don't have. He'll name the servers and the time.
- [ ] **Play Roblox games on his laptop** while he's in class: play the interesting ones, understand their loops, take notes. Needs his go-ahead, and never touch his account settings or spend.

## Drawing and video (set up 2026-12-03)
- **Krita installed** via `winget install KDE.Krita`. Blender is already installed.
- **Kdenlive installing** via `winget install KDE.Kdenlive` (open-source video editor).
- **KritaPilot** (github.com/jowinjohnchemban/kritapilot) is the Krita MCP server: 98 tools covering brushes, layers, animation, video, plus bundled art skills (anime-illustration, character-design, comic-storyboard, color-grade, etc).
- **Scan verdict (2026-12-03): the score is CRITICAL (100) but the findings are false positives for an AI-client MCP.** Per memory `skill-security-scanning`, scores are noisy and the lines matter:
  - All 4 CRITICAL "tainted flow" findings are reading an API key from env and calling an AI provider API (OpenAI, Anthropic, Groq, Cohere, Deepseek, Mistral, etc.). That IS what an AI client does.
  - The HIGH "Agent Snooping / Env Harvesting / Credential Access" findings are the same pattern.
  - All HTTP destinations are legit AI provider public APIs or public asset libraries (openverse, polyhaven). No self-modification. The only localhost call is tagged `loopback only`.
- **Installed & wired (2026-12-03):**
  1. `pip install kritapilot` (1.0.20) in dedicated venv `C:\Users\Eriol\Tools\kritapilot-venv\`.
  2. `kritapilot install` deployed the plugin to `C:\Users\Eriol\AppData\Roaming\krita\pykrita\kritapilot_plugin` and turned it on in `C:\Users\Eriol\AppData\Local\kritarc`.
  3. Wired as `krita` MCP in `C:\Users\Eriol\.claude.json` and `C:\Users\Eriol\.gemini\config\mcp_config.json`.
  4. **Next step on first use:** open Krita so the plugin creates `~/.kritapilot/token` and starts the loopback bridge on `127.0.0.1:5679` (`kritapilot doctor` verifies all links).
- **Kdenlive MCP:** none exists yet. For now I can edit videos with ffmpeg directly and drive Kdenlive's project XML. A thin MCP is worth writing later.

## Later ideas (Daniel's suggestions, 2026-12-03, not urgent)
- **AI playing games:** lumine2-ai.org, shown as proof that it's possible. Ties into the "play Roblox on his laptop" item above.
- **Hand-drawn animation study:** 221 verified YouTube tutorials, 28 GitHub repos, and Sakugabooru study tools collected in [[2026-12-03 - Hand-Drawn & Anime Animation Study Library]] and `D:\Assets\05 Guides and Research\Animation Study\` (ready for `study.py` frame-by-frame analysis and recreation in Krita through KritaPilot).

## Tweets I checked (2026-12-03)
- **x.com/noahduck283/status/2127948342420492335** — real but Chinese. It's "stop telling AI to make combat 'feel juicy', just use terms from hit games": 6 industry buckets of terms the AI understands. **Worth a full translate-and-study pass later** for how we brief the AI.
- **x.com/GMIDave/status/2128001873273577750** — real post but **it's a Claude Pro scam/clickbait** ("get Claude PRO for free, no credit card"). Ignore it.

## Thumbnail research (started 2026-12-03)
- **Pulling the icons and in-game thumbnails of the top 60 chart games into `D:\Assets\05 Guides and Research\Chart Thumbnails 2026-12-03\`** for study. ~3 images per game (icon plus 3 thumbnails), auto-named.
- Then dissect them against Tap's recipe (title match, one scene telling the whole game, realistic object on cartoony background, first-person hands).

## OneDrive first look (2026-12-03)
- The OneDrive process is running.
- C: has 199 GB free; D: has 135 GB free. The old 7% baseline is gone (that was the panic).
- Still to diagnose: specific sync errors. I'll run the full check in a dedicated pass (OneDrive event log, folder lock errors, the queued files count via the icon menu).

## Done 2026-11-28
- **watervfxtest.mp4 checked:** it looks legit. Same scene, same element vocabulary (core orb, crescent slashes, ground ripple, sparks) and matching timing after one round of feedback. Differences: wispier slashes, splashes that read as fire not water, fewer droplets. The method is our `concept-target-visual-gate` loop done with video. **Copy it for VFX:** reference video beside a capture_video render, then a scored diff.
