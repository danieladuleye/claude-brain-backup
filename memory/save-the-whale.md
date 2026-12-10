---
name: save-the-whale
description: "Save the Whale (started 2026-11-12, unpublished Place1): the lobby-to-run party game. Architecture, the verified loop, whale asset ids, the terrain liquid-channel law, and what's still open."
metadata:
  node_type: memory
  type: project
  originSessionId: 09075e05-e978-4b9e-b1fc-73fd4c6fd67f
  modified: 2026-11-13T02:49:19.741Z
---

**REJECTED 2026-11-12.** Daniel on the finished build: "utter bullshit", "this idea is ass", the whale model and the other models "ass". **Do not publish.** His architecture correction: the lobby is the START place and the run is a SEPARATE place added to the same experience; you put its place id in the teleport code. Never run lobby and game in one place again. The idea goes to the graveyard; the terrain-water law and the reserved-server notes below are still true and reusable.

Originally Daniel's pick from [[big-job-trend-research]] ("might be it lowkey, we won't know until we try"). He gave full permission on 2026-11-12 to build the whole game, playtest and publish. **Still unpublished (placeId 0) and unsaved**: computer-use access to Studio was declined twice while he was away, and nothing else can create a new experience.

**Loop (verified in solo playtests):** stand on a lobby pad → party menu → start → beach. Keep the whale wet with the Bucket, dig a channel from the sea to its nose with the Shovel, water creeps up the channel, then hold the Push prompt to slide it home. Coins on win, next whale is further up the beach.

**One place does both jobs.** A reserved server (`PrivateServerId ~= ""` and `PrivateServerOwnerId == 0`) is a run; anything else is the lobby. In Studio there's no teleport, so the same server swaps mode (`workspace` attribute `Mode`). Reserved servers use the current API: a GUID in `TeleportOptions.ReservedServerId` (`ReserveServer` is deprecated). Run settings wait in MemoryStore HashMap `Runs` under that GUID, never in teleport data. **The live teleport path has never run**; only the Studio fallback is tested.

**Where things are:**
- `ServerScriptService.Game.Main` + `Services`: Data (DataStore `WhaleSave_v1`), Party (pads), Travel, Run, Dig.
- `StarterPlayerScripts.Game.Main` + `Controllers`: Ui, PartyMenu, Hud, Tools.
- `ReplicatedStorage.Game`: `Config` (every number), `Remotes`, `State` (run attributes: Phase, Wet, Flood, Push, Stage).
- World baked in Edit mode: beach terrain at the origin (shore z=0, sea toward -Z, sea level y=0), `Workspace.Lobby` dock at x=1000 with 4 pads.
- UI: `StarterGui.GUI.Frames.Party` (Tackle cartoony, no UICorners), `Frames.Result`, `GUI.Hud`.

**Whale:** `ServerStorage.Whale`, head toward -Z. Mesh rbxassetid://123504764975342 (model 71073073825928, 3,400 tris, 20x9x39 studs), texture rbxassetid://99391534983434 (decal 105204719678076), eyes are Ball parts. Source: `Documents\Assets\03 Blender and 3D\Whale\` (`whale.py` lofts the body, `texture.py` paints the skin in the same around/along space as the UVs). Blender MCP wasn't connected, so it ran through `blender.exe -b --python`.

**Terrain water law (cost three playtests):** water is its own layer. `WriteVoxels` with `Enum.Material.Water` into a cell that has sand does nothing useful, and `ReadVoxels` reports that cell as Sand. Use `ReadVoxelChannels` / `WriteVoxelChannels` with `SolidOccupancy` and `LiquidOccupancy`. The read result carries a `Size` key that the write rejects, so copy the channels into a fresh table.

**Solo rule (Daniel):** never too taxing alone. Drain and push distance scale UP with party size from a solo baseline (`Config.DrainPerSecond`, `Config.PushStep`).

**Open:** publish and save; live teleport test; mobile and console check; tool models are plain parts; no nets, tide or weather yet; no carry-over classes; no `!reset` / `!tutorial` owner commands ([[owner-dev-commands]]); lobby is a bare dock. `simulate_mouse_input` coordinates didn't match the screenshot (viewport was 992x494 against a 1240x618 capture), so drive tests through remotes.
