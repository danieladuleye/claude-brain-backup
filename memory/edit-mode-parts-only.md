---
name: edit-mode-parts-only
description: "Build all world parts/models as baked edit-mode instances, never runtime-generated — scripts wire up what exists"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: e8a2f739-8ef8-4a98-8144-96eaa23b6efe
  modified: 2026-07-27T01:52:42.888Z
---

When building Roblox games for the user: create world geometry (plots, houses, props, maps) as real baked instances in the editor, NOT procedurally at runtime.

**Why:** the user wants to see and hand-edit everything in Studio like normal parts (move, restyle, duplicate) without code being the source of truth for layout. Stated 2026-07-20 while building [[trap-a-robber]]'s plot ring.

**How to apply:** generate parts via execute_luau in edit mode (they persist in the place), give instances attributes (like PlotId) so services can index them, and write services that REGISTER existing instances at init instead of building them. Config modules stay as reference knobs + bake-snippet inputs. Runtime creation is fine only for genuinely dynamic things (spawned NPCs, projectiles, VFX).

**NEVER bulk-destroy user-authored world content.** On 2026-07-25 I ran `workspace.Plots:Destroy()` during a concept pivot and wiped hand-built shop stall models plus the mitered conveyor rings the user had iterated on for many turns — work that had to be rebuilt from scratch. Before any destructive world edit: archive to ServerStorage (or copy templates into ReplicatedStorage.Assets) first, and re-read the current structure to see what is user-made vs generated. Reusable models belong in Assets so a map rebuild can never destroy them (that is exactly why the user's Traps/Blocks models survived that incident).

**Material standard (added same day):** every part gets `Material = Plastic` + `MaterialVariant = "Universal"`. The Universal MaterialVariant lives in MaterialService — copy it from Paint a Celebrity into new places (export/import rbxm). Also reuse Paint a Celebrity's map kit for new games: Decor folder (tree ring + bushes + paths), leaderboard shells, tinted baseplate — all transfer clean via export_rbxm/import_rbxm.
