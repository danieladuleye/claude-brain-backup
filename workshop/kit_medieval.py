# Medieval house modular kit, after Vertex Horizons "How I Made The Medieval
# Houses Modular Kit in Blender" (qD0x2tAn86c).
# The rules from the video:
#   - 1 m snap grid, piece lengths 2 m and 4 m (4 m is the base unit)
#   - tall walls for the ground floor, shorter ones for the upper storeys
#   - detailing built into the core pieces, optional bits (braces, barge ends,
#     chimney, props) to change the silhouette
#   - walls pivot on their corner, roof ends pivot in the middle so they rotate
#   - tiling textures mixed with dirt / edge / moss masks in the shader
# Every piece gets real UVs (grain along each beam), so it exports cleanly.
# Run inside the workshop Blender: exec this file, then call the stage functions.

import bpy, bmesh, math, random, os
from mathutils import Vector, Matrix, Euler

WS = r"C:\Users\Eriol\Documents\Assets\03 Blender and 3D\Workshop"
TEX = os.path.join(WS, "textures")
rng = random.Random(7)

T = 0.22          # wall depth
PL_Y0, PL_Y1 = 0.035, 0.19   # plaster sits back from the timber face
HOUSE = Vector((14.0, 0.0, 0.0))   # buildings bay
KITX = 30.0                         # kit display bay


# ---------------------------------------------------------------- materials
def _img(nodes, path, noncolor, loc):
    im = bpy.data.images.load(path, check_existing=True)
    if noncolor:
        im.colorspace_settings.name = 'Non-Color'
    n = nodes.new('ShaderNodeTexImage')
    n.image = im
    n.location = loc
    return n


def _mix(N, L, a, b, fac, blend='MIX', loc=(0, 0)):
    m = N.new('ShaderNodeMix')
    m.data_type = 'RGBA'
    m.blend_type = blend
    m.location = loc
    for src, slot in ((fac, 0), (a, 6), (b, 7)):
        if isinstance(src, (int, float)):
            m.inputs[slot].default_value = src
        elif isinstance(src, tuple):
            m.inputs[slot].default_value = src
        else:
            L.new(src, m.inputs[slot])
    return m.outputs[2]


def _math(N, L, op, a, b=None, loc=(0, 0), clamp=False):
    m = N.new('ShaderNodeMath')
    m.operation = op
    m.use_clamp = clamp
    m.location = loc
    for i, src in enumerate((a, b)):
        if src is None:
            continue
        if isinstance(src, (int, float)):
            m.inputs[i].default_value = src
        else:
            L.new(src, m.inputs[i])
    return m.outputs[0]


def _ramp(N, L, src, p0, p1, loc=(0, 0)):
    r = N.new('ShaderNodeValToRGB')
    r.location = loc
    r.color_ramp.elements[0].position = p0
    r.color_ramp.elements[1].position = p1
    L.new(src, r.inputs[0])
    return r.outputs[0]


