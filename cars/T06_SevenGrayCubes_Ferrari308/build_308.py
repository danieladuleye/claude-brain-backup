# Tutorial 6 - Seven gray Cubes "Blender Car Modeling: Basic Shape Masterclass (Part 1)" (Hb_NPGjGpCo)
# Ferrari 308 GTS (1975) body shell, box-modelled the same way as the video:
#   1 cube stretched to the car, loop cuts along the length
#   2 loops pulled to the blueprint: wedge nose, hood, windscreen, roof, rear sails, deck
#   3 more loops, wheel arches cut round the wheels
#   4 subdivision surface + smooth, the finished basic shape
# Real numbers: 4230 long, 1720 wide, 1120 high, 2340 wheelbase, ~0.60 m tyres.
# Nose points -Y, car centred on the wheelbase, metres, ground at z=0.

import bpy, bmesh, math, os
from mathutils import Vector

OUT = os.path.dirname(os.path.abspath(__file__))
REN = os.path.join(OUT, "renders")

AXLE_Y = 1.168          # measured off the video's blueprint at 292 px/m (wheelbase 2.336)
AXLE_Z = 0.325
ARCH_R = 0.39
NOSE_Y, TAIL_Y = -2.17, 2.02

# key loops measured off the blueprint side + top views, front to back
# (y, half width, sill, beltline, centre height, kind, extras)
KEYS = [
    (-2.17, 0.66, 0.30, 0.50, 0.51, "hood", {}),     # wedge nose / bumper line
    (-2.03, 0.76, 0.20, 0.57, 0.59, "hood", {}),
    (-1.79, 0.82, 0.18, 0.67, 0.68, "hood", {}),
    (-1.45, 0.86, 0.18, 0.74, 0.745, "hood", {}),
    (-1.17, 0.87, 0.18, 0.765, 0.77, "hood", {}),    # front axle
    (-0.87, 0.877, 0.17, 0.78, 0.79, "hood", {}),    # cowl
    (-0.80, 0.877, 0.17, 0.765, 0.0, "cabin", dict(gw=0.68, rw=0.66, zr=0.80)),  # windscreen base
    (-0.53, 0.877, 0.17, 0.77, 0.0, "cabin", dict(gw=0.66, rw=0.56, zr=0.955)),
    (-0.185, 0.877, 0.17, 0.79, 0.0, "cabin", dict(gw=0.64, rw=0.47, zr=1.115)),  # roof front
    (0.20, 0.877, 0.17, 0.83, 0.0, "cabin", dict(gw=0.65, rw=0.455, zr=1.12)),
    (0.50, 0.877, 0.17, 0.865, 0.0, "cabin", dict(gw=0.66, rw=0.45, zr=1.115)),   # roof back
    (0.60, 0.88, 0.17, 0.87, 0.0, "sail", dict(so=0.70, si=0.50, zr=1.09, deck=0.86)),
    (0.945, 0.89, 0.17, 0.87, 0.0, "sail", dict(so=0.68, si=0.50, zr=1.03, deck=0.86)),
    (1.168, 0.89, 0.17, 0.87, 0.0, "sail", dict(so=0.67, si=0.50, zr=0.99, deck=0.86)),  # rear axle
    (1.46, 0.87, 0.18, 0.865, 0.0, "sail", dict(so=0.65, si=0.50, zr=0.94, deck=0.855)),
    (1.77, 0.84, 0.19, 0.855, 0.0, "sail", dict(so=0.63, si=0.52, zr=0.875, deck=0.85)),
    (1.95, 0.79, 0.19, 0.85, 0.85, "hood", {}),
    (2.02, 0.76, 0.20, 0.84, 0.845, "hood", {}),     # tail panel
]

# the long cove down the door into the engine intake, deepest at the intake mouth
SCOOP_START, SCOOP_DEEP, SCOOP_END = -0.22, 0.62, 0.74
SCOOP_DEPTH = 0.075
SCOOP_Z = 0.64


def loop_points(k, box=False):
    y, w, sill, belt, ctr, kind, ex = k
    if box:
        # stage 1: still the stretched cube, loops only
        return [(w, 0.22), (w, 0.45), (w, 0.75), (w, 1.12), (w * 0.75, 1.12),
                (w * 0.5, 1.12), (w * 0.25, 1.12), (0.0, 1.12)]
    h = belt - sill
    pts = [
        (w * 0.96, sill),
        (w * 0.99, sill + h * 0.25),
        (w, sill + h * 0.62),
        (w * 0.965, belt),
    ]
    if kind == "hood":
        pts += [(w * 0.80, belt + (ctr - belt) * 0.6), (w * 0.55, ctr - 0.004),
                (w * 0.28, ctr), (0.0, ctr)]
    elif kind == "cabin":
        zr = ex["zr"]
        pts += [(ex["gw"], belt + 0.025), (ex["rw"], max(zr, belt + 0.03)),
                (ex["rw"] * 0.5, max(zr, belt + 0.03) + 0.012), (0.0, max(zr, belt + 0.03) + 0.016)]
    else:  # sail: flying buttress either side of the sunken engine deck
        so, zs = ex["so"], ex["zr"]
        pts += [((w * 0.965 + so) * 0.5, belt + (zs - belt) * 0.45), (so, zs),
                (ex["si"], ex["deck"] + 0.012), (0.0, ex["deck"])]
    return pts


