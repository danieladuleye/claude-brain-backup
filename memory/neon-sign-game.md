---
name: neon-sign-game
description: "Neon-sign Roblox game (place 106463684973192) state as of 2026-10-28 from Codex. Press-fit tubing, Blender and Open Cloud pipeline, what is unfinished. Latest active Codex game work."
metadata:
  node_type: memory
  type: project
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-11-01T01:29:45.214Z
---

Imported from Codex 2026-11-01. State as of 2026-10-28; re-inspect before relying on it.

**NOT active:** the ChatGPT handoff dated 2026-10-31 says this was paused or rejected for lack of a satisfying loop. Don't resume it unless the user asks. The pipeline notes below are still reusable.

- **Place** `game`, ID `106463684973192`. **Worktree:** `C:\Users\Eriol\.codex\worktrees\8498\New project` (exists as of 2026-11-01).
- **Mechanic correction from the user:** press tubing from above into CNC-style acrylic grooves with a roller. It is not tracing.
- **Done:** `assets/neon_signs_v2` (31 meshes, audit clean), `assets/neon_armatures_v1`, `assets/neon_press_tool`. Armature asset `125209359858746`, roller `140033992383949` at `ReplicatedStorage.NeonPressKit.PressRoller`, V2 kit at `ReplicatedStorage.NeonKit`, old kit at `ServerStorage.DevBackups.NeonMeshV1`.
- **Not done or unverified:** text and frame builds, the press interaction at runtime. Sources for Love, OPEN and DREAM plus frame variants exist, but builds were still running when the session ended, so check `NeonFrames.fbx`, `catalog.json` and `geometry_audit.json` before trusting them. No playtest has happened, by instruction.
- **Open quality issue:** "Hello doesnt look written in proper calligraphy". Treat it as provisional.
- **Technique:** skinned tubes with bone transforms, not per-frame EditableMesh rebuilds. Prefix bones by design and stroke (`<design>_<stroke>_Press_###`) because repeated names merged on import. Shapely fixed open-edge acrylic backing.

Related: [[codex-working-preferences]], [[roblox-sauce-vault]].
