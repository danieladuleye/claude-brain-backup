---
name: studio-offline-render
description: when Studio can't screenshot (window not drawing), push/pull files over a localhost bridge and render the exact Studio scene in Blender
metadata:
  type: reference
---

Found 2026-11-14 while Daniel was away and Studio's `capture_screenshot` failed ("no frame", screen asleep).

- **Localhost file bridge:** the Studio MCP's `execute_luau` runs as a plugin, so `HttpService:GetAsync/PostAsync` to `http://127.0.0.1:<port>` works without HttpEnabled. A tiny Python server (`bridge.py`: GET serves the scratchpad, POST saves to `drop/`) lets me write scripts locally, lint them with luau-lsp, and push them into Studio with one short call instead of pasting whole sources. Compile-check without running: put the source in a temp ModuleScript as `return function(...) <src> end` and `require` it.
- **Offline renders:** dump every MeshPart's CFrame, Size and Color plus the camera to JSON (POST over the bridge), then `Presents Game\studio_render.py` rebuilds the scene from the same FBX files and renders it with EEVEE. Mesh mapping: blender (x, y, z) lands in Roblox part space as (-x, z, y), recentred on the bounding box. `render.sh` in the scratchpad renders several in parallel and makes a contact sheet.
- Studio asset loads of freshly uploaded meshes can take 10+ seconds each; load one per call or the MCP call times out (the work still finishes).

Related: [[open-all-the-presents]], [[dev-tools-installed]].
