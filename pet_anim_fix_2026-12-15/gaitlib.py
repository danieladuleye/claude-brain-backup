# gaitlib - per-species walk cycles for the pack pets in brainrot_study.blend (replaces Antigravity's 9-key sine template).
# Method (the one Daniel approved on lion/camel/ostrich): legs swing STIFF from the hip, straight while planted (linear
# sweep so the foot does not slide), the lower joint folds only in the air. Every rotation is authored as a WORLD axis
# (pitch / yaw / roll of the animal) and converted to each bone's own rest frame, so bone roll never flips a motion.
# After keying, the root is ground-locked per frame against the real deformed mesh: lowest point = 0 on every frame.
import bpy, math
from mathutils import Vector, Matrix, Quaternion

UP = Vector((0, 0, 1))


def forward_of(rig):
    b = rig.data.bones; mw = rig.matrix_world.to_3x3()
    fr = [b[n].head_local for n in b.keys() if n.startswith("fleg")]
    bk = [b[n].head_local for n in b.keys() if n.startswith("bleg")]
    if fr and bk:
        v = sum(fr, Vector()) / len(fr) - sum(bk, Vector()) / len(bk)
    elif "head" in b and "tail" in b:
        v = b["head"].head_local - b["tail"].head_local
    else:
        v = Vector((0, 1, 0))
    v = mw @ v; v.z = 0
    return v.normalized()


class Gait:
    """collect world-axis rotations / offsets per bone per frame, then write one action."""

    def __init__(self, rig, N):
        self.rig, self.N = rig, N
        self.fwd = forward_of(rig)
        self.side = UP.cross(self.fwd).normalized() * -1      # = cross(down, fwd): +pitch swings down-pointing tips forward
        self.rot = {}                                          # (bone, frame) -> Quaternion in world-oriented terms
        self.loc = {}                                          # (bone, frame) -> world offset Vector
        self.R = rig.matrix_world.to_3x3()

    def axis(self, name):
        return {"pitch": self.side, "yaw": UP, "roll": self.fwd}[name]

    def rotate(self, bone, f, deg, about):
        if bone not in self.rig.pose.bones or abs(deg) < 1e-6:
            return
        q = Quaternion(self.axis(about), math.radians(deg))
        k = (bone, f)
        self.rot[k] = q @ self.rot.get(k, Quaternion())

    def move(self, bone, f, vec):
        if bone not in self.rig.pose.bones:
            return
        k = (bone, f)
        self.loc[k] = self.loc.get(k, Vector()) + Vector(vec)

    def write(self, name):
        rig, N = self.rig, self.N
        old = bpy.data.actions.get(name)
        if old and not old.get("gaitlib"):
            keep = name + "_AG_old"
            if keep in bpy.data.actions:
                bpy.data.actions.remove(bpy.data.actions[keep])
            old.name = keep; old.use_fake_user = True          # Antigravity's version kept, never deleted
        elif old:
            bpy.data.actions.remove(old)
        a = bpy.data.actions.new(name); a.use_fake_user = True; a["gaitlib"] = 1
        ad = rig.animation_data_create()
        for t in ad.nla_tracks: t.mute = True
        ad.action = a
        for pb in rig.pose.bones:
            if not pb.name.startswith(("ik_",)):
                pb.rotation_mode = "XYZ"
        Rw = self.R
        for f in range(N + 1):
            for pb in rig.pose.bones:
                if pb.name.startswith(("pole_", "paw_")):
                    continue
                M = (Rw @ pb.bone.matrix_local.to_3x3())               # bone rest frame in world
                Mi = M.inverted()
                q = self.rot.get((pb.name, f), Quaternion())
                local = (Mi @ q.to_matrix() @ M).to_euler("XYZ")
                pb.rotation_euler = local
                pb.location = Mi @ self.loc.get((pb.name, f), Vector())
                pb.keyframe_insert("rotation_euler", frame=f)
                pb.keyframe_insert("location", frame=f)
        a.frame_range = (0, N)
        for fc in fcurves_of(a):
            for kp in fc.keyframe_points:
                kp.interpolation = "LINEAR"
        return a


def fcurves_of(a):
    out = []
    for l in a.layers:
        for st in l.strips:
            for cb in st.channelbags:
                out += list(cb.fcurves)
    return out


