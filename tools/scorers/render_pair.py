"""Render a reference model and a candidate model from the SAME fixed cameras, for render_score.py.

blender -b --factory-startup --python render_pair.py -- --ref REF --cand CAND --out DIR [options]

REF / CAND: a .glb/.gltf/.fbx/.obj/.stl file, or a .blend. Pick part of a .blend with ::Name, which is either
a collection name or a comma list of object names, e.g.  car.blend::Reference  or  car.blend::Body,Wheels.
Writes DIR/{ref,cand}/v{i}_{shaded,normal}.png (RGBA: alpha = silhouette) and DIR/views.json.
Both models share one framing (the union bounding box), so the pixels compare directly.
"""
import bpy, sys, os, math, json, argparse
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument('--ref', required=True); ap.add_argument('--cand', required=True); ap.add_argument('--out', required=True)
ap.add_argument('--res', type=int, default=512)
ap.add_argument('--views', type=int, default=8, help='azimuth views around the model')
ap.add_argument('--elev', type=float, default=12.0, help='camera elevation in degrees')
ap.add_argument('--top', action='store_true', help='add a top view')
ap.add_argument('--align', choices=['none', 'ground', 'center'], default='ground',
                help='ground: centre each model in x/y and put its lowest point at z=0 (default); center: bbox centre to origin; none: keep positions')
ap.add_argument('--fit-scale', action='store_true', help='scale the candidate so its largest dimension matches the reference')
ap.add_argument('--persp', type=float, default=0.0, help='perspective lens in mm instead of orthographic (0 = ortho)')
a = ap.parse_args(argv)

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene


def load(spec, tag):
    path, _, pick = spec.partition('::')
    path = os.path.abspath(path)
    col = bpy.data.collections.new(tag); scene.collection.children.link(col)
    before = set(bpy.data.objects)
    ext = os.path.splitext(path)[1].lower()
    if ext == '.blend':
        with bpy.data.libraries.load(path, link=False) as (src, dst):
            names = list(src.objects)
            if pick and pick in src.collections:
                dst.collections = [pick]
            else:
                want = set(pick.split(',')) if pick else None
                dst.objects = [n for n in names if want is None or n in want]
        for c in getattr(dst, 'collections', []) or []:
            if c:
                for o in c.all_objects:
                    if o.name not in col.objects:
                        col.objects.link(o)
        for o in getattr(dst, 'objects', []) or []:
            if o and o.name not in col.objects:
                col.objects.link(o)
    else:
        if ext in ('.glb', '.gltf'):
            bpy.ops.import_scene.gltf(filepath=path)
        elif ext == '.fbx':
            bpy.ops.import_scene.fbx(filepath=path)
        elif ext == '.obj':
            bpy.ops.wm.obj_import(filepath=path)
        elif ext == '.stl':
            bpy.ops.wm.stl_import(filepath=path)
        else:
            sys.exit(f'unsupported file: {path}')
        for o in set(bpy.data.objects) - before:
            for c in list(o.users_collection):
                c.objects.unlink(o)
            col.objects.link(o)
    meshes = [o for o in col.all_objects if o.type == 'MESH']
    for o in list(col.all_objects):
        if o.type not in ('MESH', 'EMPTY', 'ARMATURE'):
            col.objects.unlink(o)
    if not meshes:
        sys.exit(f'no meshes loaded from {spec}')
    return col, meshes


def bbox(meshes):
    dg = bpy.context.evaluated_depsgraph_get()
    lo = Vector((1e9, 1e9, 1e9)); hi = Vector((-1e9, -1e9, -1e9))
    for o in meshes:
        ev = o.evaluated_get(dg)
        for c in ev.bound_box:
            w = ev.matrix_world @ Vector(c)
            lo = Vector(map(min, lo, w)); hi = Vector(map(max, hi, w))
    return lo, hi


def roots(col):
    return [o for o in col.all_objects if o.parent is None or o.parent.name not in col.all_objects]


