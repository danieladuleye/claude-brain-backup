---
name: owner-dev-commands
description: "Every Roblox game gets owner-only !tutorial and !reset chat commands, Daniel asked for this as a standing rule."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 463bd2dd-8812-41e5-8dbf-330b2f28fb0b
  modified: 2026-11-01T17:47:35.242Z
---

Every game we make gets `!tutorial` (restart the walkthrough from a clean state) and `!reset` (wipe the save) chat commands, working only for Daniel's user id 1753695066.

**Why:** Daniel asked on 2026-11-01: "always make sure to do this every game we make but only for me too." He tests first-session flow repeatedly.

**How to apply:** Add them while building a game's save and tutorial, gated on the server by user id. Hook both `Player.Chatted` and a `TextChatCommand`, deduped. A wipe must skip any before-save snapshot, or the old world gets written back over the blank save. Working example: `DevCommands` in the card shop.

Also from that message: don't change UI he didn't ask to change. Tell him and ask, even when the idea seems good.
