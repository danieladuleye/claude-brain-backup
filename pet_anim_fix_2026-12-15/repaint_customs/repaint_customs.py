# repaint the custom pets with the pack paint (flat per-face tone + rim). one image per distinct mesh datablock.
import bpy
exec(open(r"C:\Users\Eriol\.claude\skills\roblox-pet-modelling\scripts\petlib.py").read())
exec(open(r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix\packpaint.py").read())
W = r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\walk_fix\repaint"
import os; os.makedirs(W, exist_ok=True)
rs = bpy.data.objects.get("Rhino_Static")
if rs:
    rs.name = "Rhino_Static_v6_old"
    for c in list(rs.users_collection): c.objects.unlink(rs)
    bpy.data.collections["AG_old"].objects.link(rs)
done = set()
for n in ("Pig", "Pig_Static", "Camel", "Penguin", "Hedgehog", "Hedgehog_Walk", "Axolotl", "Axolotl_Swim", "RP_Model", "RP_Model_Walk"):
    o = bpy.data.objects[n]
    if o.data.name in done: continue
    done.add(o.data.name)
    size = 1024 if len(o.data.polygons) > 450 else 512
    img = pack_paint(o, n + "_PackPaint", size=size)
    img.filepath_raw = W + "\\" + n + "_PackPaint.png"; img.file_format = "PNG"; img.save(); img.pack()
    print("PAINTED", n, size)
bpy.ops.wm.save_mainfile()
