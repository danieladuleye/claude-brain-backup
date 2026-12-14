STUDIED 2026-12-14
# AI-generated 3D character -> Blender decimate -> Mixamo auto-rig -> playable Roblox R15 StarterCharacter
14:04 long, 30 fps. Full pipeline turning a CSM AI-generated 3D robot into a playable, animated `StarterCharacter` in Roblox Studio via Blender and Mixamo.

## What the frames show
- **0:00–1:30 (CSM -> Blender prep):** generates a low-poly robot in CSM, fixes texture blemishes, imports into Blender, applies **Decimate** modifier to drop triangle count below **Roblox's 10k triangle limit** (~9k tris), centers on the grid, sets origin to bottom, and exports `.fbx` with **`Path Mode = Copy` + Embed Textures** (`1:30`).
- **2:01–2:55 (Mixamo auto-rig):** uploads `.fbx` to Mixamo, places chin/wrist/elbow/knee/groin pins, selects matching finger count (`All Fingers` vs `Mitten`/`No Fingers`), and downloads **Idle** and **Run (`In Place` checked, `With Skin`)** `.fbx` files.
- **3:54–4:25 (Studio import + error fix):** clicks `Import 3D` on the Idle `.fbx` — hits an import error and fixes it by **renaming the file and re-importing**. Deletes extra empty folders if unused.
- **4:52–6:50 (`HumanoidRootPart` + `StarterCharacter` + `Animate`):** builds an invisible `HumanoidRootPart` spanning shoulder-to-pelvis, parents it under `StarterCharacter`, adds `Humanoid` (`RigType = R15`) + guesses `HipHeight` (synced identically inside a custom helper script). Playtests on a dummy to copy Roblox's default **`Animate`** LocalScript into `StarterCharacterScripts`.
- **7:25–10:16 (FBX animations + mesh collision + scale):** imports Idle (`Idle` priority, Loop ON), Run (`Action1`, Loop ON, pasted into both `walk` and `run` slots), and Jump (`In-air` clip, **Loop OFF**, separate Action priority so jumping doesn't glitch!). Sets mesh `CanCollide = false` / `CollisionFidelity = Precise`, tests, then adjusts `Humanoid.HipHeight` and script height identically whenever scaling the rig.

## Technique (my words)
1. **FBX texture packing + decimate before Mixamo:** decimate below 10k tris and export `.fbx` with `Path Mode = Copy` + Embed icon toggled ON so textures survive Mixamo into Studio.
2. **Jump animation = in-air loop only + `Looped = false`:** never download a full take-off/land jump from Mixamo or turn Loop ON — use the mid-air pose with looping OFF so jumps don't jitter.
3. **Sync `walk` and `run` IDs** in `Animate` and disable mesh collision boxes (let `HumanoidRootPart` handle collisions).

## What I take / fix
- **Decimate < 10k + `Path Mode = Copy` + Embed** is the reliable way to send AI/external meshes through Mixamo without losing UVs/textures.
- **Turn OFF Loop on Jump imports** (`11:30`–`13:20`) — classic Roblox custom-character bug avoided.
