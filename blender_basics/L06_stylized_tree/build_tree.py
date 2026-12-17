"""L06 Polygon Runway stylised tree, his steps in bpy. blender -b --factory-startup --python build_tree.py -- <outdir>"""
import bpy, bmesh, sys, os, math
from mathutils import Vector
out = sys.argv[sys.argv.index('--') + 1]; os.makedirs(out, exist_ok=True)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def lin(h): return tuple((int(h[i:i+2], 16) / 255) ** 2.2 for i in (1, 3, 5)) + (1,)

# 1-3: vertex chain trunk with a Y fork, not planar
me = bpy.data.meshes.new('Trunk'); bm = bmesh.new()
P = [(0, 0, -0.15), (0, 0, 0), (0.05, 0, 0.5), (-0.05, 0.03, 0.9), (0.1, 0, 1.2)]
vs = [bm.verts.new(p) for p in P]; [bm.edges.new((vs[i], vs[i + 1])) for i in range(len(vs) - 1)]
a = bm.verts.new((0.4, 0.2, 1.6)); bm.edges.new((vs[-1], a))
b1 = bm.verts.new((-0.15, -0.1, 1.42)); bm.edges.new((vs[-1], b1)); b2 = bm.verts.new((-0.45, -0.2, 1.55)); bm.edges.new((b1, b2))
bm.to_mesh(me); bm.free(); tr = bpy.data.objects.new('Trunk', me); sc.collection.objects.link(tr)
bpy.context.view_layer.objects.active = tr; tr.select_set(True)
# 4-5: convert to curve, bevel round 0.366 res 2
bpy.ops.object.convert(target='CURVE'); cu = tr.data
cu.bevel_mode = 'ROUND'; cu.bevel_depth = 0.366; cu.bevel_resolution = 2; cu.use_fill_caps = False
# 6-7: taper by radius (Alt+S + proportional): flared root, thin tips
def rad(co):
    z = co.z
    if z < 0: return 1.1
    return max(0.15, 0.7 - 0.38 * z)
for s in cu.splines:
    for p in s.points: p.radius = rad(Vector(p.co[:3]))
# 8-10: icosphere canopy x3 (volume only)
cans = []
for loc, r in [((0, 0, 2.5), 1.55), ((1.15, 0.1, 2.25), 1.0), ((0.35, -0.2, 3.5), 0.85), ((-1.1, -0.15, 2.3), 0.95)]:
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=r, location=loc); cans.append(bpy.context.object)
bpy.ops.object.select_all(action='DESELECT'); [c.select_set(True) for c in cans]; bpy.context.view_layer.objects.active = cans[0]
bpy.ops.object.join(); can = bpy.context.object; can.name = 'Canopy'
bpy.ops.object.transform_apply(location=True, scale=True)
# 11-15: leaf card from a plane: 2 cuts, pointed ends, raised crease, origin at stem, rounded sides
me = bpy.data.meshes.new('Leaf'); bm = bmesh.new()
# columns along Y: stem tip (y=0), side ring (y=0.35, 0.7), point (y=1.05); crease raised 0.1
pts = [(0, 0, 0), (-0.25, 0.3, 0), (0, 0.3, 0.1), (0.25, 0.3, 0), (-0.22, 0.7, 0), (0, 0.7, 0.1), (0.22, 0.7, 0), (0, 1.05, 0)]
v = [bm.verts.new(p) for p in pts]
for f in [(0, 2, 1), (0, 3, 2), (1, 2, 5, 4), (2, 3, 6, 5), (4, 5, 7), (5, 6, 7)]: bm.faces.new([v[i] for i in f])
bmesh.ops.scale(bm, vec=(0.42, 0.42, 0.42), verts=bm.verts); bm.to_mesh(me); bm.free()
for p in me.polygons: p.use_smooth = True
leaf = bpy.data.objects.new('Leaf', me); sc.collection.objects.link(leaf); leaf.location = (6, 0, 0); leaf.hide_render = True

# 16-18: geometry nodes on the canopy
ng = bpy.data.node_groups.new('GeometryNodes', 'GeometryNodeTree')
ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')
N = ng.nodes; L = ng.links.new
gi = N.new('NodeGroupInput'); go = N.new('NodeGroupOutput')
m2v = N.new('GeometryNodeMeshToVolume'); m2v.inputs['Density'].default_value = 1.0
try: m2v.resolution_mode = 'VOXEL_AMOUNT'
except Exception: pass
for k, val in (('Voxel Amount', 64), ('Interior Band Width', 0.2)):
    if k in m2v.inputs: m2v.inputs[k].default_value = val
dp = N.new('GeometryNodeDistributePointsInVolume'); dp.inputs['Density'].default_value = 79.51; dp.inputs['Seed'].default_value = 0
iop = N.new('GeometryNodeInstanceOnPoints'); oi = N.new('GeometryNodeObjectInfo'); oi.inputs['Object'].default_value = leaf
rr = N.new('FunctionNodeRandomValue'); rr.data_type = 'FLOAT_VECTOR'; rr.inputs[1].default_value = (math.pi * 2, math.pi, math.pi * 2)  # Max (min 0): zenith 0..180
rs = N.new('FunctionNodeRandomValue'); rs.data_type = 'FLOAT'; rs.inputs['Min'].default_value = 0.84; rs.inputs['Max'].default_value = 0.91
for i in rr.inputs:
    if i.name == 'Max' and i.type == 'VECTOR': i.default_value = (math.pi * 2, math.pi, math.pi * 2)
