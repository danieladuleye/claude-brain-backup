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

Also: Studio's File > "Export as .obj" exports the WHOLE PLACE (310 MB). Exporting only the selection is right-click > Export Selection in Explorer.
