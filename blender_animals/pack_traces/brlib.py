# brlib.py - hand rigging for brainrot traces, the SAME method as the approved pack pets (camel_rig.py / roblox-pet-modelling):
#   few bones placed by hand at measured joints; every welded island goes WHOLE to one region bone (cosmetic bits ride their part);
#   limbs that bend are split at a narrow ring (knee / elbow, blend band 0.1) exactly like camel legs;
#   motion = hand-designed key poses per character (kp curves), written through gaitlib.Gait (world-axis, LINEAR), ground-locked.
#   Per-character spec lives in brainrots/<Code>.py. Check: seam_report() (max gap opened at any joint over the cycle) + playback strips.
import bpy, math, numpy as np
from mathutils import Vector, kdtree
WF = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix"
exec(open(WF + r"\gaitlib.py").read(), globals())
exec(open(r"C:\Users\Eriol\claude-brain-backup\blender_animals\anim_audit\fixes\islandlib.py").read().split("def scan")[0], globals())
S_ = math.sin; P2 = 2 * math.pi

def wipe(code):
    for n in (code + "_Rig", code + "_Rig_Walk", code + "_Traced_Walk", code + "_Rig_Hop"):
        o = bpy.data.objects.get(n)
        if o: bpy.data.objects.remove(o, do_unlink=True)
    for a in list(bpy.data.actions):
        if a.name in (code + "_Idle", code + "_Walk", code + "_Hop"): bpy.data.actions.remove(a)
    ob = bpy.data.objects.get(code + "_Traced")
    if ob:
        for m in list(ob.modifiers):
            if m.type == "ARMATURE": ob.modifiers.remove(m)
        ob.vertex_groups.clear(); ob.parent = None
        if ob.animation_data: ob.animation_data_clear()

def dump(code):
    """islands of the trace in LOCAL frame (Y up, -Z forward): index, verts, bbox, centre. Use it to place joints."""
    ob = bpy.data.objects[code + "_Traced"]; G, co = islands(ob.data)
    out = []
    for i, g in enumerate(G):
        P = co[g]; out.append(dict(i=i, n=len(g), mn=[round(x, 2) for x in P.min(0)], mx=[round(x, 2) for x in P.max(0)], c=[round(x, 2) for x in P.mean(0)]))
    allp = co; return dict(bbox=[[round(x, 2) for x in allp.min(0)], [round(x, 2) for x in allp.max(0)]], islands=sorted(out, key=lambda d: -d["n"]))

def build_rig(code, bones, assign, rings=(), band=0.1):
    """bones: list of (name, head, tail, parent). assign(i, c, mn, mx) -> bone name for island i (whole island).
    rings: list of (upper, lower, axis, cut, side_test) - verts of islands assigned to `upper` past `cut` along axis ('y' down / 'x' out)
           blend into `lower` over +-band/2 (the camel knee ring)."""
    wipe(code)
    ob = bpy.data.objects[code + "_Traced"]; me = ob.data; G, co = islands(me)
    arm = bpy.data.armatures.new(code + "_Rig"); rig = bpy.data.objects.new(code + "_Rig", arm)
    for c in ob.users_collection: c.objects.link(rig)
    rig.matrix_world = ob.matrix_world.copy(); rig.show_in_front = True
    for o in bpy.context.selected_objects: o.select_set(False)
    bpy.context.view_layer.objects.active = rig; rig.select_set(True); bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones
    for n, h, t, p in bones:
        b = eb.new(n); b.head = h; b.tail = t; b.roll = 0
        if p: b.parent = eb[p]
    bpy.ops.object.mode_set(mode="OBJECT")
    vg = {n: ob.vertex_groups.new(name=n) for n, *_ in bones if n != "root"}
    owner = {}
    for i, g in enumerate(G):
        P = co[g]; b = assign(i, P.mean(0), P.min(0), P.max(0))
        owner[i] = b; vg[b].add([int(v) for v in g], 1.0, "REPLACE")
    for up, lo, ax, cut, test in rings:
        k = {"y": 1, "x": 0, "z": 2}[ax[-1]]; sgn = -1 if ax.startswith("-") else 1
        for i, g in enumerate(G):
            if owner[i] != up: continue
            for v in g:
                p = co[int(v)]
                if test and not test(p): continue
                t = min(1.0, max(0.0, (sgn * (p[k] - cut)) / band + 0.5))     # 0 before the ring .. 1 past it
                if t > 0.001:
                    vg[lo].add([int(v)], t, "REPLACE")
                    if t < 0.999: vg[up].add([int(v)], 1 - t, "REPLACE")
                    else: vg[up].remove([int(v)])
    for m in list(ob.modifiers):
        if m.type == "ARMATURE": ob.modifiers.remove(m)
    ob.modifiers.new("Armature", "ARMATURE").object = rig
    counts = {}
    for b in owner.values(): counts[b] = counts.get(b, 0) + 1
    return ob, rig, counts

