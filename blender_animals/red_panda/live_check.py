import bpy, numpy as np
sc = bpy.context.scene; out = {}
for mesh, rig in (("RP2_Model", "RP2_Rig"), ("RP2_Model_Walk", "RP2_Rig_Walk")):
    ob = bpy.data.objects[mesh]; r = bpy.data.objects[rig]; act = bpy.data.actions["RP2_Idle" if rig == "RP2_Rig" else "RP2_Walk"]; out.setdefault("nla", {})[rig] = [(t.name, [s.action.name for s in t.strips]) for t in r.animation_data.nla_tracks] if r.animation_data else None
    me = ob.data; E = np.array([e.vertices[:] for e in me.edges])
    rest = np.array([v.co[:] for v in me.vertices]); L0 = np.linalg.norm(rest[E[:, 0]] - rest[E[:, 1]], axis=1)
    f0, f1 = map(int, act.frame_range); lows = []; st = 1.0; worst = None
    for f in range(f0, f1 + 1):
        sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); ev = ob.evaluated_get(dg).to_mesh()
        P = np.array([v.co[:] for v in ev.vertices]); ob.evaluated_get(dg).to_mesh_clear()
        Wd = (np.array(ob.matrix_world) @ np.c_[P, np.ones(len(P))].T).T[:, :3]
        lows.append(round(float(Wd[:, 2].min()), 4))
        L = np.linalg.norm(P[E[:, 0]] - P[E[:, 1]], axis=1); ok = L0 > 0.03
        rt = L[ok] / L0[ok]; i = rt.argmax(); cm = float((L[ok] / L0[ok]).min()); out.setdefault("comp_" + mesh, []).append(round(cm, 2)) if f % 6 == 0 else None
        if rt[i] > st: st = float(rt[i]); worst = (f, [round(c, 2) for c in rest[E[ok][i][0]]])
    out[mesh] = {"action": act.name, "frames": (f0, f1), "low_min": min(lows), "low_max": max(lows), "stretch": round(st, 3), "worst": worst}
sc.frame_set(0); result = out