def scoop(y, pts):
    if not (SCOOP_START < y < SCOOP_END):
        return pts
    if y < SCOOP_DEEP:
        d = SCOOP_DEPTH * (y - SCOOP_START) / (SCOOP_DEEP - SCOOP_START)
    else:
        d = SCOOP_DEPTH * (SCOOP_END - y) / (SCOOP_END - SCOOP_DEEP)
    pts = [list(p) for p in pts]
    pts[2][0] -= d
    pts[2][1] = SCOOP_Z
    return pts


def interp_loops(y):
    ks = KEYS
    for i in range(len(ks) - 1):
        if ks[i][0] <= y <= ks[i + 1][0]:
            a, b = ks[i], ks[i + 1]
            t = (y - a[0]) / (b[0] - a[0])
            pa, pb = loop_points(a), loop_points(b)
            return [((1 - t) * p[0] + t * q[0], (1 - t) * p[1] + t * q[1]) for p, q in zip(pa, pb)]
    return loop_points(ks[-1])


def cut_arches(y, pts):
    # same as the video: lower loop verts moved onto a circle round each wheel
    pts = [list(p) for p in pts]
    for ay in (-AXLE_Y, AXLE_Y):
        dy = y - ay
        if abs(dy) < ARCH_R:
            za = AXLE_Z + math.sqrt(ARCH_R * ARCH_R - dy * dy)
            pts[0][1] = max(pts[0][1], za)
            pts[1][1] = max(pts[1][1], pts[0][1] + 0.02)
            pts[2][1] = max(pts[2][1], pts[1][1] + 0.02)
    return pts


def section_ys(stage):
    if stage <= 2:
        return [k[0] for k in KEYS]
    ys, y = [], NOSE_Y
    while y < TAIL_Y - 0.01:
        ys.append(round(y, 4))
        y += 0.07
    ys.append(TAIL_Y)
    # make sure every key loop is in there so the creases stay put
    ys = sorted(set(ys) | {k[0] for k in KEYS})
    return ys


def build(stage, mat_fn=None):
    bm = bmesh.new()
    ys = section_ys(stage)
    rings = []
    for y in ys:
        if stage == 1:
            pts = loop_points(next(k for k in KEYS if k[0] == y), box=True)
        elif stage == 2:
            pts = loop_points(next(k for k in KEYS if k[0] == y))
        else:
            pts = scoop(y, cut_arches(y, interp_loops(y)))
        rings.append([bm.verts.new((p[0], y, p[1])) for p in pts])
    n = len(rings[0])
    for i in range(len(rings) - 1):
        for j in range(n - 1):
            f = bm.faces.new((rings[i][j], rings[i][j + 1], rings[i + 1][j + 1], rings[i + 1][j]))
            if mat_fn:
                f.material_index = mat_fn((ys[i] + ys[i + 1]) * 0.5, j)
    # nose and tail caps, pulled to the centre line so the mirror closes them
    for ring, flip in ((rings[0], False), (rings[-1], True)):
        cap = [bm.verts.new((0.0, v.co.y, v.co.z)) for v in ring]
        for j in range(n - 1):
            f = (ring[j], ring[j + 1], cap[j + 1], cap[j])
            bm.faces.new(f[::-1] if flip else f)
    if stage >= 4:
        # support creases instead of extra loops: sill/arch edge, beltline, nose and tail outline
        cr = bm.edges.layers.float.get("crease_edge") or bm.edges.layers.float.new("crease_edge")

        def crease(a, b, val):
            e = bm.edges.get((a, b))
            if e:
                e[cr] = val
        for i in range(len(rings) - 1):
            crease(rings[i][0], rings[i + 1][0], 1.0)
            crease(rings[i][3], rings[i + 1][3], 0.7)
        for ring in (rings[0], rings[-1]):
            for j in range(n - 1):
                crease(ring[j], ring[j + 1], 0.85)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    me = bpy.data.meshes.new(f"F308_Body_S{stage}")
    bm.to_mesh(me)
    bm.free()
    ob = bpy.data.objects.new(f"F308_Body_S{stage}", me)
    bpy.context.scene.collection.objects.link(ob)
    mir = ob.modifiers.new("Mirror", 'MIRROR')
    mir.use_clip = True
    mir.use_mirror_merge = True
    if stage >= 4:
        sub = ob.modifiers.new("Subdivision", 'SUBSURF')
        sub.levels = 2
        sub.render_levels = 2
        for p in me.polygons:
            p.use_smooth = True
    ob.color = (0.78, 0.78, 0.80, 1)
    return ob