def walk_copy(code, dx=4.5):
    ob = bpy.data.objects[code + "_Traced"]; rig = bpy.data.objects[code + "_Rig"]
    rw = rig.copy(); rw.data = rig.data.copy(); rw.name = code + "_Rig_Walk"
    for c in rig.users_collection: c.objects.link(rw)
    mw = ob.copy(); mw.data = ob.data.copy(); mw.name = code + "_Traced_Walk"
    for c in ob.users_collection: c.objects.link(mw)
    mw.modifiers["Armature"].object = rw
    M = rw.matrix_world.copy(); M.translation.x += dx; rw.matrix_world = M; mw.matrix_world = M.copy()
    rw.animation_data_clear(); return mw, rw

def kp(t, keys, ease=True):
    """cyclic key-pose curve: keys = [(t0, v0), (t1, v1), ...] with t in [0,1); smoothstep between keys (ease) or linear."""
    ks = sorted(keys); n = len(ks)
    for j in range(n):
        t0, v0 = ks[j]; t1, v1 = ks[(j + 1) % n]
        if j == n - 1: t1 += 1.0
        tt = t if t >= t0 else t + 1.0
        if t0 <= tt <= t1:
            u = (tt - t0) / max(t1 - t0, 1e-6)
            if ease: u = u * u * (3 - 2 * u)
            return v0 + (v1 - v0) * u
    return ks[0][1]

def write(rig, name, N, fn, reps, lock=False):
    """fn(g, f, t) keys one frame through Gait (rotate(bone,f,deg,'pitch'|'roll'|'yaw'), move(bone,f,(x,y,z)) in WORLD units)."""
    g = Gait(rig, N)
    for f in range(N + 1): fn(g, f, f / N)
    a = g.write(name); err = None
    if lock: err = ground_lock(rig, a, N)
    install(rig, a, N * reps)
    return a, err

