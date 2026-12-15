"""Reads a binary Roblox model (.rbxm) and rebuilds it in Studio through the MCP.

Studio's MCP can't open local files, so this turns a character/prop .rbxm into a Luau script that
recreates it (parts, meshes, joints, clothing, face, accessories). Scripts in the file are dropped.

    python tools/rbxm.py dump  model.rbxm             # print the instance tree
    python tools/rbxm.py luau  model.rbxm studio/rigs/<name>.luau   # rebuild module, synced to SkitKit.Rigs

Covers the binary format (LZ4 or uncompressed chunks; INST/PROP/PRNT/SSTR) and the property types
characters use. Unknown types are skipped.
"""
import json
import math
import struct
import sys
from pathlib import Path


def lz4_block(src, size):
    out = bytearray()
    i = 0
    n = len(src)
    while i < n:
        tok = src[i]
        i += 1
        lit = tok >> 4
        if lit == 15:
            while True:
                b = src[i]
                i += 1
                lit += b
                if b != 255:
                    break
        out += src[i:i + lit]
        i += lit
        if i >= n:
            break
        off = src[i] | (src[i + 1] << 8)
        i += 2
        ml = tok & 15
        if ml == 15:
            while True:
                b = src[i]
                i += 1
                ml += b
                if b != 255:
                    break
        ml += 4
        start = len(out) - off
        for k in range(ml):
            out.append(out[start + k])
    return bytes(out[:size])


class R:
    def __init__(self, b):
        self.b, self.p = b, 0

    def take(self, n):
        v = self.b[self.p:self.p + n]
        self.p += n
        return v

    def u8(self):
        return self.take(1)[0]

    def u32(self):
        return struct.unpack("<I", self.take(4))[0]

    def i32(self):
        return struct.unpack("<i", self.take(4))[0]

    def f32(self):
        return struct.unpack("<f", self.take(4))[0]

    def string(self):
        return self.take(self.u32())

    def interleaved(self, n, width=4):
        raw = self.take(n * width)
        return [bytes(raw[k + j * n] for j in range(width)) for k in range(n)]


def untransform_i32(b):
    x = struct.unpack(">I", b)[0]
    return (x >> 1) ^ -(x & 1)


def untransform_f32(b):
    x = struct.unpack(">I", b)[0]
    x = ((x >> 1) | (x << 31)) & 0xFFFFFFFF
    return struct.unpack(">f", struct.pack(">I", x))[0]


NORMALS = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (-1, 0, 0), (0, -1, 0), (0, 0, -1)]


def basic_rotation(rid):
    a, b = divmod(rid - 1, 6)
    r, u = NORMALS[a], NORMALS[b]
    k = (r[1] * u[2] - r[2] * u[1], r[2] * u[0] - r[0] * u[2], r[0] * u[1] - r[1] * u[0])
    # row-major 3x3 whose columns are right, up, back
    return [r[0], u[0], k[0], r[1], u[1], k[1], r[2], u[2], k[2]]


def parse(path):
    data = Path(path).read_bytes()
    assert data[:8] == b"<roblox!", "not a binary rbxm"
    r = R(data)
    r.take(16)  # magic (8) + signature (6) + version (2)
    n_classes, n_inst = r.i32(), r.i32()
    r.take(8)
    classes, inst, sstr = {}, {}, []
    while r.p < len(data):
        name = r.take(4)
        clen, ulen = r.u32(), r.u32()
        r.take(4)
        raw = r.take(clen if clen else ulen)
        if clen:
            if raw[:4] == b"\x28\xb5\x2f\xfd":
                raise SystemExit("ZSTD-compressed chunk: re-save the model in Studio and try again")
            raw = lz4_block(raw, ulen)
        c = R(raw)
        if name == b"INST":
            cid = c.u32()
            cname = c.string().decode()
            fmt = c.u8()
            cnt = c.u32()
            refs = [untransform_i32(x) for x in c.interleaved(cnt)]
            acc = 0
            ids = []
            for v in refs:
                acc += v
                ids.append(acc)
            classes[cid] = (cname, ids)
            for i in ids:
                inst[i] = {"class": cname, "props": {}, "children": [], "parent": None}
        elif name == b"SSTR":
            c.u32()
            cnt = c.u32()
            for _ in range(cnt):
                c.take(16)
                sstr.append(c.string())
        elif name == b"PROP":
            cid = c.u32()
            pname = c.string().decode()
            tid = c.u8()
            cname, ids = classes[cid]
            n = len(ids)
            vals = read_values(c, tid, n, sstr)
            if vals is not None:
                for i, v in zip(ids, vals):
                    inst[i]["props"][pname] = v
        elif name == b"PRNT":
            c.u8()
            cnt = c.u32()
            def refarr():
                acc, out = 0, []
                for v in [untransform_i32(x) for x in c.interleaved(cnt)]:
                    acc += v
                    out.append(acc)
                return out
            kids, parents = refarr(), refarr()
            for k, p in zip(kids, parents):
                inst[k]["parent"] = p if p >= 0 else None
                if p >= 0:
                    inst[p]["children"].append(k)
        elif name == b"END\x00":
            break
    return inst


