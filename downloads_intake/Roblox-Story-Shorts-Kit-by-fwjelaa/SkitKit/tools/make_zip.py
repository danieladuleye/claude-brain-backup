"""Packages the kit for handing over.

    python tools/make_zip.py [out.zip]     (default: Desktop/Roblox-Story-Shorts-Kit-by-fwjelaa.zip)

Leaves out the reference videos (refs/), test output, captures and intermediate files.
"""
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TOP = "SkitKit"

INCLUDE = [
    "SETUP.md", "README.md", "GUIDE.md", "CLAUDE.md", ".claude", "setup", "docs", "studio", "tools", "assets",
    "research/BREAKDOWN.md", "research/sheets", "research/strips",
]
FILM_KEEP = {"script.txt", "voice.wav", "words.json", "shots.json"}
OUT_KEEP_SUFFIX = ("_final.mp4", "stills.png", "final_sheet.png")
SKIP_PARTS = {"__pycache__", "tests"}


def files():
    for item in INCLUDE:
        p = ROOT / item
        if p.is_file():
            yield p
        elif p.is_dir():
            for f in sorted(p.rglob("*")):
                if f.is_file() and not (set(f.relative_to(ROOT).parts) & SKIP_PARTS):
                    yield f
    for film in sorted((ROOT / "films").iterdir()):
        if not film.is_dir():
            continue
        for f in sorted(film.iterdir()):
            if f.is_file() and f.name in FILM_KEEP:
                yield f
        out = film / "out"
        if out.is_dir():
            for f in sorted(out.iterdir()):
                if f.name.endswith(OUT_KEEP_SUFFIX):
                    yield f


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path.home() / "Desktop" / "Roblox-Story-Shorts-Kit-by-fwjelaa.zip"
    n, size = 0, 0
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for f in files():
            arc = f"{TOP}/{f.relative_to(ROOT).as_posix()}"
            z.write(f, arc)
            n += 1
            size += f.stat().st_size
    print(f"{out}: {n} files, {size / 1e6:.1f} MB before compression, {out.stat().st_size / 1e6:.1f} MB zipped")


if __name__ == "__main__":
    main()
