# Roblox export for the Kestrel: one material per part, palette PNG + UVs, nose to Blender -Y (Roblox front),
# wheels and steering wheel keep their pivots, FBX with the tested call from roblox-blender-export, plus meta.json.
# Run: blender -b kestrel.blend --python export_kestrel.py -- OUT_DIR
import bpy, os, sys, json, math
from mathutils import Matrix, Vector
OUT = sys.argv[sys.argv.index("--") + 1]; os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
obs = [o for o in sc.objects if o.type == "MESH"]
PIVOT = lambda o: o.name.startswith("Wheel") or o.name in ("SteeringWheel", "SteeringColumn")

# 1. one material per part (the most used slot)
for o in obs:
    me = o.data
    if len(me.materials) > 1:
        cnt = {}
        for p in me.polygons: cnt[p.material_index] = cnt.get(p.material_index, 0) + 1
        keep = me.materials[max(cnt, key=cnt.get)]
        me.materials.clear(); me.materials.append(keep)
        for p in me.polygons: p.material_index = 0
roles = sorted({o.data.materials[0].name for o in obs})

# 2. palette: 8x8 px swatch per role, sRGB
def to_srgb(c): return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055
S = 8; img = bpy.data.images.new("T_Kestrel_Palette", S * len(roles), S, alpha=False)
px = [0.0] * (S * len(roles) * S * 4)
for i, r in enumerate(roles):
    col = bpy.data.materials[r].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value
    rgb = [to_srgb(c) for c in col[:3]]
    for y in range(S):
        for x in range(S):
            k = ((y * S * len(roles)) + i * S + x) * 4; px[k:k + 4] = [*rgb, 1.0]
img.pixels = px; img.filepath_raw = os.path.join(OUT, "T_Kestrel_Palette.png"); img.file_format = "PNG"; img.save()
pal = bpy.data.materials.new("M_Kestrel_Palette"); pal.use_nodes = True
tex = pal.node_tree.nodes.new("ShaderNodeTexImage"); tex.image = img; tex.interpolation = "Closest"
pal.node_tree.links.new(tex.outputs["Color"], pal.node_tree.nodes["Principled BSDF"].inputs["Base Color"])

# 3. Studio-side properties per role (colour comes from the palette; these need setting on the MeshPart)
STUDIO = {"Glass": {"Transparency": 0.4, "Material": "Glass"}, "LightHead": {"Material": "Neon"}, "LightTail": {"Material": "Neon"},
          "LightAmber": {"Material": "Neon"}, "Gauge": {"Material": "Neon"}, "Chrome": {"Material": "Metal", "Reflectance": 0.3},
          "Rim": {"Material": "Metal"}, "Paint": {"Material": "SmoothPlastic", "Reflectance": 0.1}}
meta = {"units": "studs", "front": "Roblox -Z (Blender -Y)", "palette": "T_Kestrel_Palette.png", "parts": {}}

# 4. UVs to the swatch centre, assign palette, rotate nose +X -> -Y (rotate -90 deg about Z), apply transforms
R = Matrix.Rotation(math.radians(-90), 4, "Z")
for o in obs:
    role = o.data.materials[0].name; i = roles.index(role)
    me = o.data
    uv = me.uv_layers.new(name="UVMap") if not me.uv_layers else me.uv_layers[0]
    # per-face box projection shrunk into the swatch (2 px margin): flat colour, but no zero-area UVs
    u0 = (i * S + S / 2) / (S * len(roles)); half_u = (S / 2 - 2) / (S * len(roles)); half_v = (S / 2 - 2) / S
    vs = [v.co for v in me.vertices]; mn = [min(c[k] for c in vs) for k in range(3)]; ext = max(max(c[k] for c in vs) - mn[k] for k in range(3)) or 1
    for poly in me.polygons:
        ax = max(range(3), key=lambda k: abs(poly.normal[k])); a1, a2 = [k for k in range(3) if k != ax]
        for li in poly.loop_indices:
            co = vs[me.loops[li].vertex_index]
            uv.data[li].uv = (u0 + ((co[a1] - mn[a1]) / ext - 0.5) * 2 * half_u, 0.5 + ((co[a2] - mn[a2]) / ext - 0.5) * 2 * half_v)
    me.materials.clear(); me.materials.append(pal)
    W = o.matrix_world.copy()
    if PIVOT(o):
        piv = (R @ W).to_translation()
        me.transform(R @ W); me.transform(Matrix.Translation(-piv))
        o.matrix_world = Matrix.Translation(piv)
    else:
        me.transform(R @ W); o.matrix_world = Matrix.Identity(4)
    me.update()
    p = {"role": role, **STUDIO.get(role, {})}
    if PIVOT(o): p["pivot_blender"] = [round(c, 4) for c in o.location]; p["pivot_roblox"] = [round(-o.location.x, 4), round(o.location.z, 4), round(o.location.y, 4)]
    me.calc_loop_triangles(); p["tris"] = len(me.loop_triangles)
    meta["parts"][o.name] = p
meta["notes"] = ["Each object is one MeshPart. Weld everything to Body_Paint except the four Wheel*_Tyre/_Rim pairs (weld tyre to rim, hinge the rim) and SteeringWheel (hinge on its pivot, rotate with steer input).",
                 "DriverSeatMount marks the VehicleSeat: put a VehicleSeat there, Transparency 1, and parent the car model to it.",
                 "Brake*_Disc and Brake*_Caliper stay on the body; they do not spin."]
meta["total_tris"] = sum(p["tris"] for p in meta["parts"].values())
json.dump(meta, open(os.path.join(OUT, "meta.json"), "w"), indent=1)
bpy.ops.object.select_all(action="DESELECT")
for o in obs: o.select_set(True)
bpy.ops.export_scene.fbx(filepath=os.path.join(OUT, "Kestrel.fbx"), use_selection=True, object_types={"MESH"},
    global_scale=1.0, apply_unit_scale=True, apply_scale_options="FBX_SCALE_UNITS",
    axis_forward="-Z", axis_up="Y", bake_space_transform=True, use_mesh_modifiers=True,
    mesh_smooth_type="FACE", use_triangles=True, colors_type="NONE", add_leaf_bones=False,
    bake_anim=False, path_mode="COPY", embed_textures=True)
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "kestrel_export.blend"))
print("EXPORTED", len(obs), "parts", meta["total_tris"], "tris", len(roles), "roles")
