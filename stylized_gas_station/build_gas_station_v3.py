import bpy
import bmesh
import math
import os
import sys
from mathutils import Vector, Matrix, Euler

BASE_DIR = r"C:\Users\Eriol\.gemini\antigravity\scratch\roblox_3d_craft\stylized_gas_station"
if BASE_DIR not in sys.path:
    sys.path.insert(0, BASE_DIR)

import build_gas_station_v1 as v1
import build_gas_station_v2 as v2

OUT_BLEND = os.path.join(BASE_DIR, "stylized_gas_station.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_gas_station.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v3_hero.png")


def add_smooth_palm(pos, scale, M, col, name="Palm"):
    """Silky curved Bezier palm trunk with drooping 2-part stylized fronds."""
    wf = v1.Frame(pos, 0.0)
    # Smooth curved Bezier trunk
    cd = bpy.data.curves.new(f"{name}_Trunk", type='CURVE')
    cd.dimensions = '3D'
    cd.bevel_depth = 0.20 * scale
    cd.bevel_resolution = 5
    cd.use_fill_caps = True
    sp = cd.splines.new('BEZIER')
    pts = [
        (0.0, 0.0, 0.0),
        (0.18 * scale, 0.0, 1.8 * scale),
        (0.42 * scale, 0.0, 3.6 * scale),
        (0.62 * scale, 0.0, 5.4 * scale),
    ]
    radii = [1.25, 1.0, 0.82, 0.65]
    sp.bezier_points.add(len(pts) - 1)
    for i, (p, rad) in enumerate(zip(pts, radii)):
        bp = sp.bezier_points[i]
        bp.co = wf.pt(*p)
        bp.radius = rad
        bp.handle_left_type = 'AUTO'
        bp.handle_right_type = 'AUTO'
    trunk_obj = bpy.data.objects.new(f"{name}_Trunk", cd)
    trunk_obj.data.materials.append(M["bark"])
    v1.link(trunk_obj, col)

    top_x, top_z = 0.62 * scale, 5.4 * scale
    # Coconuts
    for ca in range(3):
        ang = math.radians(ca * 120)
        mesh = bpy.data.meshes.new(f"{name}_Coco{ca}")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.14 * scale)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_Coco{ca}", mesh)
        obj.matrix_world = wf.mat @ Matrix.Translation((top_x + math.cos(ang) * 0.22 * scale, math.sin(ang) * 0.22 * scale, top_z - 0.18 * scale))
        obj.data.materials.append(M["bark"])
        v1.link(obj, col)

    # 8 drooping two-part fronds
    for a in range(8):
        ang = math.radians(a * 45 + 15)
        mat = M["foliage_bright"] if a % 2 == 0 else M["foliage_dark"]
        f1_x = top_x + math.cos(ang) * 0.68 * scale
        f1_y = math.sin(ang) * 0.68 * scale
        wf.box(f"{name}_F1_{a}", f1_x, f1_y, top_z + 0.08 * scale, 1.35 * scale, 0.44 * scale, 0.09 * scale,
               mat, col, bevel=0.02, rot=(0, math.radians(-12), ang))
        f2_x = top_x + math.cos(ang) * 1.72 * scale
        f2_y = math.sin(ang) * 1.72 * scale
        wf.box(f"{name}_F2_{a}", f2_x, f2_y, top_z - 0.34 * scale, 1.15 * scale, 0.34 * scale, 0.07 * scale,
               mat, col, bevel=0.015, rot=(0, math.radians(32), ang))


