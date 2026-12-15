# R04 - castle kit gatehouse ("02entrance", Castle kit piece 2 of 6).
# Modelled from measurements of the reference, piece by piece. Studs, Z up, front = -Y.
#
# Reference: 22 pieces, 2,484 tris, one 256 px baked atlas (stone brick, red tiles, wood, gold).
#   body 21.1 x 9.7, walls to 23 then a front/back gable to 38.4 | arched passage 7.4 wide, 17.3 high
#   cornice band 20.7-23.1 + thin floor slab | roof 22 x 13.5, ridge 40.2, eaves 23.75, overhangs the back
#   gothic window on the front gable 24.4-33.1 in a wooden panel | stairs 8.6 wide, front flight + landing
#   + back flight, top 8.1 | stair side walls, sloped rails, newel posts, white ball finials.
#
# Stage 1 = blockout (this file, STAGE="blockout"). Later stages add detail and the baked atlas.
import bpy, bmesh, math, os
from mathutils import Vector, Matrix

HERE = r"D:\Assets\04 Asset Library\Studio Stylized Exports\Reverse Engineered\R04_CastleGate"
COL = "R04 CastleGate (build)"
COLOURS = {"stone": (0.42, 0.41, 0.42, 1), "roof": (0.55, 0.08, 0.05, 1), "wood": (0.25, 0.14, 0.08, 1),
           "trim": (0.30, 0.29, 0.30, 1), "white": (0.85, 0.85, 0.82, 1), "dark": (0.06, 0.06, 0.07, 1)}


def mat(name):
    m = bpy.data.materials.get("M_Gate_" + name)
    if not m:
        m = bpy.data.materials.new("M_Gate_" + name)
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Base Color"].default_value = COLOURS[name]
        b.inputs["Roughness"].default_value = 0.9
        m.diffuse_color = COLOURS[name]
    return m


def obj(name, bm, material, col, origin):
    me = bpy.data.meshes.new(name)
    bm.normal_update()
    bm.to_mesh(me); bm.free()
    me.materials.append(mat(material))
    o = bpy.data.objects.new(name, me)
    o.location = origin
    col.objects.link(o)
    return o


