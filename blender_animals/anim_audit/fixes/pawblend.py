# pawblend.py - close the ankle wedge: grade paw island weights shin(top) -> paw(sole). Idempotent (mesh['paw_blend']).
import bpy, numpy as np
def paw_blend(ob, band=0.7):
    if ob.get("paw_blend"): return "skipped"
    exec(open("C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/islandlib.py").read(), globals())
    G, co = islands(ob.data); me = ob.data; n = 0
    vg = {g.name: g for g in ob.vertex_groups}
    for g in G:
        names = {vg_.name for i in g for x in me.vertices[int(i)].groups for vg_ in [ob.vertex_groups[x.group]] if x.weight > 0.5}
        paws = [k for k in names if k.startswith("paw_")]
        if len(paws) != 1: continue
        paw = paws[0]; shin = paw.split("_")[1].replace("leg", "shin")   # paw_fleg_R -> fshin_R
        shin = shin + "_" + paw.split("_")[2]
        if shin not in vg: continue
        ys = co[g][:, 1]; top, bot = ys.max(), ys.min()
        for i in g:
            t = (top - co[int(i)][1]) / (top - bot)
            wp = min(1.0, t / band); wp = wp * wp * (3 - 2 * wp)
            for k in (paw, shin):
                if k in vg: vg[k].remove([int(i)])
            if wp > 0.001: vg[paw].add([int(i)], wp, "REPLACE")
            if wp < 0.999: vg[shin].add([int(i)], 1 - wp, "REPLACE")
            n += 1
    me.update(); ob["paw_blend"] = 1
    return n