def build_v3_lot_and_backdrop(M, col):
    wf = v1.Frame((0.0, 0.0, 0.0), 0.0)
    wf.box("Asphalt_Lot", 0.0, 0.0, -0.06, 105.0, 105.0, 0.12, M["asphalt"], col)

    # Perimeter curbs & lush planters
    wf.box("Planter_Back", 0.0, 12.8, 0.12, 34.0, 3.8, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Back", 0.0, 10.85, 0.13, 34.2, 0.24, 0.26, M["concrete"], col, bevel=0.02)
    wf.box("Planter_Left", -15.4, 2.8, 0.12, 3.4, 21.0, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Left", -13.65, 2.8, 0.13, 0.24, 21.2, 0.26, M["concrete"], col, bevel=0.02)
    wf.box("Planter_Right", 14.8, 2.8, 0.12, 3.4, 21.0, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Right", 13.05, 2.8, 0.13, 0.24, 21.2, 0.26, M["concrete"], col, bevel=0.02)

    # Back fence wall
    wf.box("Back_Wall_Low", 0.0, 14.4, 0.72, 34.0, 0.26, 1.44, M["concrete"], col, bevel=0.02)
    for fx in range(-16, 17, 3):
        wf.box("Fence_Post", float(fx), 14.4, 1.12, 0.28, 0.34, 2.24, M["teal_brand"], col, bevel=0.02)
    wf.box("Fence_RailTop", 0.0, 14.4, 2.02, 33.8, 0.12, 0.14, M["wood_counter"], col)
    wf.box("Fence_RailMid", 0.0, 14.4, 1.66, 33.8, 0.12, 0.14, M["wood_counter"], col)

    # Crisp painted white parking space stripes aligned with shifted store (x = -5.6)
    for px in (-10.8, -8.2, -5.6, -3.0, -0.4):
        wf.box("Park_Line", px, 2.15, 0.004, 0.14, 2.35, 0.008, M["paint_white"], col)
    wf.box("Road_EdgeF", 0.0, -9.8, 0.004, 38.0, 0.18, 0.008, M["paint_white"], col)
    for dx in (-12.5, -8.0, -3.5, 1.0, 5.5, 10.0, 14.5):
        wf.box("Road_Dash", dx, -12.0, 0.004, 2.4, 0.16, 0.008, M["amber_stripe"], col)

    # Smooth curved palms, stylized pines & multi-lobe bushes!
    add_smooth_palm((-14.6, 8.8, 0.22), 1.20, M, col, "Palm_L1")
    add_smooth_palm((14.0, 9.2, 0.22), 1.16, M, col, "Palm_R1")
    v1.add_stylized_pine((-14.8, 0.8, 0.22), 1.02, M, col, "Pine_L2")
    v1.add_stylized_pine((14.4, 2.4, 0.22), 0.98, M, col, "Pine_R2")
    v1.add_stylized_pine((5.6, 12.6, 0.22), 1.18, M, col, "Pine_BackR")
    v2.add_bush_cluster((-14.6, -3.8, 0.22), 1.08, M, col, "Bush_L1")
    v2.add_bush_cluster((14.0, -1.8, 0.22), 1.08, M, col, "Bush_R1")
    v2.add_bush_cluster((8.8, 12.4, 0.22), 1.22, M, col, "Bush_B1")

    # Distant rolling horizon hills
    mat_hill = v1.make_mat("Distant_Hills", color=(0.11, 0.19, 0.24), roughness=0.92, ao_strength=0.15)
    for hx, hy, rx, ry, rz in [(-26, 48, 24, 12, 8.5), (10, 54, 30, 14, 10.5), (42, 46, 22, 12, 8.0)]:
        mesh = bpy.data.meshes.new("Hill")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
        bmesh.ops.scale(bm, vec=(rx, ry, rz), verts=bm.verts)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new("Hill", mesh)
        obj.location = Vector((hx, hy, -1.5))
        obj.data.materials.append(mat_hill)
        v1.link(obj, col)


def main():
    v1.MAT_CACHE.clear()
    v1.clear_scene()
    col_store = v1.get_col("Convenience_Store")
    col_fuel = v1.get_col("Fuel_Canopy_And_Pumps")
    col_pylon = v1.get_col("Roadside_Pylon")
    col_lot = v1.get_col("Lot_And_Landscaping")
    col_lgt = v1.get_col("Lights_And_Camera")

    M = v1.init_materials()
    v2.refine_v2_materials(M)

    v1.build_convenience_store(M, col_store)
    v1.build_fuel_canopy_and_pumps(M, col_fuel)
    v1.build_price_pylon(M, col_pylon)
    build_v3_lot_and_backdrop(M, col_lot)
    v1.setup_lighting_and_camera(col_lgt)

    # FIX #1: Shift Convenience Store cleanly left (-5.6, +0.6) so "STAR MART" sign is 100% unobstructed!
    for o in col_store.objects:
        o.location.x -= 5.6
        o.location.y += 0.6

    # Shift Fuel Canopy & 4 Pumps slightly right (+2.8, +0.2)
    for o in col_fuel.objects:
        o.location.x += 2.8
        o.location.y += 0.2
        if o.type == 'CURVE':
            o.data.bevel_depth = 0.032

    # FIX #2: Un-mirror Canopy_SignL & Canopy_SignR (rotate 180 deg around Z so "STAR FUEL" reads left-to-right!)
    for sname in ("Canopy_SignL", "Canopy_SignR"):
        if sname in bpy.data.objects:
            so = bpy.data.objects[sname]
            so.rotation_euler.z += math.pi

    # FIX #3: Position Roadside Pylon cleanly on far-right roadside (+12.2, -6.2) facing the hero camera!
    # Original pylon was at (-9.2, -7.8) with yaw=-18 deg. Rotate -12 deg more -> yaw=-30 deg facing camera (-12.5, -20.5)!
    pylon_pivot = Vector((-9.2, -7.8, 0.0))
    pylon_target = Vector((12.0, -6.2, 0.0))
    rot_delta = Matrix.Rotation(math.radians(-16.0), 4, 'Z')
    for o in col_pylon.objects:
        rel = o.matrix_world.translation - pylon_pivot
        o.matrix_world = Matrix.Translation(pylon_target) @ rot_delta @ Matrix.Translation(rel) @ o.matrix_world.to_3x3().to_4x4()

    # Align practical interior & canopy lights
    if "Store_Int_Area" in bpy.data.objects:
        bpy.data.objects["Store_Int_Area"].location = Vector((-5.6, 7.2, 4.1))
        bpy.data.objects["Store_Int_Area"].data.energy = 750.0
    if "Canopy_Area_L" in bpy.data.objects:
        bpy.data.objects["Canopy_Area_L"].location = Vector((-0.45, -3.0, 4.55))
        bpy.data.objects["Canopy_Area_L"].data.energy = 480.0
    if "Canopy_Area_R" in bpy.data.objects:
        bpy.data.objects["Canopy_Area_R"].location = Vector((6.05, -3.0, 4.55))
        bpy.data.objects["Canopy_Area_R"].data.energy = 480.0

    # Golden late-afternoon anime/Roblox lighting (96 samples OptiX)
    scene = bpy.context.scene
    scene.cycles.samples = 96
    scene.view_settings.exposure = -0.82
    for n in scene.world.node_tree.nodes:
        if n.type == 'TEX_SKY':
            n.sun_elevation = math.radians(17.0)
            n.sun_rotation = math.radians(-58.0)
            n.sun_intensity = 1.65
            n.ozone_density = 2.8

    # Hero Low Street-Level 3/4 Wide Camera framing Store + Canopy & 4 Pumps + Crisp Facing Price Pylon!
    cam = scene.camera
    cam.data.lens = 24.5
    cam.location = Vector((-12.4, -20.6, 2.30))
    target = Vector((0.8, 0.8, 3.25))
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()

    # Pack all 9 textures & save final .blend
    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved V3 .blend:", OUT_BLEND)

    # Export clean Roblox/game-ready GLB
    bpy.ops.export_scene.gltf(
        filepath=OUT_GLB,
        export_format='GLB',
        use_visible=True,
        export_materials='EXPORT',
        export_texcoords=True,
        export_normals=True,
        export_apply=True
    )
    print("Exported V3 GLB:", OUT_GLB)

    # Render V3 Hero Master Shot
    scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V3:", OUT_RENDER)


if __name__ == "__main__":
    main()