def seam_report(code, which="both", frames=None):
    """max opening (vs rest) of the closest contact between touching islands of DIFFERENT bones (a 'flying part' detector). rest contacts < 0.05."""
    out = {}
    for suffix, rname in (("_Traced", "_Rig"), ("_Traced_Walk", "_Rig_Walk")):
        if which == "idle" and suffix != "_Traced": continue
        if which == "walk" and suffix != "_Traced_Walk": continue
        ob = bpy.data.objects.get(code + suffix)
        if not ob: continue
        G, co = islands(ob.data); lab = np.zeros(len(co), int)
        for i, g in enumerate(G): lab[g] = i
        kd = kdtree.KDTree(len(co))
        for i, p in enumerate(co): kd.insert(p, i)
        kd.balance()
        pairs = []
        for i, p in enumerate(co[::3]):
            ii = i * 3
            for _, j, d in kd.find_range(co[ii], 0.3):     # blocks touch face-to-face: their vertices can be up to ~0.3 apart
                if lab[j] != lab[ii]: pairs.append((ii, j))
        if not pairs: continue
        pairs = pairs[::max(1, len(pairs) // 3000)]
        sc = bpy.context.scene; act = None
        N = 96
        if ob.animation_data is None:
            rig = bpy.data.objects[code + rname]
            ad = rig.animation_data
            if ad and ad.nla_tracks:
                for tr in ad.nla_tracks:
                    for st in tr.strips: N = int(st.action.frame_range[1])
        fr = frames or list(range(1, N + 1, max(1, N // 12)))
        # keep only ATTACHMENT contacts: islands on a parent + child bone whose rest contact sits at the child's pivot
        # (an arm hanging beside the torso may legitimately swing away; the shoulder must not open)
        rig_ = bpy.data.objects.get(code + rname); BB = rig_.data.bones if rig_ else {}
        gname = {g.index: g.name for g in ob.vertex_groups}
        def bone_of(vi):
            gs = [(x.weight, gname.get(x.group)) for x in ob.data.vertices[int(vi)].groups if gname.get(x.group) in BB]
            return max(gs)[1] if gs else None
        ib = {i: bone_of(g[0]) for i, g in enumerate(G)}
        def anc(b):
            out_ = set(); pb_ = BB[b].parent if b in BB else None
            while pb_: out_.add(pb_.name); pb_ = pb_.parent
            return out_
        rest = {}; keep = {}
        for a_, b_ in pairs:
            k_ = (lab[a_], lab[b_]); dd = float(np.linalg.norm(co[a_] - co[b_]))
            if dd < rest.get(k_, 1e9): rest[k_] = dd; keep[k_] = (a_, b_)
        good = set()
        for k_, (a_, b_) in keep.items():
            ba, bb = ib[k_[0]], ib[k_[1]]
            if not ba or not bb or ba == bb: continue
            child = ba if bb in anc(ba) else (bb if ba in anc(bb) else None)
            if not child: continue
            mid = (co[a_] + co[b_]) / 2
            if np.linalg.norm(mid - np.array(BB[child].head_local[:])) < 0.8: good.add(k_)
        pairs = [pq for pq in pairs if (lab[pq[0]], lab[pq[1]]) in good]
        if not pairs: out[suffix] = dict(max_gap=0.0, frame=None, pairs=0); continue
        worst = 0.0; wf = None
        for f in fr:
            sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg); m = ev.to_mesh()
            V = np.array([v.co[:] for v in m.vertices]); ev.to_mesh_clear()
            if len(V) != len(co): continue
            byp = {}
            for a_, b_ in pairs:                      # per touching island pair: the CLOSEST contact (still attached anywhere?)
                k_ = (lab[a_], lab[b_]); dd = float(np.linalg.norm(V[a_] - V[b_]))
                if dd < byp.get(k_, 1e9): byp[k_] = dd
            d = max(v_ - rest[k_] for k_, v_ in byp.items())   # how much each contact OPENED vs rest
            if d > worst: worst, wf = d, f
        out[suffix] = dict(max_gap=round(worst, 3), frame=wf, pairs=len(good))
    return out

def lift_legs(g, f, t, phases, stance, lift, tuck=0.0):
    """short legs: raise each leg during its swing (fk_walk 'lift'), optionally tuck the foot (pitch) - no ice skating."""
    for up, ph in phases.items():
        u = (t - ph) % 1
        if u >= stance:
            fo = math.sin(math.pi * (u - stance) / (1 - stance))
            g.move(up, f, (0, 0, lift * fo))
            if tuck: g.rotate(up, f, tuck * fo, "pitch")

def fix_paws(ob, legs, h=0.25):
    """the whole foot rides the level paw: any island left on a shin whose top is within h of the paw's top joins the paw
    (shoe + sole, foot + toes). Without it the shoe folds with the shin and splits from its sole (ballerina, 2026-12-17)."""
    G, co = islands(ob.data); moved = 0
    for up, (sh, kind) in legs.items():
        gs = ob.vertex_groups.get(sh); gp = ob.vertex_groups.get("paw_" + up)
        if not gs or not gp: continue
        def w(v, g):
            for x in ob.data.vertices[v].groups:
                if x.group == g.index: return x.weight
            return 0.0
        paw_top = max((co[int(v)][1] for g in G for v in g if w(int(v), gp) > 0.99), default=None)
        if paw_top is None: continue
        for g in G:
            if all(w(int(v), gs) > 0.99 for v in g[:: max(1, len(g) // 8)]) and co[g][:, 1].max() <= paw_top + h:
                idx = [int(v) for v in g]; gs.remove(idx); gp.add(idx, 1.0, "REPLACE"); moved += 1
    return moved

def split_up(ob, parent, child, cut_y, zone=0.07, xr=None):
    """fused head/torso: verts of `parent` ABOVE cut_y go to `child` (narrow 2*zone blend band, like add_joint but upward).
    xr=(xmin,xmax) limits the split to that x range. Run in POST_RIG (before walk_copy) so both meshes get it."""
    import bmesh
    gp = ob.vertex_groups[parent]; gc = ob.vertex_groups.get(child) or ob.vertex_groups.new(name=child)
    bm = bmesh.new(); bm.from_mesh(ob.data); dl = bm.verts.layers.deform.verify()
    sel = lambda: [v for v in bm.verts if gp.index in v[dl] and v[dl][gp.index] > 0.4 and (xr is None or xr[0] <= v.co.x <= xr[1])]
    for py in (cut_y, cut_y + zone, cut_y - zone):
        lv = sel(); faces = list({f for v in lv for f in v.link_faces}); edges = list({e for f in faces for e in f.edges})
        bmesh.ops.bisect_plane(bm, geom=faces + edges + lv, plane_co=(0, py, 0), plane_no=(0, 1, 0))
    for v in sel():
        y = v.co.y; a = 1.0 if y >= cut_y + zone - 1e-4 else (0.0 if y <= cut_y - zone + 1e-4 else 0.5 + 0.5 * (y - cut_y) / zone)
        del v[dl][gp.index]
        if gc.index in v[dl]: del v[dl][gc.index]
        if a < 1: v[dl][gp.index] = 1 - a
        if a > 0: v[dl][gc.index] = a
    bm.to_mesh(ob.data); bm.free(); ob.data.update()

def hover_root(rig, action, N, fn, fcurves_of):
    """FLIERS: throw away the ground-lock and key the root at a true hover height fn(t) (world studs above rest).
    Ground-lock on a flier makes every bank/roll bob the whole body up (lowest wingtip pinned to the floor)."""
    from mathutils import Vector
    pb = rig.pose.bones["root"]; Mi = (rig.matrix_world.to_3x3() @ pb.bone.matrix_local.to_3x3()).inverted()
    for fc in fcurves_of(action):
        if fc.data_path == 'pose.bones["root"].location':
            fc.keyframe_points.clear()
            for f in range(N + 1):
                v = Mi @ Vector((0, 0, fn(f / N)))
                fc.keyframe_points.insert(f, v[fc.array_index]).interpolation = "LINEAR"
            fc.update()

def pedal_legs(g, f, crank_deg, C, r, hips, Lt, Ls, foot_up=0.1, foot_dz=0.0, legs=("R", "L")):
    """CYCLISTS: 2-bone IK so each sole sits on its pedal while the crank turns. Works in the rig's Y-up/Z-back frame.
    crank_deg = crank rotation applied with g.rotate('crank', ..., 'pitch') (negative = pedalling forward).
    C=(y,z) crank centre, r = crank radius, hips = {side: (y, z)}. Right pedal starts at the top, left at the bottom.
    Thigh = leg_<s>, shin = shin_<s>, foot = foot_<s> (add with KNEES: leg->shin at the knee, shin->foot at the ankle).
    Lt = hip->knee, Ls = knee->ankle, foot_up = ankle height above the pedal centre."""
    w = math.radians(-crank_deg)
    for s in legs:
        a = w + (0.0 if s == "R" else math.pi)
        py, pz = C[0] + r * math.cos(a) + foot_up, C[1] - r * math.sin(a) + foot_dz   # ankle target: sole bottom ON the pedal top (forward = -z)
        hy, hz = hips[s]; vy, vz = py - hy, pz - hz; D = max(abs(Lt - Ls) + 1e-3, min(Lt + Ls - 1e-3, math.hypot(vy, vz)))
        phi = math.atan2(-vz, -vy)                                                   # angle from straight down toward forward
        alpha = math.acos(max(-1, min(1, (Lt * Lt + D * D - Ls * Ls) / (2 * Lt * D))))
        knee = math.acos(max(-1, min(1, (Lt * Lt + Ls * Ls - D * D) / (2 * Lt * Ls))))
        t1, t2 = math.degrees(phi + alpha), -math.degrees(math.pi - knee)
        g.rotate("leg_" + s, f, t1, "pitch"); g.rotate("shin_" + s, f, t2, "pitch")
        g.rotate("foot_" + s, f, -(t1 + t2), "pitch")        # ankle keeps the whole foot level ON the pedal (long pack feet)
        g.rotate("pedal_" + s, f, -crank_deg, "pitch")        # real pedals stay level on the turning crank


def rigid_part(ob, rig, parent, child, head, tail, pick, whole_islands=True):
    """Move a part onto its own bone with NO blend band (add_joint always bends a 0.07 zone -> deformed ankles/pedals).
    whole_islands=True: only connected islands of <parent> whose every vert passes pick(co) move (e.g. a separate foot block).
    False: every <parent> vert passing pick(co) moves (e.g. the pedal bar end of a crank). Call in POST_RIG."""
    from mathutils import Vector
    gp = ob.vertex_groups[parent]; gc = ob.vertex_groups.get(child) or ob.vertex_groups.new(name=child)
    me = ob.data
    own = {v.index for v in me.vertices if any(g.group == gp.index and g.weight > 0.4 for g in v.groups)}
    if whole_islands:
        nb = {i: [] for i in range(len(me.vertices))}
        for e in me.edges: a, b = e.vertices; nb[a].append(b); nb[b].append(a)
        seen, move = set(), set()
        for i in own:
            if i in seen: continue
            comp, st = [], [i]; seen.add(i)
            while st:
                k = st.pop(); comp.append(k)
                for j in nb[k]:
                    if j not in seen: seen.add(j); st.append(j)
            if all(k in own and pick(me.vertices[k].co) for k in comp): move.update(comp)
    else:
        move = {i for i in own if pick(me.vertices[i].co)}
    for i in move:
        for g in list(me.vertices[i].groups): ob.vertex_groups[g.group].remove([i])
        gc.add([i], 1.0, "REPLACE")
    if child not in rig.data.bones:
        for o in bpy.context.selected_objects: o.select_set(False)
        bpy.context.view_layer.objects.active = rig; bpy.ops.object.mode_set(mode="EDIT")
        eb = rig.data.edit_bones; c = eb.new(child); c.head = Vector(head); c.tail = Vector(tail); c.roll = 0
        c.parent = eb[parent]; c.use_connect = False
        bpy.ops.object.mode_set(mode="OBJECT")
    return len(move)
