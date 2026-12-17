import bpy
for n in ("Animalpolarbear1_diff.png","Animaljellyfish1_diff.png","Animalbear1_diff.png"):
    i=bpy.data.images.get(n); print("IMG",n, i and (i.filepath, i.packed_file is not None, tuple(i.size), i.source))
