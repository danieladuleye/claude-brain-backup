"""Download verified Blender and existing Roblox MCP updates without replacing live tools."""

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import tomllib
import urllib.parse
import urllib.request


ROOT = Path(__file__).resolve().parent
CACHE = ROOT / "cache"
ALLOWED_HOSTS = {"download.blender.org", "registry.npmjs.org"}
USER_AGENT = "Daniel-3D-Tool-Updates/1.0"


def request(url):
    parsed = urllib.parse.urlparse(url)
    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
        raise ValueError(f"Update URL is outside the official source allowlist: {url}")
    response = urllib.request.urlopen(
        urllib.request.Request(url, headers={"User-Agent": USER_AGENT}), timeout=45
    )
    final = urllib.parse.urlparse(response.url)
    if final.scheme != "https" or final.hostname not in ALLOWED_HOSTS:
        response.close()
        raise ValueError(f"Update redirected outside the source allowlist: {response.url}")
    return response


def read_text(url):
    with request(url) as response:
        data = response.read(4_000_001)
    if len(data) > 4_000_000:
        raise ValueError(f"Update metadata is unexpectedly large: {url}")
    return data.decode("utf-8")


def version_tuple(value):
    return tuple(int(part) for part in value.split("."))


def file_hash(path, algorithm):
    digest = hashlib.new(algorithm)
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.digest()


def download_verified(url, destination, algorithm, expected, check_only):
    if destination.exists():
        if file_hash(destination, algorithm) == expected:
            return "already-cached-and-verified"
        raise ValueError(f"Cached file failed {algorithm}; preserved for inspection: {destination}")
    if check_only:
        return "available-not-downloaded"
    destination.parent.mkdir(parents=True, exist_ok=True)
    partial = destination.with_suffix(destination.suffix + ".part")
    digest = hashlib.new(algorithm)
    received = 0
    try:
        with request(url) as response, partial.open("wb") as output:
            declared_size = int(response.headers.get("Content-Length", "0"))
            if declared_size > 2_000_000_000:
                raise ValueError(f"Update exceeds the 2 GB download limit: {url}")
            while block := response.read(1024 * 1024):
                received += len(block)
                if received > 2_000_000_000:
                    raise ValueError(f"Update exceeded the 2 GB download limit: {url}")
                digest.update(block)
                output.write(block)
            if declared_size and declared_size != received:
                raise ValueError(f"Incomplete download: expected {declared_size} bytes, received {received}")
        if digest.digest() != expected:
            raise ValueError(f"Downloaded file failed {algorithm}: {partial}")
        partial.replace(destination)
    except Exception:
        if partial.exists():
            partial.unlink()
        raise
    return "downloaded-and-verified"


def blender_update(check_only):
    base = "https://download.blender.org/release/"
    index = read_text(base)
    series = re.findall(r'href="Blender(\d+\.\d+)/"', index)
    if not series:
        raise ValueError("Official Blender release index did not contain version directories")
    candidates = []
    for branch in sorted(set(series), key=version_tuple, reverse=True)[:4]:
        url = base + "Blender" + branch + "/"
        listing = read_text(url)
        for version in re.findall(r'href="blender-(\d+\.\d+\.\d+)-windows-x64\.zip"', listing):
            candidates.append((version_tuple(version), version, url))
    if not candidates:
        raise ValueError("No stable Windows x64 portable Blender release found")
    _, version, folder = max(candidates)
    filename = f"blender-{version}-windows-x64.zip"
    checksum_url = folder + f"blender-{version}.sha256"
    checksums = read_text(checksum_url)
    expected = None
    for line in checksums.splitlines():
        match = re.fullmatch(r"([a-fA-F0-9]{64})\s+\*?(.+)", line.strip())
        if match and match.group(2) == filename:
            expected = bytes.fromhex(match.group(1))
            break
    if expected is None:
        raise ValueError(f"Official checksum list does not contain {filename}")
    destination = CACHE / "blender" / version / filename
    status = download_verified(folder + filename, destination, "sha256", expected, check_only)
    return {
        "version": version,
        "status": status,
        "file": str(destination),
        "source": folder + filename,
        "checksum_source": checksum_url,
        "sha256": expected.hex(),
        "activation": "Portable ZIP staged only. Existing installation, open process, preferences and MCP are unchanged.",
    }


