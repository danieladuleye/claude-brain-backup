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

OUT_BLEND = os.path.join(BASE_DIR, "stylized_city_bus.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_city_bus.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v2.png")


def fix_bus_v2(M, col_bus):
    wf = bus_v1.Frame((0.6, 0.95, 0.0), yaw_deg=0.0)
    HALF_W = 1.24

    # 1. FIX Dest_LED orientation: flush & horizontal inside Dest_Box!
    if "Dest_LED" in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects["Dest_LED"], do_unlink=True)
    # Quad local faces -Y; rotate Z=+90 deg -> faces +X; then tilt -12 deg around local Y (which is world Y!)
    mesh = bpy.data.meshes.new("Dest_LED")
    bm = bmesh.new()
    w, h = 1.76, 0.31
    # Build directly facing +X (tilted back 12 deg along +Z) so zero Euler gimbal bugs!
    tilt = math.radians(12.0)
    dx = math.sin(tilt) * (h / 2)
    dz = math.cos(tilt) * (h / 2)
    v0 = bm.verts.new((dx, -w / 2, -dz))
    v1 = bm.verts.new((dx, w / 2, -dz))
    v2 = bm.verts.new((-dx, w / 2, dz))
    v3 = bm.verts.new((-dx, -w / 2, dz))
    f = bm.faces.new((v0, v1, v2, v3))
    uv = bm.loops.layers.uv.new("UVMap")
    for lp, coord in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        lp[uv].uv = coord
    bm.to_mesh(mesh)
    bm.free()
    led_obj = bpy.data.objects.new("Dest_LED", mesh)
    led_obj.matrix_world = wf.mat @ Matrix.Translation((4.622, 0.0, 2.86))
    led_obj.data.materials.append(M["led_dest"])
    bus_v1.link(led_obj, col_bus)

    # 2. FIX License Plate facing +X cleanly (non-mirrored!)
    if "Front_Plate" in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects["Front_Plate"], do_unlink=True)
    pm = bpy.data.meshes.new("Front_Plate")
    bm = bmesh.new()
    pw, ph = 0.54, 0.22
    v0 = bm.verts.new((0, -pw / 2, -ph / 2))
    v1 = bm.verts.new((0, pw / 2, -ph / 2))
    v2 = bm.verts.new((0, pw / 2, ph / 2))
    v3 = bm.verts.new((0, -pw / 2, ph / 2))
    f = bm.faces.new((v0, v1, v2, v3))
    uv = bm.loops.layers.uv.new("UVMap")
    for lp, coord in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        lp[uv].uv = coord
    bm.to_mesh(pm)
    bm.free()
    po = bpy.data.objects.new("Front_Plate", pm)
    po.matrix_world = wf.mat @ Matrix.Translation((4.996, 0.0, 0.49))
    po.data.materials.append(M["plate"])
    bus_v1.link(po, col_bus)

    # 3. FIX Bus Doors: replace solid gray Door_Frame boxes with TRUE PIERCED glazed folding transit doors!
    for o in list(col_bus.objects):
        if o.name.startswith("Door_Frame") or o.name.startswith("Door_Glass") or o.name.startswith("Door_SealMid"):
            bpy.data.objects.remove(o, do_unlink=True)

    for dx in (3.82, 0.90):
        # Outer thin dark frame rails (top, bottom, left, right, center fold)
        dw, dh = 1.16, 2.22
        zc = 1.62
        wf.box("Door_Top", dx, -HALF_W + 0.04, zc + dh / 2 - 0.04, dw, 0.08, 0.08, M["dark_trim"], col_bus)
        wf.box("Door_Bot", dx, -HALF_W + 0.04, zc - dh / 2 + 0.05, dw, 0.08, 0.10, M["dark_trim"], col_bus)
        wf.box("Door_L", dx - dw / 2 + 0.04, -HALF_W + 0.04, zc, 0.08, 0.08, dh, M["dark_trim"], col_bus)
        wf.box("Door_R", dx + dw / 2 - 0.04, -HALF_W + 0.04, zc, 0.08, 0.08, dh, M["dark_trim"], col_bus)
        wf.box("Door_Mid", dx, -HALF_W + 0.03, zc, 0.06, 0.09, dh, M["dark_trim"], col_bus)
        # Horizontal lower door kick bar
        wf.box("Door_Kick", dx, -HALF_W + 0.04, 1.32, dw - 0.08, 0.07, 0.14, M["bus_coral"], col_bus)
        # Clear glazed folding door panes!
        wf.box("Door_PaneU", dx, -HALF_W + 0.05, 2.04, dw - 0.14, 0.025, 1.24, M["bus_glass"], col_bus)
        wf.box("Door_PaneL", dx, -HALF_W + 0.05, 0.92, dw - 0.14, 0.025, 0.62, M["bus_glass"], col_bus)

    # 4. CLEAN UP lowest fender flare overhang so wheel arches hug tires cleanly!
    for o in list(col_bus.objects):
        if o.name.startswith("FenderFlare"):
            if o.location.z < 0.62:
                bpy.data.objects.remove(o, do_unlink=True)


