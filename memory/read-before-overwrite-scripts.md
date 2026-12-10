---
name: read-before-overwrite-scripts
description: "check a script is empty/new before set_script_source; MCP source writes leave NO undo waypoint, so an overwrite is unrecoverable"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 45465b72-f902-4c96-82e6-ad03a8b5644c
  modified: 2026-11-06T06:37:07.376Z
---

On 2026-11-06 I clobbered an existing ServerScriptService.BadgeAwards (1425 chars, written by Daniel or Codex) in My Soccer Card Empire. I did `FindFirstChild(name) or Instance.new` and then `set_script_source`. The old code was lost: `UpdateSourceAsync` writes leave no ChangeHistory waypoint, and the studiosync undo only covers its own mutations.

**Why:** other agents (Codex) and Daniel edit the same place in parallel, so names I think are free often aren't.

**How to apply:**
- Before `set_script_source` on a script fetched with FindFirstChild, check `#s.Source == 0`.
- If it isn't empty, read it and either extend it or back it up to ServerStorage first.
- Re-read shared modules (PlotManager etc.) before editing them; they change under me.

Related: [[adapt-to-daniels-edits]].
