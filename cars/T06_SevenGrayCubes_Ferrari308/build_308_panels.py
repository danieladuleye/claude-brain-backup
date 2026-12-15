# Ferrari 308 GTS - Seven gray Cubes series Part 2/4 "Panels" (JqODkZipoyI)
# Takes the Part 1 shell and does what the video does:
#   - mirror baked so panels can cross the centre line
#   - doors, front lid, pop-up headlight lids, engine lid, targa roof cut out as their own panels
#   - real shut-line gaps (inset ring deleted) instead of painted lines
#   - deeper side scoop with the dark intake mouth at the back
#   - every panel gets thickness (solidify) so the gaps have depth
# Ends on a clay render like the video does. Lights/paint are Part 4.

import bpy, bmesh, math, os, importlib.util
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name, file):
    spec = importlib.util.spec_from_file_location(name, os.path.join(HERE, file))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


body308 = load("body308", "build_308.py")
full = load("full308", "build_308_full.py")

REN = os.path.join(HERE, "renders_panels")
GAP = 0.0045
THICK = 0.012

# Part 2 deepens the cove and opens the intake at its back end
body308.SCOOP_DEPTH = 0.10


def zone(y, j):
    z = full.zone(y, j)
    # intake mouth: the faces round the deepest point of the scoop go dark
    if 0.58 < y < 0.72 and j == 2:
        return 2
    return z


def panel_of(f):
    c = f.calc_center_median()
    x, y, z = abs(c.x), c.y, c.z
    if f.material_index == 1:
        return "Glass"
    if -0.62 < y < 0.42 and 0.24 < z < 0.80 and x > 0.55:
        return "Door_L" if c.x > 0 else "Door_R"
    if 0.44 < x < 0.71 and -1.98 < y < -1.66 and z > 0.55:
        return "PopUp_L" if c.x > 0 else "PopUp_R"
    if x < 0.44 and -2.03 < y < -0.92 and z > 0.55:
        return "FrontLid"
    if x < 0.49 and 0.64 < y < 1.90 and z > 0.78:
        return "EngineLid"
    if x < 0.50 and -0.17 < y < 0.48 and z > 1.0:
        return "TargaRoof"
    return "Body"


def build_panels(clay):
    src = body308.build(4, mat_fn=zone)
    me = src.data
    bm = bmesh.new()
    bm.from_mesh(me)
    # bake the mirror so lids can span the centre
    bmesh.ops.mirror(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], axis='X', merge_dist=0.0008)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bpy.data.objects.remove(src, do_unlink=True)

    groups = {}
    for f in bm.faces:
        groups.setdefault(panel_of(f), []).append(f)

    # shut lines: inset each panel's outline and throw the ring away
    for name, faces in groups.items():
        if name == "Body":
            continue
        res = bmesh.ops.inset_region(bm, faces=faces, thickness=GAP, depth=0.0,
                                     use_boundary=False, use_even_offset=True)
        bmesh.ops.delete(bm, geom=res["faces"], context='FACES')

    # one object per panel
    objs = []
    for name in groups:
        part = bm.copy()
        keep = set()
        # faces are copied in the same order, so re-classify them
        for f in part.faces:
            if panel_of(f) == name and f.is_valid:
                keep.add(f)
        bmesh.ops.delete(part, geom=[f for f in part.faces if f not in keep], context='FACES')
        pm = bpy.data.meshes.new(name)
        part.to_mesh(pm)
        part.free()
        ob = bpy.data.objects.new(name, pm)
        bpy.context.scene.collection.objects.link(ob)
        for p in pm.polygons:
            p.use_smooth = True
        sub = ob.modifiers.new("Subdivision", 'SUBSURF')
        sub.levels = sub.render_levels = 2
        sol = ob.modifiers.new("Solidify", 'SOLIDIFY')
        sol.thickness = 0.004 if name == "Glass" else THICK
        sol.offset = -1.0
        sol.use_even_offset = False  # even offset spikes on the thin cap slivers
        if name == "Glass":
            pm.materials.append(clay["glass"])
        else:
            pm.materials.append(clay["clay"])
            pm.materials.append(clay["glass"])
            pm.materials.append(clay["dark"])
        objs.append(ob)
    bm.free()
    return objs


def clay_mats():
    return dict(
        clay=full.mat("Clay", (0.72, 0.72, 0.74), rough=0.55),
        glass=full.mat("Clay_Glass", (0.05, 0.055, 0.06), rough=0.08),
        dark=full.mat("Clay_Dark", (0.03, 0.03, 0.032), rough=0.6),
        floor=full.mat("Studio_Floor", (0.82, 0.82, 0.83), rough=0.45),
    )


def closeups(cam):
    sc = bpy.context.scene
    shots = {
        "door_scoop": ((3.0, 1.9, 1.05), (0.85, 0.25, 0.62), 50),
        "front_lids": ((1.6, -3.9, 1.9), (0.1, -1.55, 0.72), 45),
        "engine_lid": ((-1.6, 3.9, 2.2), (0.0, 1.2, 0.9), 45),
    }
    for name, (loc, tgt, lens) in shots.items():
        cam.location = loc
        cam.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        cam.data.lens = lens
        sc.render.filepath = os.path.join(REN, f"panels_{name}.png")
        bpy.ops.render.render(write_still=True)


def main():
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    C = clay_mats()
    objs = build_panels(C)
    cam = full.studio(C)
    full.REN = REN
    full.shoot(cam, "panels")
    closeups(cam)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, "T06_ferrari308_part2_panels.blend"))
    print("DONE panels:", sorted(o.name for o in objs))


if __name__ == "__main__":
    main()