def fix_diorama_and_city_backdrop(M, col_stop):
    # 1. Remove photobombing foreground tree near camera (x > 8, y < -6)
    for o in list(col_stop.objects):
        if (o.name.startswith("Tree_Trunk") or o.name.startswith("Tree_Crown")) and o.location.x > 7.5:
            bpy.data.objects.remove(o, do_unlink=True)

    # 2. FIX "BUS ONLY" road marking UV orientation (facing +Z upward, reading left-to-right!)
    if "Road_BusOnly" in bpy.data.objects:
        bpy.data.objects.remove(bpy.data.objects["Road_BusOnly"], do_unlink=True)
    bm_m = bpy.data.meshes.new("Road_BusOnly")
    bm = bmesh.new()
    rw, rh = 4.4, 1.05
    # Facing +Z upward, text reading along +X when viewed from camera on -Y/+X!
    v0 = bm.verts.new((-rw / 2, -rh / 2, 0))
    v1 = bm.verts.new((rw / 2, -rh / 2, 0))
    v2 = bm.verts.new((rw / 2, rh / 2, 0))
    v3 = bm.verts.new((-rw / 2, rh / 2, 0))
    f = bm.faces.new((v0, v1, v2, v3))
    uv = bm.loops.layers.uv.new("UVMap")
    for lp, coord in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        lp[uv].uv = coord
    bm.to_mesh(bm_m)
    bm.free()
    ro = bpy.data.objects.new("Road_BusOnly", bm_m)
    ro.location = Vector((7.6, 0.95, 0.008))
    ro.data.materials.append(M["bus_only"])
    bus_v1.link(ro, col_stop)

    # 3. Upgrade terracotta planter leaves into stylized broad-leaf fronds (Polygon Runway style!)
    for o in list(col_stop.objects):
        if o.name.startswith("Plant_Leaf"):
            bpy.data.objects.remove(o, do_unlink=True)
    wf_pl = bus_v1.Frame((1.65, -3.85, 0.18 + 0.56), 0.0)
    for a in range(7):
        ang = math.radians(a * (360 / 7))
        lx, ly = math.cos(ang) * 0.24, math.sin(ang) * 0.24
        wf_pl.box("Leaf_Blade", lx, ly, 0.22, 0.42, 0.16, 0.04,
                  M["foliage_bright"] if a % 2 == 0 else M["foliage_dark"], col_stop,
                  bevel=0.015, rot=(0, math.radians(-38), ang))

    # 4. Add stylized city buildings across the avenue behind the bus (kills empty grey horizon!)
    mat_b1 = bus_v1.make_mat("City_BG_Cream", color=(0.56, 0.54, 0.48), roughness=0.82, ao_strength=0.45, ao_dist=1.2)
    mat_b2 = bus_v1.make_mat("City_BG_Sage", color=(0.24, 0.38, 0.35), roughness=0.82, ao_strength=0.45, ao_dist=1.2)
    mat_b3 = bus_v1.make_mat("City_BG_Slate", color=(0.20, 0.28, 0.38), roughness=0.80, ao_strength=0.45, ao_dist=1.2)
    mat_win = bus_v1.make_mat("City_BG_Win", color=(0.14, 0.22, 0.30), roughness=0.25, ao_strength=0.1,
                          emission_color=(1.0, 0.82, 0.52), emission_strength=0.32)

    wf_bg = bus_v1.Frame((0.0, 0.0, 0.0), 0.0)
    # Far sidewalk curb across the street
    wf_bg.box("Far_Sidewalk", 0.0, 12.2, 0.09, 55.0, 4.2, 0.18, M["sidewalk"], col_stop, bevel=0.02)

    buildings = [
        (-16.0, 17.5, 9.5, 7.0, 13.5, mat_b2),
        (-6.2, 18.2, 9.0, 7.5, 10.5, mat_b1),
        (3.2, 17.8, 8.8, 7.2, 14.8, mat_b3),
        (12.5, 18.5, 9.2, 7.5, 11.2, mat_b1),
    ]
    for bx, by, bw, bd, bh, bmat in buildings:
        wf_bg.box("City_Bldg", bx, by, bh / 2, bw, bd, bh, bmat, col_stop, bevel=0.08)
        wf_bg.box("City_Parapet", bx, by, bh + 0.25, bw + 0.3, bd + 0.3, 0.5, M["sidewalk"], col_stop, bevel=0.04)
        # Clean stylized window grid on front face (-Y facing road)
        n_floors = int(bh // 2.8)
        for fl in range(1, n_floors):
            wz = fl * 2.75
            for wx_off in (-bw * 0.28, 0.0, bw * 0.28):
                wf_bg.box("BG_Win", bx + wx_off, by - bd / 2 - 0.04, wz, bw * 0.20, 0.08, 1.35, mat_win, col_stop)


def refine_v2_materials_and_lighting(M):
    # Enrich colors so nothing washes out!
    for key, col in [
        ("bus_blue", (0.025, 0.15, 0.42)),
        ("bus_cream", (0.82, 0.80, 0.74)),
        ("bus_coral", (0.76, 0.14, 0.08)),
        ("sidewalk", (0.28, 0.29, 0.30)),
        ("asphalt", (0.024, 0.028, 0.035)),
        ("grass", (0.06, 0.20, 0.07)),
    ]:
        for n in M[key].node_tree.nodes:
            if n.type == 'RGB':
                n.outputs["Color"].default_value = (*col, 1.0)

    scene = bpy.context.scene
    scene.cycles.samples = 64
    scene.view_settings.exposure = -1.28

    # Crisp golden late-afternoon raking light (zero washed-out glare!)
    for n in scene.world.node_tree.nodes:
        if n.type == 'BACKGROUND':
            n.inputs["Strength"].default_value = 0.42
        elif n.type == 'TEX_SKY':
            n.sun_elevation = math.radians(17.5)
            n.sun_rotation = math.radians(78.0)  # Golden raking light along bus nose + curb side + shelter!
            n.sun_intensity = 1.55
            n.ozone_density = 2.8

    # Boost warm cabin & shelter practical lights so bus interior glows warmly!
    if "Bus_Cabin_Light" in bpy.data.objects:
        bpy.data.objects["Bus_Cabin_Light"].data.energy = 420.0
    if "Shelter_Light" in bpy.data.objects:
        bpy.data.objects["Shelter_Light"].data.energy = 260.0

    # Refine Hero 3/4 Low Street-Level Camera (clean composition, zero obstruction!)
    cam = scene.camera
    cam.data.lens = 28.0
    cam.location = Vector((11.6, -7.2, 2.05))
    target = Vector((0.8, -0.6, 1.75))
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

    fix_bus_v2(M, col_bus)
    fix_diorama_and_city_backdrop(M, col_stop)
    refine_v2_materials_and_lighting(M)

    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved Bus V2 .blend:", OUT_BLEND)

    bpy.context.scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered Bus V2:", OUT_RENDER)


if __name__ == "__main__":
    main()
