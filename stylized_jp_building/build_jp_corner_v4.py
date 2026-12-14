import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_jp_building"
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import build_jp_corner_v2 as v2
import build_jp_corner_v3 as v3

OUT_BLEND = os.path.join(BASE_DIR, "stylized_jp_corner_building.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_jp_corner_building.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v4_hero.png")


def add_vertical_grime_and_boost_ao(mat, ao_dist=1.4, ao_factor=0.62, grime_strength=0.24):
    """Boosts Ambient Occlusion crevice shading AND injects procedural vertical rain-streak weathering."""
    if not mat or not mat.use_nodes:
        return
    nt = mat.node_tree
    nodes = nt.nodes
    links = nt.links

    bsdf = None
    ao_node = None
    ao_ramp = None
    ao_mix = None
    for n in nodes:
        if n.type == 'BSDF_PRINCIPLED':
            bsdf = n
        elif n.type == 'AMBIENT_OCCLUSION':
            ao_node = n
        elif n.type == 'VALTORGB':
            ao_ramp = n
        elif n.type == 'MIX' and n.blend_type == 'MULTIPLY':
            # Pick the AO multiply node feeding BSDF Base Color
            if any(l.to_node == bsdf and l.to_socket.name == "Base Color" for l in n.outputs[2].links):
                ao_mix = n

    if ao_node:
        ao_node.samples = 12
        ao_node.inputs["Distance"].default_value = ao_dist
    if ao_ramp:
        ao_ramp.color_ramp.elements[0].position = 0.08
        ao_ramp.color_ramp.elements[0].color = (0.16, 0.19, 0.24, 1.0)
        ao_ramp.color_ramp.elements[1].position = 0.86
        ao_ramp.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)
    if ao_mix:
        ao_mix.inputs["Factor"].default_value = ao_factor

    # Inject subtle procedural vertical rain-streak / painterly grime right before BSDF Base Color
    if bsdf and grime_strength > 0.0 and bsdf.inputs["Base Color"].is_linked:
        src_socket = bsdf.inputs["Base Color"].links[0].from_socket
        for l in list(bsdf.inputs["Base Color"].links):
            links.remove(l)

        tc = nodes.new("ShaderNodeTexCoord")
        tc.location = (-520, 420)
        mp = nodes.new("ShaderNodeMapping")
        mp.location = (-340, 420)
        # Stretched vertically (small Z scale) for authentic rain/weathering streaks!
        mp.inputs["Scale"].default_value = (1.8, 1.8, 0.28)
        noise = nodes.new("ShaderNodeTexNoise")
        noise.location = (-140, 420)
        noise.inputs["Scale"].default_value = 1.6
        noise.inputs["Detail"].default_value = 6.5
        noise.inputs["Roughness"].default_value = 0.65

        ramp_g = nodes.new("ShaderNodeValToRGB")
        ramp_g.location = (60, 420)
        ramp_g.color_ramp.elements[0].position = 0.28
        ramp_g.color_ramp.elements[0].color = (0.52, 0.50, 0.45, 1.0)  # Lived-in warm-grey weathering
        ramp_g.color_ramp.elements[1].position = 0.72
        ramp_g.color_ramp.elements[1].color = (1.0, 1.0, 1.0, 1.0)

        mix_g = nodes.new("ShaderNodeMix")
        mix_g.data_type = 'RGBA'
        mix_g.blend_type = 'MULTIPLY'
        mix_g.location = (220, 220)
        mix_g.inputs["Factor"].default_value = grime_strength

        links.new(tc.outputs["Object"], mp.inputs["Vector"])
        links.new(mp.outputs["Vector"], noise.inputs["Vector"])
        links.new(noise.outputs["Fac"], ramp_g.inputs["Fac"])
        links.new(src_socket, mix_g.inputs[6])
        links.new(ramp_g.outputs["Color"], mix_g.inputs[7])
        links.new(mix_g.outputs[2], bsdf.inputs["Base Color"])


