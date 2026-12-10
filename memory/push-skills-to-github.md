---
name: push-skills-to-github
description: "Every new or changed Claude skill gets committed and pushed to Daniel's skills backup repo"
metadata:
  node_type: memory
  type: feedback
  originSessionId: e392b986-a88f-4781-92a7-e35ea23a36a7
  modified: 2026-12-10T06:07:08.766Z
---

Always push Claude skills to GitHub: `~/.claude/skills` is a git repo -> github.com/danieladuleye/claude-skills-backup (branch main). After creating or editing any skill: `git add -A`, commit (with Co-Authored-By line), `push`. Keep `.gitignore` (pycache) in place.

**Why:** Daniel asked (2026-12-10): "make sure u always push ur claude skills to our repos... every new skill u get or make".

**How to apply:** do it in the same turn the skill changes; no need to ask again. First push was the roblox-pet-modelling skill ([[pack-pet-design-rules]]).
