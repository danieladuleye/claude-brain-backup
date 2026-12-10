---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (edit-mode-parts-only)
---

# Edit-Mode Parts Only

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

When building Roblox games for the user: create world geometry (plots, houses, props, maps) as real baked instances in the editor, NOT procedurally at runtime.

**Why:** the user wants to see and hand-edit everything in Studio like normal parts (move, restyle, duplicate) without code being the source of truth for layout. Stated 2026-07-20 while building `trap-a-robber`'s plot ring.

**How to apply:** generate parts via execute_luau in edit mode (they persist in the place), give instances attributes (like PlotId) so services can index them, and write services that REGISTER existing instances at init instead of building them. Config modules stay as reference knobs + bake-snippet inputs. Runtime creation is fine only for genuinely dynamic things (spawned NPCs, projectiles, VFX).

**NEVER bulk-destroy user-authored world content.** On 2026-07-25 I ran `workspace.Plots:Destroy()` during a concept pivot and wiped hand-built shop stall models plus the mitered conveyor rings the user had iterated on for many turns — work that had to be rebuilt from scratch. Before any destructive world edit: archive to ServerStorage (or copy templates into ReplicatedStorage.Assets) first, and re-read the current structure to see what is user-made vs generated. Reusable models belong in Assets so a map rebuild can never destroy them (that is exactly why the user's Traps/Blocks models survived that incident).

**Material standard (added same day):** every part gets `Material = Plastic` + `MaterialVariant = "Universal"`. The Universal MaterialVariant lives in MaterialService — copy it from Paint a Celebrity into new places (export/import rbxm). Also reuse Paint a Celebrity's map kit for new games: Decor folder (tree ring + bushes + paths), leaderboard shells, tinted baseplate — all transfer clean via export_rbxm/import_rbxm.

