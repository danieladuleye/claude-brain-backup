# Make Blender show Roblox OBJ exports the way Studio does.
# Studio multiplies a MeshPart's (often greyscale) texture by the part's Color.
# The OBJ carries that Color as Kd, but Blender's importer links the texture straight
# into Base Color and leaves Kd unused, so trees come in grey and grass comes in white.
import bpy

TAG = "RobloxTint"
# Medium stone grey (163,162,165) in linear: Studio's default part Color. A textured MeshPart left at
# the default shows its texture as-is, so only colours someone actually set get multiplied in.
DEFAULT_GREY = (0.366, 0.361, 0.376)


def is_default(kd):
    return all(abs(kd[i] - DEFAULT_GREY[i]) < 0.015 for i in range(3))


def fix_materials(materials=None):
    fixed = 0
    for m in materials or bpy.data.materials:
        nt = m.node_tree
        if not nt:
            continue
        b = next((n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED'), None)
        if not b or nt.nodes.get(TAG):
            continue
        bc = b.inputs["Base Color"]
        kd = tuple(bc.default_value)
        if not bc.is_linked or min(kd[:3]) > 0.97 or is_default(kd):
            continue
        src = bc.links[0].from_socket
        mix = nt.nodes.new('ShaderNodeMix')
        mix.name = mix.label = TAG
        mix.data_type = 'RGBA'
        mix.blend_type = 'MULTIPLY'
        mix.inputs[0].default_value = 1.0
        mix.inputs[7].default_value = kd
        mix.location = (b.location.x - 220, b.location.y + 120)
        nt.links.new(src, mix.inputs[6])
        nt.links.new(mix.outputs[2], bc)
        m.diffuse_color = kd               # Solid view's Material colour too
        fixed += 1
    return fixed


def write_kd(mtl_path, colours, specular=None):
    """Blender's OBJ exporter skips Kd when a map_Kd exists and writes shiny defaults.
    Write the material block the way Studio does: Ka = Kd = part Color, Ks small, Ns 0."""
    specular = specular or {}
    out = []
    for line in open(mtl_path, encoding='utf-8'):
        if line.split(" ")[0] in ("Kd", "Ka", "Ks", "Ns"):
            continue
        out.append(line)
        if line.startswith("newmtl "):
            name = line.split(None, 1)[1].strip()
            kd = colours.get(name)
            if kd:
                ks = specular.get(name, (0.03, 0.03, 0.03))
                out.append("Ka %.6f %.6f %.6f\n" % tuple(kd[:3]))
                out.append("Kd %.6f %.6f %.6f\n" % tuple(kd[:3]))
                out.append("Ks %.6f %.6f %.6f\n" % tuple(ks[:3]))
                out.append("Ns 0\n")
    open(mtl_path, "w", encoding='utf-8').write("".join(out))
