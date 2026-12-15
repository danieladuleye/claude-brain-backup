# Boot script for the live workshop Blender.
# The old blender_mcp_bridge add-on and the Blender Lab MCP extension both
# want port 9876; the bridge wins the race and the MCP tools time out.
# Turn the bridge off for good, then start the Lab MCP server.
import bpy, addon_utils

for mod in addon_utils.modules():
    if mod.__name__ == "blender_mcp_bridge":
        try:
            bpy.ops.mcp.stop_server()
        except Exception:
            pass
        addon_utils.disable("blender_mcp_bridge", default_set=True)
        bpy.ops.wm.save_userpref()
        print("workshop_boot: blender_mcp_bridge disabled")


def start_mcp():
    try:
        bpy.ops.blmcp.server_start()
        print("workshop_boot: Lab MCP started")
    except Exception as ex:
        print("workshop_boot: MCP start said", ex)
    return None


bpy.app.timers.register(start_mcp, first_interval=4.0)
