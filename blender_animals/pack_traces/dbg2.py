import bpy, json
m=bpy.data.materials["Animalpony1Mtl.001"]; o=[]
for n in m.node_tree.nodes: o.append((n.name,n.type,getattr(n,"blend_type",None),n.image.name if getattr(n,"image",None) else None))
for l in m.node_tree.links: o.append((l.from_node.name,l.from_socket.name,"->",l.to_node.name,l.to_socket.name))
print("DBG",json.dumps(o))
