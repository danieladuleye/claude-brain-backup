import os, re

BASE_DIR = r"<USER_HOME>\.gemini\antigravity\scratch\BoxingSuiteV2"
with open(os.path.join(BASE_DIR, "BoxingClipData.luau"), "r", encoding="utf-8") as f:
    src = f.read()

# Extract clip blocks cleanly
blocks = re.findall(r"\t\t\{\n.*?\n\t\t\},", src, flags=re.S)
assert len(blocks) == 21, f"Expected 21 clip blocks, got {len(blocks)}"

def write_part(filename, mod_name, sub_blocks):
    lines = [
        "--!strict",
        f"-- Boxing Suite V2 Packed 60 FPS Real-MoCap Clip Data ({mod_name}).",
        "-- Sources: OSU ACCAD Male2 (CC BY 3.0) + CMU MoCap 90_16 (Public Domain).",
        "",
        f"local {mod_name} = {{",
        "\tFPS = 60,",
        "\tCLIPS = {",
    ]
    lines.extend(sub_blocks)
    lines.append("\t},")
    lines.append("}")
    lines.append(f"return {mod_name}")
    p = os.path.join(BASE_DIR, filename)
    with open(p, "w", encoding="utf-8") as out:
        out.write("\n".join(lines) + "\n")
    print(f"Wrote {filename}: {len(sub_blocks)} clips, {os.path.getsize(p)/1024:.1f} KB")

write_part("BoxingClipDataA.luau", "BoxingClipDataA", blocks[:11])
write_part("BoxingClipDataB.luau", "BoxingClipDataB", blocks[11:])