def tex_mat(name, tex, tile, tint=(1, 1, 1), tint_fac=0.0, rough_add=0.0,
            moss=0.0, grime=0.5, ao_dirt=0.6, nor=1.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    nt = m.node_tree
    N, L = nt.nodes, nt.links
    N.clear()
    out = N.new('ShaderNodeOutputMaterial'); out.location = (1500, 0)
    bsdf = N.new('ShaderNodeBsdfPrincipled'); bsdf.location = (1200, 0)
    L.new(bsdf.outputs[0], out.inputs[0])

    tc = N.new('ShaderNodeTexCoord'); tc.location = (-1400, 0)
    mp = N.new('ShaderNodeMapping'); mp.location = (-1200, 0)
    mp.inputs['Scale'].default_value = (1 / tile, 1 / tile, 1)
    L.new(tc.outputs['UV'], mp.inputs['Vector'])
    f = os.path.join(TEX, tex)
    d = _img(N, os.path.join(f, f"{tex}_diff_1k.jpg"), False, (-900, 300))
    r = _img(N, os.path.join(f, f"{tex}_rough_1k.jpg"), True, (-900, 0))
    n = _img(N, os.path.join(f, f"{tex}_nor_1k.jpg"), True, (-900, -300))
    for t in (d, r, n):
        L.new(mp.outputs[0], t.inputs['Vector'])

    col = _mix(N, L, d.outputs['Color'], (*tint, 1), tint_fac, 'MULTIPLY', (-500, 400))

    # dirt: crevices (AO) and splash grime near the ground, broken up by noise
    geo = N.new('ShaderNodeNewGeometry'); geo.location = (-1400, -600)
    ao = N.new('ShaderNodeAmbientOcclusion'); ao.location = (-900, -700)
    ao.inputs['Distance'].default_value = 0.35
    crev = _math(N, L, 'SUBTRACT', 1.0, _ramp(N, L, ao.outputs['AO'], 0.3, 0.95, (-700, -700)), (-450, -700))
    sep = N.new('ShaderNodeSeparateXYZ'); sep.location = (-1100, -900)
    L.new(geo.outputs['Position'], sep.inputs[0])
    low = N.new('ShaderNodeMapRange'); low.location = (-900, -950)
    low.inputs['From Min'].default_value = 0.0
    low.inputs['From Max'].default_value = 1.1
    low.inputs['To Min'].default_value = 1.0
    low.inputs['To Max'].default_value = 0.0
    L.new(sep.outputs['Z'], low.inputs['Value'])
    noise = N.new('ShaderNodeTexNoise'); noise.location = (-900, -1200)
    noise.inputs['Scale'].default_value = 2.2
    noise.inputs['Detail'].default_value = 8.0
    L.new(geo.outputs['Position'], noise.inputs['Vector'])
    breakup = _ramp(N, L, noise.outputs['Fac'], 0.35, 0.7, (-700, -1200))
    dirt = _math(N, L, 'MAXIMUM', _math(N, L, 'MULTIPLY', crev, ao_dirt),
                 _math(N, L, 'MULTIPLY', low.outputs['Result'], grime), (-250, -800))
    dirt = _math(N, L, 'MULTIPLY', dirt, _math(N, L, 'ADD', breakup, 0.35), (-100, -800), clamp=True)
    col = _mix(N, L, col, (0.07, 0.055, 0.04, 1), _math(N, L, 'MULTIPLY', dirt, 0.75), 'MIX', (0, 300))

    rough = _math(N, L, 'ADD', r.outputs['Color'], rough_add, (-500, 0), clamp=True)

    if moss > 0:
        # moss gathers on up-facing surfaces, in patches
        nsep = N.new('ShaderNodeSeparateXYZ'); nsep.location = (-1100, -1500)
        L.new(geo.outputs['Normal'], nsep.inputs[0])
        up = N.new('ShaderNodeMapRange'); up.location = (-900, -1500)
        up.inputs['From Min'].default_value = 0.35
        up.inputs['From Max'].default_value = 0.85
        L.new(nsep.outputs['Z'], up.inputs['Value'])
        mn = N.new('ShaderNodeTexNoise'); mn.location = (-900, -1800)
        mn.inputs['Scale'].default_value = 1.4
        mn.inputs['Detail'].default_value = 10.0
        mn.inputs['Roughness'].default_value = 0.65
        L.new(geo.outputs['Position'], mn.inputs['Vector'])
        patches = _ramp(N, L, mn.outputs['Fac'], 0.46, 0.62, (-700, -1800))
        mfac = _math(N, L, 'MULTIPLY', _math(N, L, 'MULTIPLY', up.outputs['Result'], patches), moss, (-300, -1500), clamp=True)
        mcol = _mix(N, L, (0.10, 0.14, 0.035, 1), (0.20, 0.22, 0.06, 1), mn.outputs['Fac'], 'MIX', (-300, -1300))
        col = _mix(N, L, col, mcol, mfac, 'MIX', (300, 300))
        rough = _math(N, L, 'MAXIMUM', rough, _math(N, L, 'MULTIPLY', mfac, 0.95), (300, 0))

    L.new(col, bsdf.inputs['Base Color'])
    L.new(rough, bsdf.inputs['Roughness'])
    nm = N.new('ShaderNodeNormalMap'); nm.location = (900, -300)
    nm.inputs['Strength'].default_value = nor
    L.new(n.outputs['Color'], nm.inputs['Color'])
    L.new(nm.outputs['Normal'], bsdf.inputs['Normal'])
    return m


def flat_mat(name, color, rough=0.5, metal=0.0, emit=None, strength=0.0):
    m = bpy.data.materials.get(name) or bpy.data.materials.new(name)
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1)
        b.inputs["Emission Strength"].default_value = strength
    m.diffuse_color = (*color, 1)
    return m