def meshes_of(rig):
    return [o for o in bpy.data.objects if o.type == "MESH" and any(m.type == "ARMATURE" and m.object == rig for m in o.modifiers)]


def lowest(rig):
    dg = bpy.context.evaluated_depsgraph_get(); z = 1e9
    for me in meshes_of(rig):
        ev = me.evaluated_get(dg); mw = me.matrix_world
        z = min(z, min((mw @ v.co).z for v in ev.data.vertices))
    return z


def ground_lock(rig, action, N, passes=2):
    """key the root so the lowest deformed vertex sits exactly on the rig's ground on every frame."""
    scn = bpy.context.scene; ground = rig.get("ground", rig.matrix_world.translation.z)
    pb = rig.pose.bones["root"]; Mi = (rig.matrix_world.to_3x3() @ pb.bone.matrix_local.to_3x3()).inverted()
    rig.animation_data.action = action
    for _ in range(passes):
        err = []
        for f in range(N + 1):
            scn.frame_set(f)
            d = lowest(rig) - ground; err.append(d)
        for f in range(N + 1):
            scn.frame_set(f)
            pb.location = pb.location + Mi @ Vector((0, 0, -err[f]))
            pb.keyframe_insert("location", frame=f)
    for fc in fcurves_of(action):
        for kp in fc.keyframe_points:
            kp.interpolation = "LINEAR"
    res = []
    for f in range(N + 1):
        scn.frame_set(f); res.append(lowest(rig) - ground)
    return max(abs(x) for x in res)


def install(rig, action, frames=480):
    ad = rig.animation_data; ad.action = None
    for t in list(ad.nla_tracks):
        ad.nla_tracks.remove(t)
    st = ad.nla_tracks.new().strips.new(action.name, 0, action)
    st.repeat = max(1, round(frames / action.frame_range[1]))
    bpy.context.scene.frame_set(0)


# ---------------------------------------------------------------- the walk itself
def legs_of(rig):
    P = rig.pose.bones
    return {n: n.replace("leg", "shin") if n.replace("leg", "shin") in P else None
            for n in P.keys() if "leg" in n and not n.startswith(("ik_", "pole_", "paw_"))}


def mute_ik(rig):
    for pb in rig.pose.bones:
        for c in pb.constraints:
            if c.type == "IK":
                c.mute = True


def chain(g, f, t, bones, yaw=0.0, pitch=0.0, lag=0.12, freq=1, grow=1.25, phase=0.0):
    """travelling wave down a chain (tail_1..n, trunk_1..n): each link lags the one before and swings a bit more."""
    amp = 1.0
    for i, b in enumerate(bones):
        tt = 2 * math.pi * (freq * t - phase - lag * (i + 1))
        if yaw:
            g.rotate(b, f, yaw * amp * math.sin(tt), "yaw")
        if pitch:
            g.rotate(b, f, pitch * amp * math.sin(tt * (2 if freq == 1 else 1)), "pitch")
        amp *= grow


