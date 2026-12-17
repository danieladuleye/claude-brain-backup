import bpy
cols = {c.name: [o.name for o in c.objects][:12] for c in bpy.data.collections if 'Custom' in c.name or 'Panda' in c.name}
pack = [o.name for o in bpy.data.objects if o.name.lower().startswith('animal') and o.type=='MESH']
result = {'file': bpy.data.filepath, 'cols': cols, 'pack': pack, 'cat': [list(bpy.data.objects[n].matrix_world.translation) for n in pack if 'cat' in n.lower() or 'bear' in n.lower() or 'kitsune' in n.lower()]}
