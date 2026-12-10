---
name: reverse-engineer-skill
description: "Our own \"reverse engineer anything\" skill (built 2026-11-22) — use it for any teardown or clone-the-style request; the REA lessons behind it"
metadata:
  node_type: memory
  type: reference
  originSessionId: 60b6e3df-3923-412d-8e7a-fcc732d4a5dc
  modified: 2026-11-22T23:45:10.863Z
---

`~/.claude/skills/reverse-engineer/` (built 2026-11-22 at Daniel's request). Loop: gate, triage/route, cheapest inventory, seen/inferred/unknown evidence, parity checklist, build ours, score with the same tools, done after two passing rounds, one-line lesson in references/lessons.md.

Scripts:
- `triage.py`: any file, by magic bytes
- `roblox_game.py`: public stats, passes and badge funnel for any game
- `look.py`: palette and layout numbers for images

Videos route to [[reel-study]], whose compare.py is the video scorecard.

**Why lean, not REA's MCP:** morluto/rea (474K stars) tested no better than a plain-CLI skill, at about 2x the cost (rea-lab, leanrea). Lookalike repos (NabilRFG12/...) are malware-lure pattern; only use official sources. See [[skill-security-scanning]].

Vault note: `90 - Research Inbox/2026-11-22 - Reverse Engineer Anything Research.md`.
