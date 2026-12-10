"""Render an original, bounded string board made entirely from simple solids."""
from __future__ import annotations

import json
import math
from pathlib import Path

import bpy
from mathutils import Vector

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "geometry-proof"
OUT.mkdir(exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

asset = bpy.data.collections.new("StringArt_GeometryProof")
preview = bpy.data.collections.new("Preview_Only")
bpy.context.scene.collection.children.link(asset)
bpy.context.scene.collection.children.link(preview)
geometry = []


def material(name, rgb, roughness=0.65, metallic=0.0):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    mat.use_nodes = True
    shader = mat.node_tree.nodes.get("Principled BSDF")
    shader.inputs["Base Color"].default_value = (*rgb, 1)
    shader.inputs["Roughness"].default_value = roughness
    shader.inputs["Metallic"].default_value = metallic
    return mat


def move_to(obj, collection):
    for current in list(obj.users_collection):
        current.objects.unlink(obj)
    collection.objects.link(obj)


def box(name, center, size, mat, rotation=0.0, bevel=0.0):
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = size
    obj.rotation_euler.z = rotation
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if bevel:
        modifier = obj.modifiers.new("Small edge", "BEVEL")
        modifier.width = bevel
        modifier.segments = 1
        bpy.ops.object.modifier_apply(modifier=modifier.name)
    obj.data.materials.append(mat)
    move_to(obj, asset)
    geometry.append(dict(name=name, kind="box", center=list(center), size=list(size),
                         rotation_z=rotation, color=list(mat.diffuse_color[:3])))
    return obj


board_mat = material("Charcoal board", (0.025, 0.045, 0.060))
frame_mat = material("Natural warm frame", (0.28, 0.16, 0.085))
peg_mat = material("Simple brass pegs", (0.55, 0.39, 0.15), 0.35, 0.5)
colors = [(0.08, 0.72, 0.67), (0.12, 0.43, 0.83), (0.81, 0.18, 0.43), (0.95, 0.54, 0.10)]
thread_mats = [material("Thread " + str(i + 1), rgb) for i, rgb in enumerate(colors)]

box("Board", (0, 0, 0.10), (8.0, 8.0, 0.20), board_mat)
box("Frame top", (0, 4.04, 0.20), (8.48, 0.32, 0.40), frame_mat, bevel=0.035)
box("Frame bottom", (0, -4.04, 0.20), (8.48, 0.32, 0.40), frame_mat, bevel=0.035)
box("Frame left", (-4.04, 0, 0.20), (0.32, 7.76, 0.40), frame_mat, bevel=0.035)
box("Frame right", (4.04, 0, 0.20), (0.32, 7.76, 0.40), frame_mat, bevel=0.035)

peg_count = 48
radius = 3.42
points = [(radius * math.cos(i * math.tau / peg_count), radius * math.sin(i * math.tau / peg_count))
          for i in range(peg_count)]
for i, (x, y) in enumerate(points):
    bpy.ops.mesh.primitive_cylinder_add(vertices=8, radius=0.065, depth=0.18, location=(x, y, 0.29))
    obj = bpy.context.object
    obj.name = f"Peg {i + 1:02d}"
    obj.data.materials.append(peg_mat)
    move_to(obj, asset)
    geometry.append(dict(name=obj.name, kind="cylinder", center=[x, y, 0.29], radius=0.065,
                         depth=0.18, color=list(peg_mat.diffuse_color[:3])))

used = set()
thread_count = 0
for family, multiplier in enumerate([2, 3]):
    for i in range(peg_count):
        j = (i * multiplier + family * 5) % peg_count
        edge = tuple(sorted((i, j)))
        if i == j or edge in used:
            continue
        used.add(edge)
        a, b = Vector(points[i]), Vector(points[j])
        delta = b - a
        if delta.length < 0.05:
            continue
        middle = (a + b) * 0.5
        color_index = (i // 12 + family) % len(thread_mats)
        height = 0.27 + 0.032 * family
        obj = box(f"Thread {thread_count + 1:03d}", (middle.x, middle.y, height),
                  (delta.length, 0.026, 0.026), thread_mats[color_index],
                  math.atan2(delta.y, delta.x))
        geometry[-1].update(from_peg=i + 1, to_peg=j + 1)
        thread_count += 1

ground_mat = material("Preview surface", (0.72, 0.73, 0.70))
bpy.ops.mesh.primitive_plane_add(size=200, location=(0, 0, -0.035))
ground = bpy.context.object
ground.name = "Preview surface - not part of asset"
ground.data.materials.append(ground_mat)
move_to(ground, preview)


def area_light(name, location, energy, size):
    data = bpy.data.lights.new(name, "AREA")
    data.energy = energy
    data.shape = "DISK"
    data.size = size
    obj = bpy.data.objects.new(name, data)
    preview.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector((0, 0, 0.1)) - obj.location).to_track_quat("-Z", "Y").to_euler()


area_light("Soft key", (1, -4, 11), 1200, 8)
area_light("Soft fill", (-6, 3, 7), 650, 8)
camera_data = bpy.data.cameras.new("Preview camera")
camera = bpy.data.objects.new("Preview camera", camera_data)
preview.objects.link(camera)
camera_data.type = "ORTHO"
scene = bpy.context.scene
scene.camera = camera
scene.render.engine = "CYCLES"
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.render.resolution_x = 1100
scene.render.resolution_y = 1100
scene.render.resolution_percentage = 100
scene.world.color = (0.5, 0.5, 0.5)
scene.view_settings.view_transform = "AgX"
scene.render.image_settings.file_format = "PNG"


def render(name, location, scale):
    camera.location = location
    camera.rotation_euler = (Vector((0, 0, 0.18)) - camera.location).to_track_quat("-Z", "Y").to_euler()
    camera_data.ortho_scale = scale
    scene.render.filepath = str(OUT / name)
    bpy.ops.render.render(write_still=True)


render("string-art-top.png", (0, -0.01, 14), 9.6)
render("string-art-preview.png", (8, -10, 15), 13.2)
mesh_objects = [obj for obj in asset.objects if obj.type == "MESH"]
triangles = 0
for obj in mesh_objects:
    obj.data.calc_loop_triangles()
    triangles += len(obj.data.loop_triangles)
report = dict(status="Offline geometry proof only; no Studio import, interaction, or performance verification",
              units="One Blender unit represents one stud; preview is Z-up, Roblox construction would be Y-up",
              footprint_studs=[8.48, 8.40], peg_count=peg_count, thread_count=thread_count,
              solid_count=len(mesh_objects), triangles=triangles, textures=0,
              material_count=len(thread_mats) + 3, board_parts=5,
              gameplay_collision="Only the board/frame need deliberate collision; visual pegs/threads should not simulate physics",
              geometry=geometry)
(OUT / "geometry.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
bpy.ops.wm.save_as_mainfile(filepath=str(OUT / "string-art-geometry-proof.blend"))
print("GEOMETRY_PROOF " + json.dumps({k: v for k, v in report.items() if k != "geometry"}))
