"""
Packs Blender-exported glove_mesh_v2.json into a compact Luau ModuleScript (`GloveMeshData.luau`).
Binary layout per sub-mesh (little-endian, Base64-encoded):
  uint16 nVerts, uint16 nTris
  nVerts * (int16 vx, int16 vy, int16 vz)  [scale 16384 -> +/-2.0 studs, 0.00006 stud precision!]
  nVerts * (uint8 r, uint8 g, uint8 b)
  nTris  * (uint16 i0, uint16 i1, uint16 i2)  [0-based vertex indices]
"""
import os, json, struct, base64

IN_JSON = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\blender_gloves\glove_mesh_v2.json"
OUT_LUA = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2\GloveMeshData.luau"

with open(IN_JSON, "r", encoding="utf-8") as f:
    data = json.load(f)

def pack_part(part):
    verts = part["verts"]
    cols = part["colors"]
    tris = part["tris"]
    buf = bytearray()
    buf += struct.pack("<HH", len(verts), len(tris))
    for vx, vy, vz in verts:
        buf += struct.pack(
            "<hhh",
            max(-32767, min(32767, int(round(vx * 16384.0)))),
            max(-32767, min(32767, int(round(vy * 16384.0)))),
            max(-32767, min(32767, int(round(vz * 16384.0)))),
        )
    for r, g, b in cols:
        buf += struct.pack("<BBB", r, g, b)
    for i0, i1, i2 in tris:
        buf += struct.pack("<HHH", i0, i1, i2)
    return base64.b64encode(bytes(buf)).decode("ascii"), len(verts), len(tris)

lines = [
    "--!strict",
    "-- Blender 4.5.4 LTS sculpted Pro 10oz Boxing Glove binary mesh payload.",
    "-- Reconstructed natively in Studio via AssetService:CreateEditableMesh + CreateDataModelContentAsync.",
    "local GloveMeshData = {",
    "\tSCALE_INV = 1 / 16384,",
    "\tPARTS = {",
]

total = 0
for key, label in [
    ("Glove_LeatherShell", "LeatherShell"),
    ("Glove_LacesAndTrim", "LacesAndTrim"),
    ("Glove_BrassEyelets", "BrassEyelets"),
]:
    b64, nv, nt = pack_part(data[key])
    total += len(b64)
    print(f"  {label:14s}: {nv:4d} verts | {nt:4d} tris | {len(b64)/1024:5.1f} KB b64")
    lines.append(f'\t\t{label} = "{b64}",')

lines += ["\t},", "}", "return GloveMeshData"]
with open(OUT_LUA, "w", encoding="utf-8") as f:
    f.write("\n".join(lines) + "\n")
print(f"Wrote {OUT_LUA} ({os.path.getsize(OUT_LUA)/1024:.1f} KB total)")
