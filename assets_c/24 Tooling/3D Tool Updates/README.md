# Blender and Roblox MCP update downloads

Set up November 15, 2026 for Daniel. This is a native Windows user-level scheduled task, so it does not need Codex to be open. It never closes/restarts Blender or Studio, changes a scene, changes MCP configuration, installs a competing bridge, or replaces an active executable.

## Automatic behavior

Task name: **Daniel 3D Tool Update Downloads**.

- Runs daily at **04:30 in Windows local time**, and when Eriol signs in. The current Windows zone is Alberta Standard Time.
- Uses Eriol's interactive login with limited privileges. If the machine/user session is unavailable, `StartWhenAvailable` catches up later; network is required. It does not wake a sleeping computer.
- Runs `check_updates.py` directly with the existing Python 3.14 `pythonw.exe` runtime, which creates no console window. `run_updates.ps1` is an optional hidden manual runner, not the scheduled action.
- Finds the latest numbered stable Windows x64 portable Blender ZIP on the official release server. Alpha, beta and release-candidate filenames are excluded.
- Downloads it to `cache/blender/<version>/` and checks its SHA-256 against the official release checksum file. Rechecks an existing cached archive rather than downloading it again.
- Reads the already-configured Roblox MCP entry, downloads the latest stable `@chrrxs/robloxstudio-mcp` package from npm, and verifies npm's SHA-512 integrity. It stages the archive without executing it.
- Writes `status.json` and a dated JSON result in `logs`. Any component failure is recorded and returns a nonzero task result. Concurrent checks are prevented with a lock.
- Preserves previous cached versions for rollback/reference; no automatic deletion is performed.

## Existing Roblox update ownership

The official `Roblox_Studio` configuration uses `%LOCALAPPDATA%\Roblox\mcp.bat`. This is Roblox Studio's built-in MCP and is delivered with Studio updates. Roblox's own update flow saves/closes the place before update/restart; this task does not bypass it or install the archived standalone Rust server.

The third-party `robloxstudio` entry already uses `npx -y @chrrxs/robloxstudio-mcp@latest --auto-install-plugin`. On a fresh MCP launch, its existing setup resolves the latest package and manages its matching plugin. This task adds a verified download cache, without replacing the current server/plugin or rewriting that configuration. Studio/client restart may still be needed to activate a new plugin/server version.

The separate local Blender MCP server is a source checkout at `C:\Users\Eriol\.codex\mcp\blender-mcp-server`; it is not automatically overwritten. Changing it without reviewing local changes and bridge compatibility would risk the active workflow.

## Verified first run

- Current open Blender: **4.5.4**, `C:\Program Files\Blender Foundation\Blender 4.5\blender.exe`.
- Latest stable found in the official release index: **Blender 5.3.0**.
- Downloaded `cache/blender/5.3.0/blender-5.3.0-windows-x64.zip` and verified official SHA-256 `3ac567a63d59d9934f7b9213bfb27ba05760e1fb366f8f55c381573ec3eabfa8`.
- Downloaded and verified **RobloxStudio MCP 3.5.0** (`cache/robloxstudio-mcp/3.5.0/robloxstudio-mcp-3.5.0.tgz`) against npm's SHA-512 integrity field.
- `python -m py_compile check_updates.py` passed.
- Seven meaningful tests passed: numeric version ordering, host restriction, verified commit/reuse, bad checksum cleanup, corrupted-cache preservation, truncated download handling and metadata-only mode.
- The task was registered and invoked directly for an end-to-end scheduler check. See its current last result and `status.json`; do not confuse a registration receipt with successful execution.

Blender 5.3.0 is **downloaded/staged**, not installed or selected for the active scene. The current Blender/MCP installation remains available. A later compatibility check can open the portable version side by side without overwriting 4.5.4 or migrating the working file automatically.

## Files and operations

- `check_updates.py`: complete update discovery, download, checksum and result/log implementation.
- `run_updates.ps1`: optional hidden manual runner.
- `test_updates.py`: isolated fixture tests; does not execute downloaded packages.
- `scheduled-task.xml`: exported task definition for review/recovery.
- `status.json`: latest check/download result.
- `logs/`: dated receipts.
- `cache/`: verified archives, organized by version.

To run now, run `python check_updates.py` from this folder, or start the named task in Windows Task Scheduler. For metadata-only inspection, use `python check_updates.py --check-only`. Disable the named task in Task Scheduler to pause it; no MCP configuration rollback is needed because the setup did not change it. Cached artifacts are never automatically launched.

## Primary sources

- [Blender official releases](https://www.blender.org/releases/) and [download index](https://download.blender.org/release/).
- [Blender 5.3 release files](https://download.blender.org/release/Blender5.3/) and [official checksum list](https://download.blender.org/release/Blender5.3/blender-5.3.0.sha256).
- [Roblox built-in MCP setup](https://create.roblox.com/docs/studio/mcp).
- [Roblox Studio update behavior](https://create.roblox.com/docs/studio/setup).
- [RobloxStudio MCP maintainer setup/update instructions](https://github.com/Chrrxs/robloxstudio-mcp).
- [npm package metadata](https://registry.npmjs.org/@chrrxs%2frobloxstudio-mcp/latest).
