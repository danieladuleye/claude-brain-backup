STUDIED 2026-12-14
# Making custom characters (Minecraft-style spider) from scratch in Roblox Studio + troubleshooting
20:31 long, 30 fps. Full end-to-end tutorial building a blocky 8-legged spider character, rigging it with RigEdit, tuning `HipHeight`, wiring custom `Animate` local scripts, and fixing the 3 biggest custom-rig bugs.

## What the frames show
- **0:00–5:10 (building & naming):** constructs an unanchored spider out of Parts (`Head`, `UpperTorso`, `LowerTorso`, `LeftLeg1..4`, `RightLeg1..4`, `Eye`, `Fang`). Explains why **`Head` is mandatory** (Humanoid expects it and puts the nameplate above it; hide nameplate via `Humanoid.DisplayDistanceType = Enum.HumanoidDisplayDistanceType.None`).
- **5:30–7:00 (`HumanoidRootPart` + `PrimaryPart`):** duplicates `UpperTorso` -> names it **`HumanoidRootPart`** (exact casing), makes it transparent, sets **`Model.PrimaryPart = HumanoidRootPart`** (fixes the crooked bounding box).
- **7:20–10:30 (RigEdit: Welds for details, Joints at hinges):**
  - uses **`Create Welds`** for non-animated decorative parts (`Eye -> Head`, `Fang -> Head`);
  - uses **`Create Joints`** (`HumanoidRootPart -> UpperTorso -> LowerTorso / Head`, `UpperTorso -> LeftLeg1..4 / RightLeg1..4`), then **drags the black joint spheres inward from leg midpoints to the body hip sockets** (`9:18`) so legs pivot from the torso instead of spinning around their centers.
- **11:05–12:00 (`HipHeight` fix):** unanchored spider doesn't collapse, but **slides along the floor** until **`Humanoid.HipHeight` is raised to `2`** (`11:40`).
- **12:30–17:40 (animating & `Animate` script):** blocks a shuffling spider walk in Animation Editor, sets Priority to `Movement`, publishes, drops Model into `StarterPlayer` renamed `StarterCharacter`, and plays `walkTrack` when `Humanoid.Running` speed > 0 (`17:01`).
- **18:00–20:31 (the 3 classic custom-rig bugs & fixes):**
  1. **Character walks backward (`18:18`):** `HumanoidRootPart`'s `Front` face (test by dropping a `Decal` onto it) was pointing backward — rotate `HumanoidRootPart` 180°, **and re-link `HumanoidRootPart -> UpperTorso` in RigEdit** (moving parts breaks the joint!).
  2. **`"Following parts are affected by multiple Motor6Ds"` error (`19:30`):** happens when you select child -> parent in the wrong order or rig two parents to one child.
  3. **Parts animate in viewport but don't appear in Animation Editor timeline (`20:10`):** missing `HumanoidRootPart -> Torso` joint — reconnect them in RigEdit.

## Technique (my words)
1. **Debug custom rigs with 4 fast checks:**
   - Drop a temporary `Decal` on `HumanoidRootPart` -> verify `Front` faces forward;
   - Set `Humanoid.HipHeight` > 0 so legs don't drag/skate on the floor;
   - Weld static eyes/fangs (`Create Welds`), joint only moving limbs at hip sockets (`Create Joints` + drag spheres inward);
   - Never rotate/move `HumanoidRootPart` *after* rigging without re-creating its `Torso` Motor6D.

## What I take / fix
- **Temporary `Decal` check on `HumanoidRootPart`** is the fastest way to catch a backward-walking pet/character rig in 2 seconds.
- **The 3 troubleshooting fixes at 18:00–20:31** (`Front` face flipped, multiple Motor6Ds on one child, missing root->torso joint) cover 95% of custom Roblox rig failures.