def move(col, meshes, mode):
    if mode == 'none':
        return
    lo, hi = bbox(meshes)
    c = (lo + hi) / 2
    off = Vector((-c.x, -c.y, -lo.z if mode == 'ground' else -c.z))
    for o in roots(col):
        o.location += off
    bpy.context.view_layer.update()


rcol, rmesh = load(a.ref, 'REF')
ccol, cmesh = load(a.cand, 'CAND')
bpy.context.view_layer.update()
move(rcol, rmesh, a.align); move(ccol, cmesh, a.align)
if a.fit_scale:
    rl, rh = bbox(rmesh); cl, ch = bbox(cmesh)
    s = max(rh - rl) / max(max(ch - cl), 1e-9)
    for o in roots(ccol):
        o.scale *= s; o.location *= s
    bpy.context.view_layer.update(); move(ccol, cmesh, a.align)

rl, rh = bbox(rmesh); cl, ch = bbox(cmesh)
lo = Vector(map(min, rl, cl)); hi = Vector(map(max, rh, ch))
center = (lo + hi) / 2; size = max(hi - lo); radius = (hi - lo).length / 2

scene.render.engine = 'BLENDER_WORKBENCH'
scene.render.resolution_x = scene.render.resolution_y = a.res
scene.render.resolution_percentage = 100
scene.render.film_transparent = True
scene.render.image_settings.file_format = 'PNG'; scene.render.image_settings.color_mode = 'RGBA'
scene.view_settings.view_transform = 'Standard'
sh = scene.display.shading
sh.show_cavity = False; sh.show_object_outline = False; sh.show_shadows = False; sh.show_specular_highlight = False

cam_data = bpy.data.cameras.new('ScoreCam')
if a.persp > 0:
    cam_data.type = 'PERSP'; cam_data.lens = a.persp
else:
    cam_data.type = 'ORTHO'; cam_data.ortho_scale = size * 1.15
cam = bpy.data.objects.new('ScoreCam', cam_data); scene.collection.objects.link(cam); scene.camera = cam
cam_data.clip_end = radius * 50 + 100

views = []
el = math.radians(a.elev)
for i in range(a.views):
    az = 2 * math.pi * i / a.views
    views.append((math.degrees(az), a.elev, Vector((math.sin(az) * math.cos(el), -math.cos(az) * math.cos(el), math.sin(el)))))
if a.top:
    views.append((0.0, 89.9, Vector((0, -0.0017, 1))))

dist = radius * 4 + 1 if a.persp <= 0 else radius / math.tan(math.atan(18 / a.persp)) * 1.15
os.makedirs(a.out, exist_ok=True)
meta = {'ref': a.ref, 'cand': a.cand, 'res': a.res, 'align': a.align, 'fit_scale': a.fit_scale,
        'ref_dims': list(rh - rl), 'cand_dims': list(ch - cl), 'views': []}
for i, (az, elv, d) in enumerate(views):
    cam.location = center + d * dist
    cam.rotation_euler = (center - cam.location).to_track_quat('-Z', 'Y').to_euler()
    meta['views'].append({'i': i, 'azimuth': az, 'elevation': elv})
    for tag, col, other in (('ref', rcol, ccol), ('cand', ccol, rcol)):
        col.hide_render = False; other.hide_render = True
        d_out = os.path.join(a.out, tag); os.makedirs(d_out, exist_ok=True)
        # shaded: studio light with material colours
        sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'
        scene.render.filepath = os.path.join(d_out, f'v{i}_shaded.png'); bpy.ops.render.render(write_still=True)
        # normal: view-space normal matcap (decoded in render_score.py)
        sh.light = 'MATCAP'; sh.studio_light = 'check_normal+y.exr'; sh.color_type = 'SINGLE'; sh.single_color = (1, 1, 1)
        scene.render.filepath = os.path.join(d_out, f'v{i}_normal.png'); bpy.ops.render.render(write_still=True)
rcol.hide_render = ccol.hide_render = False
json.dump(meta, open(os.path.join(a.out, 'views.json'), 'w'), indent=1)
print('RENDER_PAIR_OK', a.out)
