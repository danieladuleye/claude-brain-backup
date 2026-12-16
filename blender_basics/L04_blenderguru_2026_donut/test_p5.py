"""L04 part 5 (2:03:46-2:35:40): PBR texturing, shader nodes, UV unwrap basics. Loads out/p4_materials.blend.
He uses Poliigon scans (free account). Stand-in: tex_gen.py makes my own map sets; the wiring is his "traditional way":
Image Texture -> Base Color (sRGB); Normal (Non-Color) -> Normal Map node -> Normal; Roughness (Non-Color) -> Roughness;
Displacement (Non-Color) -> Displacement node -> Material Output Displacement + material Displacement = Displacement and Bump."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *
import tex_gen

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p4_materials.blend'))
sc = bpy.context.scene
TEX = os.path.join(OUT, 'textures')
paths = tex_gen.make_all(TEX, n=1024) if not os.path.exists(os.path.join(TEX, "FriedDough_Normal.png")) else {(a, k): os.path.join(TEX, f"{a}_{k}.png") for a in ("Concrete", "CeramicSpeckle", "IcingGlaze", "FriedDough") for k in ("BaseColor", "Roughness", "Normal", "Displacement")}   # reuse maps already made
check('P5 map sets written (4 sets x 4 maps)', len(paths) == 16 and all(os.path.exists(p) for p in paths.values()))
donut, icing, plate, table, mug = (bpy.data.objects[n] for n in ('Donut', 'Icing', 'Plate', 'Table', 'Mug'))


def pbr(name, setname, base=True, rough=True, normal=True, disp=None, color=None, sss=0.0, sss_scale=0.05, normal_strength=1.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; N = nt.nodes; L = nt.links
    b = N['Principled BSDF']; out = N['Material Output']
    def img(k, cs, x, y):
        n = N.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(paths[(setname, k)], check_existing=True)
        n.image.colorspace_settings.name = cs; n.location = (x, y); return n
    if base:
        L.new(img('BaseColor', 'sRGB', -700, 300).outputs['Color'], b.inputs['Base Color'])       # only base colour is sRGB
    if color is not None:
        b.inputs['Base Color'].default_value = (*color, 1)
    if rough:
        L.new(img('Roughness', 'Non-Color', -700, 0).outputs['Color'], b.inputs['Roughness'])
    if normal:
        nm = N.new('ShaderNodeNormalMap'); nm.location = (-300, -250); nm.inputs['Strength'].default_value = normal_strength
        L.new(img('Normal', 'Non-Color', -700, -300).outputs['Color'], nm.inputs['Color'])          # colour -> vector via Normal Map
        L.new(nm.outputs['Normal'], b.inputs['Normal'])
    if disp is not None:
        d = N.new('ShaderNodeDisplacement'); d.location = (0, -500); d.inputs['Scale'].default_value = disp; d.inputs['Midlevel'].default_value = 0.5
        L.new(img('Displacement', 'Non-Color', -700, -600).outputs['Color'], d.inputs['Height'])
        L.new(d.outputs['Displacement'], out.inputs['Displacement'])
        m.displacement_method = 'BOTH'                                                                 # Displacement and Bump
    if sss:
        b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (1, 1, 1)
        b.inputs['Subsurface Scale'].default_value = sss_scale
    return m


def set_mat(o, m):
    o.data.materials.clear(); o.data.materials.append(m)


def uv_scale(o, s, center=(0.5, 0.5)):
    uv = o.data.uv_layers.active.data
    for l in uv:
        l.uv = (Vector(l.uv) - Vector(center)) * s + Vector(center)


def unwrap(o, method='ANGLE_BASED'):
    select(o); bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.unwrap(method=method, margin=0.01); bpy.ops.object.mode_set(mode='OBJECT')


# ---- table: concrete (128:26-139:42), plane UVs already 0-1; scale so the tile is ~0.9 m
set_mat(table, pbr('Concrete', 'Concrete')); uv_scale(table, 2.6 / 0.9)
check('P5 table: 3 maps wired, colour sRGB, others Non-Color', all(
    n.image.colorspace_settings.name == ('sRGB' if 'BaseColor' in n.image.name else 'Non-Color')
    for n in table.active_material.node_tree.nodes if n.type == 'TEX_IMAGE'))

# ---- plate: speckled ceramic, U > Unwrap (Angle Based), S to size the speckles (142:15-145:16)
set_mat(plate, pbr('CeramicSpeckle', 'CeramicSpeckle', normal_strength=0.4))
unwrap(plate)
uv_scale(plate, 1.6)
check('P5 plate unwrapped', plate.data.uv_layers.active is not None)

# ---- icing: seams on the outer rim and inner rim (Ctrl+E > Mark Seam), Unwrap Angle Based (145:48-149:21)
from mathutils.bvhtree import BVHTree
dg = bpy.context.evaluated_depsgraph_get(); dtree = BVHTree.FromObject(donut, dg)
bm = bmesh.new(); bm.from_mesh(icing.data)
mw = icing.matrix_world; dmi = donut.matrix_world.inverted()
def on_donut(f):                         # the shell touching the donut vs the outer shell
    p = dmi @ (mw @ f.calc_center_median())
    return dtree.find_nearest(p)[3] < 0.004
cls = {f: on_donut(f) for f in bm.faces}
seams = 0
for e in bm.edges:
    if len(e.link_faces) == 2 and cls[e.link_faces[0]] != cls[e.link_faces[1]]:
        e.seam = True; seams += 1
# His two rim seams leave each shell as an annulus cut from a curved dome: that can't flatten without stretch (0.41 spread).
# One extra radial seam on the hidden back side (x>0 behind the camera... any side; pattern hides it) opens it into a strip.
radial = 0
ic = icing.matrix_world.inverted() @ donut.matrix_world.translation
for e in bm.edges:
    if len(e.link_faces) == 2:
        a, b = (f.calc_center_median() - ic for f in e.link_faces)
        if a.x > 0 and b.x > 0 and (a.y < 0) != (b.y < 0):
            e.seam = True; radial += 1
bm.to_mesh(icing.data); bm.free()
check('P5 extra radial seam opens the annuli', radial > 10, radial)
check('P5 icing seams marked along both rims', seams > 100, seams)
unwrap(icing)
# stretch check: per-face UV area / 3D area should be nearly uniform after a good unwrap
bm = bmesh.new(); bm.from_mesh(icing.data); uvl = bm.loops.layers.uv.active
ratios = []
for f in bm.faces:
    a3 = f.calc_area()
    if a3 < 1e-12: continue
    uv = [l[uvl].uv for l in f.loops]
    a2 = 0.5 * abs(sum(uv[i].x * uv[(i + 1) % len(uv)].y - uv[(i + 1) % len(uv)].x * uv[i].y for i in range(len(uv))))
    ratios.append(a2 / a3)
bm.free()
import statistics
mean = statistics.mean(ratios); cv = statistics.pstdev(ratios) / mean
check('P5 icing UV stretch low (area-ratio spread < 35 %)', cv < 0.35, f'cv {cv:.3f}')
set_mat(icing, pbr('IcingGlaze', 'IcingGlaze', base=False, color=tex_gen.srgb_to_lin([0.91, 0.56, 0.84]).tolist(), sss=1.0, sss_scale=0.02,
                   normal_strength=0.6))                       # 149:52: captured colour disconnected, his own pink + SSS back
uv_scale(icing, 3.0)

# ---- donut: torus primitive UVs; colour/rough/normal + displacement (Displacement and Bump), Subdivision 3 for the detail
set_mat(donut, pbr('FriedDough', 'FriedDough', normal=True, disp=0.004, sss=1.0, sss_scale=0.05))
sd = donut.modifiers.new('Subdivision', 'SUBSURF'); sd.levels = 3; sd.render_levels = 3
check('P5 donut displacement into Material Output, method BOTH', donut.active_material.displacement_method == 'BOTH' and
      donut.active_material.node_tree.nodes['Material Output'].inputs['Displacement'].is_linked)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p5_textures.blend'))
sc.render.resolution_x, sc.render.resolution_y = 960, 540; sc.eevee.taa_render_samples = 64
sc.render.filepath = os.path.join(OUT, 'p5_render_eevee.png'); bpy.ops.render.render(write_still=True)
close = render(os.path.join(OUT, 'p5_closeup.png'), (0.05, -0.36, 0.26), (0.0, 0.0, 0.05), lens=50, engine='BLENDER_EEVEE')
save_results('p5')