MATS = {}


def stage_materials():
    MATS.update(
        TIM=tex_mat("M_Timber", "weathered_planks", 1.6, (0.55, 0.38, 0.24), 0.55, 0.05, moss=0.25, grime=0.6),
        PLA=tex_mat("M_Plaster", "worn_plaster_wall", 2.2, (1.0, 0.93, 0.8), 0.35, 0.0, moss=0.0, grime=0.8, ao_dirt=0.8),
        SID=tex_mat("M_Planks", "weathered_plank_siding", 1.8, (0.6, 0.45, 0.3), 0.4, 0.05, moss=0.2),
        ROOF=tex_mat("M_RoofSlate", "roof_slates_02", 1.6, (0.42, 0.42, 0.45), 0.7, 0.0, moss=0.7, grime=0.0, ao_dirt=0.5),
        STONE=tex_mat("M_Stone", "stacked_stone_wall", 1.6, (0.9, 0.85, 0.78), 0.3, 0.0, moss=0.6, grime=0.9),
        FLR=tex_mat("M_FloorPlanks", "wood_planks_dirt", 2.0, (0.6, 0.45, 0.3), 0.3, 0.05),
        COB=tex_mat("M_Cobbles", "cobblestone_floor_04", 2.5, (0.9, 0.88, 0.85), 0.2, 0.0, moss=0.35, grime=0.0),
        GLASS=flat_mat("M_WindowGlass", (0.015, 0.022, 0.03), rough=0.06),
        IRON=flat_mat("M_Iron", (0.045, 0.043, 0.042), rough=0.55, metal=1.0),
        GLOW=flat_mat("M_LanternGlow", (1.0, 0.6, 0.25), rough=0.4, emit=(1.0, 0.55, 0.2), strength=6.0),
    )
    return sorted(m.name for m in MATS.values())


# ---------------------------------------------------------------- mesh helpers
class Piece:
    def __init__(self, name):
        self.name = name
        self.bm = bmesh.new()
        self.uv = self.bm.loops.layers.uv.new("UVMap")
        self.mats = []

    def _mi(self, key):
        if key not in self.mats:
            self.mats.append(key)
        return self.mats.index(key)

    def box(self, mat, size, loc, rot=(0, 0, 0), u_axis=None):
        """Box from its own frame; UVs laid out before rotating so the grain
        follows the long axis of every beam."""
        dims = size
        M = Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4()
        ou, ov = rng.random() * 5, rng.random() * 5
        mi = self._mi(mat)
        for axis in range(3):
            b, c = (axis + 1) % 3, (axis + 2) % 3
            for sign in (1, -1):
                pts = []
                for pb, pc in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
                    p = [0.0, 0.0, 0.0]
                    p[axis] = sign * dims[axis] / 2
                    p[b] = pb * dims[b] / 2
                    p[c] = pc * dims[c] / 2
                    pts.append(p)
                if sign < 0:
                    pts.reverse()
                if u_axis in (b, c):
                    ua = u_axis
                else:
                    ua = b if dims[b] >= dims[c] else c
                va = c if ua == b else b
                verts = [self.bm.verts.new(M @ Vector(p)) for p in pts]
                f = self.bm.faces.new(verts)
                f.material_index = mi
                for loop, p in zip(f.loops, pts):
                    loop[self.uv].uv = (p[ua] + dims[ua] / 2 + ou, p[va] + dims[va] / 2 + ov)

    def prism(self, mat, profile, y0, y1, M=Matrix()):
        """Convex XZ outline pushed from y0 to y1; UVs by dominant axis."""
        mi = self._mi(mat)
        front = [self.bm.verts.new(M @ Vector((x, y0, z))) for x, z in profile]
        back = [self.bm.verts.new(M @ Vector((x, y1, z))) for x, z in profile]
        faces = [self.bm.faces.new(front), self.bm.faces.new(list(reversed(back)))]
        n = len(profile)
        for i in range(n):
            j = (i + 1) % n
            faces.append(self.bm.faces.new((front[i], back[i], back[j], front[j])))
        for f in faces:
            f.material_index = mi
            f.normal_update()
            a = max(range(3), key=lambda k: abs(f.normal[k]))
            b, c = (a + 1) % 3, (a + 2) % 3
            for loop in f.loops:
                co = loop.vert.co
                loop[self.uv].uv = (co[b], co[c])

    def cyl(self, mat, r1, r2, depth, loc, segs=16, rot=(0, 0, 0)):
        mi = self._mi(mat)
        M = Matrix.Translation(Vector(loc)) @ Euler(rot).to_matrix().to_4x4()
        res = bmesh.ops.create_cone(self.bm, cap_ends=True, cap_tris=False, segments=segs,
                                    radius1=r1, radius2=r2, depth=depth, matrix=M, calc_uvs=True)
        vs = set(res['verts'])
        for f in self.bm.faces:
            if all(v in vs for v in f.verts):
                f.material_index = mi
                f.smooth = len(f.verts) == 4

    def build(self, coll):
        bmesh.ops.recalc_face_normals(self.bm, faces=self.bm.faces)
        me = bpy.data.meshes.get(self.name)
        if me:
            for o in list(me.users and bpy.data.objects):
                if o.data == me:
                    bpy.data.objects.remove(o)
            bpy.data.meshes.remove(me)
        me = bpy.data.meshes.new(self.name)
        self.bm.to_mesh(me)
        self.bm.free()
        for k in self.mats:
            me.materials.append(MATS[k])
        ob = bpy.data.objects.new(self.name, me)
        coll.objects.link(ob)
        return ob


