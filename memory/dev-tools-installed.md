---
name: dev-tools-installed
description: "Dev tools installed: luau-lsp, Context7, ccstatusline, Ollama (4 models), Open WebUI, uv, ComfyUI+nodes, Real-ESRGAN, 7 Roblox libs - with exact paths and how to use them."
metadata:
  node_type: memory
  type: reference
  originSessionId: 974bc14a-07f1-4b88-b605-024723f71524
  modified: 2026-12-05T04:08:14.467Z
---

Added 2026-11-01 at Daniel's request.

- **lune 0.10.5** (already on disk, 2026-11-14): run it directly as `~/.rokit/tool-storage/lune-org/lune/0.10.5/lune.exe run file.luau`. The `~/.rokit/bin/lune.exe` shim errors without a project manifest. `require("@lune/roblox")` gives the real CFrame and Vector3 maths, so Roblox modules run offline: load their source with `@lune/luau` `load` and a custom environment that shims `game:GetService`, TweenService easing and `Enum`. Used for the viewmodel harness (`Presents Game\ViewmodelTools\round9\vm.luau`). Trap: its `ToAxisAngle` can return angles above pi.
- **luau-lsp 1.70.1** (rokit global): `~/.rokit/bin/luau-lsp analyze --defs=$HOME/.luau-lsp/globalTypes.d.luau file.luau`. Roblox types are a snapshot from the repo's main branch, so re-download when APIs change. Scripts must be on disk first; dump Studio source to a temp file. Add `--!strict` to catch wrong property names. Reinforces [[lua-scope-and-rename-law]].
- **Context7** MCP (user scope), pinned `@upstash/context7-mcp@4.4.4`. Library names in queries go to Upstash's servers, so never send secrets or private code. Creator Hub stays the source of truth for Roblox APIs.
- **ccstatusline** pinned `ccstatusline@2.2.33` in `~/.claude/settings.json`; config at `~/.config/ccstatusline/settings.json`. It runs in the terminal `claude` CLI; it may not appear in the desktop app.
- In Git Bash, prefix `claude mcp add` with `MSYS_NO_PATHCONV=1` or `/c` becomes `C:/`. In PowerShell, `claude.ps1` eats `--`.

Added 2026-12-04:
- **Ollama local models:** gemma4-e4b-heretic (5.3GB, fast uncensored), gemma4-12b-heretic (7.4GB, smarter uncensored), qwen2.5-coder:14b (9.0GB, best local coder), deepseek-coder-v2:16b (8.9GB, code+reasoning). Run with `ollama run <model>`. Ollama starts with Windows.
- **Open WebUI** (pending install): ChatGPT-like interface for Ollama at localhost:8080. Python 3.12 venv at `D:\Tools\open-webui-env`. Launch with `D:\Tools\start-open-webui.bat`.
- **uv 0.13.13**: fast Python environment manager, installed via winget. Manages Python versions and venvs.
- **youtube-transcript-api**: Python package for pulling YouTube captions without downloading video.
- **ComfyUI** at `D:\ComfyUI` with custom nodes: ComfyUI-Manager, comfyui_controlnet_aux, ComfyUI_IPAdapter_plus. Needs PyTorch installed before it can run.
- **Real-ESRGAN** at `D:\Assets\06 Libraries\Real-ESRGAN`: 4x image upscaler.
- **Roblox libraries** at `D:\Assets\06 Libraries\Roblox\`: ByteNet, ProfileStore, react-lua, luau-math, Blink, Cmdr, Fusion.
