# Tutorial #8 in the queue: Praize3d 4zMbKjwxxjo "Car modeling course for beginners | BMW E30 | Blender" (part 1, 1:18:22)
# His method (from frames): blueprints from the-blueprints.com (BMW 3-Series Coupe E30, 1990: L 4320, WB 2570, W 1645, H 1380).
# Start from a single PLANE on the roof in the top view, extrude edges outward panel by panel, mirror + clipping,
# Subdivision Surface on top, so the topology is quad grids with extra loops (Ctrl R) to hold the panel edges.
# Each body panel is its own piece with a shut-line gap: roof + windshield frame + A-pillars, hood, front fender (with arch), front face.
# Part 1 ends with that front half shell. Stages here:
#   S1 roof + windshield frame + A-pillars     S2 + hood (kidney nose dip)     S3 + front fender with the round arch
#   S4 + front face: grille band, kidneys, quad headlights, bumper            S5 presentation: paint, glass, wheel, our finish
# Frame: metres, front at -Y, ground 0. Front axle y = -1.285, tyre r = 0.31. Mirror on X.
import bpy, bmesh, math, sys, os
from mathutils import Vector
a = sys.argv[sys.argv.index("--") + 1:]
STAGE = int(a[0]); OUT = a[1]; os.makedirs(OUT, exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
AX, AZ, AR = -1.285, 0.31, 0.37
def lerp(a, b, t): return a + (b - a) * t
def smooth(t): return t * t * (3 - 2 * t)

def mat(name, hexc, rough=0.4, metal=0.0):
    h = hexc.lstrip("#"); c = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    c = tuple(((x + 0.055) / 1.055) ** 2.4 if x > 0.04045 else x / 12.92 for x in c)
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*c, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    return m
FINAL = STAGE >= 5
M = {"paint": mat("Paint", "#2f6fa8" if FINAL else "#4b8fc4", 0.25 if FINAL else 0.45),   # his viewport blue; final: Estoril-ish blue
     "glass": mat("Glass", "#1d252d", 0.06), "trim": mat("Trim", "#141517", 0.55), "chrome": mat("Chrome", "#c8cbd0", 0.15, 1.0),
     "lamp": mat("Lamp", "#e9eef2", 0.05), "rubber": mat("Rubber", "#19191a", 0.85), "amber": mat("Amber", "#d98a1c", 0.3)}

def panel(name, fn, nu, nv, matk="paint", thick=0.012, subd=2, hole=None, mirror=True):
    """quad grid panel: fn(u, v) -> point, u across (0 = centre line when mirrored), v along. Subsurf + solidify like his panels."""
    bm = bmesh.new()
    G = [[bm.verts.new(fn(i / nu, j / nv)) for i in range(nu + 1)] for j in range(nv + 1)]
    for j in range(nv):
        for i in range(nu):
            q = [G[j][i], G[j][i + 1], G[j + 1][i + 1], G[j + 1][i]]
            c = sum((v.co for v in q), Vector()) / 4
            if hole and hole(c): continue
            bm.faces.new(q)
    for v in [v for v in bm.verts if not v.link_faces]: bm.verts.remove(v)
    if hole:   # snap the hole rim onto the true circle so the arch comes out round, not stair-stepped
        for v in bm.verts:
            if v.is_boundary and hole.rim(v.co): hole.snap(v)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(M[matk])
    if mirror:
        mm = o.modifiers.new("Mirror", "MIRROR"); mm.use_clip = True; mm.use_mirror_merge = True
    if subd:
        s = o.modifiers.new("Subsurf", "SUBSURF"); s.levels = subd; s.render_levels = subd
    if thick:
        so = o.modifiers.new("Solidify", "SOLIDIFY"); so.thickness = thick; so.offset = -1
    for p in me.polygons: p.use_smooth = True
    return o

# ---------- S1 roof + windshield frame + A-pillars ----------
Y_WS0, Y_WS1, Y_RF1 = -0.62, -0.06, 0.92          # windshield foot, windshield top, roof back edge
def roof(u, v):
    y = lerp(Y_WS1, Y_RF1, v); x = u * lerp(0.60, 0.62, v)
    z = 1.355 - 0.07 * u ** 2 - 0.02 * (2 * v - 1) ** 2
    return Vector((x, y, z))
panel("Roof", roof, 6, 8)
def frame_top(u, v):   # header rail over the windshield
    y = lerp(Y_WS1 - 0.06, Y_WS1, v); x = u * 0.60; z = lerp(1.335, 1.355, v) - 0.07 * u ** 2
    return Vector((x, y, z))
panel("Header", frame_top, 6, 1)
def apillar(u, v):     # pillar strip from the cowl corner up to the roof corner, u across the strip
    foot = Vector((0.68, Y_WS0, 0.93)); top = Vector((0.60, Y_WS1 - 0.03, 1.33))
    p = foot.lerp(top, v); side = Vector((0.07, 0.03, 0.0))
    return p + side * (u - 0.5)
panel("APillar", apillar, 2, 6, mirror=False)
o = panel("APillarR", lambda u, v: apillar(u, v) * Vector((-1, 1, 1)), 2, 6, mirror=False)
if STAGE >= 1:
    def ws(u, v):
        y = lerp(Y_WS0 + 0.03, Y_WS1 - 0.05, v); x = u * lerp(0.64, 0.56, v); z = lerp(0.95, 1.32, v) - 0.05 * u ** 2
        return Vector((x, y, z))
    panel("Windshield", ws, 4, 4, "glass", thick=0.006)

# ---------- S2 hood: cowl to nose, shut lines run along the fender-top crease ----------
Y_COWL, Y_NOSE = -0.66, -1.98
def hood_z(u, v):
    zc = lerp(0.925, 0.80, smooth(v) * 0.9 + 0.1 * v)        # falls toward the nose
    return zc - 0.045 * u ** 2 + 0.008 * math.sin(math.pi * u) * (1 - v)   # crown, a faint centre swell
if STAGE >= 2:
    def hood(u, v):
        y = lerp(Y_COWL, Y_NOSE, v); x = u * lerp(0.70, 0.66, v ** 2)
        return Vector((x, y, hood_z(u, v)))
    panel("Hood", hood, 7, 10)
    # cowl / scuttle panel between hood and windshield
    panel("Cowl", lambda u, v: Vector((u * 0.68, lerp(Y_WS0 + 0.02, Y_COWL + 0.025, v), lerp(0.935, 0.928, v) - 0.04 * u ** 2)), 6, 2, "trim")

# ---------- S3 front fender: hood edge crease -> down the side, round arch cut ----------
class Arch:
    def __call__(self, c): return (c.y - AX) ** 2 + (c.z - AZ) ** 2 < (AR + 0.02) ** 2
    def rim(self, co): return abs(math.hypot(co.y - AX, co.z - AZ) - AR) < 0.07 and co.z > AZ - 0.12   # tight: the fender top edge is only 0.12 outside the arch
    def snap(self, v):
        d = Vector((0, v.co.y - AX, v.co.z - AZ)); d.normalize(); p = Vector((v.co.x, AX, AZ)) + d * AR; v.co.y, v.co.z = p.y, p.z
if STAGE >= 3:
    def fender(u, v):     # u: 0 = crease at the hood edge, 1 = bottom of the fender; v: cowl -> nose
        y = lerp(Y_COWL + 0.02, Y_NOSE + 0.01, v)
        xe = lerp(0.70, 0.66, v ** 2) + 0.006                     # crease follows the hood's edge, just outside the shut line
        top = Vector((xe, y, hood_z(1.0, v) - 0.005)); shoulder = Vector((xe + 0.095, y, hood_z(1.0, v) - 0.07))
        low = Vector((0.815, y, 0.24))
        p = top.lerp(shoulder, min(u / 0.18, 1)) if u < 0.18 else shoulder.lerp(low, (u - 0.18) / 0.82)
        p.x += 0.012 * math.sin(math.pi * min(max((u - 0.18) / 0.82, 0), 1))          # slight side bulge
        nose_round = smooth(max(v - 0.85, 0) / 0.15); p.x -= 0.05 * nose_round * min(u / 0.3, 1)   # corner rolls in, the crease stays on the hood edge
        return p
    panel("Fender", fender, 12, 16, hole=Arch(), mirror=True)
    # wheel-well liner: dark half tube inside the arch
    bm = bmesh.new(); ring = []
    for k in range(13):
        t = math.radians(-10 + 200 * k / 12)
        ring.append([bm.verts.new((x, AX + AR * math.cos(t), AZ + AR * math.sin(t))) for x in (0.52, 0.80)])
    for k in range(12): bm.faces.new([ring[k][0], ring[k][1], ring[k + 1][1], ring[k + 1][0]])
    me = bpy.data.meshes.new("Liner"); bm.to_mesh(me); bm.free()
    lo = bpy.data.objects.new("Liner", me); bpy.context.scene.collection.objects.link(lo); me.materials.append(M["trim"])
    lo.modifiers.new("Mirror", "MIRROR")

# ---------- S4 front face: black grille band, kidneys, quad headlights, bumper ----------
def box(name, x0, x1, y0, y1, z0, z1, matk, mirror=True):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    for v in bm.verts: v.co = Vector((lerp(x0, x1, v.co.x + 0.5), lerp(y0, y1, v.co.y + 0.5), lerp(z0, z1, v.co.z + 0.5)))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(M[matk])
    if mirror: o.modifiers.new("Mirror", "MIRROR")
    return o
def disc(name, r, x, y, z, depth, matk, sides=16):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=sides, radius1=r, radius2=r, depth=depth)
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(M[matk])
    # bake rotation + position into the mesh: a Mirror modifier mirrors about the OBJECT origin, so an offset origin mirrors onto itself
    from mathutils import Matrix
    me.transform(Matrix.Translation((x, y, z)) @ Matrix.Rotation(math.radians(90), 4, "X")); o.modifiers.new("Mirror", "MIRROR")
    for p in me.polygons: p.use_smooth = False
    return o
