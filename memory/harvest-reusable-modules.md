---
name: harvest-reusable-modules
description: "Standing rule - whenever a Roblox Studio place or Daniel's modules holder is open, look for reusable modules without being asked, save them, and reuse them in future games. Finding useful modules online is allowed."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-01T01:58:36.457Z
---

Whenever Daniel opens a Roblox Studio place or his modules holder, look for reusable modules and components without being told. Save them, then use them in a future game when it makes sense. Finding useful modules online is also allowed.

**Why:** Daniel asked for this on 2026-11-01 ("look for any like reuseable modules w/o me telling u okay just remmeber to do it").

**How to apply:**
- Check connected Studio instances at the start of Roblox work, and scan new ones. Reading and saving copies is fine; don't edit the place.
- Library: `C:\Users\Eriol\roblox-modules\`, one folder per module with the source, what it does, its dependencies, the place it came from and the date. Keep `INDEX.md` current. Check it before writing a new system. See also [[studio-plugins]] (Module Vault).
- Save only what's reusable: skip game-specific scripts and duplicates.
- Provenance first: never harvest from decompiled rips or other people's games without rights (`slime rng (1).rbxl` is a rip, see Cross-Place GUI Transfer in the vault). Mark third-party code with its license.
- Online modules are candidates until they pass the vault's Roblox Source and Asset Trust Review: pinned version, license, source read, no hidden remotes or loadstring. Saving one doesn't approve it.
- Don't touch credentials or API keys in scripts; strip them and flag them.