def subcoll(parent_name, name):
    parent = bpy.data.collections[parent_name]
    c = bpy.data.collections.get(name)
    if c is None:
        c = bpy.data.collections.new(name)
        parent.children.link(c)
    return c


# ---------------------------------------------------------------- wall parts
def _window(p, cx, z0, z1, w=0.9):
    """Framed casement with cross mullion, sill, lintel and open shutters."""
    x0, x1 = cx - w / 2, cx + w / 2
    h = z1 - z0
    fd = 0.15
    for (sx, sz, lx, lz) in ((0.08, h, x0 + 0.04, (z0 + z1) / 2), (0.08, h, x1 - 0.04, (z0 + z1) / 2),
                             (w, 0.08, cx, z0 + 0.04), (w, 0.08, cx, z1 - 0.04)):
        p.box("TIM", (sx, fd, sz), (lx, 0.04 + fd / 2, lz))
    p.box("GLASS", (w - 0.14, 0.02, h - 0.14), (cx, 0.13, (z0 + z1) / 2))
    p.box("TIM", (0.045, 0.05, h - 0.14), (cx, 0.11, (z0 + z1) / 2))
    p.box("TIM", (w - 0.14, 0.05, 0.045), (cx, 0.11, z0 + (h * 0.6)))
    p.box("TIM", (w + 0.24, 0.16, 0.07), (cx, -0.03, z0 - 0.02))          # sill
    p.box("TIM", (w + 0.24, 0.08, 0.13), (cx, -0.02, z1 + 0.05))          # lintel
    sw = w / 2
    for side in (-1, 1):                                                  # shutters folded open
        sx = cx + side * (w / 2 + sw / 2 + 0.03)
        p.box("SID", (sw, 0.035, h), (sx, -0.045, (z0 + z1) / 2), u_axis=2)
        for bz in (z0 + 0.15, z1 - 0.15):
            p.box("SID", (sw - 0.06, 0.03, 0.07), (sx, -0.075, bz))
            p.box("IRON", (sw * 0.7, 0.012, 0.035), (sx - side * sw * 0.12, -0.093, bz))
    return x0, x1


def _plaster(p, x0, x1, z0, z1):
    if x1 - x0 > 0.01 and z1 - z0 > 0.01:
        p.box("PLA", (x1 - x0, PL_Y1 - PL_Y0, z1 - z0), ((x0 + x1) / 2, (PL_Y0 + PL_Y1) / 2, (z0 + z1) / 2))


def _brace(p, x0, z0, x1, z1, depth=0.12):
    d = Vector((x1 - x0, 0, z1 - z0))
    ang = math.atan2(d.z, d.x)
    p.box("TIM", (d.length + 0.1, depth, 0.16), ((x0 + x1) / 2, depth / 2, (z0 + z1) / 2), rot=(0, -ang, 0), u_axis=0)


