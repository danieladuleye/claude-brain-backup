import bpy
old = bpy.data.collections.get("AG_old")
for n in ("Rhino", "Rhino_Walk", "RH_Rig", "RH_Rig_Walk"):
    o = bpy.data.objects.get(n)
    if o:
        o.name = n + "_v6_old"
        for c in list(o.users_collection): c.objects.unlink(o)
        old.objects.link(o)
exec(open(r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix\rhino_v7_build.py").read(), {"__name__": "x"})
g = {"__name__": "x"}
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\examples\rhino_rig.py").read(), g)
print("GROUND", max(abs(x) for x in g["GROUND_ERR"]))
r = bpy.data.objects["RH_Rig"]; print("TALLY", {vg.name: sum(1 for v in bpy.data.objects["Rhino"].data.vertices for gg in v.groups if gg.group == vg.index) for vg in bpy.data.objects["Rhino"].vertex_groups})
bpy.ops.wm.save_mainfile()
