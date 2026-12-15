"""Writes studio/manifest.json so Studio can pull the kit and films from the local server.

    python tools/sync.py                 # refresh the manifest
    python tools/sync.py --serve         # refresh, then serve the project on http://127.0.0.1:8792

Studio side: run studio/sync.luau through the MCP execute_luau tool (it flips HttpEnabled on only for
the duration of the pull, then back to what it was).
"""
import http.server
import json
import sys
from functools import partial
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PORT = 8792


def manifest():
    files = []
    for p in sorted((ROOT / "studio" / "SkitKit").glob("*.luau")):
        files.append({"path": f"SkitKit/{p.name}", "name": p.stem, "folder": None})
    for p in sorted((ROOT / "studio" / "films").glob("*.luau")):
        files.append({"path": f"films/{p.name}", "name": p.stem, "folder": "Films"})
    for p in sorted((ROOT / "studio" / "rigs").glob("*.luau")):
        files.append({"path": f"rigs/{p.name}", "name": p.stem, "folder": "Rigs"})
    out = ROOT / "studio" / "manifest.json"
    out.write_text(json.dumps({"files": files}, indent=1))
    print(f"{len(files)} files -> {out}")


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()


if __name__ == "__main__":
    manifest()
    if "--serve" in sys.argv:
        handler = partial(Quiet, directory=str(ROOT))
        print(f"serving {ROOT} on http://127.0.0.1:{PORT}")
        http.server.ThreadingHTTPServer(("127.0.0.1", PORT), handler).serve_forever()