nrm = N.new('GeometryNodeInputNormal'); sns = N.new('GeometryNodeSampleNearestSurface'); sns.data_type = 'FLOAT_VECTOR'
sna = N.new('GeometryNodeStoreNamedAttribute'); sna.data_type = 'FLOAT_VECTOR'; sna.domain = 'INSTANCE'; sna.inputs['Name'].default_value = 'normals'
sm = N.new('GeometryNodeSetMaterial')
L(gi.outputs[0], m2v.inputs['Mesh']); L(m2v.outputs[0], dp.inputs['Volume']); L(dp.outputs['Points'], iop.inputs['Points'])
L(oi.outputs['Geometry'], iop.inputs['Instance'])
L([o for o in rr.outputs if o.type == 'VECTOR' and o.enabled][0], iop.inputs['Rotation'])
L([o for o in rs.outputs if o.type == 'VALUE' and o.enabled][0], iop.inputs['Scale'])
L(gi.outputs[0], sns.inputs['Mesh']); L(nrm.outputs[0], [i for i in sns.inputs if i.type == 'VECTOR' and i.enabled and i.name != 'Sample Position'][0])
L(iop.outputs[0], sna.inputs['Geometry']); L([o for o in sns.outputs if o.type == 'VECTOR' and o.enabled][0], [i for i in sna.inputs if i.type == 'VECTOR' and i.enabled][0])
L(sna.outputs[0], sm.inputs['Geometry']); L(sm.outputs[0], go.inputs[0])
mod = can.modifiers.new('GeometryNodes', 'NODES'); mod.node_group = ng

# 19-20: toon materials: Diffuse > Shader to RGB > Map Range (-0.42..1) > constant ramp
def toon(name, stops, normals=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; t.nodes.clear(); n = t.nodes; l = t.links.new
    d = n.new('ShaderNodeBsdfDiffuse'); d.inputs['Roughness'].default_value = 1.0
    if normals:
        at = n.new('ShaderNodeAttribute'); at.attribute_type = 'INSTANCER'; at.attribute_name = 'normals'; l(at.outputs['Vector'], d.inputs['Normal'])
    s2r = n.new('ShaderNodeShaderToRGB'); mr = n.new('ShaderNodeMapRange'); mr.inputs['From Min'].default_value = -0.42
    cr = n.new('ShaderNodeValToRGB'); cr.color_ramp.interpolation = 'CONSTANT'; el = cr.color_ramp.elements
    while len(el) < len(stops): el.new(0.5)
    for e, (pos, h) in zip(el, stops): e.position = pos; e.color = lin(h)
    o = n.new('ShaderNodeOutputMaterial')
    l(d.outputs[0], s2r.inputs[0]); l(s2r.outputs['Color'], mr.inputs['Value']); l(mr.outputs[0], cr.inputs['Fac']); l(cr.outputs['Color'], o.inputs['Surface'])
    return m
LEAF = toon('Leaf', [(0, '#3B544C'), (0.333, '#2B6643'), (0.649, '#BCB771'), (0.92, '#DDE142')], True)
TREE = toon('Tree', [(0, '#31100C'), (0.277, '#733723'), (0.6, '#A55D46'), (0.9, '#C98A5E')])
leaf.data.materials.append(LEAF); sm.inputs['Material'].default_value = LEAF; tr.data.materials.append(TREE)

# scene: sky blue world, sun from upper right, grass ground
w = bpy.data.worlds.new('W'); sc.world = w; w.use_nodes = True; w.node_tree.nodes['Background'].inputs['Color'].default_value = lin('#8DBBE0'); w.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.6
sun = bpy.data.objects.new('Sun', bpy.data.lights.new('Sun', 'SUN')); sun.data.energy = 5; sun.rotation_euler = (math.radians(30), math.radians(-20), math.radians(35)); sc.collection.objects.link(sun)
bpy.ops.mesh.primitive_plane_add(size=60); g = bpy.context.object; gm = bpy.data.materials.new('Grass'); gm.use_nodes = True
gm.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = lin('#7DAA5C'); g.data.materials.append(gm)
sc.render.engine = 'BLENDER_EEVEE_NEXT'; sc.render.resolution_x, sc.render.resolution_y = 1280, 720
cam = bpy.data.objects.new('Cam', bpy.data.cameras.new('Cam')); sc.collection.objects.link(cam); sc.camera = cam
def shot(name, loc, tgt):
    cam.location = loc; cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
    sc.render.filepath = os.path.join(out, name + '.png'); bpy.ops.render.render(write_still=True)
shot('front', (0, -12, 1.6), (0, 0, 2.2)); shot('threequarter', (8, -9, 3.0), (0, 0, 2.2)); shot('side', (12, 0, 1.6), (0, 0, 2.2))
dg = bpy.context.evaluated_depsgraph_get(); ev = can.evaluated_get(dg)
n_inst = sum(1 for i in dg.object_instances if i.is_instance and i.parent and i.parent.name == 'Canopy')
print('LEAVES', n_inst)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(out, 'tree.blend'))
