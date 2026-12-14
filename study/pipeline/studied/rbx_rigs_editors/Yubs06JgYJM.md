STUDIED 2026-12-14
# Rigging non-character models (crossbow) in Roblox Studio with Rig Editor
10:19 long, 30 fps. Thorough beginner tutorial showing how to rig a multi-part weapon/prop (`Crossbow`) from scratch using Roblox's `Rig Editor` so it can be animated via `AnimationController` / `Humanoid`.

## What the frames show
- **0:00–1:30 (grouping & unique naming):** selects all parts -> `Ctrl+G` to group into a Model (`Crossbow`), **unanchors every part**, inserts a `Humanoid`, and **gives every single part a unique name** (warns duplicate `"Part"` names break animation tracks).
- **1:39–2:45 (`HumanoidRootPart` + `Head` rule):** creates an invisible (`Transparency = 1`, `CanCollide = false`) bounding-box part named **`HumanoidRootPart`** (exact capitalization) as the root/hitbox. Renames the main movable shaft to **`Head`** (notes Humanoid rigs expect a `Head` part; if overhead display text doesn't update, delete and re-insert `Humanoid` to refresh).
- **3:27–6:58 (branching hierarchy in `Rig Editor`):** opens `Rig Editor`, picks `HumanoidRootPart` as base part, then wires **two independent branches** off `HumanoidRootPart`:
  - Upper branch: `HumanoidRootPart -> Head (shaft) -> LeftArm / RightArm / Front / Top / String`, and chains the arrow sequentially (`Head -> ArrowWood -> ArrowTip`) so rotating `ArrowWood` moves `ArrowTip` without pulling the bow;
  - Lower branch: `HumanoidRootPart -> BaseLow -> Support -> UpperArm` so the stand stays planted while the upper crossbow aims/recoils independently.
- **7:21–10:19 (testing in Animation Editor):** opens Studio Animation Editor, clicks `+ -> Add All Body`, verifies `Head` tilts the upper crossbow without moving `BaseLow`, keys a recoil/reload test, and publishes via `... -> Publish to Roblox` to get the `AnimationId`.

## Technique (my words)
1. **Unique part names are mandatory:** Studio's Animation Editor maps tracks by part name — two parts both named `Part` will collide and refuse to animate cleanly.
2. **Split independent moving sub-assemblies off `HumanoidRootPart`:** connect `BaseLow` and `UpperShaft` as separate siblings under `HumanoidRootPart` rather than chaining them together, so aiming/recoiling the upper turret/bow leaves the stand anchored.
3. **Always set `HumanoidRootPart.CanCollide = false`** on prop/weapon rigs so the bounding box doesn't lift or snag the player.

## What I take / fix
- **Sibling branching off `HumanoidRootPart` (`Upper` vs `Base`)** is the exact pattern needed for cannons, turrets, doors, chests, and multi-piece tools in Roblox.
- Check for **duplicate `Part` names** first whenever Studio's Animation Editor ignores a limb/piece.
