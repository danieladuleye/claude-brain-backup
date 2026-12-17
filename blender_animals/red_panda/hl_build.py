# headless: blender -b --factory-startup --python hl_build.py -- out.blend
import bpy, sys
out = sys.argv[sys.argv.index('--') + 1]
D = r"C:\Users\Eriol\claude-brain-backup\blender_animals\red_panda"
with bpy.data.libraries.load(r"C:\Users\Eriol\Videos\brainrot_reverse_engineer\brainrot_study.blend") as (fr, to): to.objects = ["Animalcat1", "Animalbear1"]
sc = bpy.context.scene
for o in to.objects: sc.collection.objects.link(o)
ns = {}; exec(open(D + r"\rp_build.py").read(), ns)
from mathutils import Matrix; import math
M = Matrix.Rotation(math.radians(90), 4, "X"); M.translation = (7, 560, -ns["G"])
ob = ns["build"](sc.collection, M, "RP2_Model")
img = ns["paint"](ob, "RP2_Painted"); img.filepath_raw = D + r"\RP2_Painted.png"; img.file_format = "PNG"; img.save(); img.pack()
bpy.data.libraries.write(out, {ob, to.objects[0], to.objects[1]}, fake_user=True)
print("BUILT", len(ob.data.polygons), [round(d,2) for d in ob.dimensions])
