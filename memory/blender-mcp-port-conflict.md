---
name: blender-mcp-port-conflict
description: Blender MCP timeouts on 9876 = two add-ons (blender_mcp_bridge + Blender Lab mcp) both bound to 9876; stop the bridge
metadata:
  node_type: memory
  type: reference
  originSessionId: e392b986-a88f-4781-92a7-e35ea23a36a7
  modified: 2026-12-09T20:53:15.636Z
---

Blender has two MCP add-ons enabled, both on port 9876: `blender_mcp_bridge` (operator `bpy.ops.mcp.start_server/stop_server`, logs "MCP Bridge started") and Blender Lab's official `bl_ext.user_default.mcp` (operator `bpy.ops.blmcp.server_start`, Preferences > Add-ons > MCP). Both bind on Windows, so requests time out ("Blender connection timed out at localhost:9876", connection accepted then dropped).

Fix (2026-12-09): in Blender's Python console run `bpy.ops.mcp.stop_server()` and keep the Blender Lab one running. The Claude `Blender` MCP tools speak the Blender Lab protocol. Consider disabling `blender_mcp_bridge` permanently (ask Daniel first).

The Blender Lab MCP (`extensions/user_default/mcp`) is installed ONLY in Blender 5.1 and 5.3, not 4.5. Blender 4.5 has only `blender_mcp_bridge`, so the Claude Blender tools never answer from 4.5. Computer-use clicks don't register in Blender (keys do: ctrl+PageDown switches workspaces). When the MCP is down, don't stall: build headless with `C:\Users\Eriol\Apps\Blender\5.3.0\blender.exe --background --factory-startup --python script.py` and render to PNG (used for car tutorials T05/T06 in `Documents\Assets\03 Blender and 3D\Cars\`).

Second cause (2026-12-14, possibly misdiagnosed): only ONE process on 9876, yet calls time out and the UI ignores clicks while CPU sits at 0. Blender's main loop is blocked (Antigravity's `live_car_watcher.py` window). Diagnose with `Get-NetTCPConnection -LocalPort 9876` + a CPU delta check; the fix is to close that Blender and reopen it. Daniel wants this fixed by me, not handed to him ([[be-the-captain]]).

Also: Studio's File > "Export as .obj" exports the WHOLE PLACE (310 MB). Exporting only the selection is right-click > Export Selection in Explorer.

**Real cause and fix (2026-12-14, confirmed working):** any Blender 4.5 with the old `blender_mcp_bridge` add-on also listens on 127.0.0.1:9876 and swallows the requests, so the Lab MCP times out (the TCP connect succeeds, but nothing answers). `Get-NetTCPConnection -LocalPort 9876 -State Listen` shows which PID owns it. Fix: hover that Blender's 3D view, press Shift+F4 (opens a Python console), type `bpy.ops.mcp.stop_server()`, then start or restart Blender 5.3. The bridge is now disabled in 5.3's prefs (`Workshop\workshop_boot.py`). Keyboard input works in Blender through computer-use; clicks don't. A window started by Start-Process opens minimised; restore it with user32 ShowWindow(h,3).
