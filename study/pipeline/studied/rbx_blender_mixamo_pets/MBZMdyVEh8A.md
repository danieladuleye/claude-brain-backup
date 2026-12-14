STUDIED 2026-12-14
# Mixamo -> Blender -> Roblox R15: deleting root XYZ channels + upper-body-only attack split
11:56 long, 30 fps. Clean modern `.fbx` pipeline (no legacy Roblox Blender add-on required) for importing Mixamo combat moves onto R15 and layering them over live movement.

## What the frames show
- **0:00–2:24 (Mixamo -> FBX):** uploads a custom/shared R15 rig to `mixamo.com`, picks a `Right Hook` punch, and downloads `.fbx` **`Without Skin`** (`1:57`).
- **3:13–4:52 (the Blender root-slide fix):** explains why raw Mixamo `.fbx` imports slide, twist, or drift off the character in Roblox: Mixamo bakes root translation onto the root bone. Opens Blender, imports `.fbx`, switches to **Graph Editor**, expands the **Root bone**, selects **`X`, `Y`, and `Z Location` channels, and deletes them** (`4:03–4:25`). Exports `.fbx` with **`Selected Objects` / `Armature` only** and **unchecks `Add Leaf Bones`** (`4:52`).
- **5:15–7:21 (Studio FBX import + upper/lower split):** publishes the place to Roblox (required for Animation Editor FBX import), opens Studio Animation Editor on an R15 Block Rig -> `... -> Import -> From FBX Animation`, previews `Right Hook`, and publishes `HookFull`. Then **deletes the `LeftUpperLeg`, `LeftLowerLeg`, `RightUpperLeg`, `RightLowerLeg` tracks** (`6:31–7:21`) and publishes a second clip `HookUpperBody`.
- **9:22–10:52 (why split upper-body?):** playtests pressing `F` while running: `HookFull` locks/corrupts the legs mid-run (`10:07`), whereas `HookUpperBody` blends cleanly over Roblox's default Run animation so the player can punch while sprinting (`10:52`).

## Technique (my words)
1. **Fix Mixamo root drift in 10 seconds in Blender:** `Graph Editor -> Root bone -> delete X/Y/Z Location channels`, then export `Armature` only with **`Add Leaf Bones` unchecked**.
2. **Split combat animations into `UpperBody` for mobile attacks:** deleting leg tracks in Studio's Animation Editor lets higher-priority `Action` punches layer cleanly over Roblox's built-in `Movement` walk/run without sliding or leg snapping.

## What I take / fix
- **Deleting Root `X/Y/Z Location` channels + unchecking `Add Leaf Bones`** is the cleanest modern Mixamo-to-Roblox `.fbx` export recipe.
- **Always make an `UpperBody`-only variant (delete leg tracks)** for any melee swing, reload, or spell cast meant to fire while moving.