def read_values(c, tid, n, sstr):
    if tid == 0x01:  # String
        out = []
        for _ in range(n):
            s = c.string()
            try:
                out.append(s.decode())
            except UnicodeDecodeError:
                out.append(None)
        return out
    if tid == 0x02:
        return [bool(x) for x in c.take(n)]
    if tid == 0x03:
        return [untransform_i32(x) for x in c.interleaved(n)]
    if tid == 0x04:
        return [untransform_f32(x) for x in c.interleaved(n)]
    if tid == 0x05:
        return [struct.unpack("<d", c.take(8))[0] for _ in range(n)]
    if tid == 0x0B:  # BrickColor
        return [struct.unpack(">I", x)[0] for x in c.interleaved(n)]
    if tid == 0x0C:  # Color3
        rr = [untransform_f32(x) for x in c.interleaved(n)]
        gg = [untransform_f32(x) for x in c.interleaved(n)]
        bb = [untransform_f32(x) for x in c.interleaved(n)]
        return [{"color3": [a, b, d]} for a, b, d in zip(rr, gg, bb)]
    if tid == 0x0E:  # Vector3
        xs = [untransform_f32(x) for x in c.interleaved(n)]
        ys = [untransform_f32(x) for x in c.interleaved(n)]
        zs = [untransform_f32(x) for x in c.interleaved(n)]
        return [{"v3": [a, b, d]} for a, b, d in zip(xs, ys, zs)]
    if tid in (0x10, 0x1E):  # CFrame, OptionalCFrame
        if tid == 0x1E:
            c.u8()  # inner type id (CFrame)
        rots = []
        for _ in range(n):
            rid = c.u8()
            if rid == 0:
                rots.append([c.f32() for _ in range(9)])
            else:
                rots.append(basic_rotation(rid))
        xs = [untransform_f32(x) for x in c.interleaved(n)]
        ys = [untransform_f32(x) for x in c.interleaved(n)]
        zs = [untransform_f32(x) for x in c.interleaved(n)]
        out = [{"cf": [a, b, d] + m} for a, b, d, m in zip(xs, ys, zs, rots)]
        if tid == 0x1E:
            c.u8()  # bool type id
            present = list(c.take(n))
            out = [v if p else None for v, p in zip(out, present)]
        return out
    if tid == 0x12:  # Enum
        return [{"enum": struct.unpack(">I", x)[0]} for x in c.interleaved(n)]
    if tid == 0x13:  # Referent
        acc, out = 0, []
        for v in [untransform_i32(x) for x in c.interleaved(n)]:
            acc += v
            out.append({"ref": acc if acc >= 0 else None})
        return out
    if tid == 0x1A:  # Color3uint8
        rr, gg, bb = c.take(n), c.take(n), c.take(n)
        return [{"color3": [a / 255, b / 255, d / 255]} for a, b, d in zip(rr, gg, bb)]
    if tid == 0x1C:  # SharedString index
        return [{"sstr": struct.unpack(">I", x)[0]} for x in c.interleaved(n)]
    if tid == 0x22:  # Content (newer files): type ids, then uri strings / object refs
        return None
    return None


KEEP = {
    "Name", "Size", "CFrame", "Color", "Transparency", "Reflectance", "Material", "Shape", "Anchored",
    "CanCollide", "MeshType", "MeshId", "TextureId", "TextureID", "Scale", "Offset", "VertexColor", "Texture",
    "Face", "ShirtTemplate", "PantsTemplate", "Graphic", "C0", "C1", "Part0", "Part1",
    "HeadColor3", "LeftArmColor3", "RightArmColor3", "LeftLegColor3", "RightLegColor3", "TorsoColor3",
    "AttachmentPoint", "RigType", "PrimaryPart", "InitialSize", "Enabled",
}


def lua_value(prop, v, ids):
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return repr(round(float(v), 6)) if isinstance(v, float) else str(v)
    if isinstance(v, str):
        return json.dumps(v)
    if isinstance(v, dict):
        if "v3" in v:
            return "Vector3.new(%s)" % ", ".join("%.6g" % x for x in v["v3"])
        if "color3" in v:
            return "Color3.new(%s)" % ", ".join("%.6g" % x for x in v["color3"])
        if "cf" in v:
            return "CFrame.new(%s)" % ", ".join("%.6g" % x for x in v["cf"])
        if "ref" in v:
            return "R[%d]" % ids[v["ref"]] if v["ref"] in ids else None
    return None


