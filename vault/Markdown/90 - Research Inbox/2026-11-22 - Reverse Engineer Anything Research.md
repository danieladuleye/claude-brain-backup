---
tags: [research, github, reverse-engineering, claude-code, skills, tools]
status: Researched 2026-11-22. Nothing installed. Our own skill built from it, at ~/.claude/skills/reverse-engineer.
---

# Reverse Engineer Anything (REA) research

Related: [[2026-11-22 - Faceless Reverse Engineer (Jad) Teardown]], [[2026-11-20 - Claude Code Tip Reels Teardown]]

## The short version

1. **REA = morluto/rea.**
   - What it is: an MCP server plus a skill that lets an agent inspect shipped software (native binaries via Hopper/Ghidra/IDA, Electron/JS, .NET, Android, firmware, websites, runtime traces).
   - Stats: about 474K stars and 115K forks; created 2026-04-14; MIT. The npm package is `rea-agents`.
   - Its showcases are old-game math recovered from x86 (DX-Ball, Touhou) and Notion's Electron clipboard bridge.
2. **The hype is bigger than the gain.** Two third-party tests:
   - rea-lab (482 runs): no significant gain in solve rate, about 2x the time and cost.
   - leanrea (36 runs): one 8 KB plain-CLI skill matched it (74/75 vs 75/75) with 38% less time, 35% less cost and 56% fewer turns.

   **So we copied the method, not the tool.**
3. **What's actually worth taking:**
   - Every claim labelled **seen / inferred / unknown**, with a confidence level.
   - **Route by what the target really is** (magic bytes), cheapest inventory first.
   - **A finding ledger** that you revisit before saying "done".
   - From the Speedrunlab self-learning loop:
     - write the parity checklist ("what 100% means") **before** building
     - score with the same tools on theirs and ours
     - done = every must passes **twice in a row**
     - save one-line lessons after each run
4. **The ecosystem:**
   - Awesome lists: maluramichael (31 KB), AIshihzong (57 KB, has the evidence section), git-sanbu, sqwu/rea-gems.
   - Prompt packs: JoasASantos/REA-Prompts (26 skill packs: feature tracing, cloning, games, WASM ports).
   - Ports to other agents: smartworldarafath/REA_Skill, the DeepSeek bridge, Nix flake, a French guide.
   - Next to it, the "Crafting Apps" trend: storytold's clean-room Rust rebuilds of Photoshop, Word, Excel and AutoCAD (PhotoCraft 81K stars).
   - Lots of game "recomp" repos (some piracy-adjacent).
5. **Danger:** same-name copies.
   - NabilRFG12/Reverse-Engineer-anything is a non-fork copy pushed once, the classic malware-lure pattern.
   - robort-gabriel's "download all apps reverse engineered" repo is the same smell.
   - REA's own README warns about this. Never download from a lookalike.

## What we built: `reverse-engineer` skill

At `C:\Users\Eriol\.claude\skills\reverse-engineer\`. One loop for any target: gate → identify and route → inventory cheapest first → explain with evidence → parity checklist → build ours → score → fix → save the lesson.

- `scripts/triage.py`:
  - what a file really is: magic bytes, sha256, entropy and packing hint
  - PE details (x64, .NET or not, sections), zip/APK/IPA/office detection, asar listing from the header
  - interesting strings, and the route to take next

  Tested on yt-dlp.exe and Obsidian's app.asar.
- `scripts/roblox_game.py`: public, logged-out numbers. Playing now, visits, favourites per 1k visits, like %, the pass ladder with prices, the badge funnel (awards and past day), and a sample of the fullest servers. Tested:
  - **Adopt Me**: 310K playing, 24 passes (5 on sale, 285–795 R$), badge funnel 22.7M down to 1.6M.
  - **Grow a Garden**: 14.8K playing, 36B visits, 89.9% likes; "first carrot" badge at 80% of the top badge.
- `scripts/look.py`: palette with shares, brightness, saturation, contrast, how busy the image is and where (3x3), and the outline colour. For UI, thumbnails and art style.
- `references/`: routes for games (Roblox teardown: numbers, timed session log, economy ratios, feel in frames, UI), media (video via reel-study, UI, art style, 3D, sound), software (Windows-first leanrea table), the parity/gap/ledger templates, and lessons.md.
- Hard lines: no saveinstance or place copiers, no decompiling other people's scripts, no exploits, no cracking or DRM. We take style, pacing, loops and numbers, never assets, names or code.

Scratch copies of the repos read were in the session scratchpad (`re_src`), which can be wiped. This note is the record.