def walk(rig, name, N, phases, amp=18, fold=(50, 40), stance=0.6, roll=2.5, sway=3, pitch=1.5,
         neck=(4, 0.08), head=(5, 0.14), tail=(12, 6, 0.18), ears=6, extra=None):
    """phases: {leg: 0..1 touchdown offset}. amp = hip swing (deg either side). fold = lower-leg fold in the air
    (front, hind). roll/sway = body roll toward the planted side + yaw follow. neck/head = (nod deg, lag in cycle).
    tail = (yaw swish deg, pitch lift deg, lag). extra(g, f, t) adds the species signature."""
    g = Gait(rig, N)
    mute_ik(rig)
    legs = legs_of(rig)
    tails = sorted(b for b in rig.pose.bones.keys() if b.startswith("tail_"))
    for f in range(N + 1):
        t = f / N
        for up, sh in legs.items():
            if up not in phases:
                continue
            u = (t - phases[up]) % 1
            if u < stance:                                   # planted: linear sweep front -> back, leg straight
                th = amp * (1 - 2 * u / stance); fo = 0.0
            else:                                            # swing: eased return, lower leg folds up and back
                w = (u - stance) / (1 - stance)
                th = -amp * math.cos(math.pi * w); fo = math.sin(math.pi * w) ** 1.3
            g.rotate(up, f, th, "pitch")
            if sh:
                front = up.startswith(("f", "arm"))
                g.rotate(sh, f, -(fold[0] if front else fold[1]) * fo, "pitch")
                g.rotate(up, f, (fold[0] if front else fold[1]) * fo * 0.35, "pitch")   # knee lifts: thigh comes forward a bit more
            g.rotate("ik_" + up, f, 18 * fo, "pitch")                                   # paw/hoof curls in the air, flat when planted
        # weight shift: the body rolls over whichever side has more legs planted, a quarter-beat early
        tw = t + 0.08
        side = math.sin(2 * math.pi * tw)
        g.rotate("body", f, roll * side, "roll")
        g.rotate("body", f, sway * math.sin(2 * math.pi * (t + 0.2)), "yaw")
        g.rotate("body", f, pitch * math.sin(4 * math.pi * t), "pitch")
        if neck[0]:
            g.rotate("neck", f, neck[0] * math.sin(4 * math.pi * (t - neck[1])), "pitch")
        if head[0]:
            g.rotate("head", f, -head[0] * math.sin(4 * math.pi * (t - head[1])), "pitch")
            g.rotate("head", f, -sway * 0.8 * math.sin(2 * math.pi * (t + 0.2 - head[1])), "yaw")   # head keeps looking ahead
        if tail[0] or tail[1]:
            g.rotate("tail", f, tail[0] * math.sin(2 * math.pi * (t - tail[2])), "yaw")
            g.rotate("tail", f, tail[1] * math.sin(4 * math.pi * (t - tail[2])), "pitch")
            if tails:
                chain(g, f, t, tails, yaw=tail[0] / len(tails), pitch=tail[1] / len(tails), lag=tail[2] * 0.6)
        if ears:
            for s, e in ((1, "ear_L"), (-1, "ear_R")):
                g.rotate(e, f, ears * math.sin(4 * math.pi * (t - 0.25) + (0 if s > 0 else 1.3)), "pitch")
        if extra:
            extra(g, f, t)
    a = g.write(name)
    err = ground_lock(rig, a, N)
    install(rig, a)
    return a, err


def reskin_spine(mesh, rig, band=0.2):
    """Antigravity's traced meshes are loose faces, each weighted to one bone by its centre -> neighbouring faces split
    when the neck bends. Re-weight every body/neck/head vertex by POSITION across the joint planes (normal = neck
    direction), with a smooth band, so coincident vertices always share a weight. Ears, jaw, legs, tail untouched."""
    from mathutils import Vector
    B = rig.data.bones
    chain = [b for b in ("body", "neck", "head") if b in B]
    vg = {n: mesh.vertex_groups[n] for n in chain}
    inv = mesh.matrix_world.inverted() @ rig.matrix_world               # rig space -> mesh space
    J = {n: inv @ B[n].head_local for n in chain}
    if "neck" in B:
        n_ = (inv.to_3x3() @ (B["neck"].tail_local - B["neck"].head_local)).normalized()
    else:
        n_ = (J["head"] - J["body"]).normalized()
    fwd = (mesh.matrix_world.inverted().to_3x3() @ forward_of(rig)).normalized()
    n2 = (n_ + fwd).normalized()                                        # head plane leans forward so the whole head block (snout, chin) stays head
    def sm(x):
        x = min(1.0, max(0.0, (x + band) / (2 * band))); return x * x * (3 - 2 * x)
    idx = {mesh.vertex_groups[n].index: n for n in chain}
    changed = 0
    for v in mesh.data.vertices:
        ws = {idx[g.group]: g.weight for g in v.groups if g.group in idx}
        tot = sum(g.weight for g in v.groups)
        if not ws or sum(ws.values()) < 0.5 * tot:
            continue                                                    # belongs to an ear/leg/tail piece
        p = v.co
        k = sm((p - J[chain[1]]).dot(n_))                               # past the first joint
        h = sm((p - J[chain[2]]).dot(n2)) if len(chain) > 2 else None  # past the second joint (tilted toward the snout)
        if h is None:
            w = {chain[0]: 1 - k, chain[1]: k}
        else:
            w = {chain[0]: 1 - k, chain[1]: k * (1 - h), chain[2]: k * h}
        for n, x in w.items():
            if x > 1e-3: vg[n].add([v.index], x, "REPLACE")
            else: vg[n].remove([v.index])
        changed += 1
    mesh.data.update()
    return changed
