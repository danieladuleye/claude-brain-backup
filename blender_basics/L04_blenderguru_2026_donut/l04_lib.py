"""Shared helpers for L04 (Blender Guru Beginner Tutorial 2026, z-Xl9tGqH14). Each part script imports this.
Run any part:  blender -b --factory-startup --python test_p1_p2.py -- OUTDIR"""
import bpy, bmesh, sys, os, math, json
from mathutils import Vector, Matrix

OUT = sys.argv[sys.argv.index('--') + 1] if '--' in sys.argv else os.path.join(os.path.dirname(__file__), 'out')
os.makedirs(OUT, exist_ok=True)
R = []


def check(name, cond, info=''):
    R.append({'step': name, 'ok': bool(cond), 'info': str(info)})
    print(('PASS ' if cond else 'FAIL ') + name, info)


def save_results(tag):
    p = os.path.join(OUT, f'result_{tag}.json')
    json.dump({'passed': sum(r['ok'] for r in R), 'total': len(R), 'steps': R}, open(p, 'w'), indent=1)
    print(f'== {tag}: {sum(r["ok"] for r in R)}/{len(R)} passed')


def select(o):
    for x in bpy.context.selected_objects:
        x.select_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o


def apply_mod(o, name):
    select(o)
    bpy.ops.object.modifier_apply(modifier=name)


def mesh_health(o):
    """non-manifold edges, wire edges, loose verts, degenerate faces, n-gons (>4) on the evaluated base mesh"""
    bm = bmesh.new(); bm.from_mesh(o.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold and not e.is_boundary)
    bd = sum(1 for e in bm.edges if e.is_boundary)
    wire = sum(1 for e in bm.edges if e.is_wire)
    loose = sum(1 for v in bm.verts if not v.link_edges)
    degen = sum(1 for f in bm.faces if f.calc_area() < 1e-10)
    ngons = sum(1 for f in bm.faces if len(f.verts) > 4)
    # consistent normals: every manifold edge's two faces must traverse it in opposite directions
    flipped = 0
    for e in bm.edges:
        if len(e.link_faces) == 2:
            a, b = e.link_loops
            if a.vert == b.vert:
                flipped += 1
    bm.free()
    return dict(nonmanifold=nm, boundary=bd, wire=wire, loose=loose, degenerate=degen, ngons=ngons, flipped=flipped)


def ring_verts(bm, z, tol=1e-4):
    return [v for v in bm.verts if abs(v.co.z - z) < tol]


def set_ring(verts, r=None, z=None):
    """the tutorial's Alt+click edge loop then S (scale about the loop centre) / G Z: sets the loop's radius and height"""
    c = sum((v.co for v in verts), Vector()) / len(verts)
    for v in verts:
        d = Vector((v.co.x - c.x, v.co.y - c.y, 0))
        if r is not None and d.length > 1e-9:
            d = d.normalized() * r
        v.co.x, v.co.y = c.x + d.x, c.y + d.y
        if z is not None:
            v.co.z = z


def render(path, cam_loc, cam_target, lens=50, ortho=None, res=(960, 720), engine='BLENDER_WORKBENCH', samples=32, keep_cam=False):
    sc = bpy.context.scene
    cam = bpy.data.objects.get('QA_Cam')
    if cam is None:
        cam = bpy.data.objects.new('QA_Cam', bpy.data.cameras.new('QA_Cam'))
        sc.collection.objects.link(cam)
    cam.location = cam_loc
    d = Vector(cam_target) - Vector(cam_loc)
    cam.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
    cam.data.lens = lens
    if ortho:
        cam.data.type = 'ORTHO'; cam.data.ortho_scale = ortho
    else:
        cam.data.type = 'PERSP'
    old = sc.camera
    sc.camera = cam
    sc.render.engine = engine
    if engine == 'BLENDER_WORKBENCH':
        sh = sc.display.shading
        sh.light = 'STUDIO'; sh.color_type = 'MATERIAL'; sh.show_cavity = False
    elif engine == 'CYCLES':
        sc.cycles.samples = samples; sc.cycles.use_denoising = True
        try:
            sc.cycles.device = 'GPU'
        except Exception:
            pass
    sc.render.resolution_x, sc.render.resolution_y = res
    sc.render.resolution_percentage = 100
    sc.render.filepath = path
    bpy.ops.render.render(write_still=True)
    if keep_cam is False and old is not None:
        sc.camera = old
    return path


def render_mask(path, cam_loc, cam_target, ortho, res, hide=()):
    """silhouette from the alpha channel (transparent film), for overlaying on his frames"""
    sc = bpy.context.scene
    for o in hide: o.hide_render = True
    sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'
    render(path, cam_loc, cam_target, ortho=ortho, res=res)
    sc.render.film_transparent = False
    for o in hide: o.hide_render = False
