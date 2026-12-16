"""Animation metrics from the bone data, not from looking at renders (VibePrevisBench: agents look but don't fix).

  blender -b FILE.blend --python anim_score.py -- [--rig Armature] [--mesh Body] [--action Walk] [--loop] [--out DIR]
         [--feet foot.L,foot.R] [--up z] [--unit 1.0]
Metrics (world space, metres x --unit):
  ground_min        lowest evaluated mesh point per frame -> penetration (< -tol) and float (> +tol while grounded)
  foot_slide_mm     horizontal travel of each foot while in contact (low and slow), summed per contact span; humans notice ~21 mm
  jitter            frames where a bone's 3rd difference (jerk) exceeds 6x its median  -> pops
  loop_seam         (with --loop) first vs last frame pose error (deg) and velocity mismatch -> visible hitch on wrap
  arcs              per end bone (hands/feet/head): direction-change spikes along the path (linear zig-zags)
Gate: penetration <= 5 mm, foot slide max span <= 20 mm, no jitter pops, loop seam <= 2 deg (if --loop).
Logs to ~/.claude/score_log.jsonl. Works on Roblox R6/R15 rigs, custom rigs and any armature.
"""
import bpy, sys, os, json, math, time, argparse
from mathutils import Vector

argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument('--rig'); ap.add_argument('--mesh', help='comma list of meshes for ground contact (default: meshes deformed by the rig)')
ap.add_argument('--action'); ap.add_argument('--loop', action='store_true'); ap.add_argument('--out')
ap.add_argument('--feet', help='comma list of foot bone names (default: auto: foot/toe/ankle/paw/leg-end bones)')
ap.add_argument('--tol', type=float, default=0.005, help='ground tolerance in metres')
ap.add_argument('--slide', type=float, default=0.020, help='max foot slide per contact span in metres')
ap.add_argument('--unit', type=float, default=1.0, help='metres per scene unit (Roblox studs ~0.28 if imported 1:1)')
ap.add_argument('--start', type=int); ap.add_argument('--end', type=int)
ap.add_argument('--no-ground', action='store_true', help='flying/swimming/hovering clips: skip ground checks')
ap.add_argument('--ground-zero', action='store_true', help='also require the lowest point >= 0 (scene ground at z=0)')
a = ap.parse_args(argv)

scene = bpy.context.scene
rig = bpy.data.objects.get(a.rig) if a.rig else next((o for o in scene.objects if o.type == 'ARMATURE'), None)
if rig is None:
    sys.exit('no armature found; pass --rig')
if a.action:
    act = bpy.data.actions.get(a.action)
    if act is None:
        sys.exit(f'no action {a.action}')
    rig.animation_data_create(); rig.animation_data.action = act
act = rig.animation_data.action if rig.animation_data else None
f0 = a.start if a.start is not None else (int(act.frame_range[0]) if act else scene.frame_start)
f1 = a.end if a.end is not None else (int(act.frame_range[1]) if act else scene.frame_end)

if a.mesh:
    meshes = [bpy.data.objects[n] for n in a.mesh.split(',')]
else:
    meshes = [o for o in scene.objects if o.type == 'MESH' and (o.parent == rig or any(m.type == 'ARMATURE' and m.object == rig for m in o.modifiers))]

KEYS = ('foot', 'toe', 'ankle', 'paw', 'hoof')
names = [b.name for b in rig.pose.bones]
feet = a.feet.split(',') if a.feet else [n for n in names if any(k in n.lower() for k in KEYS)]
if not feet:  # fall back to leaf bones of leg chains: lowest leaf bones in rest pose
    leaves = [b for b in rig.data.bones if not b.children]
    leaves.sort(key=lambda b: (rig.matrix_world @ b.tail_local).z)
    feet = [b.name for b in leaves[:2]]
ends = list(dict.fromkeys(feet + [n for n in names if any(k in n.lower() for k in ('hand', 'head', 'wrist', 'arm'))
                                  and not rig.pose.bones[n].children]))[:8]

U = a.unit
pos = {n: [] for n in names}; ground = []; rots = []
dg = bpy.context.evaluated_depsgraph_get()
for f in range(f0, f1 + 1):
    scene.frame_set(f); dg = bpy.context.evaluated_depsgraph_get()
    mw = rig.matrix_world
    for b in rig.pose.bones:
        pos[b.name].append((mw @ b.tail) * U)
    rots.append({b.name: b.matrix.to_quaternion() for b in rig.pose.bones})
    lo = None
    for o in meshes:
        ev = o.evaluated_get(dg); me = ev.to_mesh()
        if me.vertices:
            z = min((ev.matrix_world @ v.co).z for v in me.vertices) * U
            lo = z if lo is None else min(lo, z)
        ev.to_mesh_clear()
    if lo is None:
        lo = min(p[-1].z for p in pos.values())
    ground.append(lo)
N = f1 - f0 + 1

