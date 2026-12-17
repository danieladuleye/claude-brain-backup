"""L09 - Grant Abbitt hand-painted plank (lIe5noBp2kU). Texture is 'painted' by code in his order:
base fill -> colour-varied base bands -> dark grain/knots -> highlight beside every dark line -> Screen edges -> Multiply darken.
Each texel is rasterised to its 3D surface point, so strokes run continuously across UV seams.
blender -b --factory-startup --python build_plank.py -- <outdir>"""
import bpy, bmesh, sys, os, math
import numpy as np
from mathutils import Matrix, Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
RES = 2048; rng = np.random.default_rng(9)

# ---- model: steps 1-5 (scale, 2 loop cuts, rotate loop1 ~3deg, scale loop2 ~1.08, end face ~1.15)
bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2.0)
bmesh.ops.scale(bm, vec=(1, 3.877, 0.355), verts=bm.verts)
long_e = [e for e in bm.edges if abs(e.verts[0].co.y - e.verts[1].co.y) > 1]
bmesh.ops.subdivide_edges(bm, edges=long_e, cuts=2, use_grid_fill=True)
loops = sorted({round(v.co.y, 3) for v in bm.verts})        # -3.877, -1.292, 1.292, 3.877
def ring(y): return [v for v in bm.verts if abs(v.co.y - y) < 1e-3]
def ctr(vs): return sum((v.co for v in vs), Vector()) / len(vs)
l1 = ring(loops[1]); bmesh.ops.rotate(bm, verts=l1, cent=ctr(l1), matrix=Matrix.Rotation(math.radians(3), 3, 'Z'))
l2 = ring(loops[2]); c = ctr(l2); bmesh.ops.scale(bm, vec=(1.08, 1, 1.08), verts=l2, space=Matrix.Translation(-c))
le = ring(loops[3]); c = ctr(le); bmesh.ops.scale(bm, vec=(1.15, 1, 1.15), verts=le, space=Matrix.Translation(-c))
# rest positions (pre-deform) stored for painting: paint in the plank's own coordinate frame
rest = {v.index: None for v in bm.verts}
me = bpy.data.meshes.new('Plank'); bm.to_mesh(me); bm.free()
ob = bpy.data.objects.new('Plank', me); sc.collection.objects.link(ob); bpy.context.view_layer.objects.active = ob; ob.select_set(True)
# ---- UV: steps 6-10 seams (one bottom long edge + both end faces), angle-based unwrap, pack
bm = bmesh.new(); bm.from_mesh(me)
for e in bm.edges:
    a, b = e.verts
    if all(abs(abs(v.co.y) - 3.877) < 1e-3 for v in (a, b)): e.seam = True                       # end-face borders
    elif a.co.x > 0.9 and b.co.x > 0.9 and a.co.z < -0.3 and b.co.z < -0.3: e.seam = True        # one bottom long edge
bm.to_mesh(me); bm.free()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.unwrap(method='ANGLE_BASED', margin=0.001); bpy.ops.uv.pack_islands(rotate=True, margin=0.01)
bpy.ops.object.mode_set(mode='OBJECT')

# ---- rasterise: every texel -> 3D point + face normal
me.calc_loop_triangles(); uvl = me.uv_layers.active.data
P = np.zeros((RES, RES, 3), np.float32); N = np.zeros((RES, RES, 3), np.float32); M = np.zeros((RES, RES), bool)
for t in me.loop_triangles:
    uv = np.array([uvl[l].uv for l in t.loops]) * RES; co = np.array([me.vertices[v].co for v in t.vertices])
    x0, y0 = np.floor(uv.min(0)).astype(int) - 2; x1, y1 = np.ceil(uv.max(0)).astype(int) + 2
    xs, ys = np.meshgrid(np.arange(max(x0, 0), min(x1, RES)), np.arange(max(y0, 0), min(y1, RES)))
    px = np.stack([xs + .5, ys + .5], -1)
    a, b, c_ = uv; v0, v1 = b - a, c_ - a; d = v0[0] * v1[1] - v1[0] * v0[1]
    if abs(d) < 1e-9: continue
    w = px - a; l1_ = (w[..., 0] * v1[1] - v1[0] * w[..., 1]) / d; l2_ = (v0[0] * w[..., 1] - w[..., 0] * v0[1]) / d; l0 = 1 - l1_ - l2_
    ins = (l0 >= -0.004) & (l1_ >= -0.004) & (l2_ >= -0.004)
    pos = l0[..., None] * co[0] + l1_[..., None] * co[1] + l2_[..., None] * co[2]
    P[ys[ins], xs[ins]] = pos[ins]; N[ys[ins], xs[ins]] = np.array(t.normal); M[ys[ins], xs[ins]] = True
