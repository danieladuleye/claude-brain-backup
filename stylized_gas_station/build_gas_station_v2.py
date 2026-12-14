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

OUT_BLEND = os.path.join(BASE_DIR, "stylized_gas_station.blend")
OUT_GLB = os.path.join(BASE_DIR, "stylized_gas_station.glb")
OUT_RENDER = os.path.join(BASE_DIR, "render_v2.png")


def add_curved_palm(pos, scale, M, col, name="Palm"):
    """Stylized multi-segment curved palm tree with drooping 2-part fronds."""
    wf = v1.Frame(pos, 0.0)
    for i in range(7):
        t = i / 6.0
        lean = 0.55 * (t ** 1.6) * scale
        wf.cyl(f"{name}_Seg{i}", lean, 0.0, (0.42 + i * 0.78) * scale,
               (0.24 - 0.018 * i) * scale, (0.21 - 0.018 * i) * scale, 0.86 * scale,
               M["bark"], col, segs=8, rot=(0, math.radians(6 * i), 0))
    top_x, top_z = 0.58 * scale, 5.45 * scale
    # Coconut cluster under crown
    for ca in range(3):
        ang = math.radians(ca * 120)
        mesh = bpy.data.meshes.new(f"{name}_Coco{ca}")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.14 * scale)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_Coco{ca}", mesh)
        obj.matrix_world = wf.mat @ Matrix.Translation((top_x + math.cos(ang) * 0.22 * scale, math.sin(ang) * 0.22 * scale, top_z - 0.22 * scale))
        obj.data.materials.append(M["bark"])
        v1.link(obj, col)

    # 8 two-segment drooping fronds
    for a in range(8):
        ang = math.radians(a * 45 + 15)
        mat = M["foliage_bright"] if a % 2 == 0 else M["foliage_dark"]
        # Inner rising frond segment
        f1_x = top_x + math.cos(ang) * 0.68 * scale
        f1_y = math.sin(ang) * 0.68 * scale
        wf.box(f"{name}_F1_{a}", f1_x, f1_y, top_z + 0.08 * scale, 1.35 * scale, 0.44 * scale, 0.09 * scale,
               mat, col, bevel=0.02, rot=(0, math.radians(-12), ang))
        # Outer drooping tip segment
        f2_x = top_x + math.cos(ang) * 1.72 * scale
        f2_y = math.sin(ang) * 1.72 * scale
        wf.box(f"{name}_F2_{a}", f2_x, f2_y, top_z - 0.34 * scale, 1.15 * scale, 0.34 * scale, 0.07 * scale,
               mat, col, bevel=0.015, rot=(0, math.radians(32), ang))


def add_bush_cluster(pos, scale, M, col, name="Bush"):
    wf = v1.Frame(pos, 0.0)
    offsets = [(0, 0, 0.38, 0.48), (-0.36, 0.14, 0.28, 0.36), (0.38, -0.10, 0.30, 0.38), (0.08, 0.28, 0.26, 0.32)]
    for i, (ox, oy, oz, r) in enumerate(offsets):
        mesh = bpy.data.meshes.new(f"{name}_{i}")
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r * scale)
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"{name}_{i}", mesh)
        obj.matrix_world = wf.mat @ Matrix.Translation((ox * scale, oy * scale, oz * scale))
        obj.data.materials.append(M["foliage_bright"] if i % 2 == 0 else M["foliage_dark"])
        v1.link(obj, col)


