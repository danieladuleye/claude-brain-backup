---
name: backup-everything-to-github
description: "Push everything to Daniel's GitHub after every batch of work, not only at the end - which repo gets what, and that claude-brain-backup is public"
metadata:
  type: feedback
---

Daniel (2026-12-10): "always push everything u learn to my github ... even the obsidian vault ... so if anything ever happens to u or this laptop we can always workaround it." Again on 2026-12-21: "make sure u push everything you do to github like in docs like progress and everything and all ur [vids] and shit youve learned".

**Why:** the laptop or the Claude setup could be lost. Progress, notes, learnings and clips must survive.

**How to apply:** after every batch of work, not just at the end of a session:
- Game work (scripts, models, renders, progress docs, clips): the private `danieladuleye/roblox-projects-vault`. Check it's still private first. Clips as small copies, originals stay on the laptop.
- Skills: commit and push `~/.claude/skills` to `danieladuleye/claude-skills-backup`.
- Memory, the Roblox Sauce vault and study notes: `danieladuleye/claude-brain-backup`. **It has been public since at least 2026-12-19**, so no secrets, personal details or strangers' usernames in there. `sync.ps1` in that repo mirrors everything and runs `git add -A`, so look at `git status` first. Other sessions leave files in it that aren't ours to commit.

See [[push-skills-to-github]], [[country-game-asset-plan]].
