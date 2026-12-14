import bpy
import bmesh
import math
import os
from mathutils import Vector, Matrix, Euler

# Reuse our clean V2 architecture module and upgrade lighting, materials, street props, framing & GLB export!
import sys
BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_jp_building"
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import build_jp_corner_v2 as v2

OUT_BLEND = os.path.join(BASE_DIR, "stylized_jp_corner_building.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_jp_corner_building.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v3_hero.png")


def add_v3_street_polish(M, col):
    """Adds authentic anime Japanese street details: painted road edge line, utility pole + overhead wires."""
    wf = v2.WallFrame((0.0, 0.0, 0.0), 0.0)
    # Crisp painted white Japanese street edge line curving past the corner
    mat_line = v2.make_anime_mat("Road_Line_White", base_color=(0.74, 0.75, 0.72), roughness=0.85, ao_strength=0.2)
    wf.box("RoadLine_C", 0.0, -5.6, 0.004, 16.0, 0.16, 0.008, mat_line, col)
    wf.box("RoadLine_L", -9.2, -4.4, 0.004, 9.0, 0.16, 0.008, mat_line, col)

    # Classic Japanese concrete utility pole on far-left alley edge with transformer & overhead wires!
    wf_pole = v2.WallFrame((-10.4, -2.6, 0.0), 0.0)
    wf_pole.cylinder("Utility_Pole", 0.0, 0.0, 5.4, 0.14, 10.8, M["concrete"], col, segs=14)
    # Crossarms
    wf_pole.box("Pole_Arm1", 0.0, 0.0, 9.8, 1.85, 0.10, 0.10, M["dark_metal"], col)
    wf_pole.box("Pole_Arm2", 0.0, 0.0, 8.9, 1.55, 0.10, 0.10, M["dark_metal"], col)
    # Cylindrical pole transformer drum
    wf_pole.cylinder("Pole_Transformer", 0.34, 0.0, 8.2, 0.24, 0.72, M["ac_body"], col, segs=14)
    # Overhead anime power lines draping cleanly from utility pole toward the corner building!
    v2.add_sagging_cable((-9.6, -2.6, 9.8), (-1.6, -2.6, 10.4), sag=0.85, radius=0.016, mat=M["cable"], col=col, name="Overhead_Wire1")
    v2.add_sagging_cable((-9.8, -2.6, 8.9), (-1.6, -2.6, 9.5), sag=0.72, radius=0.014, mat=M["cable"], col=col, name="Overhead_Wire2")


def refine_v3_materials(M):
    """Deepens asphalt & interior warm glow so nothing clips to white under crisp daylight."""
    # Richer grounded matte asphalt (prevents blown-out white street on sunlit left!)
    asphalt = M["asphalt"]
    for n in asphalt.node_tree.nodes:
        if n.type == 'RGB':
            n.outputs["Color"].default_value = (0.11, 0.125, 0.145, 1.0)

    # Deeper curb stone
    curb = M["curb"]
    for n in curb.node_tree.nodes:
        if n.type == 'RGB':
            n.outputs["Color"].default_value = (0.34, 0.35, 0.33, 1.0)

    # Rich amber ramen interior glow (no white clipping so lanterns & bowls pop!)
    ig = M["interior_glow"]
    for n in ig.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Color"].default_value = (1.0, 0.54, 0.16, 1.0)
            n.inputs["Emission Strength"].default_value = 1.35

    # Warm cream vitrine glow (so miniature cameras read sharply!)
    vg = M["vitrine_glow"]
    for n in vg.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Color"].default_value = (1.0, 0.86, 0.58, 1.0)
            n.inputs["Emission Strength"].default_value = 0.92

    # Slightly deeper warm sunset window glow
    ww = M["window_warm"]
    for n in ww.node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Strength"].default_value = 0.62

    # Slightly deeper atmospheric slate on background towers so sunlit side doesn't clip white
    bt = M["bg_tower"]
    for n in bt.node_tree.nodes:
        if n.type == 'MIX' and n.blend_type == 'MULTIPLY':
            if n.inputs["Factor"].default_value == 0.55:
                n.inputs["Factor"].default_value = 0.72
                n.inputs[7].default_value = (0.58, 0.70, 0.84, 1.0)


def refine_v3_lighting_and_camera():
    scene = bpy.context.scene
    scene.cycles.samples = 96  # Extra crisp final render!

    # Balanced anime daylight exposure — crisp shadows, zero blown highlights!
    scene.view_settings.exposure = -0.88

    # Tune Nishita sky sun angle & ozone for vibrant Makoto Shinkai blue sky + clean warm/cool split
    world = scene.world
    for n in world.node_tree.nodes:
        if n.type == 'BACKGROUND':
            n.inputs["Strength"].default_value = 0.45
        elif n.type == 'TEX_SKY':
            n.sun_intensity = 1.35
            n.sun_elevation = math.radians(31.0)
            n.sun_rotation = math.radians(-46.0)
            n.ozone_density = 2.4

    # Soften interior point lights slightly so they warm up counters without blowing out walls
    for name, energy in [("Ramen_Interior_Light", 95.0), ("Ramen_Counter_Light", 80.0), ("Cam_Shop_Light", 55.0)]:
        if name in bpy.data.objects:
            bpy.data.objects[name].data.energy = energy

    # Refine Hero Camera: pull back slightly & aim up a touch to reveal rooftop water tank + stairwell + full street!
    cam_obj = scene.camera
    cam_obj.data.lens = 25.0
    cam_obj.location = Vector((-1.15, -20.4, 2.50))
    target = Vector((0.15, -0.3, 6.25))
    direction = target - cam_obj.location
    cam_obj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()


def main():
    v2.MAT_CACHE.clear()
    v2.clear_scene()
    col_hero = v2.get_or_create_collection("Hero_Corner_Building")
    col_cam = v2.get_or_create_collection("Camera_Shop")
    col_ctx = v2.get_or_create_collection("Street_And_Context")
    col_lgt = v2.get_or_create_collection("Lights_And_Camera")

    M = v2.init_materials()
    v2.build_hero_corner_building(M, col_hero)
    v2.build_camera_shop(M, col_cam)
    v2.build_street_and_context(M, col_ctx)
    add_v3_street_polish(M, col_ctx)
    v2.setup_lighting_and_camera(col_lgt)

    refine_v3_materials(M)
    refine_v3_lighting_and_camera()

    # Pack all textures & save final .blend
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved V3 .blend:", OUT_BLEND)

    # Export clean GLB (Roblox / web / game-engine ready!)
    # Temporarily hide offscreen shadow caster so GLB stays clean
    if "Offscreen_ShadowCaster" in bpy.data.objects:
        bpy.data.objects["Offscreen_ShadowCaster"].hide_viewport = True
    bpy.ops.export_scene.gltf(
        filepath=OUT_GLB,
        export_format='GLB',
        use_visible=True,
        export_materials='EXPORT',
        export_texcoords=True,
        export_normals=True,
        export_apply=True
    )
    if "Offscreen_ShadowCaster" in bpy.data.objects:
        bpy.data.objects["Offscreen_ShadowCaster"].hide_viewport = False
    print("Exported GLB:", OUT_GLB)

    # Render V3 Master Hero Shot
    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V3:", OUT_RENDER)


if __name__ == "__main__":
    main()