# binary files store some properties under their serialized names
RENAME = {"size": "Size", "Color3uint8": "Color", "shape": "Shape", "formFactorRaw": "FormFactor"}

ENUMS = {
    "Material": "Material", "Shape": "PartType", "MeshType": "MeshType", "Face": "NormalId",
    "RigType": "HumanoidRigType",
}


def to_luau(inst, root_name=None):
    order = []
    roots = [i for i, d in inst.items() if d["parent"] is None]

    def walk(i):
        order.append(i)
        for k in inst[i]["children"]:
            walk(k)
    for r in roots:
        walk(r)
    ids = {ref: n + 1 for n, ref in enumerate(order)}
    lines = ["--!nocheck", "-- rebuilt from .rbxm by tools/rbxm.py (scripts dropped). require(this)() -> the model",
             "return function()", "local R = {}"]
    skip = {"Script", "LocalScript", "ModuleScript"}
    mesh_parts = []
    for ref in order:
        d = inst[ref]
        cls = d["class"]
        if cls in skip:
            continue
        n = ids[ref]
        if cls == "MeshPart":
            mesh_parts.append(ref)
            lines.append(f"R[{n}] = Instance.new('Part')  -- MeshPart rebuilt as Part + FileMesh")
        else:
            lines.append(f"R[{n}] = Instance.new({json.dumps(cls)})")
    later = []
    for ref in order:
        d = inst[ref]
        if d["class"] in skip:
            continue
        n = ids[ref]
        p = d["props"]
        for k, v in list(p.items()):
            k = RENAME.get(k, k)
            if k not in KEEP or v is None:
                continue
            if d["class"] == "MeshPart" and k in ("MeshId", "TextureID", "InitialSize"):
                continue
            if k in ENUMS and isinstance(v, dict) and "enum" in v:
                lines.append(f"pcall(function() R[{n}].{k} = Enum.{ENUMS[k]}:FromValue({v['enum']}) end)")
                continue
            if k == "Name":
                lines.append(f"R[{n}].Name = {json.dumps(v)}")
                continue
            lv = lua_value(k, v, ids)
            if lv is None:
                continue
            if isinstance(v, dict) and "ref" in v:
                later.append(f"pcall(function() R[{n}].{k} = {lv} end)")
            else:
                lines.append(f"pcall(function() R[{n}].{k} = {lv} end)")
        if d["class"] == "MeshPart":
            mid, tid, isz, sz = p.get("MeshId"), p.get("TextureID"), p.get("InitialSize"), p.get("size") or p.get("Size")
            if isinstance(mid, str) and mid:
                sc = "Vector3.new(1,1,1)"
                if isz and sz and "v3" in isz and "v3" in sz:
                    sc = "Vector3.new(%s)" % ", ".join("%.6g" % (a / b if b else 1) for a, b in zip(sz["v3"], isz["v3"]))
                lines.append(f"do local m = Instance.new('SpecialMesh'); m.MeshType = Enum.MeshType.FileMesh; m.MeshId = {json.dumps(mid)}; "
                             f"m.TextureId = {json.dumps(tid or '')}; m.Scale = {sc}; m.Parent = R[{n}] end")
    lines += later
    for ref in order:
        d = inst[ref]
        if d["class"] in skip or d["parent"] is None or d["parent"] not in ids:
            continue
        lines.append(f"R[{ids[ref]}].Parent = R[{ids[d['parent']]}]")
    top = [ids[r] for r in roots if inst[r]["class"] not in skip]
    lines.append(f"return R[{top[0]}]")
    lines.append("end")
    return "\n".join(lines)


def dump(inst):
    def walk(i, depth):
        d = inst[i]
        p = d["props"]
        extra = []
        for k in ("Size", "MeshId", "TextureID", "Texture", "ShirtTemplate", "PantsTemplate", "MeshType"):
            if k in p and p[k] not in (None, ""):
                v = p[k]
                if isinstance(v, dict) and "v3" in v:
                    v = "(%s)" % ", ".join("%.2f" % x for x in v["v3"])
                elif isinstance(v, dict) and "enum" in v:
                    v = v["enum"]
                extra.append(f"{k}={v}")
        print("  " * depth + f"{p.get('Name', '?')} <{d['class']}> " + " ".join(extra))
        for k in d["children"]:
            walk(k, depth + 1)
    for i, d in inst.items():
        if d["parent"] is None:
            walk(i, 0)


if __name__ == "__main__":
    mode, path = sys.argv[1], sys.argv[2]
    tree = parse(path)
    if mode == "dump":
        dump(tree)
    else:
        Path(sys.argv[3]).write_text(to_luau(tree), encoding="utf-8")
        print("wrote", sys.argv[3])