def wall(name, length, storey, kind, coll):
    """storey 'ground' = 3 m with stone plinth, 'upper' = 2.5 m.
    kind: plain / window / door. Origin on the outer corner, length on +X,
    outside face looking down -Y."""
    p = Piece(name)
    ground = storey == "ground"
    H = 3.0 if ground else 2.5
    base = 0.5 if ground else 0.0              # top of stone plinth
    sill_top = base + 0.2
    top_low = H - 0.22
    posts = [0.1] + [x + 0.0 for x in range(2, int(length), 2)]
    bays = []
    edges = [0.0] + [x for x in range(2, int(length), 2)] + [length]
    for i in range(len(edges) - 1):
        bays.append((edges[i] + (0.2 if i == 0 else 0.1), edges[i + 1] - (0.0 if i == len(edges) - 2 else 0.1)))

    door_bay = 0 if kind == "door" else None
    win_bay = len(bays) - 1 if kind == "window" else None
    dx0 = dx1 = None
    if door_bay is not None:
        cx = sum(bays[0]) / 2
        dx0, dx1 = cx - 0.55, cx + 0.55

    # stone plinth (ground floor) and sill beam, split around the door
    runs = [(0.0, length)] if dx0 is None else [(0.0, dx0 - 0.06), (dx1 + 0.06, length)]
    for a, b in runs:
        if ground:
            p.box("STONE", (b - a, T + 0.07, base), ((a + b) / 2, T / 2 - 0.035, base / 2))
        p.box("TIM", (b - a, T, 0.2), ((a + b) / 2, T / 2, base + 0.1), u_axis=0)
    p.box("TIM", (length, T + 0.04, 0.22), (length / 2, T / 2 - 0.02, H - 0.11), u_axis=0)
    for x in posts:
        p.box("TIM", (0.2, T, top_low - sill_top), (x if x > 0.2 else 0.1, T / 2, (sill_top + top_low) / 2), u_axis=2)

    for i, (x0, x1) in enumerate(bays):
        if i == door_bay:
            dtop = 2.3
            p.box("TIM", (0.12, T + 0.02, dtop), (dx0 - 0.06, T / 2 - 0.01, dtop / 2), u_axis=2)
            p.box("TIM", (0.12, T + 0.02, dtop), (dx1 + 0.06, T / 2 - 0.01, dtop / 2), u_axis=2)
            p.box("TIM", (dx1 - dx0 + 0.44, T + 0.06, 0.18), ((dx0 + dx1) / 2, T / 2 - 0.03, dtop + 0.09), u_axis=0)
            p.box("SID", (dx1 - dx0, 0.06, dtop), ((dx0 + dx1) / 2, 0.15, dtop / 2), u_axis=2)
            for z in (0.35, 1.15, 1.95):
                p.box("IRON", (dx1 - dx0 - 0.12, 0.015, 0.06), ((dx0 + dx1) / 2, 0.115, z))
            p.cyl("IRON", 0.035, 0.035, 0.06, (dx1 - 0.2, 0.09, 1.05), segs=10, rot=(math.pi / 2, 0, 0))
            p.box("STONE", (dx1 - dx0 + 0.5, 0.55, 0.16), ((dx0 + dx1) / 2, -0.2, 0.08))
            _plaster(p, x0, dx0 - 0.12, sill_top, top_low)
            _plaster(p, dx1 + 0.12, x1, sill_top, top_low)
            _plaster(p, dx0 - 0.12, dx1 + 0.12, dtop + 0.18, top_low)
        elif i == win_bay:
            cx = (x0 + x1) / 2
            z0, z1 = (1.15, 2.3) if ground else (0.75, 1.85)
            wx0, wx1 = _window(p, cx, z0, z1)
            _plaster(p, x0, wx0, sill_top, top_low)
            _plaster(p, wx1, x1, sill_top, top_low)
            _plaster(p, wx0, wx1, sill_top, z0)
            _plaster(p, wx0, wx1, z1, top_low)
        else:
            _plaster(p, x0, x1, sill_top, top_low)
            if ground:
                if i % 2 == 0:
                    _brace(p, x0, sill_top, x1, (sill_top + top_low) / 2 + 0.3)
                else:
                    _brace(p, x0, (sill_top + top_low) / 2 + 0.3, x1, sill_top)
            else:
                _brace(p, x0, sill_top, x1, top_low)
                _brace(p, x0, top_low, x1, sill_top, depth=0.11)
    return p.build(coll)