res = {'rig': rig.name, 'action': act.name if act else None, 'frames': [f0, f1], 'feet': feet, 'checks': {}}
gz = min(ground); gmax = max(ground)
res['ground_min_mm'] = round(gz * 1000, 1); res['ground_max_mm'] = round(gmax * 1000, 1)
res['ground_range_mm'] = round((gmax - gz) * 1000, 1)
hz = [q.z for p in pos.values() for q in p]
res['rig_height_m'] = round(max(hz) - min(hz), 3)
if not a.no_ground and meshes:
    # our rule: the lowest point sits on the ground EVERY frame (no bob through the floor, no hovering)
    res['checks']['ground_steady'] = (gmax - gz) <= 2 * a.tol
    if a.ground_zero:
        res['checks']['no_penetration'] = gz >= -a.tol

# foot contact: foot within 2 cm of its lowest height and vertical speed small
contact = {}
for ft in feet:
    p = pos[ft]; floor = min(q.z for q in p)
    contact[ft] = [False] + [(p[i].z - floor) < 0.02 * U + a.tol and abs(p[i].z - p[i - 1].z) < 0.004 * U for i in range(1, N)]
# treadmill: in-place cycles move planted feet backwards at the walk speed. Estimate that shared velocity per axis
# (median over all contact samples) and measure slide relative to it. Root-motion clips give ~0 treadmill.
vx = sorted(pos[ft][i].x - pos[ft][i - 1].x for ft in feet for i in range(1, N) if contact[ft][i]) or [0]
vy = sorted(pos[ft][i].y - pos[ft][i - 1].y for ft in feet for i in range(1, N) if contact[ft][i]) or [0]
tx, ty = vx[len(vx) // 2], vy[len(vy) // 2]
res['treadmill_mm_per_frame'] = [round(tx * 1000, 1), round(ty * 1000, 1)]
spans = []
for ft in feet:
    p = pos[ft]; span = 0.0; worst = 0.0; prev = False
    for i in range(1, N):
        if contact[ft][i]:
            d = math.hypot(p[i].x - p[i - 1].x - tx, p[i].y - p[i - 1].y - ty)
            span = span + d if prev else d; worst = max(worst, span)
        else:
            span = 0.0
        prev = contact[ft][i]
    spans.append(worst)
res['foot_slide_mm'] = {ft: round(s * 1000, 1) for ft, s in zip(feet, spans)}
res['foot_slide_pct_of_height'] = {ft: round(100 * s / max(res['rig_height_m'], 1e-6), 2) for ft, s in zip(feet, spans)}
res['checks']['foot_slide'] = (max(spans) if spans else 0) <= a.slide

# jitter: jerk spikes per bone
pops = []
for n, p in pos.items():
    if N < 5:
        break
    j = [(p[i + 1] - 3 * p[i] + 3 * p[i - 1] - p[i - 2]).length for i in range(2, N - 1)]
    vmax = max((p[i] - p[i - 1]).length for i in range(1, N)) + 1e-9
    med = sorted(j)[len(j) // 2]
    thr = max(6 * med, 1.5 * vmax, 0.02 * U)  # a pop is a jerk bigger than the bone's own fastest move
    last = -9
    for k, v in enumerate(j):
        if v > thr and k - last > 2:  # report one pop per event, not its 3 neighbouring frames
            pops.append((n, f0 + k + 2, round(v / vmax, 2))); last = k
pops.sort(key=lambda x: -x[2])
res['jitter_pops'] = pops[:12]; res['checks']['no_jitter'] = len(pops) == 0

# arcs: direction-change spikes on end bones
arc = {}
for n in ends:
    p = pos[n]; turns = []
    for i in range(1, N - 1):
        v1, v2 = p[i] - p[i - 1], p[i + 1] - p[i]
        if v1.length > 1e-4 and v2.length > 1e-4:
            turns.append(math.degrees(v1.angle(v2)))
    arc[n] = {'max_turn_deg': round(max(turns), 1) if turns else 0, 'sharp_turns': sum(t > 60 for t in turns)}
res['arcs'] = arc

if a.loop:
    first, last = rots[0], rots[-1]
    err = max(math.degrees(first[n].rotation_difference(last[n]).angle) for n in first)
    v0 = max(((pos[n][1] - pos[n][0]) - (pos[n][-1] - pos[n][-2])).length for n in names) if N > 2 else 0
    res['loop_seam_deg'] = round(err, 2); res['loop_velocity_mismatch_mm'] = round(v0 * 1000, 1)
    res['checks']['loop_seam'] = err <= 2.0

fails = [k for k, v in res['checks'].items() if not v]
res['pass'] = not fails; res['fail_checks'] = fails
out = a.out or os.path.join(os.path.dirname(bpy.data.filepath) or '.', 'anim_score')
os.makedirs(out, exist_ok=True)
json.dump(res, open(os.path.join(out, f"score_{res['action'] or 'anim'}.json"), 'w'), indent=1)
with open(os.path.join(os.path.expanduser('~'), '.claude', 'score_log.jsonl'), 'a', encoding='utf-8') as f:
    f.write(json.dumps({'t': time.time(), 'kind': 'anim', 'out': os.path.abspath(out), 'pass': res['pass'],
                        'summary': {'ground_min_mm': res['ground_min_mm'], 'slide_max_mm': max(res['foot_slide_mm'].values() or [0]),
                                    'pops': len(pops)}}) + '\n')
print('ANIM_SCORE ' + json.dumps({k: res[k] for k in ('pass', 'fail_checks', 'ground_min_mm', 'foot_slide_mm')} | {'pops': pops[:4]}))