x, y, z = P[..., 0], P[..., 1], P[..., 2]
top = N[..., 2] > 0.7; bot = N[..., 2] < -0.7; side = np.abs(N[..., 0]) > 0.7; end = np.abs(N[..., 1]) > 0.7

def hexc(h): return np.array([int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)], np.float32)
def noise1(t, seed, n=64):                 # smooth 1D value noise
    tab = np.random.default_rng(seed).random(n + 1); t = np.mod(t, n); i = np.clip(np.floor(t).astype(int), 0, n - 1); f = np.clip(t - i, 0, 1); f = f * f * (3 - 2 * f)
    return tab[i] * (1 - f) + tab[i + 1] * f
def mix(img, col, a): a = np.clip(a, 0, 1)[..., None]; return img * (1 - a) + col * a

# step 12: base fill #665521
img = np.broadcast_to(hexc('#7d6326'), (RES, RES, 3)).copy()
# step 16: colour-varied base bands along the length (4 near colours, 50px strokes)
knots = [(0.15, 0.6, 0.8, 0.24), (-0.35, -1.9, 0.6, 0.17)]   # (x, y, half-length, half-width): eye shapes along the grain
across = np.where(side, z * 2.8, x)                         # coordinate across the grain on each face
for kx, ky, ln, wd in knots:                                # grain flows around each knot (he curves the lines)
    bump = np.exp(-((x - kx) / (wd * 2.2)) ** 2 - ((y - ky) / (ln * 1.6)) ** 2) * top
    across = across + 0.22 * bump * np.sign(x - kx + 1e-6)
for k, h in enumerate(['#6a4c1c', '#a08a42', '#8a6024', '#7f6c2a']):
    band = noise1(across * 3.0 + k * 7.3 + noise1(y * 0.35, 40 + k) * 1.5, 10 + k) ** 2.2
    img = mix(img, hexc(h), band * 0.75)
# step 17: grain lines (#371c01): long tapered lines along Y, heavier mid-stroke; plus his two deep grooves on top
g = across * 2.6 + 0.9 * noise1(across * 3.0 + 11, 55) + 0.2 * np.sin(y * 0.45 + across * 1.3) + 0.2 * noise1(y * 0.8, 77)
fr = np.abs(np.mod(g, 1.0) - 0.5) * 2                      # 1 at line centre
lineid = np.floor(g)
taper = np.clip(noise1(y * 0.3 + lineid * 5.1, 90) * 1.8 - 0.75, 0, 1)
width = 0.13 * taper
dark = np.clip((fr - (1 - width)) / np.maximum(width, 1e-4), 0, 1) * (taper > 0)
groove = np.zeros_like(x)
for gx, w_ in ((0.78, 0.03), (0.66, 0.022)):              # two through-cracks (ref: grooves near the long edge)
    gp = gx + 0.03 * np.sin(y * 0.7)
    groove = np.maximum(groove, np.clip(1 - np.abs(x - gp) / w_, 0, 1) * (top | bot))
# knots: 2 eye shapes with rings on the top face
kn = np.zeros_like(x); kn_hi = np.zeros_like(x)
for kx, ky, ln, wd in knots:
    rr = np.sqrt(((x - kx) / wd) ** 2 + ((y - ky) / ln) ** 2)
    ringv = np.abs(np.mod(rr * 2.2, 1.0) - 0.5) * 2
    kn = np.maximum(kn, np.where(rr < 1.0, np.clip((ringv - 0.72) / 0.28, 0, 1), 0) * top)
    kn = np.maximum(kn, np.clip(1 - rr / 0.35, 0, 1) ** 0.7 * top)
    kn_hi = np.maximum(kn_hi, np.clip(1 - np.abs(rr - 1.05) / 0.12, 0, 1) * top)
    # bend grain lines around the knot (he curves the grain)
# end faces: growth rings
er = np.sqrt((x - 0.2) ** 2 + ((z + 0.9) * 2.0) ** 2)
ering = np.abs(np.mod(er * 5.0, 1.0) - 0.5) * 2
endd = np.clip((ering - 0.8) / 0.2, 0, 1) * end
DARK = hexc('#2e1600')
img = mix(img, DARK, np.maximum.reduce([dark * 0.9, groove, kn * 1.0, endd * 0.7]))
# step 20: highlight beside every dark line (offset copy, lighter #938846, lower strength)
hl = np.clip(1 - np.abs(np.mod(g + 0.11, 1.0) - 0.5) * 2 - (1 - width * 0.8), 0, 1) / np.maximum(width * 0.8, 1e-4) * (taper > 0)
hg = np.zeros_like(x)
for gx, w_ in ((0.78, 0.03), (0.66, 0.022)):
    gp = gx + 0.03 * np.sin(y * 0.7) + w_ * 1.6
    hg = np.maximum(hg, np.clip(1 - np.abs(x - gp) / 0.03, 0, 1) * (top | bot))