def corner_post(name, H, coll):
    p = Piece(name)
    p.box("TIM", (0.3, 0.3, H), (0.11, 0.11, H / 2), u_axis=2)
    return p.build(coll)


def floor_4x2(coll):
    p = Piece("SM_Floor_4x2")
    p.box("FLR", (4.0, 2.0, 0.1), (2.0, 1.0, 0.15), u_axis=1)
    for x in (0.5, 2.0, 3.5):
        p.box("TIM", (0.16, 2.0, 0.18), (x, 1.0, 0.02), u_axis=1)
    return p.build(coll)


def jetty_brace(coll):
    """Knee brace under a 1 m jetty. Origin at the wall face, bottom of the brace."""
    p = Piece("SM_JettyBrace")
    p.box("TIM", (0.16, 1.15, 0.16), (0.0, -0.4, 0.4), rot=(math.radians(135), 0, 0), u_axis=1)
    p.box("TIM", (0.18, 0.06, 0.3), (0.0, -0.03, 0.05), u_axis=2)
    return p.build(coll)


RISE, HALF, OVER = 3.0, 3.0, 0.45     # 45 deg roof over a 6 m deep upper floor


def roof_4m(coll):
    """Gable roof section 4 m long. Origin: x start, y centre of span, z eave plate."""
    p = Piece("SM_Roof_4m")
    run = HALF + OVER
    slope = math.hypot(run, run)
    th = 0.14
    for side in (-1, 1):
        ang = math.radians(45) * (1 if side < 0 else -1)
        n = Vector((0, side * math.sin(math.radians(45)), math.cos(math.radians(45))))
        c = Vector((2.0, side * run / 2, RISE - run / 2)) + n * (th / 2)
        p.box("ROOF", (4.0, slope, th), c, rot=(ang, 0, 0), u_axis=0)
        e = Vector((2.0, side * run, RISE - run)) + n * 0.02
        p.box("TIM", (4.0, 0.05, 0.22), e + Vector((0, side * 0.02, -0.06)), rot=(ang, 0, 0), u_axis=0)
        for x in (0.5, 1.5, 2.5, 3.5):                      # rafter tails under the eave
            t = Vector((x, side * (HALF + 0.3), RISE - HALF - 0.3)) - n * 0.08
            p.box("TIM", (0.1, 0.65, 0.12), t, rot=(ang, 0, 0), u_axis=1)
    p.box("TIM", (4.0, 0.26, 0.26), (2.0, 0.0, RISE + 0.12), rot=(math.radians(45), 0, 0), u_axis=0)
    return p.build(coll)


def roof_end(coll):
    """Barge overhang for a gable end. Origin at the ridge line on the gable
    plane, so rotating 180 deg fits the other end."""
    p = Piece("SM_Roof_End")
    run = HALF + OVER
    slope = math.hypot(run, run)
    th = 0.14
    for side in (-1, 1):
        ang = math.radians(45) * (1 if side < 0 else -1)
        n = Vector((0, side * math.sin(math.radians(45)), math.cos(math.radians(45))))
        c = Vector((-0.2, side * run / 2, RISE - run / 2)) + n * (th / 2)
        p.box("ROOF", (0.42, slope, th), c, rot=(ang, 0, 0), u_axis=0)
        b = Vector((-0.42, side * run / 2, RISE - run / 2)) + n * 0.02
        p.box("TIM", (0.06, slope + 0.1, 0.26), b, rot=(ang, 0, 0), u_axis=1)
    return p.build(coll)


def gable_6m(coll):
    """Triangle gable infill. Origin at base centre, outside face down -Y."""
    p = Piece("SM_Gable_6m")
    p.prism("PLA", [(-HALF + 0.25, 0.2), (HALF - 0.25, 0.2), (0.0, RISE - 0.2)], PL_Y0, PL_Y1)
    p.box("TIM", (2 * HALF, T, 0.2), (0, T / 2, 0.1), u_axis=0)
    for side in (-1, 1):
        ang = math.radians(45)
        mid = Vector((side * HALF / 2, T / 2, RISE / 2 - 0.08))
        p.box("TIM", (math.hypot(HALF, RISE) + 0.1, T, 0.2), mid, rot=(0, -ang if side < 0 else ang, 0), u_axis=0)
        p.box("TIM", (0.16, 0.12, 1.4), (side * 0.9, 0.06, 0.85), rot=(0, -side * math.radians(28), 0), u_axis=2)
    p.box("TIM", (0.2, T, RISE - 0.3), (0, T / 2, (RISE - 0.3) / 2 + 0.1), u_axis=2)
    # little louvred vent
    p.box("TIM", (0.62, 0.1, 0.5), (0, 0.0, 1.75))
    p.box("GLASS", (0.5, 0.04, 0.38), (0, -0.02, 1.75))
    for z in (1.63, 1.73, 1.83):
        p.box("TIM", (0.5, 0.03, 0.04), (0, -0.05, z), rot=(math.radians(30), 0, 0))
    return p.build(coll)


