# Tutorial 5 - Enpix "Best Way To Model A Car In Blender" (fbgJKel2i0E)
# The video only models the 2017 Mustang GT hood, poly by poly over blueprints,
# so that's what this builds. Same order as the video, one render set per stage:
#   1 hood line edges (top/side/front matched)
#   2 extruded to the centre, mirror with clipping, faces filled
#   3 nose drop to the headlight + fender strip down the sides
#   4 extra loop cuts, vents inset and the vent faces deleted
# Real Mustang numbers from the blueprint in the video: 4784 long, 1381 high, 2720 wheelbase.
# Nose points -Y like the blueprint front view (numpad 1). Metres.

import bpy, bmesh, math, os, sys
from mathutils import Vector

OUT = os.path.dirname(os.path.abspath(__file__))
REN = os.path.join(OUT, "renders")

# rows front -> back: (y, half width, centre height)
ROWS = [
    (-2.08, 0.54, 0.865),   # leading edge of the hood
    (-1.92, 0.615, 0.895),
    (-1.72, 0.68, 0.918),
    (-1.50, 0.73, 0.936),
    (-1.28, 0.765, 0.950),
    (-1.06, 0.79, 0.962),
    (-0.86, 0.805, 0.972),
    (-0.70, 0.795, 0.980),  # cowl, where the windscreen starts
]
# columns as a fraction of the half width, centre -> outer crease
COLS = [0.0, 0.16, 0.32, 0.48, 0.62, 0.76, 0.88, 1.0]
# the power dome in the middle, flat between, slight roll into the crease
DZ = [0.030, 0.029, 0.022, 0.010, 0.002, 0.0, -0.008, -0.030]


def hood_point(r, c):
    y, w, zc = ROWS[r]
    f = COLS[c]
    # front edge bows forward in the middle (top view of the blueprint)
    bow = {0: 0.085, 1: 0.05, 2: 0.02}.get(r, 0.0)
    y = y - bow * (1.0 - f * f)
    # the nose rolls down a bit more at the outer corners
    corner = 0.03 * f * f if r <= 1 else 0.0
    return Vector((w * f, y, zc + DZ[c] - corner))


def clear():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for m in list(bpy.data.meshes):
        bpy.data.meshes.remove(m)


def build(stage):
    bm = bmesh.new()
    nr, nc = len(ROWS), len(COLS)
    grid = [[bm.verts.new(hood_point(r, c)) for c in range(nc)] for r in range(nr)]

    if stage == 1:
        # just the hood lines: the centre-most run and the outer crease run,
        # plus the cross lines, the way the video places them before filling
        for r in range(nr - 1):
            bm.edges.new((grid[r][nc - 1], grid[r + 1][nc - 1]))
            bm.edges.new((grid[r][0], grid[r + 1][0]))
        for r in range(nr):
            for c in range(nc - 1):
                bm.edges.new((grid[r][c], grid[r][c + 1]))
    else:
        for r in range(nr - 1):
            for c in range(nc - 1):
                bm.faces.new((grid[r][c], grid[r][c + 1], grid[r + 1][c + 1], grid[r + 1][c]))

    if stage >= 3:
        # fender strip: outer crease drops down and slightly out
        strip = []
        for r in range(nr):
            p = grid[r][nc - 1].co
            strip.append(bm.verts.new((p.x + 0.035, p.y, p.z - 0.11)))
        for r in range(nr - 1):
            bm.faces.new((grid[r][nc - 1], strip[r], strip[r + 1], grid[r + 1][nc - 1]))
        # nose drop: front row pulls down towards the headlight / grille line
        # two rows so the nose rolls over instead of folding
        prev, prev_s = grid[0], strip[0]
        for dy, dz in ((-0.035, -0.045), (-0.05, -0.135)):
            row = [bm.verts.new((v.co.x * 0.985, v.co.y + dy, v.co.z + dz)) for v in prev]
            # corner follows the strip down, no deeper than it
            s = bm.verts.new((prev_s.co.x * 0.985, prev_s.co.y + dy, prev_s.co.z + dz * 0.4))
            for c in range(nc - 1):
                bm.faces.new((prev[c], prev[c + 1], row[c + 1], row[c]))
            bm.faces.new((prev[nc - 1], prev_s, s, row[nc - 1]))
            prev, prev_s = row, s

    if stage >= 4:
        # vent: inset the faces under the slot, push the inset edge down, delete the face
        bm.faces.ensure_lookup_table()
        vent_faces = []
        for f in bm.faces:
            cen = f.calc_center_median()
            if 0.24 < cen.x < 0.37 and -1.66 < cen.y < -1.30 and cen.z > 0.9:
                vent_faces.append(f)
        res = bmesh.ops.inset_region(bm, faces=vent_faces, thickness=0.035, depth=0.0)
        for v in {v for f in vent_faces for v in f.verts}:
            v.co.z -= 0.004
        bmesh.ops.delete(bm, geom=vent_faces, context='FACES')

    me = bpy.data.meshes.new(f"Hood_Stage{stage}")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(f"Hood_Stage{stage}", me)
    bpy.context.scene.collection.objects.link(ob)
    if stage >= 2:
        mir = ob.modifiers.new("Mirror", 'MIRROR')
        mir.use_clip = True
        mir.use_mirror_merge = True
        for p in me.polygons:
            p.use_smooth = stage >= 4
        if stage >= 4:
            # keep the fender crease and vent edges crisp, smooth the panel
            me.set_sharp_from_angle(angle=math.radians(35))
    return ob


