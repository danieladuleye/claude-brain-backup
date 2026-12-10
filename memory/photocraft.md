---
name: photocraft
description: "PhotoCraft (open-source Photoshop clone in Rust) installed portable at C:\\Users\\Eriol\\Tools\\PhotoCraft; headless CLI renders PSDs with layer effects, has an MCP server."
metadata:
  node_type: memory
  type: reference
  originSessionId: ed1acb49-7950-4c5e-a858-ab5b53268d33
  modified: 2026-11-26T02:52:19.555Z
---

Installed 2026-11-25 at Daniel's request as his Photoshop alternative: `C:\Users\Eriol\Tools\PhotoCraft` (portable v0.24.0-rc.2 from github.com/storytold/photocraft; 81k stars, Apache/MIT, signed releases, SHA256 verified). Early alpha.

- `photocraft.exe` is the app. `photocraft-cli.exe` is headless: `convert`, `info`, `run --cmd <command> --params <json>`, `batch`, `commands` (500+ command registry), and `mcp` (an MCP server on stdio, headless or bridged to the open app once enabled in ArtCraft Launcher › Settings › AI agents).
- Big PSDs need `--approve-high-memory`. His 320-layer `Buttons.psd` (now `D:\Assets\04 Asset Library\UI and Icons\Buttons.psd`) rendered in about a minute with layer effects intact, so this **replaces the Photopea bridge** for flattening PSDs ([[button-pack-psd]]). Missing fonts (Rajdhani, Comic Neue Angular) fall back, so install those for exact text.

**2026-11-26:** registered as a user-scope MCP server (`claude mcp add --scope user photocraft -- ...photocraft-cli.exe mcp`), and `claude mcp list` shows it connected. Its tools load in new sessions. When the PhotoCraft window is open, the MCP bridges to it if Daniel enables ArtCraft Launcher > Settings > AI agents; otherwise it runs headless.
