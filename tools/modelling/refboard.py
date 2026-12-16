"""Model from photos when there is no tutorial: set up scaled reference planes, then score the model against every view.

Prep each photo first (cut out + tight crop):  kit.py refprep side.jpg --out refs/side   (likewise front, top, back)
Convention: length along X (front of the object at -X), width along Y, height along Z, ground at z=0.
  side  photo: object facing LEFT   (camera at -Y looking +Y; image right = +X)
  front photo: looking at its front (camera at -X looking +X; image right = -Y)
  back  photo: looking at its back  (camera at +X looking -X; image right = +Y)
  top   photo: front pointing LEFT  (camera above; image right = +X, image up = +Y)

SETUP (one real measurement fixes the scale; the other views are scaled to agree with it):
  blender -b scene.blend --python refboard.py -- setup --side refs/side/crop.png --front refs/front/crop.png
          [--top refs/top/crop.png] [--back refs/back/crop.png] --length 4.6 [--save]
  -> collection REF with image planes placed just outside the object's box, refboard.json with the dims each view implies
     and how much the views disagree (photo lens distortion / bad crop). Over 5% disagreement: re-crop or find a truer view.
CHECK (silhouette of a collection vs each reference mask, same framing as the reference):
  blender -b scene.blend --python refboard.py -- check --coll CAR --board refboard.json --out DIR
  -> per view IoU + an XOR sheet (red = photo has it, model doesn't; blue = model has extra). Logs to score_log.jsonl.
  Gate: every view IoU >= 0.92 for a 'from photos' claim (photos are perspective, so ~0.95 is near the ceiling).
"""
import bpy, bmesh, sys, os, json, math, time, argparse
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser(); sp = ap.add_subparsers(dest='cmd', required=True)
s = sp.add_parser('setup')
for v in ('side', 'front', 'top', 'back'):
    s.add_argument('--' + v)
s.add_argument('--length', type=float, help='real length (X) in metres; or give --height'); s.add_argument('--height', type=float)
s.add_argument('--out', default='refboard.json'); s.add_argument('--save', action='store_true'); s.add_argument('--opacity', type=float, default=0.6)
c = sp.add_parser('check'); c.add_argument('--coll', required=True); c.add_argument('--board', required=True); c.add_argument('--out', required=True)
c.add_argument('--res', type=int, default=512)
a = ap.parse_args(argv)


def img_size(p):
    im = bpy.data.images.load(os.path.abspath(p), check_existing=True); return im, im.size[0], im.size[1]


def plane(name, img, w, h, loc, rot, opacity):
    me = bpy.data.meshes.new(name); bm = bmesh.new()
    vs = [bm.verts.new(Vector((x * w / 2, y * h / 2, 0))) for x, y in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
    f = bm.faces.new(vs); uv = bm.loops.layers.uv.new()
    for lp, (u, v) in zip(f.loops, ((0, 0), (1, 0), (1, 1), (0, 1))):
        lp[uv].uv = (u, v)
    bm.to_mesh(me); bm.free()
    ob = bpy.data.objects.new(name, me); ob.location = loc; ob.rotation_euler = rot
    mat = bpy.data.materials.new(name + '_M'); mat.use_nodes = True; nt = mat.node_tree
    bsdf = nt.nodes.get('Principled BSDF'); tex = nt.nodes.new('ShaderNodeTexImage'); tex.image = img
    nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])
    mul = nt.nodes.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.inputs[1].default_value = opacity
    nt.links.new(tex.outputs['Alpha'], mul.inputs[0]); nt.links.new(mul.outputs[0], bsdf.inputs['Alpha'])
    try:
        mat.surface_render_method = 'BLENDED'
    except Exception:
        pass
    mat.diffuse_color = (1, 1, 1, opacity); me.materials.append(mat)
    ob.hide_select = True; ob.display_type = 'TEXTURED'
    return ob


def setup():
    col = bpy.data.collections.get('REF') or bpy.data.collections.new('REF')
    if col.name not in bpy.context.scene.collection.children:
        bpy.context.scene.collection.children.link(col)
    for o in list(col.objects):
        bpy.data.objects.remove(o)
    views = {v: getattr(a, v) for v in ('side', 'front', 'top', 'back') if getattr(a, v)}
    if 'side' not in views:
        sys.exit('side view is required (it fixes length and height)')
    im, sw, sh = img_size(views['side'])
    if a.length:
        L = a.length; H = L * sh / sw
    elif a.height:
        H = a.height; L = H * sw / sh
    else:
        sys.exit('give --length or --height (one real measurement)')
    dims = {'L': L, 'H': H}; implied = {}; W = None
    if 'front' in views:
        _, fw, fh = img_size(views['front']); W = H * fw / fh; implied['front_W'] = W
    if 'back' in views:
        _, bw, bh = img_size(views['back']); implied['back_W'] = H * bw / bh; W = W or implied['back_W']
    if 'top' in views:
        _, tw, th = img_size(views['top']); implied['top_W'] = L * th / tw; W = W or implied['top_W']
    W = W or L * 0.4
    dims['W'] = W
    ws = [v for k, v in implied.items()]
    disagree = (max(ws) - min(ws)) / (sum(ws) / len(ws)) if len(ws) > 1 else 0.0
    pad = 0.05 * max(L, W, H)
    board = {'dims_m': {k: round(v, 4) for k, v in dims.items()}, 'implied_width_m': {k: round(v, 4) for k, v in implied.items()},
             'width_disagreement': round(disagree, 4), 'views': {}}
    for v, p in views.items():
        img, iw, ih = img_size(p)
        if v == 'side':
            w, h, loc, rot = L, H, (0, W / 2 + pad, H / 2), (math.radians(90), 0, 0)
        elif v == 'front':
            w, h, loc, rot = W, H, (L / 2 + pad, 0, H / 2), (math.radians(90), 0, math.radians(-90))
        elif v == 'back':
            w, h, loc, rot = W, H, (-L / 2 - pad, 0, H / 2), (math.radians(90), 0, math.radians(90))
        else:
            w, h, loc, rot = L, L * ih / iw, (0, 0, -pad), (0, 0, 0)
        ob = plane(f'REF_{v}', img, w, h, loc, rot, a.opacity); col.objects.link(ob)
        board['views'][v] = {'image': os.path.abspath(p), 'w_m': round(w, 4), 'h_m': round(h, 4)}
    json.dump(board, open(a.out, 'w'), indent=1)
    if a.save and bpy.data.filepath:
        bpy.ops.wm.save_mainfile()
    print('REFBOARD ' + json.dumps(board))
    if disagree > 0.05:
        print(f'WARNING views disagree on width by {disagree:.1%}: re-crop, or the photos have strong perspective')