def chimney(coll):
    p = Piece("SM_Chimney")
    p.box("STONE", (0.9, 0.9, 3.0), (0, 0, 1.5), u_axis=2)
    p.box("STONE", (1.08, 1.08, 0.14), (0, 0, 3.07))
    p.box("STONE", (0.8, 0.8, 0.3), (0, 0, 3.29))
    p.box("IRON", (0.5, 0.5, 0.02), (0, 0, 3.45))
    return p.build(coll)


def barrel(coll):
    p = Piece("SM_Barrel")
    p.cyl("SID", 0.27, 0.31, 0.45, (0, 0, 0.225), segs=18)
    p.cyl("SID", 0.31, 0.27, 0.45, (0, 0, 0.675), segs=18)
    for z in (0.12, 0.45, 0.78):
        r = 0.27 + 0.04 * (1 - abs(z - 0.45) / 0.45)
        p.cyl("IRON", r + 0.012, r + 0.012, 0.05, (0, 0, z), segs=18)
    return p.build(coll)


def crate(coll):
    p = Piece("SM_Crate")
    s = 0.7
    p.box("SID", (s - 0.04, s - 0.04, s - 0.04), (0, 0, s / 2), u_axis=2)
    for a in (-1, 1):
        for b in (-1, 1):
            p.box("TIM", (0.07, 0.07, s), (a * (s / 2 - 0.035), b * (s / 2 - 0.035), s / 2), u_axis=2)
            p.box("TIM", (s, 0.07, 0.07), (0, a * (s / 2 - 0.035), s / 2 + b * (s / 2 - 0.035)), u_axis=0)
            p.box("TIM", (0.07, s, 0.07), (a * (s / 2 - 0.035), 0, s / 2 + b * (s / 2 - 0.035)), u_axis=1)
    return p.build(coll)


def lantern(coll):
    """Wall lantern. Origin on the wall face, outside is -Y."""
    p = Piece("SM_Lantern")
    p.box("IRON", (0.04, 0.4, 0.04), (0, -0.2, 0.3))
    p.box("IRON", (0.04, 0.03, 0.3), (0, -0.015, 0.15))
    p.box("IRON", (0.22, 0.22, 0.03), (0, -0.38, 0.17))
    p.box("IRON", (0.26, 0.26, 0.05), (0, -0.38, -0.12))
    p.box("GLOW", (0.17, 0.17, 0.24), (0, -0.38, 0.03))
    p.cyl("IRON", 0.16, 0.02, 0.14, (0, -0.38, 0.25), segs=4, rot=(0, 0, math.pi / 4))
    return p.build(coll)


# ---------------------------------------------------------------- stages
def stage_kit():
    kit = subcoll("03_ModularKits", "KIT_MedievalHouse")
    pieces = [
        wall("SM_Wall_G_4m", 4, "ground", "plain", kit),
        wall("SM_Wall_G_Window_4m", 4, "ground", "window", kit),
        wall("SM_Wall_G_Door_4m", 4, "ground", "door", kit),
        wall("SM_Wall_G_2m", 2, "ground", "plain", kit),
        wall("SM_Wall_U_4m", 4, "upper", "plain", kit),
        wall("SM_Wall_U_Window_4m", 4, "upper", "window", kit),
        wall("SM_Wall_U_2m", 2, "upper", "plain", kit),
        wall("SM_Wall_U_Window_2m", 2, "upper", "window", kit),
        corner_post("SM_CornerPost_3m", 3.0, kit),
        corner_post("SM_CornerPost_2_5m", 2.5, kit),
        floor_4x2(kit), jetty_brace(kit), roof_4m(kit), roof_end(kit), gable_6m(kit),
        chimney(kit), barrel(kit), crate(kit), lantern(kit),
    ]
    # lay the kit out on the display bay, rows by type
    x, y = KITX, -6.0
    for ob in pieces:
        w = max(ob.dimensions.x, 0.8)
        if x + w > KITX + 26:
            x, y = KITX, y + 7.5
        ob.location = (x, y, 0.0 if not ob.name.startswith(("SM_Roof", "SM_Gable")) else 0.0)
        x += w + 1.2
    return [o.name for o in pieces]


