"""L04 part 8 (3:46:13-4:19:10): parenting, lighting (sun + window blockers, big soft sky lamp, indoor bounce), EEVEE settings
(shadow steps 16, samples, light probe volume, jittered shadows), depth of field on the icing, then Cycles on the GPU.
Loads out/p7_sprinkles.blend. Final comparison against his 4:17:30 frame."""
import sys, os, math, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from l04_lib import *
from mathutils.bvhtree import BVHTree
from tex_gen import srgb_to_lin

bpy.ops.wm.open_mainfile(filepath=os.path.join(OUT, 'p7_sprinkles.blend'))
sc = bpy.context.scene; O = bpy.data.objects
donut, icing, plate, mug, foam, table = (O[n] for n in ('Donut', 'Icing', 'Plate', 'Mug', 'Foam', 'Table'))

# ---------------- parenting, Ctrl+P > Object (Keep Transform): icing->donut->plate->table, foam->mug->table
def parent(child, par):
    mw = child.matrix_world.copy(); child.parent = par; child.matrix_world = mw
for c, p in ((icing, donut), (donut, plate), (foam, mug), (plate, table), (mug, table)):
    parent(c, p)
bpy.context.view_layer.update()
check('P8 hierarchy: table > plate > donut > icing, table > mug > foam', icing.parent == donut and donut.parent == plate and
      plate.parent == table and foam.parent == mug and mug.parent == table)
# G Shift+Z: move the mug back across the table without lifting it (his 232:52); plate nudged into the light
mug.location.x -= 0.0; mug.location.y += 0.06

# ---------------- lights: delete the default point lamp, one at a time in isolation
for o in [o for o in O if o.type == 'LIGHT']: bpy.data.objects.remove(o)
lcoll = bpy.data.collections.new('Lighting'); sc.collection.children.link(lcoll)
def light(name, kind, **kw):
    d = bpy.data.lights.new(name, kind)
    for k, v in kw.items():
        if hasattr(d, k): setattr(d, k, v)
    o = bpy.data.objects.new(name, d); lcoll.objects.link(o); return o