def check():
    import numpy as np
    board = json.load(open(a.board)); d = board['dims_m']; L, W, H = d['L'], d['W'], d['H']
    os.makedirs(a.out, exist_ok=True)
    sc = bpy.context.scene; coll = bpy.data.collections[a.coll]
    keep = {o.name for o in coll.all_objects}
    for o in sc.objects:
        o.hide_render = o.name not in keep
    sc.render.engine = 'BLENDER_WORKBENCH'; sc.render.film_transparent = True; sc.display.shading.light = 'FLAT'
    cam_d = bpy.data.cameras.new('RB_cam'); cam_d.type = 'ORTHO'; cam = bpy.data.objects.new('RB_cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
    far = 10 * max(L, W, H); res = {}; rows = []
    spec = {'side': ((0, -far, H / 2), (math.radians(90), 0, 0), L, H),
            'front': ((-far, 0, H / 2), (math.radians(90), 0, math.radians(-90)), W, H),
            'back': ((far, 0, H / 2), (math.radians(90), 0, math.radians(90)), W, H),
            'top': ((0, 0, far), (0, 0, 0), L, None)}
    cam_d.clip_end = far * 3
    for v, info in board['views'].items():
        loc, rot, w, h = spec[v]; h = h or info['h_m']
        cam.location = loc; cam.rotation_euler = rot; cam_d.ortho_scale = max(w, h)
        rw = a.res if w >= h else int(a.res * w / h); rh = int(rw * h / w)
        sc.render.resolution_x, sc.render.resolution_y = rw, rh; sc.render.resolution_percentage = 100
        p = os.path.join(a.out, f'{v}_model.png'); sc.render.filepath = p; bpy.ops.render.render(write_still=True)
        mi = bpy.data.images.load(p); m = np.array(mi.pixels[:]).reshape(rh, rw, 4)[::-1, :, 3] > 0.5; bpy.data.images.remove(mi)
        ri = bpy.data.images.load(info['image']); ri.scale(rw, rh); r = np.array(ri.pixels[:]).reshape(rh, rw, 4)[::-1, :, 3] > 0.5
        if v == 'front':  # the front plane is seen from -X, so the photo maps mirrored vs the side-on convention
            pass
        inter = (m & r).sum(); uni = (m | r).sum(); iou = float(inter / max(uni, 1))
        res[v] = {'iou': round(iou, 4), 'missing_px': int((r & ~m).sum()), 'extra_px': int((m & ~r).sum())}
        sheet = np.zeros((rh, rw * 3, 3)); sheet[:, :rw] = r[..., None]; sheet[:, rw:2 * rw] = m[..., None]
        x = sheet[:, 2 * rw:]; x[r & m] = 0.5; x[r & ~m] = (1, 0, 0); x[m & ~r] = (0, 0.4, 1)
        rows.append(sheet)
    Wmax = max(s.shape[1] for s in rows); full = np.concatenate([np.pad(s, ((0, 0), (0, Wmax - s.shape[1]), (0, 0))) for s in rows])
    out = bpy.data.images.new('RB_sheet', full.shape[1], full.shape[0]); px = np.concatenate([full[::-1], np.ones(full.shape[:2] + (1,))], -1)
    out.pixels = px.ravel().tolist(); out.filepath_raw = os.path.join(a.out, 'check_sheet.png'); out.file_format = 'PNG'; out.save()
    ok = all(r['iou'] >= 0.92 for r in res.values())
    summary = {'pass': ok, 'mean_iou': round(sum(r['iou'] for r in res.values()) / len(res), 4), 'worst': min(res, key=lambda k: res[k]['iou']), 'views': res}
    json.dump(summary, open(os.path.join(a.out, 'score.json'), 'w'), indent=1)
    with open(os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl'), 'a', encoding='utf-8') as f:
        f.write(json.dumps({'t': time.time(), 'kind': 'photo3d', 'out': os.path.abspath(a.out), 'pass': ok,
                            'summary': {'mean_iou': summary['mean_iou'], **{k + '_iou': v['iou'] for k, v in res.items()}}}) + '\n')
    print('REFCHECK ' + json.dumps(summary))


{'setup': setup, 'check': check}[a.cmd]()
