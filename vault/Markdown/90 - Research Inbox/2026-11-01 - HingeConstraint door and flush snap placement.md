---
tags: [roblox, research, physics, building]
status: confirmed-in-studio
verified: 2026-11-01
---

# HingeConstraint door and flush snap placement

Label: Confirmed in a Studio solo playtest unless marked otherwise. Docs read 2026-11-01: [HingeConstraint](https://create.roblox.com/docs/reference/engine/classes/HingeConstraint.md), [hinge guide](https://create.roblox.com/docs/physics/constraints/hinge).

## Servo door on a HingeConstraint

- The docs give the axis (both attachments' X axes) but not the sign of `TargetAngle`. Measure it. With both attachments rotated `CFrame.Angles(0, 0, math.pi / 2)` so X points up, and the door extending along its +X from the hinge, a positive angle swung the free edge toward the door's -Z.
- A hinge on the door's own centre line puts a door opened 180 inside a wall. Put the hinge line beside the door, on the side it opens to. For a 0.3 thick door in a 1 stud wall, an offset of 0.4 left it about 0.2 to 0.3 studs off the wall face.
- To open either way, move both attachments to the other side's hinge line while the door is shut. Both lines hold a shut door in the same place, so it doesn't jump.
- `TargetAngle` of 178 rather than 180 reached its target every run, in both directions. The wrap risk at exactly 180 is a precaution, not tested.
- `AngularSpeed` 3.2 with `AngularResponsiveness` 18 took about 1.4 seconds to settle over 178 degrees, read at about 38 degrees per 0.2 seconds mid-swing.
- `CanCollide = false` on the door, server network owner: it never shoved a character in these runs. Only teleported characters were tested, not walking through it.

## Flush placement

Why ghosts feel broken on an integer grid: with mixed widths, centre snapping can't make edges touch, and invisible keep-out zones refuse space the player can see.

**Rejected:** edge magnets with slide-to-free-side, a hovering and tilting ghost. Daniel called it trash even though the saved layout showed flush edges with no overlaps. Clean data did not mean it felt right.

**Use instead:** modular cells, the pattern in the retail tycoon reference, whose furniture all has a 10 by 10 Base. Every piece fills whole cells with no overhang, the edge lands on a grid line, and pieces join by construction with no snapping code. Show the grid and the no-go cells on the floor while placing, and return a reason from the placement check. A flood fill from the door stops a player walling customers out.

## Placement checks: blame only what changed

A whole-shop reachability check refused every spot because one saved shelf was already unreachable. Test "reachable before and not after", so old state can't poison new placements. On cell-based furniture, run the flood on the same cells the player sees; a finer inflated map disagreed with the visible grid. Confirmed in a solo test, 2026-11-01.

## NPC walking (confirmed by trace in a solo test)

- A humanoid's `MoveTo` settled about 0.9 studs short of its target here. An arrival check tighter than about 1.1 reports failure on every walk, and fallback logic then runs silently. A 0.6 check sent customers to fallback spots outside the walls.
- Corridor raycasts from `HumanoidRootPart` height pass over low furniture. Cast at knee height, a body width apart.
- A 180 degree door mirrors across its hinge line, so the hinge offset is (wall face distance + half door thickness) / 2 for that side. Measure both faces; they can differ.

## Transfer

`export_rbxm` followed by `import_rbxm` carried a full Frame between connected places on 2026-11-01. This corrects the older note that import is dead.
