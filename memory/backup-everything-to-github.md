---
name: backup-everything-to-github
description: "Push everything learned to Daniel's private GitHub after every session - skills repo + claude-brain-backup (memory, vault, study notes) via sync.ps1"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e392b986-a88f-4781-92a7-e35ea23a36a7
  modified: 2026-12-10T17:34:07.541Z
---

Daniel (2026-12-10): "always push everything u learn to my github ... even the obsidian vault ... so if anything ever happens to u or this laptop we can always workaround it."

**Why:** the laptop or the Claude setup could be lost. Memory, learnings and the vault must survive.

**How to apply:** after any session where something was learned or built:
- Skills: commit and push `~/.claude/skills` to `danieladuleye/claude-skills-backup`.
- Everything else (memory, the Roblox Sauce vault, study notes, Krita and R6 research): run `powershell -ExecutionPolicy Bypass -File C:\Users\Eriol\claude-brain-backup\sync.ps1 "message"`. It pushes to the private repo `danieladuleye/claude-brain-backup`.
- New knowledge files belong somewhere the sync covers, or add them to `sync.ps1`.
- Scan for secrets before adding new sources. Media (mp3/mp4/png) is excluded on purpose.

Make the procedure visible in commit messages. See [[push-skills-to-github]].
