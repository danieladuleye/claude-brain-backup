import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_city_bus"
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import build_city_bus_v1 as bus_v1
import build_city_bus_v2 as bus_v2

OUT_BLEND = os.path.join(BASE_DIR, "stylized_city_bus.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_city_bus.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v3_hero.png")


def polish_v3(M, col_bus, col_stop):
    # 1. Seamless curved bus shelter roof (close tiny gaps between slats!)
    for o in col_stop.objects:
        if o.name.startswith("Shelter_RoofSeg"):
            o.scale.y = 1.24

    # 2. Move terracotta planter cleanly beside the left side of shelter so Route 42 Map is 100% unobstructed!
    for o in col_stop.objects:
        if o.name == "Planter_Pot" or o.name.startswith("Leaf_Blade"):
            o.location.x -= 5.85
            o.location.y += 0.25

    # 3. Position "BUS ONLY" cleanly inside hero camera frame (100% readable!)
    if "Road_BusOnly" in bpy.data.objects:
        ro = bpy.data.objects["Road_BusOnly"]
        ro.location = Vector((6.95, 0.95, 0.008))
        ro.scale = Vector((0.84, 0.86, 1.0))

    # 4. Upgrade background city windows to rich dark reflective glass with subtle warm interior glow!
    mat_bg_win = bpy.data.materials.get("City_BG_Win")
    if mat_bg_win and mat_bg_win.use_nodes:
        for n in mat_bg_win.node_tree.nodes:
            if n.type == 'RGB':
                n.outputs["Color"].default_value = (0.04, 0.07, 0.12, 1.0)
            elif n.type == 'BSDF_PRINCIPLED':
                n.inputs["Roughness"].default_value = 0.12
                n.inputs["Metallic"].default_value = 0.25
                n.inputs["Emission Color"].default_value = (1.0, 0.78, 0.44, 1.0)
                n.inputs["Emission Strength"].default_value = 0.22

    # 5. Add clean sidewalk expansion-joint lines for grounded urban detail
    wf = bus_v1.Frame((0.0, 0.0, 0.0), 0.0)
    for jx in range(-12, 16, 3):
        wf.box("Sidewalk_Joint", float(jx), -4.6, 0.181, 0.03, 5.9, 0.004, M["dark_trim"], col_stop)

    # 6. Slightly wider & lower cinematic hero camera + 96 samples!
    scene = bpy.context.scene
    scene.cycles.samples = 96
    scene.view_settings.exposure = -1.24
    cam = scene.camera
    cam.data.lens = 27.0
    cam.location = Vector((12.0, -7.6, 1.95))
    target = Vector((1.0, -0.5, 1.65))
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()


def main():
    bus_v1.MAT_CACHE.clear()
    bus_v1.clear_scene()
    col_bus = bus_v1.get_col("Stylized_City_Bus")
    col_stop = bus_v1.get_col("Bus_Stop_Diorama")
    col_lgt = bus_v1.get_col("Lights_And_Camera")

    M = bus_v1.init_materials()
    bus_v1.build_stylized_city_bus(M, col_bus)
    bus_v1.build_bus_stop_diorama(M, col_stop)
    bus_v1.setup_lighting_and_camera(col_lgt)

    bus_v2.fix_bus_v2(M, col_bus)
    bus_v2.fix_diorama_and_city_backdrop(M, col_stop)
    bus_v2.refine_v2_materials_and_lighting(M)
    polish_v3(M, col_bus, col_stop)

    # Pack all 6 custom textures & save final .blend
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved Bus V3 .blend:", OUT_BLEND)

    # Export clean Roblox/game-ready GLB!
    bpy.ops.export_scene.gltf(
        filepath=OUT_GLB,
        export_format='GLB',
        use_visible=True,
        export_materials='EXPORT',
        export_texcoords=True,
        export_normals=True,
        export_apply=True
    )
    print("Exported Bus V3 GLB:", OUT_GLB)

    # Render V3 Hero Master Shot
    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered Bus V3:", OUT_RENDER)


if __name__ == "__main__":
    main()