def box(mn, mx):
    bm = bmesh.new()
    c = [(x, y, z) for x in (mn[0], mx[0]) for y in (mn[1], mx[1]) for z in (mn[2], mx[2])]
    v = [bm.verts.new(p) for p in c]
    for f in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)):
        bm.faces.new([v[i] for i in f])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def prism_x(profile_yz, x0, x1):
    """Extrude a Y/Z outline along X (for stairs and gables seen from the side)."""
    bm = bmesh.new()
    a = [bm.verts.new((x0, y, z)) for y, z in profile_yz]
    b = [bm.verts.new((x1, y, z)) for y, z in profile_yz]
    bm.faces.new(a); bm.faces.new(b[::-1])
    n = len(a)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def prism_y(profile_xz, y0, y1):
    """Extrude an X/Z outline along Y (for the gable wall, roof, arches seen from the front)."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y0, z)) for x, z in profile_xz]
    b = [bm.verts.new((x, y1, z)) for x, z in profile_xz]
    bm.faces.new(a); bm.faces.new(b[::-1])
    n = len(a)
    for i in range(n):
        bm.faces.new((a[i], a[(i + 1) % n], b[(i + 1) % n], b[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return bm


def arch_outline(half_w, z0, spring, segs=8, pointed=False):
    """Doorway outline: straight sides up to `spring`, then a round (or pointed) top."""
    pts = [(-half_w, z0), (half_w, z0)]
    for i in range(segs + 1):
        a = math.pi * i / segs
        x = half_w * math.cos(a)
        z = spring + half_w * math.sin(a) * (1.35 if pointed else 1.0)
        if pointed:
            z = spring + half_w * 1.35 * (1 - abs(math.cos(a)) ** 1.6) if 0 < i < segs else spring
        pts.append((x, z))
    return pts


def cut(target, cutter_bm, name="cut"):
    me = bpy.data.meshes.new(name); cutter_bm.to_mesh(me); cutter_bm.free()
    c = bpy.data.objects.new(name, me)
    c.location = target.location
    bpy.context.scene.collection.objects.link(c)
    mod = target.modifiers.new("cut", 'BOOLEAN'); mod.operation = 'DIFFERENCE'; mod.object = c; mod.solver = 'EXACT'
    with bpy.context.temp_override(object=target, active_object=target):
        bpy.ops.object.modifier_apply(modifier=mod.name)
    bpy.data.objects.remove(c); bpy.data.meshes.remove(me)


def blockout(origin=Vector()):
    col = bpy.data.collections.get(COL)
    if col:
        for o in list(col.objects):
            bpy.data.objects.remove(o)
    else:
        col = bpy.data.collections.new(COL)
        bpy.context.scene.collection.children.link(col)
    o = Vector(origin)
    made = []

    # body = plinth (sloped top) + walls inset behind the cornice + gable set back from the front
    plinth = prism_x([(-2.43, 1.0), (-2.43, 2.9), (-2.24, 5.7), (-2.24, 6.5), (7.22, 6.5), (7.22, 5.7), (6.93, 2.9), (6.93, 1.0)][::-1], -10.55, 10.55)
    p = obj("Gate_Plinth", plinth, "trim", col, o); made.append(p)
    walls = obj("Gate_Walls", box((-9.57, -1.52, 6.5), (9.57, 6.51, 23.1)), "stone", col, o); made.append(walls)
    made.append(obj("Gate_Gable", prism_y([(-10.47, 23.35), (10.47, 23.35), (0, 38.44)], -0.25, 6.03), "stone", col, o))
    for t in (p, walls):
        cut(t, prism_y(arch_outline(3.7, 7.9, 13.6), -5, 10))                 # through-passage

    # door frames front and back + passage lining
    for nm, y0, y1 in (("Gate_ArchFront", -2.9, -0.81), ("Gate_ArchBack", 4.5, 7.46)):
        f = obj(nm, prism_y(arch_outline(5.03, 8.01, 13.3), y0, y1), "trim", col, o)
        cut(f, prism_y(arch_outline(3.7, 7.9, 13.6), y0 - 1, y1 + 1)); made.append(f)

    # cornice band and floor slab
    made.append(obj("Gate_Cornice", box((-10.48, -2.3, 20.66), (10.48, 6.55, 23.02)), "wood", col, o))
    made.append(obj("Gate_Slab", box((-10.62, -2.42, 23.02), (10.62, 6.68, 23.35)), "trim", col, o))

    # roof: two sloped slabs, ridge 40.2 at x=0, eaves 23.75 at x=+-10.98, back overhang to 11.86
    for s in (-1, 1):
        prof = [(0, 40.22), (s * 10.98, 23.75), (s * 10.98, 24.95), (0, 41.4)]
        made.append(obj(f"Gate_Roof_{'L' if s < 0 else 'R'}", prism_y(prof, -1.61, 11.86), "roof", col, o))

    # gable window: wooden panel + pointed frame + dark glass
    made.append(obj("Gate_WindowPanel", prism_y([(-3.75, 23.92), (3.75, 23.92), (3.75, 31.0), (0, 35.74), (-3.75, 31.0)], -0.9, 0.27), "wood", col, o))
    win = obj("Gate_WindowFrame", prism_y(arch_outline(3.12, 24.44, 28.5, pointed=True), -0.59, -0.95), "trim", col, o)
    made.append(win)
    made.append(obj("Gate_WindowGlass", prism_y(arch_outline(2.3, 25.1, 28.6, pointed=True), -0.98, -1.05), "dark", col, o))

    # stairs: front flight, landing through the gate, back flight (10 steps each, rise 0.81)
    n, top = 10, 8.13
    prof = [(-15.05, 0.0)]
    for i in range(n):
        y = -15.05 + i * 1.05
        prof += [(y, (i + 1) * top / n), (y + 1.05, (i + 1) * top / n)]
    prof += [(5.0, top)]
    for i in range(n):
        y = 5.0 + i * 1.037
        prof += [(y, top - i * top / n), (y, top - (i + 1) * top / n)] if i else [(y, top - top / n)]
        prof += [(y + 1.037, top - (i + 1) * top / n)]
    prof += [(15.37, 0.0)]
    clean = [prof[0]]
    for p in prof[1:]:
        if (abs(p[0] - clean[-1][0]) > 1e-4 or abs(p[1] - clean[-1][1]) > 1e-4):
            clean.append(p)
    made.append(obj("Gate_Stairs", prism_x(clean[::-1], -4.31, 4.31), "stone", col, o))

    # stair side walls, sloped rails, landing rails, newel posts, ball finials
    for s in (-1, 1):
        xa, xb = sorted((s * 3.43, s * 5.0))
        made.append(obj(f"Gate_StairWall_{s:+d}", prism_x([(-14.34, 1.02), (-4.5, 8.68), (6.45, 8.68), (6.45, 1.02)][::-1] if s > 0 else
                                                          [(-14.34, 1.02), (-4.5, 8.68), (6.45, 8.68), (6.45, 1.02)][::-1], xa, xb), "stone", col, o))
        xa, xb = sorted((s * 3.48, s * 5.07))
        made.append(obj(f"Gate_Rail_{s:+d}", prism_x([(-15.37, 0.97), (-15.37, 2.2), (-3.6, 9.92), (-3.6, 8.7)], xa, xb), "trim", col, o))
        xa, xb = sorted((s * 3.96, s * 5.07))
        made.append(obj(f"Gate_LandingRail_{s:+d}", box((xa, -3.75, 8.68), (xb, 6.45, 9.9)), "trim", col, o))
        xa, xb = sorted((s * 3.33, s * 5.19))
        made.append(obj(f"Gate_Post_{s:+d}", box((xa, -4.51, 1.04), (xb, -2.64, 10.08)), "trim", col, o))
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.94)
        bmesh.ops.scale(bm, vec=(1, 1, 0.8), verts=bm.verts)
        bmesh.ops.translate(bm, vec=(s * 4.26, -3.57, 10.8), verts=bm.verts)
        made.append(obj(f"Gate_Finial_{s:+d}", bm, "white", col, o))
    for m in made:
        for p in m.data.polygons:
            p.use_smooth = False
    return made
