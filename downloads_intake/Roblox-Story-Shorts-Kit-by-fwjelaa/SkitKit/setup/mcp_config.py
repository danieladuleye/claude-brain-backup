"""Connects Roblox Studio to Claude Code. Used by setup.ps1.

    py setup/mcp_config.py --studio   turn on Studio's MCP server switch and create its connector (mcp.bat)
    py setup/mcp_config.py --claude   add the Roblox_Studio server to %USERPROFILE%\\.claude.json

--studio edits Studio's own settings file %LOCALAPPDATA%\\Roblox\\AssistantSettings\\<account>.json
("mcp-server": {"enabled": true}), the same thing the switch in Studio does. Studio must be closed, and
must have been opened and logged in once (that's when it creates the file). Backups are made first.
--claude is only needed when the `claude` command line isn't installed (desktop app only).
SKITKIT_ROBLOX_DIR / SKITKIT_HOME override the folders (for testing).
"""
import json
import os
import shutil
import sys
from pathlib import Path

ENTRY = {"type": "stdio", "command": "cmd.exe", "args": ["/c", "cd /d %LOCALAPPDATA%\\Roblox && .\\mcp.bat"]}

# Roblox's own mcp.bat looks the current Studio version up in the registry; this is that lookup on its own,
# so it keeps working after Studio updates.
MCP_BAT = """@echo off
for /f "tokens=2*" %%A in ('reg query HKEY_CURRENT_USER\\Software\\Roblox\\RobloxStudio /v ContentFolder') do (
"%%B/..\\StudioMCP.exe" %*
)
"""


def roblox_dir():
    return Path(os.environ.get("SKITKIT_ROBLOX_DIR") or Path(os.environ.get("LOCALAPPDATA", "")) / "Roblox")


def backup(path):
    b = path.with_name(path.name + ".skitkit-backup")
    if not b.exists():
        shutil.copyfile(path, b)


def studio():
    rd = roblox_dir()
    files = sorted((rd / "AssistantSettings").glob("*.json"))
    if not files:
        print("  !!   Roblox Studio hasn't been opened and logged in on this PC yet.")
        print("       Open Roblox Studio once, log in, close it, then run setup again.")
        return 1
    changed = 0
    for f in files:
        try:
            data = json.loads(f.read_text(encoding="utf-8-sig") or "{}")
        except json.JSONDecodeError:
            print(f"  !!   couldn't read {f.name}, skipped")
            continue
        srv = data.get("mcp-server")
        if isinstance(srv, dict) and srv.get("enabled") is True:
            continue
        backup(f)
        data["mcp-server"] = dict(srv or {}, enabled=True)
        f.write_text(json.dumps(data, indent=4), encoding="utf-8")
        changed += 1
    print(f"  OK   Studio MCP switch turned on ({changed} account file(s) changed)" if changed
          else "  OK   Studio MCP switch already on")
    bat = rd / "mcp.bat"
    if bat.exists():
        print("  OK   Studio connector (mcp.bat) already there")
    else:
        bat.write_text(MCP_BAT, encoding="ascii")
        print("  OK   Studio connector (mcp.bat) created")
    return 0


def claude():
    home = Path(os.environ.get("SKITKIT_HOME") or Path.home())
    path = home / ".claude.json"
    data = {}
    if path.exists():
        data = json.loads(path.read_text(encoding="utf-8"))
    servers = data.setdefault("mcpServers", {})
    if "Roblox_Studio" in servers:
        print("  OK   Claude already connected to Studio")
        return 0
    note = ""
    if path.exists():
        backup(path)
        note = " (backup: .claude.json.skitkit-backup)"
    servers["Roblox_Studio"] = ENTRY
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")
    print(f"  OK   Claude connected to Studio{note}. Restart the Claude app to load it.")
    return 0


if __name__ == "__main__":
    args = set(sys.argv[1:]) or {"--claude"}
    code = 0
    if "--studio" in args:
        code |= studio()
    if "--claude" in args:
        code |= claude()
    sys.exit(code)
