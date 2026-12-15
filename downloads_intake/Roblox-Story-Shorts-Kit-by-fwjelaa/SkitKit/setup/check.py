"""SkitKit health check: is everything installed and connected?

    py C:\\SkitKit\\setup\\check.py

Prints one line per item, OK or FIX with what to do. Exit code 0 when everything passes.
"""
import importlib
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
results = []


def check(name, ok, fix=""):
    results.append((name, ok, fix))


def ffmpeg_info():
    exe = shutil.which("ffmpeg")
    if not exe:
        return 0, False
    try:
        first = subprocess.run([exe, "-version"], capture_output=True, text=True, timeout=20).stdout.splitlines()[0]
        major = int("".join(ch for ch in first.split("version", 1)[1].strip().lstrip("n").split(".")[0] if ch.isdigit()) or 0)
        filters = subprocess.run([exe, "-hide_banner", "-filters"], capture_output=True, text=True, timeout=20).stdout
        return major, "gfxcapture" in filters
    except Exception:
        return 0, False


def main():
    check("Windows", platform.system() == "Windows", "SkitKit's recorder needs Windows 10 or 11")
    check(f"Python {sys.version_info.major}.{sys.version_info.minor}", sys.version_info >= (3, 10),
          "install Python 3.10+ from python.org")
    for mod, pkg in [("numpy", "numpy"), ("PIL", "pillow"), ("faster_whisper", "faster-whisper"), ("edge_tts", "edge-tts")]:
        try:
            importlib.import_module(mod)
            check(f"package {pkg}", True)
        except Exception:
            check(f"package {pkg}", False, f"py -m pip install {pkg}")
    major, gfx = ffmpeg_info()
    check(f"FFmpeg {major or 'missing'}", major >= 8, "winget install Gyan.FFmpeg, then open a new window")
    check("FFmpeg window capture (gfxcapture)", gfx, "needs FFmpeg 8 or newer")
    roblox = Path(os.environ.get("LOCALAPPDATA", "")) / "Roblox"
    switch_on = False
    for f in (roblox / "AssistantSettings").glob("*.json"):
        try:
            switch_on |= json.loads(f.read_text(encoding="utf-8-sig")).get("mcp-server", {}).get("enabled") is True
        except Exception:
            pass
    check("Roblox Studio MCP switch on", switch_on,
          "open Roblox Studio once and log in, close it, then run setup\\setup.ps1 again")
    check("Roblox Studio connector (mcp.bat)", (roblox / "mcp.bat").exists(),
          "close Roblox Studio, then run setup\\setup.ps1 again")
    cfg = Path.home() / ".claude.json"
    connected = False
    if cfg.exists():
        try:
            data = json.loads(cfg.read_text(encoding="utf-8"))
            connected = "Roblox_Studio" in data.get("mcpServers", {}) or any(
                "Roblox_Studio" in (p or {}).get("mcpServers", {}) for p in data.get("projects", {}).values())
        except Exception:
            pass
    check("Roblox Studio connected to Claude Code", connected, "run setup\\setup.ps1 again")
    check("SkitKit skill", (KIT / ".claude" / "skills" / "roblox-story-shorts" / "SKILL.md").exists(),
          "the kit folder is incomplete: unzip it again")
    check("SkitKit commands", (KIT / ".claude" / "commands" / "make-short.md").exists(),
          "the kit folder is incomplete: unzip it again")

    width = max(len(n) for n, _, _ in results) + 2
    for name, ok, fix in results:
        print(f"  {'OK ' if ok else 'FIX'}  {name.ljust(width)}{'' if ok else '-> ' + fix}")
    bad = [r for r in results if not r[1]]
    print("\nAll good. Restart the Claude app, open this folder, open Roblox Studio, type /skitkit-start"
          if not bad else f"\n{len(bad)} thing(s) to fix (see FIX lines above).")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
