---
tags: [research, instagram, reels, claude-code, tools, short-form, marketing]
status: Researched 2026-11-20 (81 reels). Afterwards installed SkillSpector and claude-code-setup; all existing skills scanned clean.
---

# Claude Code tip reels teardown

Related: [[2026-11-20 - Karpathy How I Use LLMs Breakdown]]

What I looked at, on 2026-11-20:
- **Both reels Daniel sent** (@petergriffin.ai): watched at 2 frames a second, every cut found, audio transcribed.
- **12 more @petergriffin.ai reels**: all transcribed, with an overview strip of each.
- **The top 12 #claudecode reels**: downloaded, transcribed, overview strips.
- **56 more #claudecode reels**: captions and stats only (no video).

Every tool these reels push was looked up on GitHub before anything here was written. **Nothing was installed.**

## The short version

1. **These reels mostly sell the comment-for-DM loop, not the tips.** Most say "comment CLAUDE and I'll DM you". That's a ManyChat-style auto-DM that only fires if you follow. The pinned @petergriffin.ai posts have **36k to 70k comments**, which is what Instagram rewards.
2. **One template copied everywhere.** "Don't use Claude Code until you install these 5 plugins" turns up from nick_saraev (54k likes), petergriffin.ai (75k and 79k), joestoltelive, bob.curtis.creator, 99hud (pt), kairozmind (pt, credits petergriffin), mao_hiiro (jp), classai_id (id) and others. They reuse the same graphics (pixel-Claude mascot, star-history chart, OmniRoute logo card). The list items change a bit; the format never does.
3. **About half the "tips" are noise or risky.** The real built-in commands, and a handful of popular repos, are what's left.
4. **The trend that's actually new (Oct–Nov 2026):** people are using Claude Code as a **video editor and animation studio**. The Peter Griffin format itself is the kind of video these pipelines make. That's the part worth something to us. See "What's worth stealing".

## @petergriffin.ai format, measured

Reel 1 (DavN_06t105, 13 Jul 2026, 79k likes, 2.4k comments, 78s, 28 cuts) and reel 2 (DfVM_VITy5a, 4 Nov 2026, 4.3k likes, 301 comments, 68s, 16 cuts).

| Beat | Time | What happens |
|---|---|---|
| Hook | 0–5s | Stewie complains, envious: *"Peter, everyone's Claude is out here writing entire apps, and mine can't even remember my name five minutes later."* |
| Blame + promise | 5–11s | Peter: *"Because you're using Claude wrong."* Then a number promise: "5 skills / 5 plugins". |
| Skeptic objection | 11–15s | Stewie doubts it: "Claude has over 100,000 skills, you're telling me the fix is only five?" This sets up the list. |
| List | ~10s per item | Name, one-line benefit, Stewie restates it as a question ("So it actually remembers me?"), Peter: "Exactly." |
| Close | last 8s | Stewie: "that's actually a little terrifying". Peter: "comment X / broadcast channel / telegram in bio". It ends on his profile card with a "CLICK HERE" arrow. |

How it's built:
- **Background:** Minecraft parkour footage (keeps people watching), with the speaking character's PNG standing in front. The PNG swaps when the speaker changes.
- **Captions:** 2–3 words at a time, centred, white with **one keyword in cyan**.
- **Insert cards:** every beat gets one in the top third. Logos, a mock terminal, a GitHub README, a star-history chart, a fake "Installing…" progress bar, a meme (Goku powering up, "C'mon, do something…").
- **Pacing:** a cut about every 2.5–4 seconds.
- **Voices:** AI-cloned Peter and Stewie.
- **Captions on the post:** stuffed with a `[keywords: …]` block for Instagram search.

What the account is actually doing:
- **Same script, any product.** The same Peter/Stewie script sells sponsored tools: Klap (5 GTA 6 "clipping money" reels in 6 days), AI-Inspo, FavStash. It also runs "**illegal uncensored AI**" bait. The pinned posts are like that: "how to hide a body", pirate-site lists, "Epstein files", "comment SECRET". Treat everything this account links to as an ad.
- **False claims.** "YouTube pays $2,000–$10,000 per million views" is wrong. Shorts pay roughly tens of dollars per million. "Claude has 100,000 skills" counts every random community skill.

## What the reels push, checked

**Real and popular** (stars and licence as of 2026-11-20):

| Tool | What it actually is | Stars | Notes for us |
|---|---|---|---|
| obra/superpowers | Plan, test, review discipline | 323k | **Already installed** |
| DietrichGebert/ponytail | "Write the least code" style | 196k | We have the `ponytail-review` skill already |
| Graphify-Labs/graphify | Turns code into a graph you can query | 151k | **Installed today** |
| addyosmani/agent-skills | 25 engineering skills | 119k | Overlaps superpowers |
| thedotmack/claude-mem | Memory across sessions | 119k | We already have file memory and the vault. Skip unless that breaks down |
| pbakaus/impeccable | Design vocabulary for agents | 114k | Web UI, not Roblox. Our UI style system beats it for Roblox |
| Panniantong/Agent-Reach | Read X, Reddit, YouTube, Instagram | 114k | Useful for research. Check how it signs in before using |
| heygen-com/hyperframes | Video editing in code | 88k | Part of the video pipeline below |
| usestrix/strix | AI pen-testing | 77k | Web apps only |
| headroomlabs-ai/headroom | Shrinks tool output before it reaches the model | 80k | A local proxy. Only worth it if we keep hitting limits |
| MemPalace/mempalace | Memory system | 61k | Same as claude-mem |
| Yeachan-Heo/oh-my-claudecode | Many agents working together | 41k | Heavy |
| vercel-labs/skills (`find-skills`) | Finds and installs skills | 40k | Claude Code already has skill search built in |
| **NVIDIA/SkillSpector** | **Scans skills for malicious code** | 27k | **The most useful one for "don't download viruses"** |
| **claude-code-setup** | **Official Anthropic plugin**: scans a repo and recommends hooks, skills and subagents | official | **Safe to try** |
| lemomo-ai/lemo-opuscar | 99 film styles made in code | 19k | Video pipeline |
| Vibha-Ramprakash/claude-video-effects | 51 `/effects` presets | 1.1k | Small and new |