dc = donut.matrix_world.translation.copy()
sun = light('Sun', 'SUN', energy=7.0, angle=math.radians(1.2), use_temperature=True, temperature=4300)
if not hasattr(sun.data, 'temperature'): sun.data.color = (1.0, 0.78, 0.58)
EL, AZ = math.radians(27), math.radians(138)          # early morning, low, from behind-left: shadows fall front-right like his
sdir = Vector((math.cos(EL) * math.cos(AZ), math.cos(EL) * math.sin(AZ), math.sin(EL)))   # towards the sun
sun.rotation_euler = (-sdir).to_track_quat('-Z', 'Y').to_euler()
sun.location = dc + sdir * 2.0
sun.data.use_shadow_jitter = True                     # 250:25: tighter EEVEE shadows
# blockers: planes between sun and scene, out of camera, shaping a window slit of light across donut + mug
target = (dc + mug.matrix_world.translation) / 2
u = sdir.cross(Vector((0, 0, 1))).normalized(); w_ = u.cross(sdir).normalized()   # window plane axes (horizontal, up)
def blocker(name, offset_u, offset_w, size_u, size_w, tilt=0.0):
    me = bpy.data.meshes.new(name)
    hu, hw = size_u / 2, size_w / 2
    centre = target + sdir * 1.1 + u * offset_u + w_ * offset_w
    uu = (Matrix.Rotation(tilt, 3, sdir) @ u); ww = (Matrix.Rotation(tilt, 3, sdir) @ w_)
    vs = [centre + uu * a * hu + ww * b * hw for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    me.from_pydata([tuple(v) for v in vs], [], [(0, 1, 2, 3)])
    o = bpy.data.objects.new(name, me); lcoll.objects.link(o)
    o.visible_camera = False; return o
# a window frame: walls left and right, lintel above, sill below -> one patch of sun over donut + mug, the rest in shade
b1 = blocker('Blocker', -1.45, 0.0, 2.0, 4.0, tilt=math.radians(10))
b2 = blocker('Blocker.001', 1.30, 0.0, 2.0, 4.0, tilt=math.radians(10))
b3 = blocker('Blocker.002', 0.0, 1.4, 4.6, 2.0, tilt=math.radians(10))
b4 = blocker('Blocker.003', 0.0, -1.25, 4.6, 2.0, tilt=math.radians(10))
sky = light('Sky', 'POINT', energy=70.0, shadow_soft_size=1.1, color=tuple(srgb_to_lin((0.66, 0.78, 1.0)).tolist()))
sky.location = dc + Vector((-0.9, 1.1, 1.5))
bounce = light('Indoor bounce', 'POINT', energy=14.0, shadow_soft_size=0.7, color=tuple(srgb_to_lin((1.0, 0.9, 0.8)).tolist()))
bounce.location = dc + Vector((1.1, -1.0, 0.45))
check('P8 three lights: warm sun (jittered shadows), big soft blue sky lamp, indoor bounce',
      sun.data.type == 'SUN' and sky.data.shadow_soft_size >= 0.8 and bounce.data.type == 'POINT' and sun.data.use_shadow_jitter)

# shadow-shaping test: from the donut top, the sun is visible; from the table far to the left, the blockers shadow it
dg = bpy.context.evaluated_depsgraph_get()
def lit(p):
    hit, *_ = sc.ray_cast(dg, p + sdir * 1e-3, sdir)
    return not hit
top = dc + Vector((0, 0, 0.12))
far_pts = [dc + Vector((x, y, 0.001)) for x in (-0.9, -0.6, 0.95) for y in (-0.55, 0.85)]
check('P8 window light: donut top in sun, much of the table in shadow', lit(top) and sum(not lit(p) for p in far_pts) >= 3,
      f'donut lit {lit(top)}, table shadowed {sum(not lit(p) for p in far_pts)}/{len(far_pts)}')

# ---------------- camera: tighter on the donut, like his final view
cam = sc.camera
cam.location = dc + Vector((-0.12, -0.98, 0.55)); cam.data.lens = 50
cam.rotation_euler = ((dc + Vector((0.11, 0.12, 0.02))) - cam.location).to_track_quat('-Z', 'Y').to_euler()
cam.data.dof.use_dof = True; cam.data.dof.focus_object = icing; cam.data.dof.aperture_fstop = 4.0
check('P8 depth of field on, focused on the icing', cam.data.dof.use_dof and cam.data.dof.focus_object == icing)

# ---------------- material touch-ups after lighting (244:14): icing SSS scale .03, sprinkles .008
ibsdf = icing.active_material.node_tree.nodes['Principled BSDF']
ibsdf.inputs['Subsurface Scale'].default_value = 0.006   # his .03 turned my 1 cm icing shell pale + blotchy in Cycles (light walks through)
ibsdf.inputs['Base Color'].default_value = (*srgb_to_lin((0.93, 0.42, 0.64)).tolist(), 1)   # his frame reads deeper pink than mine
bpy.data.materials['Sprinkles'].node_tree.nodes['Principled BSDF'].inputs['Subsurface Scale'].default_value = 0.0025   # .008 washed the 7 mm sprinkles out in Cycles

# ---------------- EEVEE settings
ee = sc.eevee
ee.use_raytracing = True
if hasattr(ee, 'ray_tracing_options'): ee.ray_tracing_options.resolution_scale = '2'      # 1:2 like his panel
ee.shadow_step_count = 16                              # "the default steps value is wrong": max it
ee.taa_render_samples = 128
check('P8 EEVEE: raytracing on, shadow steps 16, 128 render samples', ee.use_raytracing and ee.shadow_step_count == 16)
# light probe volume around the set, probes just above the table, baked
bpy.ops.object.lightprobe_add(type='VOLUME', location=(dc.x + 0.15, dc.y + 0.15, 0.17))
probe = bpy.context.active_object; probe.scale = (0.6, 0.55, 0.17)
for k, v in (('resolution_x', 4), ('resolution_y', 4), ('resolution_z', 3)):
    if hasattr(probe.data, k): setattr(probe.data, k, v)
baked = 'unknown'
try:
    bpy.ops.object.select_all(action='DESELECT'); probe.select_set(True); bpy.context.view_layer.objects.active = probe
    baked = str(bpy.ops.object.lightprobe_cache_bake(subset='ALL'))
except Exception as e:
    baked = f'failed: {e}'
check('P8 light probe volume added and baked', 'FINISHED' in baked, baked)

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'p8_final.blend'))
sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.render.resolution_percentage = 50
sc.render.engine = 'BLENDER_EEVEE'
t = time.time(); sc.render.filepath = os.path.join(OUT, 'p8_final_eevee.png'); bpy.ops.render.render(write_still=True)
check('P8 EEVEE final rendered', os.path.exists(sc.render.filepath), f'{time.time() - t:.1f}s')
save_results('p8')