if STAGE >= 4:
    YF = Y_NOSE - 0.02
    box("GrilleBand", 0.0, 0.76, YF - 0.03, YF + 0.06, 0.56, 0.77, "trim")
    for x in (0.38, 0.60):                                                     # quad headlights, outer slightly larger
        disc("Bezel", 0.085 if x > 0.5 else 0.078, x, YF - 0.035, 0.665, 0.02, "chrome")
        disc("Headlight", 0.07 if x > 0.5 else 0.064, x, YF - 0.045, 0.665, 0.02, "lamp")
    # kidneys: two tall narrow chrome-rimmed openings either side of the centre line
    box("KidneyRim", 0.02, 0.16, YF - 0.06, YF - 0.02, 0.58, 0.79, "chrome")
    box("Kidney", 0.035, 0.145, YF - 0.065, YF - 0.05, 0.60, 0.77, "trim")
    for z in (0.63, 0.67, 0.71, 0.75): box("KidneyBar", 0.035, 0.145, YF - 0.07, YF - 0.06, z, z + 0.01, "chrome")
    # lower front panel + the thick black E30 bumper with a chrome strip, wrapping round the corners
    box("Valance", 0.0, 0.78, YF - 0.0, YF + 0.10, 0.36, 0.56, "paint")
    box("Bumper", 0.0, 0.80, YF - 0.12, YF + 0.02, 0.34, 0.50, "trim")
    box("BumperChrome", 0.0, 0.80, YF - 0.125, YF - 0.115, 0.44, 0.465, "chrome")
    box("BumperWrap", 0.74, 0.83, YF - 0.10, YF + 0.30, 0.34, 0.50, "trim")
    box("Indicator", 0.62, 0.74, YF - 0.13, YF - 0.12, 0.37, 0.42, "amber")
    box("Spoiler", 0.0, 0.76, YF - 0.06, YF + 0.15, 0.24, 0.30, "trim")
