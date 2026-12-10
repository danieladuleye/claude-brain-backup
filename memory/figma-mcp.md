---
name: figma-mcp
description: "The Figma MCP at C:\\Users\\Eriol\\figma-mcp - built 2026-08-22, mirrors the Roblox Studio bridge; the plugin must be open, and the port-3056 hub election."
metadata: 
  node_type: memory
  type: project
  originSessionId: ae038b41-0a8e-4b47-a23c-e8e6b0bd84ad
  modified: 2026-08-22T16:17:43.604Z
---

Built 2026-08-22. Lets Claude Code, Codex and ChatGPT build **inside** Figma.
Full docs in `C:\Users\Eriol\figma-mcp\README.md`; this is only what is not
obvious from reading the code.

**Why a plugin and not the API.** Figma's REST API and the official Dev Mode MCP
are both read-only — neither can create a single node. The Plugin API is the
only write path, which is why this has the same shape as [[studio-mcp-reconnect]]:
work happens inside a plugin, the server just brokers. Free plan is fine for the
plugin path; only the official Dev Mode MCP needs a paid seat.

**The plugin must be open.** Figma desktop → Plugins → Development → MCP Bridge,
every session. Closing that little window is the same as closing Studio. Same
law as the Roblox bridge.

**Port 3056 hub election.** Whichever process grabs the port owns the plugin
connection; the others forward to it over `/rpc`. So Claude, Codex and the
ChatGPT tunnel can all drive one open Figma, in any start order, with no
coordination. No separate server to launch for Claude/Codex.

**The token trap.** `start-chatgpt.ps1` generates `config.json` on first run,
which sets a token. Claude Code and Codex read that file at spawn, so they must
be **restarted** afterwards or every call 401s.

**MCP servers only load at session start.** Registering it does not make the
tools appear in the session you registered it from — restart first.

Tests: `npm test` in that folder. `smoke.js` fakes the plugin and drives both
transports; `plugin-logic.js` runs `plugin/code.js` against a stubbed Figma API.
Neither can prove the real Figma API agrees — only Figma can.

**Drops (2026-11-25, unconfirmed cause):** the plugin showed "Connected" in Figma, but the hub's `/health` flipped to `connected:false` (the plugin hadn't polled for over 45 s) between calls, and stayed false for over 2 minutes. Likely cause: Figma throttles the plugin while its window is in the background or minimised. Fix: keep Figma in front during a build. Retry loop: poll `/health` until connected, then `node call.js create_nodes "<json>"`.

**Bridge gotchas (2026-11-25):**
- `move_nodes` ignores `index` unless `parentId` is also passed, and the index uses Figma's order (0 = bottom).
- `set_properties` can't add a LAYER_BLUR, because the normaliser adds `blendMode` and Figma rejects it. Blur the image first in PIL instead.
- An image tile needs its imageHash, which the bridge doesn't expose. Import a pre-tiled PNG, or clone the imported rectangle.
- New frames placed far off-canvas (x 8000) are invisible to Daniel until he selects the frame and presses Shift+2.

**Added 2026-11-25:**
- **Autosave:** 20 s after the last edit through the bridge (at most once every 3 min), the hub saves a named version in Figma's history ("Bridge autosave ...") and a page JSON snapshot to `figma-mcp\autosave` (keeps 40). `save_version` is also a tool. `FIGMA_MCP_AUTOSAVE=0` turns it off (the smoke test uses this).
- The plugin polls from a Web Worker with a 40 s abort. The hub logs stalls to `poll-gaps.log`, and they show Figma still pauses the plugin while hidden. The desktop shortcut "Figma (Claude bridge)" adds Chromium's no-throttling switches; that it fixes the stalls is unverified.
- **Big specs:** post them to `http://127.0.0.1:3056/mcp` with curl `--data-binary @file`. Windows caps command-line arguments at about 32 KB.
- **Recipe:** `figma-mcp\recipes\stud_shop.py` generates the stud Shop (expanded, or the in-game view with a scrollbar). It has the shine-strip maths and a padding/overlap check that rejects bad layouts. Daniel's rules: no images or icons on frames for now, no stud texture, VIP is gold, and children never leave their face's padding.
- Backups of the pre-change files are in `figma-mcp\backup-2026-11-25`.

**Daniel's verdict on the first stud Shop (2026-11-25): "10/10 for ur first time", plus these rules for next time:**
- **One shine strip only,** built as its own separate, universal object outside the blocks, because it gets scripted to slide across for the shine effect. No baked-in pairs per block.
- **Design for Studio:** no fake scrollbars or anything Studio already provides; use a ScrollingFrame there. Each frame and button must stay a separate, editable part, so animations can target it. Export with `export_roblox` (it writes separate instances), never as one flattened image.

**2026-11-26:**
- **The plugin's job queue blocked:** `figma.saveVersionHistoryAsync` never settled while Figma was hidden. Jobs run one at a time, so everything after it timed out.
  - Fixed: each job now has a deadline (`withDeadline` in `plugin/code.js`), and the hub skips version saves while the plugin reports `hidden`.
  - **The plugin must be reopened** before the fixed `bridge.js` loads.
- `figcall.js <tool> <args.json> [secs] [out]` calls the hub's `/rpc` with a long timeout and no length limit on the arguments.
- Designs also go straight to Studio: `recipes/spec2luau.py` turns a spec into a Luau table, and `ServerStorage.DesignBuilder` in "roblox shi" builds native UI from it. See the vault note "2026-11-26 - Figma designs to native Studio UI".
- **Starting the plugin without Daniel (2026-11-26):** `restart-figma-bridge.ps1` relaunches Figma with no-throttle switches, which is verified: the launcher forwards them. But its SendKeys never reached Figma, even with the Alt-tap focus trick. What worked: computer-use with Figma granted, Ctrl+/ then typing "MCP Bridge" opens the main menu at Plugins > Development, and clicking Development's row started the plugin. The probe answered in 0.7 s.
