---
name: assets-folder-rule
description: "Standing permission - use dev assets in OneDrive Desktop Assets freely, and move Roblox-related files found on the laptop into their proper place there, telling Daniel what moved."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-01T02:19:07.881Z
---

**The places on this laptop are Daniel's (2026-11-01): "i made those places / bought them".** Use them freely as references and to learn from, and don't treat them as off limits. The exception is the two Slime pack backups, which are the DMCA'd packs from Split a Slime: don't ship those in a game.

**Open Cloud:** a key exists in the environment variable `ROBLOX_OPEN_CLOUD_API_KEY`. Never print its value. Check its scopes and owner before relying on it, and only make live uploads when asked.

**Free asset sites to check whenever I need assets:** clearlydev.com and builtbybit.com/resources/roblox (Daniel says "buildbybit"). Check price and license per listing. Daniel also has Discord servers with lots of assets; I can't see those unless he shares links or files.

`C:\Users\Eriol\Documents\Assets` is the home for Roblox dev material. Use its assets freely. When I find Roblox-related files elsewhere on the laptop, move them to the proper folder there and tell Daniel what I moved.

**Why:** Daniel asked for this on 2026-11-01: "move them to that asset folder and place them in the proper place. js lmk whatever ur moving".

**How to apply:** log every move in `Assets\organization-moves.csv`. Never move things that break by moving: git repos and active workspaces (`Documents\New project` once failed mid-move and needed a rollback), `.codex`, `.claude`, Roblox app folders, AutoSaves, or tool folders that configs point at. Tell him about those instead. Check licenses before shipping assets in a game. Moved 52 files on 2026-11-01. Slime pack backups from the Desktop are now in `02 Roblox Studio\Templates and Imports`. Six junctions in the user folder had been dead since the rename from `Roblox Dev Stuff` and were repointed the same day. If this folder is ever renamed again, repoint them. Related: [[roblox-sauce-vault]].