def build_v2_lot_and_backdrop(M, col):
    wf = v1.Frame((0.0, 0.0, 0.0), 0.0)
    # Dark matte asphalt lot
    wf.box("Asphalt_Lot", 0.0, 0.0, -0.06, 95.0, 95.0, 0.12, M["asphalt"], col)

    # Raised concrete perimeter curbs & rich green planters
    wf.box("Planter_Back", 0.0, 12.8, 0.12, 32.0, 3.8, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Back", 0.0, 10.85, 0.13, 32.2, 0.24, 0.26, M["concrete"], col, bevel=0.02)
    wf.box("Planter_Left", -14.2, 2.8, 0.12, 3.4, 21.0, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Left", -12.45, 2.8, 0.13, 0.24, 21.2, 0.26, M["concrete"], col, bevel=0.02)
    wf.box("Planter_Right", 14.2, 2.8, 0.12, 3.4, 21.0, 0.24, M["grass"], col, bevel=0.03)
    wf.box("Curb_Right", 12.45, 2.8, 0.13, 0.24, 21.2, 0.26, M["concrete"], col, bevel=0.02)

    # Clean stylized perimeter timber/concrete fence along back lot line (frames the diorama!)
    wf.box("Back_Wall_Low", 0.0, 14.4, 0.72, 32.0, 0.26, 1.44, M["concrete"], col, bevel=0.02)
    for fx in range(-15, 16, 3):
        wf.box("Fence_Post", float(fx), 14.4, 1.12, 0.28, 0.34, 2.24, M["teal_brand"], col, bevel=0.02)
    wf.box("Fence_RailTop", 0.0, 14.4, 2.02, 31.8, 0.12, 0.14, M["wood_counter"], col)
    wf.box("Fence_RailMid", 0.0, 14.4, 1.66, 31.8, 0.12, 0.14, M["wood_counter"], col)

    # Crisp painted white parking space stripes in front of staggered store (x = -4.0)
    for px in (-9.2, -6.6, -4.0, -1.4, 1.2):
        wf.box("Park_Line", px, 2.15, 0.004, 0.14, 2.35, 0.008, M["paint_white"], col)
    # Roadside foreground edge line & dashed yellow center stripes
    wf.box("Road_EdgeF", 0.0, -9.8, 0.004, 34.0, 0.18, 0.008, M["paint_white"], col)
    for dx in (-11.5, -7.0, -2.5, 2.0, 6.5, 11.0):
        wf.box("Road_Dash", dx, -12.0, 0.004, 2.4, 0.16, 0.008, M["amber_stripe"], col)

    # Well-separated stylized palms, pines & lush multi-lobe bush clusters!
    add_curved_palm((-13.6, 8.8, 0.22), 1.18, M, col, "Palm_L1")
    add_curved_palm((13.4, 9.2, 0.22), 1.14, M, col, "Palm_R1")
    v1.add_stylized_pine((-13.8, 1.2, 0.22), 1.02, M, col, "Pine_L2")
    v1.add_stylized_pine((13.8, 1.8, 0.22), 0.98, M, col, "Pine_R2")
    v1.add_stylized_pine((5.8, 12.6, 0.22), 1.15, M, col, "Pine_BackR")
    add_bush_cluster((-13.4, -3.5, 0.22), 1.05, M, col, "Bush_L1")
    add_bush_cluster((13.4, -2.8, 0.22), 1.08, M, col, "Bush_R1")
    add_bush_cluster((8.5, 12.4, 0.22), 1.20, M, col, "Bush_B1")

    # Distant atmospheric low-poly horizon hills (kills flat grey void!)
    mat_hill = v1.make_mat("Distant_Hills", color=(0.14, 0.22, 0.26), roughness=0.92, ao_strength=0.15)
    for hx, hy, rx, ry, rz in [(-24, 48, 22, 12, 8.5), (12, 54, 28, 14, 10.5), (42, 46, 20, 12, 7.5)]:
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


def refine_v2_materials(M):
    # Richer emerald grass & darker grounded asphalt
    for n in M["grass"].node_tree.nodes:
        if n.type == 'RGB':
            n.outputs["Color"].default_value = (0.075, 0.24, 0.075, 1.0)
    for n in M["asphalt"].node_tree.nodes:
        if n.type == 'RGB':
            n.outputs["Color"].default_value = (0.032, 0.036, 0.044, 1.0)
        elif n.type == 'BSDF_PRINCIPLED':
            n.inputs["Roughness"].default_value = 0.80
    # Brighter warm interior visibility
    for n in M["drinks_cooler"].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Strength"].default_value = 1.45
    for n in M["sign_mart"].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Strength"].default_value = 0.65
    for n in M["sign_fuel"].node_tree.nodes:
        if n.type == 'BSDF_PRINCIPLED':
            n.inputs["Emission Strength"].default_value = 0.45


def main():
    v1.MAT_CACHE.clear()
    v1.clear_scene()
    col_store = v1.get_col("Convenience_Store")
    col_fuel = v1.get_col("Fuel_Canopy_And_Pumps")
    col_pylon = v1.get_col("Roadside_Pylon")
    col_lot = v1.get_col("Lot_And_Landscaping")
    col_lgt = v1.get_col("Lights_And_Camera")

    M = v1.init_materials()
    refine_v2_materials(M)

    # Build store, canopy+pumps, pylon using v1 builders, then apply STAGGERED L-layout offsets!
    v1.build_convenience_store(M, col_store)
    v1.build_fuel_canopy_and_pumps(M, col_fuel)
    v1.build_price_pylon(M, col_pylon)
    build_v2_lot_and_backdrop(M, col_lot)
    v1.setup_lighting_and_camera(col_lgt)

    # STAGGERED COMPOSITION:
    # Shift Convenience Store to the left-back (-4.0, +0.6, 0) so STAR MART & glowing storefront are 100% unobstructed!
    for o in col_store.objects:
        o.location.x -= 4.0
        o.location.y += 0.6
    # Shift Fuel Canopy & 4 Pumps slightly right (+2.8, +0.2, 0)
    for o in col_fuel.objects:
        o.location.x += 2.8
        o.location.y += 0.2
    # Shift Roadside Pylon cleanly to the far-right roadside corner (+20.8 in X from -9.2 -> +11.6, -7.2)
    # and angle slightly toward camera so all 3 prices read razor-sharp without blocking anything!
    pylon_pivot = Vector((-9.2, -7.8, 0.0))
    pylon_target = Vector((11.6, -6.4, 0.0))
    rot_delta = Matrix.Rotation(math.radians(38.0), 4, 'Z')
    for o in col_pylon.objects:
        rel = o.matrix_world.translation - pylon_pivot
        o.matrix_world = Matrix.Translation(pylon_target) @ rot_delta @ Matrix.Translation(rel) @ o.matrix_world.to_3x3().to_4x4()
    # Thicken fuel hoses slightly for crisp silhouette readability
    for o in col_fuel.objects:
        if o.type == 'CURVE':
            o.data.bevel_depth = 0.032

    # Move practical interior & canopy lights to match staggered buildings!
    if "Store_Int_Area" in bpy.data.objects:
        bpy.data.objects["Store_Int_Area"].location = Vector((-4.0, 7.2, 4.1))
        bpy.data.objects["Store_Int_Area"].data.energy = 680.0
    if "Canopy_Area_L" in bpy.data.objects:
        bpy.data.objects["Canopy_Area_L"].location = Vector((-0.45, -3.0, 4.55))
        bpy.data.objects["Canopy_Area_L"].data.energy = 420.0
    if "Canopy_Area_R" in bpy.data.objects:
        bpy.data.objects["Canopy_Area_R"].location = Vector((6.05, -3.0, 4.55))
        bpy.data.objects["Canopy_Area_R"].data.energy = 420.0

    # Tune golden late-afternoon sky & exposure
    scene = bpy.context.scene
    scene.cycles.samples = 64
    scene.view_settings.exposure = -0.72
    for n in scene.world.node_tree.nodes:
        if n.type == 'TEX_SKY':
            n.sun_elevation = math.radians(19.0)
            n.sun_rotation = math.radians(-58.0)
            n.sun_intensity = 1.60
            n.ozone_density = 2.6

    # Hero 3/4 Low Street-Level Wide Camera framing Store (left) + Canopy & 4 Pumps (center) + Price Pylon (right)!
    cam = scene.camera
    cam.data.lens = 25.0
    cam.location = Vector((-12.2, -19.8, 2.35))
    target = Vector((1.2, 0.8, 3.35))
    cam.rotation_euler = (target - cam.location).to_track_quat('-Z', 'Y').to_euler()

    bpy.ops.file.pack_all()
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    print("Saved V2 .blend:", OUT_BLEND)

    scene.render.filepath = OUT_RENDER
    bpy.ops.render.render(write_still=True)
    print("Rendered V2:", OUT_RENDER)


if __name__ == "__main__":
    main()