**Avoid:**
- **"Use Claude Code free" routers.** FreeLLM API (56k), OmniRoute (89k), free-claude-code (72k), "Nararouter", and the Claude Desktop **Developer Mode → Configure Third-Party Inference → a gateway URL I'll DM you** trick (satwik.js, krishna.ai_9, centered_div_).
  - Every prompt and every file of your code goes to whatever free providers they route to.
  - The answers come from weaker models, so it isn't really Claude.
  - A gateway URL that a stranger sends you by DM can log everything.
  - **Never paste one.**
- **"Uncensored AI" sites** pushed by comment-for-DM.
- **Small tools sold in sponsored posts** (FavStash skills 94 stars, AI-Inspo, Ootto, ChatPlace). They're ads.

**Prompt "secret codes" (mavgpt 116k likes, cindiezhu, nicholas.puru):**
- `/godmode`, `L99`, `/ghost` and `OODA` are **not features**. They're just words. Claude has no hidden modes. Any effect comes from Claude reading the word as a loose instruction.
- The honest version (itsmariahbrunner, who opens with "most of them do not f***ing work") lists real prompting techniques: **ELI5, pre-mortem, steelman, red team, first principles.** These work because they're plain instructions. A pre-mortem or red team on a game pitch is a good habit for us.
- "Artifacts" is a real claude.ai feature. "Ultrathink" really does ask for more thinking.

**Real built-in tips that hold up:**
- `/init` writes a CLAUDE.md. Keep it **under ~200 lines**; it's a table of contents, not a manual (dennisbayo.ai, citing Anthropic).
- `/clear` between topics.
- `/compact` for long sessions.
- `/resume` to pick up yesterday's session.
- `/model`: a fast model for simple tasks, a strong one for hard tasks.
- `/loop 30m <task>` to keep working while you sleep (kadugrowth, 36k likes).
- `/schedule` for cloud routines that run with the laptop off.
- `/plugin` for connectors.
- The Codex plugin, `/codex:setup`, so Claude plans and reviews while Codex builds (ai_jitan_ai, poteto_claudecode). **We already have it.**

## What's worth stealing for our games

1. **The "Claude Code as video editor" setup** (adilet.fndr, melvynxdev, ippeimatsuo, diego.scendit, heyalok.ai, guipaulinooo, itsflxkzy, morrow.studio3d):
   - **Setup:** the Claude desktop app, Code tab, a project folder with `footage / references / exports` subfolders.
   - **Tools:** Remotion or HyperFrames, FFmpeg, Whisper, yt-dlp.
   - **Teach it a style:** feed it 3–5 reference videos you like and it learns the look.
   - **Fix by talking:** "make the hook bigger".
   - **Results they claim:**
     - guipaulinooo: 60 reels in 2 weeks, over 1M views, +11k followers.
     - itsflxkzy: 72k, 42k and 36k views.
     - heyalok: two block-built characters, ElevenLabs voices, mouths and captions synced to each word, rendered locally (1,302 frames in about 3 minutes).
   - **What it means for us:** cheap ad and TikTok creative for our Roblox games without an editor. Gameplay recorded in Studio, plus a scripted hook, plus captions word by word. We already have FFmpeg, yt-dlp and faster-whisper working on this laptop.
2. **The Peter Griffin script shape works for game ads:** complaint hook → "you're doing it wrong" → a skeptic objects → payoff → CTA. A two-character argument over gameplay suits short-form ads for a Roblox game.
   - **Don't use Family Guy characters.** That's copyrighted, and the account risks takedowns. Use original characters.
3. **Reels as research** (kallawaymarketing, 32k likes): batch-analyse dozens of competitors' videos for hooks, format and structure. That's what this note did by hand. It could become a skill.
4. **Comment-for-DM** drives the algorithm on Instagram, but it's spammy and depends on follow-gates. Not for a Roblox game page.

## Raw material

These files are in the session's temporary folder and **may be wiped**. Move them if they're needed:
- Videos, transcripts, captions, contact sheets: `C:\Users\Eriol\AppData\Local\Temp\claude\7d2bd553adb2e118\53f648f2-cdae-429f-a6a6-efaf4c26756d\scratchpad\reels\` (`captions.txt`, `tag2_captions.txt`, `*/*.txt`).
- Tools installed for this research: `yt-dlp` and `graphifyy` (both via pipx, isolated). Downloads were video files only.