def apply_v4_materials(M):
    # 1. Dark matte asphalt (#2B2F36 in sRGB -> ~0.024, 0.028, 0.037 linear) with roughness 0.78!
    asphalt = M["asphalt"]
    for n in asphalt.node_tree.nodes:
        if n.type == 'RGB':
            n.outputs["Color"].default_value = (0.032, 0.037, 0.046, 1.0)
        elif n.type == 'BSDF_PRINCIPLED':
            n.inputs["Roughness"].default_value = 0.78
            if "Specular IOR Level" in n.inputs:
                n.inputs["Specular IOR Level"].default_value = 0.18

    # Subtle grounded sidewalk curb
    for n in M["curb"].node_tree.nodes:
        if n.type == 'RGB':
            n.outputs["Color"].default_value = (0.20, 0.21, 0.20, 1.0)

    # 2. Boost AO crevice shading (1.4m, 0.62) + painterly vertical rain-streak grime on facades!
    for key, grime in [
        ("stucco_cream", 0.28),
        ("stucco_sage", 0.28),
        ("concrete", 0.30),
        ("pilaster_teal", 0.22),
        ("slate_blue", 0.24),
        ("cornice_teal", 0.18),
        ("wood_honey", 0.18),
        ("wood_warm", 0.18),
        ("ac_body", 0.22),
    ]:
        if key in M:
            add_vertical_grime_and_boost_ao(M[key], ao_dist=1.40, ao_factor=0.62, grime_strength=grime)

    # 3. Rich warm golden-hour ramen glow & window reflection pop against cool shadow!
    for n in M["interior_glow"].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Color"].default_value = (1.0, 0.56, 0.18, 1.0)
            n.inputs["Emission Strength"].default_value = 1.65

    for n in M["vitrine_glow"].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Color"].default_value = (1.0, 0.88, 0.62, 1.0)
            n.inputs["Emission Strength"].default_value = 1.15

    for n in M["window_warm"].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Strength"].default_value = 0.78

    # Deepen background towers so neither side clips white under low golden sun
    for n in M["bg_tower"].node_tree.nodes:
        if n.type == 'MIX' and n.blend_type == 'MULTIPLY':
            if n.inputs["Factor"].default_value >= 0.5:
                n.inputs["Factor"].default_value = 0.80
                n.inputs[7].default_value = (0.36, 0.48, 0.62, 1.0)


def apply_v4_lighting_and_camera(col_ctx):
    scene = bpy.context.scene
    scene.cycles.samples = 96
    scene.view_settings.exposure = -0.55
    try:
        scene.view_settings.look = 'AgX - Medium High Contrast'
    except Exception:
        pass

    # Dramatic Late-Afternoon Anime Sun:
    # Elevation = 18.5 deg, Azimuth = -56 deg (warm golden raking light across upper facades & vertical sign!)
    world = scene.world
    for n in world.node_tree.nodes:
        if n.type == 'BACKGROUND':
            n.inputs["Strength"].default_value = 0.48
        elif n.type == 'TEX_SKY':
            n.sun_intensity = 1.55
            n.sun_elevation = math.radians(18.5)
            n.sun_rotation = math.radians(-58.0)
            n.sun_size = math.radians(1.1)
            n.air_density = 1.35
            n.dust_density = 1.05
            n.ozone_density = 2.6  # Deep crisp anime blue zenith contrasting warm golden sun!

    # Reposition offscreen foreground shadow-caster so a crisp diagonal shadow blankets
    # the entire foreground asphalt street while leaving upper facades bathed in golden raking light!
    if "Offscreen_ShadowCaster" in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects["Offscreen_ShadowCaster"], do_unlink=True)
    # With sun_rotation=-58 deg, sun rays come from front-left (-X, -Y) toward (+X, +Y).
    # Make Offscreen_ShadowCaster invisible to camera (visible_camera=False) so it NEVER blocks
    # the Camera Shop while still casting a crisp diagonal shadow across the foreground asphalt!
    wf_sh = v2.WallFrame((-13.5, -15.5, 0.0), yaw_deg=18.0)
    mat_sh = bpy.data.materials.get("Asphalt_Street")
    sh_obj = wf_sh.box("Offscreen_ShadowCaster", 0.0, 0.0, 2.8, 26.0, 3.0, 5.6, mat_sh, col_ctx)
    if sh_obj:
        sh_obj.visible_camera = False

    # HERO WORM'S-EYE WIDE ANGLE CAMERA (street-level z=1.65m, 23.5mm wide, dramatic upward tilt!)
    cam_obj = scene.camera
    cam_obj.data.lens = 23.5
    cam_obj.location = Vector((-1.05, -17.8, 1.65))
    target = Vector((0.20, -0.4, 5.75))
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
    v3.add_v3_street_polish(M, col_ctx)
    v2.setup_lighting_and_camera(col_lgt)

    v3.refine_v3_materials(M)
    apply_v4_materials(M)
    apply_v4_lighting_and_camera(col_ctx)

    # Pack all 17 textures & save final .blend
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved V4 .blend:", OUT_BLEND)

    # Export clean GLB (hiding offscreen shadow caster)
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
    print("Exported V4 GLB:", OUT_GLB)

    # Render V4 Cinematic Hero Shot
    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V4:", OUT_RENDER)


if __name__ == "__main__":
    main()
