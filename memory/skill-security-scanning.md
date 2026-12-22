---
name: skill-security-scanning
description: "Scan any third-party skill or plugin with NVIDIA SkillSpector before installing it; the scanner is noisy, so read the flagged lines before calling anything malicious."
metadata:
  node_type: memory
  type: reference
  originSessionId: 53f648f2-cdae-429f-a6a6-efaf4c26756d
  modified: 2026-11-21T05:32:04.097Z
---

**Before installing any skill or plugin, scan it first.** Daniel said "don't download viruses" (2026-11-20).

**The scanner:** NVIDIA SkillSpector 2.12, installed via pipx with Python 3.13 (it needs 3.12 or 3.13 for its YARA wheels; 3.14 won't build). The exe is at `~/.local/bin/skillspector.exe`.

**Commands:**
- `skillspector scan <path-or-github-url> --no-llm --format json > report.json`
- Don't pass `--output`. It errors on Windows ("Safe file output is unsupported"), so redirect stdout instead.
- `--recursive` on `~/.claude/skills` stops after about 32 skills because of a size limit. Scan the rest one by one.
- `--no-llm` keeps it offline. It still checks dependencies against OSV.dev.

**Baseline from 2026-11-20:** every installed skill and plugin is clean once you read the actual lines. The score is pattern-based and noisy. Known false positives:
- `blender-lpm-skill`: sends the user's own fal.ai key to fal.run, which is what it's for.
- `graphify`: rule lines like "Never skip…", and an `rm` of its own temp file.
- `blender-asset-qa`: Python cache files (`__pycache__` .pyc) that Blender created on 2026-11-15.
- `hybrid-creature-modeling`: tests calling `exec` on the skill's own functions.
- `roblox-ui-styles`: "update this skill" gets flagged as a "rogue agent".
- Official plugins (hookify, claude-code-setup, ralph-loop): documentation examples.

**How to judge a result:** a high score alone means nothing. Open each CRITICAL or HIGH finding's file and line. Real red flags: sending data to a URL the skill isn't about, obfuscated or base64 code, cache or binary files you didn't create, instructions telling the agent to hide things from the user.

Related: [[dev-tools-installed]]

**Installed 2026-11-25 after scanning:** 8 Roblox skills from `gamedev-skills/awesome-gamedev-agent-skills` (11k stars, Apache-2.0, pushed 2026-11-12): roblox-luau, roblox-networking, roblox-datastores, roblox-physics, roblox-characters, roblox-simulator-economy, roblox-ui, roblox-studio-workflow. SkillSpector found 0 high or critical, only low and medium noise. The only external links are the Lune releases and Roblox's official studio-agent plugin. They're technique references; **roblox-sauce still wins on style and rules.** Also built our own: `ai-model-pipeline`, `game-psychology`, `tweet-study`.

**Installed 2026-12-19 after scanning and reading every high or critical flag (all false positives):** virality-skills 0.10.1 (`roblox-thumbnails`, `roblox-ui-packs` updated; `roblox-gameplay`, `intelfy-vfx` new) and `roblox-vfx-animation` (adnvli/vfxskill). Watch: the Intelfy API route in `roblox-gameplay` keeps uploaded videos indefinitely for training and needs their Discord, so prefer local analysis. Uploads through `roblox-vfx-animation` are permanent Roblox assets.

2026-12-19, awesome-roblox-skills list (81 repos): 68 copied as plain files to `C:\Users\Eriol\roblox-skills-library`, reached through the `roblox-skill-library` skill. Microsoft Defender found no threats, and SkillSpector's high and critical flags (first 15 per repo read) were false alarms. Held back `gamerytzombie306-alt/DEVCORE`: not malware, but it ships pentest and credential-collection skills. 8 repos had no SKILL.md, 3 were empty, 1 no longer exists. Don't push the shelf to the public backup; licences weren't checked.