if FINAL:
    for nm, x in (("Tyre", 0.70),):
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=24, radius1=0.31, radius2=0.31, depth=0.20)
        me = bpy.data.meshes.new(nm); bm.to_mesh(me); bm.free()
        t = bpy.data.objects.new(nm, me); bpy.context.scene.collection.objects.link(t); me.materials.append(M["rubber"])
        from mathutils import Matrix
        T = Matrix.Translation((x, AX, AZ)) @ Matrix.Rotation(math.radians(90), 4, "Y")
        t.data.transform(T); t.modifiers.new("Mirror", "MIRROR")
        bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=20, radius1=0.20, radius2=0.20, depth=0.21)
        me = bpy.data.meshes.new("Rim"); bm.to_mesh(me); bm.free()
        r = bpy.data.objects.new("Rim", me); bpy.context.scene.collection.objects.link(r); me.materials.append(M["chrome"])
        r.data.transform(T); r.modifiers.new("Mirror", "MIRROR")

dg = bpy.context.evaluated_depsgraph_get()
tot = 0; base = 0
for o in bpy.context.scene.objects:
    if o.type == "MESH":
        base += len(o.data.polygons)
        e = o.evaluated_get(dg); m = e.to_mesh(); tot += sum(len(p.vertices) - 2 for p in m.polygons); e.to_mesh_clear()
print("STATS", STAGE, "objects", sum(1 for o in bpy.context.scene.objects if o.type == "MESH"), "cage faces", base, "render tris", tot)
sc = bpy.context.scene; sc.render.engine = "BLENDER_EEVEE"; sc.render.resolution_x = 960; sc.render.resolution_y = 600
sc.view_settings.view_transform = "AgX"
w = bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (0.62, 0.64, 0.68, 1)
bpy.ops.object.light_add(type="SUN", rotation=(math.radians(45), math.radians(12), math.radians(-30))); bpy.context.object.data.energy = 3.5
bpy.ops.mesh.primitive_plane_add(size=40); bpy.context.object.data.materials.append(mat("Floor", "#7a7b7f", 0.9))
cam = bpy.data.cameras.new("C"); co = bpy.data.objects.new("C", cam); sc.collection.objects.link(co); sc.camera = co; cam.lens = 50
t = Vector((0, -0.9, 0.75))
for name, d in (("q", (3.2, -3.4, 1.6)), ("side", (5.6, 0.0, 0.3)), ("front", (0.0, -5.0, 0.4)), ("top", (0.01, 0.0, 6.0))):
    co.location = t + Vector(d); co.rotation_euler = (t - co.location).to_track_quat("-Z", "Y").to_euler()
    sc.render.filepath = os.path.join(OUT, f"S{STAGE}_{name}.png"); bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, f"e30_S{STAGE}.blend"))
