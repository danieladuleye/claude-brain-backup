---
description: First run in a Roblox Studio place - installs SkitKit into the open place and builds a test scene
---
Get SkitKit ready in the Roblox Studio place that is open right now. The person you're helping may have
never used AI or a terminal: say what you're doing in one short plain sentence per step, never paste code
at them, and tell them exactly what to click if you need them.

1. Run `py setup/check.py`. If anything says FIX, fix it first (SETUP.md, "If setup fails").
2. Check Claude can see Studio (Roblox Studio MCP `list_roblox_studios`). If no Studio window shows up,
   tell them: "Please open Roblox Studio, then close and reopen this app." and stop.
   If several Studio windows are open, ask which place to use.
3. Start the sync server in the background: `py tools/sync.py --serve`.
4. Install the kit into the place: run the contents of `studio/install.luau` with the Studio MCP
   `execute_luau` tool (Edit mode).
5. Build the snail demo (`K.setup("snail")`) and make a stills sheet of it (workflow.md, step 6). Open
   `films/snail/out/stills.png` for them and say what it is: "one picture from every shot of a test video".
6. Finish with exactly this: "Ready. To make a video: drag in your voice-over and your characters
   (.rbxm files), then type /make-short and say who is who."

Never change anything in Studio outside Workspace.SkitKit, ReplicatedStorage.SkitKit and ServerStorage.SK_*.