def _inst(src, coll, loc, rz=0.0, name=None):
    ob = bpy.data.objects.new(name or src + "_i", bpy.data.objects[src].data)
    coll.objects.link(ob)
    ob.location = HOUSE + Vector(loc)
    ob.rotation_euler = (0, 0, math.radians(rz))
    return ob


def stage_house():
    """House A: 8 x 4 m ground floor, 1 m jetties front and back so the upper
    floor is 8 x 6, gable roof along X, chimney on the back slope."""
    c = subcoll("02_Buildings", "BLD_MedievalHouse_A")
    for o in list(c.objects):
        bpy.data.objects.remove(o)
    G = [  # ground floor runs, counter-clockwise, each from its start corner
        ("SM_Wall_G_Door_4m", (0, 0), 0), ("SM_Wall_G_Window_4m", (4, 0), 0),
        ("SM_Wall_G_4m", (8, 0), 90),
        ("SM_Wall_G_Window_4m", (8, 4), 180), ("SM_Wall_G_4m", (4, 4), 180),
        ("SM_Wall_G_4m", (0, 4), 270),
    ]
    for src, (x, y), r in G:
        _inst(src, c, (x, y, 0), r)
    for (x, y), r in (((0, 0), 0), ((8, 0), 90), ((8, 4), 180), ((0, 4), 270)):
        _inst("SM_CornerPost_3m", c, (x, y, 0), r)
    for x in (0, 4):
        for y in (-1, 1, 3):
            _inst("SM_Floor_4x2", c, (x, y, 3.0))
    for x in (0.1, 2.0, 4.0, 6.0, 7.9):
        _inst("SM_JettyBrace", c, (x, 0, 2.15))
        _inst("SM_JettyBrace", c, (8 - x, 4, 2.15), 180)
    U = [
        ("SM_Wall_U_Window_4m", (0, -1), 0), ("SM_Wall_U_Window_4m", (4, -1), 0),
        ("SM_Wall_U_4m", (8, -1), 90), ("SM_Wall_U_Window_2m", (8, 3), 90),
        ("SM_Wall_U_Window_4m", (8, 5), 180), ("SM_Wall_U_4m", (4, 5), 180),
        ("SM_Wall_U_2m", (0, 5), 270), ("SM_Wall_U_4m", (0, 3), 270),
    ]
    for src, (x, y), r in U:
        _inst(src, c, (x, y, 3.2), r)
    for (x, y), r in (((0, -1), 0), ((8, -1), 90), ((8, 5), 180), ((0, 5), 270)):
        _inst("SM_CornerPost_2_5m", c, (x, y, 3.2), r)
    eave = 3.2 + 2.5
    for x in (0, 4):
        _inst("SM_Roof_4m", c, (x, 2, eave))
    _inst("SM_Roof_End", c, (0, 2, eave))
    _inst("SM_Roof_End", c, (8, 2, eave), 180)
    _inst("SM_Gable_6m", c, (0, 2, eave), 270)
    _inst("SM_Gable_6m", c, (8, 2, eave), 90)
    _inst("SM_Chimney", c, (6.3, 3.4, eave + 1.0))
    _inst("SM_Lantern", c, (3.85, 0, 2.2))
    _inst("SM_Barrel", c, (5.3, -0.7, 0))
    _inst("SM_Barrel", c, (5.95, -0.55, 0))
    _inst("SM_Crate", c, (-1.0, 0.6, 0)).rotation_euler.z = 0.3
    return len(c.objects)


def stage_ground():
    c = subcoll("02_Buildings", "BLD_Ground")
    for o in list(c.objects):
        bpy.data.objects.remove(o)
    p = Piece("SM_Cobbles_Yard")
    p.box("COB", (16.0, 14.0, 0.1), (4.0, 2.0, -0.05), u_axis=0)
    ob = p.build(c)
    ob.location = HOUSE
    return ob.name
