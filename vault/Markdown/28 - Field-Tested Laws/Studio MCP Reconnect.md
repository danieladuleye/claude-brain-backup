---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (studio-mcp-reconnect)
---

# Studio MCP Reconnect

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

When the `robloxstudio` MCP plugin drops (`unrecognized_instance_id`, `count: 0`, or "plugin connection timeout"), **fix it immediately and continue the task** — do not report the disconnect as a blocker or skip verification because of it.

The cause is almost always two node servers fighting over port 58741:

```bash
Get-NetTCPConnection -LocalPort 58741 -State Listen | ForEach-Object { $p = Get-Process -Id $_.OwningProcess; "{0} pid={1}" -f $_.LocalAddress, $_.OwningProcess }
```

- `127.0.0.1` → `@chrrxs/robloxstudio-mcp` — **the correct one, keep it**
- `0.0.0.0` → unscoped `robloxstudio-mcp` — **stale, kill it**

Confirm which is which with `Get-CimInstance Win32_Process -Filter "ProcessId=<pid>" | Select CommandLine`, then `Stop-Process -Id <stale pid> -Force`. The plugin re-binds within ~2s; verify with `get_place_info`.

**Never run `npx ... --auto-install-plugin` mid-session** — it caused a full outage once. Killing the stale process is the safe fix.

**Why:** the plugin silently binds to whichever server grabbed the port first, and the stale one has no Studio attached, so every call fails while the bridge looks "up".

**A SECOND, DIFFERENT CAUSE OF THE SAME ERROR (2026-08-15): too many Studio windows open.** With 3 places connected, every `start_playtest` and `get_script_analysis` call returned "plugin connection timeout" while `get_place_info`, `grep_scripts` and `execute_luau` all worked fine — because those accept `instance_id` and **`start_playtest` / `get_playtest_output` / `get_script_analysis` do not**, so they cannot route and just hang. The port check will look clean. Fix: close the other Studio windows down to the one place being worked on, or ask Daniel to. Until then, substitute `execute_luau` + `loadstring(script.Source)` for a compile check, which needs no playtest and no routing.

**A THIRD CAUSE, and the one that makes the advice above BACKFIRE (2026-08-27): two
different PACKAGES, not two copies of one.** There are two published bridges and they are
not interchangeable:

- `@chrrxs/robloxstudio-mcp` — the maintained one, currently **3.0.3**
- `robloxstudio-mcp` (unscoped) — abandoned at **2.6.0**

`~/.claude.json` had `mcpServers.robloxstudio` launching the **unscoped 2.6.0**, while the
Studio plugin and Codex's session were both on **@chrrxs 3.0.3**, which owned port 58741.
So my tools were attached to a 2.6.0 bridge with no port and no plugin, while the plugin
talked happily to a 3.0.3 bridge belonging to someone else. `/status` on 58741 reports
`serverVersion` — **check it against the package in your own config before killing
anything.**

In that state the "kill the `0.0.0.0` listener" rule above is actively wrong: the
`0.0.0.0` listener was mine, killing it removed my only bridge, and the survivor belonged
to the other agent. Fixed by pointing the config at the same package:

```json
"robloxstudio": { "command": "cmd",
  "args": ["/c", "npx", "-y", "@chrrxs/robloxstudio-mcp@latest"] }
```

Config is read at session start, so this needs a restart to take effect. Back up
`.claude.json` first; Claude Code rewrites it on exit.

**Diagnostics that are worth the time, in order:** `curl 127.0.0.1:58741/status` gives
`pluginConnected` and `serverVersion` in one shot; `/health` gives capabilities; the
Studio-side view is Plugins ribbon > **MCP Server**, which shows the PLUGIN's version and a
Disconnect/Connect pair. Plugin stuck on "Retrying (Ns)" against a live server means a
version or package mismatch, not a dead server. `HttpService.HttpEnabled` is a red herring
in Studio -- it was already true and plugins do not need it.

**How to apply:** on the first disconnect, `curl /status` FIRST, compare `serverVersion` to
your configured package, and only then look at listeners. Related: `my-evil-lair`,
`be-the-captain`.


## THE COMMON FAILURE IS VERSION DRIFT, NOT A STALE SERVER (2026-09-02)

Symptom in the Studio output, and it is explicit - read it, do not guess:

```
[robloxstudio-mcp] /ready rejected ... HTTP 400 ... error=missing_ready_fields
message=/ready missing required field(s): peerId, transportPeerId
request={... "pluginVersion":"3.0.5" ...}
```

`npx` silently updates the **server** package while Studio keeps the **plugin** it loaded at startup. The newer server requires handshake fields the older plugin does not send, so every place fails `/ready` and `get_connected_instances` returns empty forever. Nothing is wrong with the port, and the 0.0.0.0-vs-127.0.0.1 fix above does NOT apply.

**Diagnose in three commands:**
1. Server version: `package.json` under the npx cache path from the node process's own command line (`Get-CimInstance Win32_Process -Filter "ProcessId = <pid>"` gives it).
2. The server SHIPS the matching plugin at `<pkg>/studio-plugin/MCPPlugin.rbxmx`. Compare its size/date with `%LOCALAPPDATA%\Roblox\Plugins\MCPPlugin.rbxmx`.
3. Prove it rather than trusting version numbers: `Select-String -Pattern 'transportPeerId'` against both files. The old one does not contain the string at all, so it *cannot* send the field.

**Fix:** back up the installed plugin, copy the shipped one over it, and **restart Studio** - it loads plugins at startup and does not reliably hot-reload a replaced `.rbxmx`, so the copy alone does nothing. Keep backups OUT of the Plugins folder (move them to Temp); by 2026-09-02 there were already three `.bak-*` files sitting in there from previous swaps, which is itself the tell that this drift recurs every time the server updates.

This supersedes "never auto-install-plugin mid-session" for THIS case: the bridge is already dead, so swapping the file costs nothing and is the only thing that fixes it. The old caution still applies to installing a plugin while a working session is live.

