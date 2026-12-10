---
name: new-player-60s-audit
description: Standing rule from Daniel (2026-11-25): whenever a game is finished, play its first 60 seconds as a brand-new player, rank every confusing, boring or stuck moment by how many players would leave there, then fix the top 3 in his code.
metadata:
  type: feedback
---

Whenever I finish making a game (or a big feature that changes the first session), I play the first 60 seconds as a **brand-new player**, using his real scripts and UI: a fresh save, `!reset` first, mobile-sized viewport too.

Then:
1. List every moment a new player could get **confused** (what do I do, where do I go, what does this button mean), **bored** (waiting, nothing moving, reading) or **stuck** (no money, blocked path, prompt hidden, tutorial not advancing).
2. **Rank them by how many players would leave at that moment.** Earlier and more universal moments rank higher; anything in the first 10 seconds beats anything later.
3. **Fix the top 3 in his code**, then re-run the 60 seconds to confirm.

**Why:** Daniel asked for it as a standing step. First-session drop-off decides discovery (see [[success-formula]], [[kids-and-select-launch-gate]]).

**How to apply:** this needs a playtest, so ask for the go-ahead first ([[codex-working-preferences]]: never start a playtest unasked). Solo, one client. Write the ranked list into the handoff with the evidence (time stamp, screenshot) for each moment.