def setup_scene():
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1280, 900
    w = bpy.data.worlds.new("W") if not sc.world else sc.world
    sc.world = w
    w.use_nodes = True
    bg = w.node_tree.nodes.get("Background")
    bg.inputs[0].default_value = (0.18, 0.18, 0.19, 1)
    bg.inputs[1].default_value = 1.0
    cam_data = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_data)
    sc.collection.objects.link(cam)
    sc.camera = cam
    return cam


def aim(cam, loc, target, ortho=None):
    cam.location = loc
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    if ortho:
        cam.data.type = 'ORTHO'
        cam.data.ortho_scale = ortho
    else:
        cam.data.type = 'PERSP'
        cam.data.lens = 50


def workbench(wire):
    sc = bpy.context.scene
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'SINGLE'
    sh.single_color = (0.75, 0.75, 0.77)
    sh.show_cavity = False
    sh.show_backface_culling = False
    sh.show_object_outline = True
    sc.display.shading.show_xray = False
    # wire overlay for topology shots
    for o in sc.objects:
        if o.type == 'MESH':
            o.show_wire = wire


def shots(stage, cam):
    sc = bpy.context.scene
    target = (0.0, -1.35, 0.9)
    views = {
        "persp": ((2.9, -4.3, 2.4), None),
        "top": ((0.0, -1.35, 6.0), 2.4),
        "side": ((6.0, -1.35, 0.92), 2.4),
        "front": ((0.0, -7.0, 0.95), 2.4),
    }
    for name, (loc, ortho) in views.items():
        aim(cam, loc, target if name != "top" else (0.0, -1.35, 0.0), ortho)
        if name == "top":
            cam.rotation_euler = (0, 0, 0)
        sc.render.filepath = os.path.join(REN, f"stage{stage}_{name}.png")
        bpy.ops.render.render(write_still=True)


def main():
    os.makedirs(REN, exist_ok=True)
    clear()
    cam = setup_scene()
    for stage in (1, 2, 3, 4):
        for o in [o for o in bpy.data.objects if o.type == 'MESH']:
            bpy.data.objects.remove(o, do_unlink=True)
        ob = build(stage)
        if stage == 1:
            # edges don't render on their own, give them a thin skin so the lines show
            sk = ob.modifiers.new("Skin", 'SKIN')
            for v in ob.data.skin_vertices[0].data:
                v.radius = (0.008, 0.008)
        workbench(wire=stage < 4)
        shots(stage, cam)

    # keep the final one, wire off, save the file
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "T05_mustang_hood.blend"))
    print("DONE", ob.name, len(ob.data.vertices), "verts", len(ob.data.polygons), "faces")


main()
