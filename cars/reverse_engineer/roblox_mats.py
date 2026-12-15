# Rebuild imported Studio-OBJ materials the way Roblox shows them:
#   colour = mix(part Color Kd, texture rgb, texture alpha)   (SurfaceAppearance "overlay" / TextureID behaviour)
#   see-through only when MTL d < 1 or rbx_alphamode transparent
#   placeholder textures (opaque, near-uniform, shared by >= 20 materials) are ignored -> plain Kd
import bpy, os
def parse_mtl(path):
    M = {}; cur = None
    for l in open(path, encoding="utf-8", errors="replace"):
        p = l.split()
        if not p: continue
        if p[0] == "newmtl": cur = p[1]; M[cur] = {}
        elif cur: M[cur][p[0]] = p[1:]
    return M
def apply(mtl_path):
    M = parse_mtl(mtl_path); base = os.path.dirname(mtl_path)
    users = {}
    for d in M.values():
        if "map_Kd" in d: users[d["map_Kd"][-1]] = users.get(d["map_Kd"][-1], 0) + 1
    for mat in bpy.data.materials:
        key = mat.name.split(".")[0]; d = M.get(key)
        if d is None: continue
        mat.use_nodes = True; nt = mat.node_tree; nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial"); bs = nt.nodes.new("ShaderNodeBsdfPrincipled")
        nt.links.new(bs.outputs[0], out.inputs[0])
        kd = [float(x) for x in d.get("Kd", ["0.5"] * 3)]
        bs.inputs["Base Color"].default_value = (*kd, 1); bs.inputs["Roughness"].default_value = 0.5
        tex = d.get("map_Kd", [None])[-1]
        if tex and users.get(tex, 0) < 20 and os.path.exists(os.path.join(base, tex)):
            im = nt.nodes.new("ShaderNodeTexImage"); im.image = bpy.data.images.load(os.path.join(base, tex), check_existing=True)
            mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = "RGBA"
            mix.inputs["A"].default_value = (*kd, 1)
            nt.links.new(im.outputs["Alpha"], mix.inputs["Factor"]); nt.links.new(im.outputs["Color"], mix.inputs["B"])
            nt.links.new(mix.outputs["Result"], bs.inputs["Base Color"])
        alpha = float(d.get("d", ["1"])[0])
        if d.get("rbx_alphamode", [""])[0] == "transparent" and tex and os.path.exists(os.path.join(base, tex)):
            nt.links.new(im.outputs["Alpha"], bs.inputs["Alpha"])
        elif alpha < 1: bs.inputs["Alpha"].default_value = alpha
        ke_map = d.get("map_Ke", [None])[-1]
        if ke_map and os.path.exists(os.path.join(base, ke_map)):   # emissive map: glow only where the map is bright
            em = nt.nodes.new("ShaderNodeTexImage"); em.image = bpy.data.images.load(os.path.join(base, ke_map), check_existing=True)
            nt.links.new(em.outputs["Color"], bs.inputs["Emission Color"]); bs.inputs["Emission Strength"].default_value = 1
        mat.diffuse_color = (*kd, alpha)