def wire_copy(ob):
    # dark wire on top so the loops read like the video's edit-mode shots
    w = bpy.data.objects.new(ob.name + "_wire", ob.data)
    bpy.context.scene.collection.objects.link(w)
    m = w.modifiers.new("Mirror", 'MIRROR')
    m.use_clip = True
    wm = w.modifiers.new("Wire", 'WIREFRAME')
    wm.thickness = 0.008
    wm.use_replace = True
    w.color = (0.12, 0.12, 0.13, 1)
    return w


def ref_wheels():
    # wheels aren't part of this video, these are only so the shell reads at scale
    obs = []
    for sx in (-1, 1):
        for sy in (-1, 1):
            bpy.ops.mesh.primitive_cylinder_add(vertices=32, radius=0.32, depth=0.21,
                                                location=(sx * 0.73, sy * AXLE_Y, AXLE_Z),
                                                rotation=(0, math.radians(90), 0))
            o = bpy.context.active_object
            o.name = "RefWheel"
            o.color = (0.10, 0.10, 0.11, 1)
            # smooth the tread only, flat sidewalls
            for p in o.data.polygons:
                p.use_smooth = abs(p.normal.x) < 0.5
            obs.append(o)
    return obs


def setup_scene():
    sc = bpy.context.scene
    sc.render.resolution_x, sc.render.resolution_y = 1400, 800
    sc.render.engine = 'BLENDER_WORKBENCH'
    sh = sc.display.shading
    sh.light = 'STUDIO'
    sh.color_type = 'OBJECT'
    sh.show_cavity = True
    sh.cavity_type = 'WORLD'
    sh.show_object_outline = False
    sh.show_backface_culling = False
    w = sc.world or bpy.data.worlds.new("W")
    sc.world = w
    w.color = (0.32, 0.32, 0.34)
    w.use_nodes = False
    cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam"))
    sc.collection.objects.link(cam)
    sc.camera = cam
    return cam


def aim(cam, loc, target, ortho=None):
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    if ortho:
        cam.data.type = 'ORTHO'
        cam.data.ortho_scale = ortho
    else:
        cam.data.type = 'PERSP'
        cam.data.lens = 45


def shots(tag, cam, names=("persp", "side", "top", "front", "rear")):
    sc = bpy.context.scene
    views = {
        "persp": ((4.1, -5.3, 1.9), (0, -0.1, 0.5), None),
        "side": ((9.0, 0.0, 0.6), (0, 0, 0.6), 4.8),
        "top": ((0.0, 0.0, 9.0), (0, 0, 0), 4.8),
        "front": ((0.0, -9.0, 0.6), (0, 0, 0.6), 2.3),
        "rear": ((-3.8, 5.0, 1.8), (0, 0.2, 0.55), None),
    }
    for name in names:
        loc, tgt, ortho = views[name]
        aim(cam, loc, tgt, ortho)
        if name == "top":
            # car lies across the frame, nose left
            cam.rotation_euler = (0, 0, math.radians(-90))
        sc.render.filepath = os.path.join(REN, f"{tag}_{name}.png")
        bpy.ops.render.render(write_still=True)


def clear_meshes():
    for o in [o for o in bpy.data.objects if o.type == 'MESH']:
        bpy.data.objects.remove(o, do_unlink=True)


def overlay_shots(ob, cam):
    # same framing as the blueprint crops (292 px/m) so the two can be stacked and compared
    sc = bpy.context.scene
    keep = (sc.render.resolution_x, sc.render.resolution_y, tuple(ob.color))
    ob.color = (0.85, 0.38, 0.12, 1)
    for name, res, loc, rotz in (
        ("side", (1320, 390), (9.0, -0.048, 0.558), None),
        ("top", (1320, 570), (0.0, -0.065, 9.0), 90),
    ):
        sc.render.resolution_x, sc.render.resolution_y = res
        tgt = (0.0, loc[1], loc[2]) if name == "side" else (0.0, loc[1], 0.0)
        aim(cam, loc, tgt, 1320 / 292)
        if rotz is not None:
            cam.rotation_euler = (0, 0, math.radians(rotz))
        sc.render.filepath = os.path.join(REN, f"overlay_{name}.png")
        bpy.ops.render.render(write_still=True)
    sc.render.resolution_x, sc.render.resolution_y = keep[0], keep[1]
    ob.color = keep[2]


def main():
    os.makedirs(REN, exist_ok=True)
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    cam = setup_scene()
    for stage in (1, 2, 3):
        clear_meshes()
        ob = build(stage)
        wire_copy(ob)
        shots(f"stage{stage}", cam, ("persp", "side"))
    clear_meshes()
    ob = build(4)
    shots("stage4_shell", cam, ("persp", "side", "top", "front"))
    ref_wheels()
    shots("stage4_wheels", cam, ("persp", "rear", "side"))
    overlay_shots(ob, cam)
    for o in [o for o in bpy.data.objects if o.name.startswith("RefWheel")]:
        o.hide_render = True
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "T06_ferrari308_body.blend"))
    me = ob.data
    print("DONE", len(me.vertices), "cage verts", len(me.polygons), "cage faces")


if __name__ == "__main__":
    main()