img = mix(img, hexc('#938846'), np.maximum.reduce([np.clip(hl, 0, 1) * 0.45, hg * 0.6, kn_hi * 0.45]))
# step 23: Screen pass on edges and corners (light yellow, low strength). Edge distance = 2nd smallest distance to the box faces
hx = 1.0 + 0.15 * np.clip((y - 1.3) / 2.6, 0, 1); hz = 0.355 * (1 + 0.15 * np.clip((y - 1.3) / 2.6, 0, 1))
dd = np.sort(np.stack([np.abs(hx - np.abs(x)), np.abs(hz - np.abs(z)) * 2.5, np.abs(3.877 - np.abs(y))], -1), -1)[..., 1]
edge = np.clip(1 - dd / 0.22, 0, 1) ** 1.6
corner = np.clip(1 - np.sort(np.stack([np.abs(hx - np.abs(x)), np.abs(hz - np.abs(z)) * 2.5, np.abs(3.877 - np.abs(y))], -1), -1)[..., 2] / 0.6, 0, 1)
scr = hexc('#d8c070'); s_a = np.clip(edge * 0.35 + corner * 0.25, 0, 1)[..., None]
img = img * (1 - s_a) + (1 - (1 - img) * (1 - scr)) * s_a
# step 24: Multiply darken: underside, end faces, sides lower half (value structure: top light, below dark)
mul = hexc('#5a4630'); m_a = (bot * 0.55 + end * 0.3 + side * (0.35 + np.clip(-z / 0.35, 0, 1) * 0.35) + noise1(y * 0.6 + x * 2, 300) * 0.15)
m_a = np.clip(m_a, 0, 1)[..., None]; img = img * (1 - m_a) + img * mul * m_a
# seam bleed: dilate painted texels 8 px into empty space
filled = M.copy()
for _ in range(8):
    for dy_, dx_ in ((0, 1), (0, -1), (1, 0), (-1, 0)):
        sh = np.roll(filled, (dy_, dx_), (0, 1)); src = np.roll(img, (dy_, dx_), (0, 1)); take = sh & ~filled
        img[take] = src[take]; filled |= take
# write image (sRGB values -> Blender float buffer for an sRGB image)
im = bpy.data.images.new('L09 Plank Base Color', RES, RES, alpha=False)
px4 = np.concatenate([img, np.ones((RES, RES, 1), np.float32)], -1)
im.pixels.foreach_set(px4.astype(np.float32).ravel())
im.filepath_raw = os.path.join(out, 'plank_basecolor.png'); im.file_format = 'PNG'; im.save(); im.pack()
# step 11: Image Texture -> Principled -> Output
mat = bpy.data.materials.new('L09 Plank'); mat.use_nodes = True; nt = mat.node_tree; bsdf = nt.nodes['Principled BSDF']
tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = im; tex.location = (-400, 300); nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
bsdf.inputs['Roughness'].default_value = 0.8; bsdf.inputs['Specular IOR Level'].default_value = 0.2
me.materials.append(mat)
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.object.shade_smooth_by_angle(angle=math.radians(40))   # step 26 (smooth, but keep the box edges crisp)
# render like his outro: dark grey studio, soft light, Standard so the painted colour shows 1:1
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = (0.03, 0.03, 0.03, 1); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 1
w.node_tree.nodes['Background'].inputs['Strength'].default_value = 6.0
sun = bpy.data.objects.new('Key', bpy.data.lights.new('Key', 'SUN')); sun.data.energy = 3.4; sun.data.angle = math.radians(25); sun.rotation_euler = (math.radians(35), 0, math.radians(-30)); sc.collection.objects.link(sun)
sc.view_settings.view_transform = 'Standard'; sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.film_transparent = True
sc.render.resolution_x, sc.render.resolution_y = 1280, 720
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam; cam.data.lens = 50
def shot(name, loc, tgt=(0, 0, 0)):
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('hero', (-7.5, -6.5, 7.0), (0.3, 0.6, 0)); shot('top', (0, -0.01, 16)); shot('end', (6, 9, 3.5))
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'plank.blend'))
print('DONE', len(me.polygons))