def roblox_update(check_only):
    config_file = Path(os.environ.get("USERPROFILE", str(Path.home()))) / ".codex" / "config.toml"
    config = tomllib.loads(config_file.read_text(encoding="utf-8"))
    servers = config.get("mcp_servers", {})
    official = servers.get("Roblox_Studio", {})
    third_party = servers.get("robloxstudio", {})
    args = third_party.get("args", [])
    expected_package = "@chrrxs/robloxstudio-mcp@latest"
    if expected_package not in args:
        raise ValueError("Existing robloxstudio MCP no longer uses the reviewed @chrrxs latest entry; update policy needs review")
    metadata_url = "https://registry.npmjs.org/@chrrxs%2frobloxstudio-mcp/latest"
    package = json.loads(read_text(metadata_url))
    version = package["version"]
    if not re.fullmatch(r"\d+\.\d+\.\d+", version):
        raise ValueError(f"Latest Roblox MCP is not a stable semantic version: {version}")
    distribution = package["dist"]
    integrity = distribution.get("integrity", "")
    if not integrity.startswith("sha512-"):
        raise ValueError("npm did not publish the required SHA-512 integrity for Roblox MCP")
    expected = base64.b64decode(integrity[7:], validate=True)
    destination = CACHE / "robloxstudio-mcp" / version / f"robloxstudio-mcp-{version}.tgz"
    status = download_verified(distribution["tarball"], destination, "sha512", expected, check_only)
    local_app_data = Path(os.environ["LOCALAPPDATA"])
    official_launcher = local_app_data / "Roblox" / "mcp.bat"
    return {
        "official_builtin_configured": bool(official),
        "official_launcher_exists": official_launcher.is_file(),
        "official_update_owner": "Roblox Studio. The built-in MCP ships with Studio updates; do not install the archived Rust server.",
        "third_party_version": version,
        "third_party_status": status,
        "file": str(destination),
        "source": distribution["tarball"],
        "integrity": integrity,
        "activation": "Existing npx @latest --auto-install-plugin updates on a fresh MCP launch. No running process or plugin file is replaced by this checker.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check-only", action="store_true", help="Check metadata and existing cache without downloading packages")
    arguments = parser.parse_args()
    ROOT.mkdir(parents=True, exist_ok=True)
    lock_file = ROOT / "update.lock"
    with lock_file.open("a+b") as lock:
        import msvcrt
        lock.seek(0)
        if not lock.read(1):
            lock.write(b"0")
            lock.flush()
        lock.seek(0)
        try:
            msvcrt.locking(lock.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as error:
            raise RuntimeError("Another tool-update check is already running") from error
        result = {"checked_utc": dt.datetime.now(dt.timezone.utc).isoformat(), "check_only": arguments.check_only, "updates": {}, "errors": []}
        for name, operation in (("blender", blender_update), ("roblox_mcp", roblox_update)):
            try:
                result["updates"][name] = operation(arguments.check_only)
            except Exception as error:
                result["errors"].append({"component": name, "error": f"{type(error).__name__}: {error}"})
        serialized = json.dumps(result, indent=2)
        temporary = ROOT / "status.json.tmp"
        temporary.write_text(serialized + "\n", encoding="utf-8")
        temporary.replace(ROOT / "status.json")
        logs = ROOT / "logs"
        logs.mkdir(exist_ok=True)
        log_name = dt.datetime.now(dt.timezone.utc).strftime("%Y%m%dT%H%M%SZ") + ("-check" if arguments.check_only else "-download") + ".json"
        (logs / log_name).write_text(serialized + "\n", encoding="utf-8")
        print(serialized)
        return 1 if result["errors"] else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception as failure:
        print(f"Tool updater failed: {type(failure).__name__}: {failure}", file=sys.stderr)
        sys.exit(1)
