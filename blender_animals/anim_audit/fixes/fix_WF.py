# fix_WF.py - idempotent; exec inside a Blender file containing the animal. sets result.
import bpy
D = "C:/Users/Eriol/claude-brain-backup/blender_animals/anim_audit/fixes/"
OBJS = "WF_Traced,WF_Traced_Walk".split(",")
result = []

# wolf: the walk mesh carries a full duplicate set of *.001 groups with no bones; fold them into the base groups and drop them
for n in OBJS:
    o = bpy.data.objects.get(n)
    if not o: continue
    for g in [g for g in o.vertex_groups if g.name.endswith(".001")]:
        base = o.vertex_groups.get(g.name[:-4])
        if base:
            for v in o.data.vertices:
                w = [x.weight for x in v.groups if x.group == g.index]
                if w:
                    b = [x.weight for x in v.groups if x.group == base.index]
                    base.add([v.index], max(w[0], b[0] if b else 0.0), "REPLACE")
        o.vertex_groups.remove(g)
    result.append(dict(obj=n, dup_groups_merged=True))

# rigid knees/hocks/elbows: no 50/50 stretch ring (kneelib)
exec(open(D + "kneelib.py").read())
result += rigid_legs(OBJS)

# idle loop: last frame = first frame
exec(open(D + "looplib.py").read())
result.append(close_loop("WF_Idle"))
