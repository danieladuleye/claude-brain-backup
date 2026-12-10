---
name: chatgpt-studio-bridge
description: "gpt-bridge project — exposing Roblox Studio MCP (port 58741) to ChatGPT as a remote connector, and the plain file bridge for non-Roblox work."
metadata: 
  node_type: memory
  type: project
  originSessionId: 0001d7c8-bf90-49a0-abfa-e7fe32465ac9
  modified: 2026-11-01T17:29:36.036Z
---

Built 2026-08-19 at `C:\Users\Eriol\gpt-bridge`. Goal: code off the unlimited
ChatGPT chat quota instead of burning Codex/Claude credits (the "broke maxing"
method from a Smarty stream).

The non-obvious discovery: **`robloxstudio-mcp` already serves MCP over HTTP**
at `http://127.0.0.1:58741/mcp`, not just to local clients. Auth is
`X-MCP-Auth: <token>` or a bearer, token read from
`C:\Users\Eriol\.robloxstudio-mcp\auth-token`. `/health` and `/status` are
unauthenticated — `/status` reports `pluginConnected` and the open place.
Verified: 81 tools over a full initialize → tools/list handshake, including
`set_script_source`, `find_and_replace_in_scripts`, `eval_server_runtime`.

So Roblox work does NOT need a filesystem bridge — Eriol doesn't use Rojo and
never has. `studio-proxy.js` fronts 58741, injects the auth header, and gates on
a secret URL path; tunnel it and add it to ChatGPT as a Developer-mode MCP
connector. **MCP connectors support always-allow; Custom GPT Actions do not** —
that's the whole reason to prefer the connector route.

The plain file bridge (`server.js`, 6 OpenAPI actions, bearer auth, roots
confinement) is only for non-Roblox projects like [[clipper-project]] and
[[sunday-attendance]]. It is deliberately NOT set up — don't run `setup.ps1`.

Final shape as of 2026-08-22, all automatic:
- Permanent URL via ngrok free static domain (one per free account). Scheduled
  task `RobloxStudioBridge` starts it hidden at login and self-restarts; nothing
  to run by hand. Desktop shortcut "Start Bridge" is the manual fallback.
- **winget ships ngrok 3.3.1, but accounts require agent 3.20.0+** — it fails by
  printing its help text, which looks like a bad flag. Fix: `ngrok update`.
- PowerShell 5.1 traps that cost time here: `RandomNumberGenerator::Fill` is PS7
  only (use `RNGCryptoServiceProvider`), and `Out-File -Encoding utf8` writes a
  BOM that `JSON.parse` rejects (use `[IO.File]::WriteAllText`).
- Two runner loops will fight over the tunnel forever, since each kills any
  running ngrok before starting its own. A `Global\` mutex in start-studio.ps1
  now prevents a second copy.

**Eriol's network runs a SafeBrowse web filter that blocks tunnel domains**
(ngrok, and likely trycloudflare). Port 80 redirects to a "Potential Threat
Detected" page; port 443 dies mid-TLS with WRONG_VERSION_NUMBER. DNS is clean,
so it's transparent interception by hostname. This means any local reachability
test of a tunnel URL fails even when the tunnel is fine — only the remote client
matters. It will also break webhook testing and local previews.

Free-AI alternatives from the same stream, in value order: Kilo Code VS Code
extension on `auto (free)`, Google Antigravity (free Gemini 3.7 Flash + Opus
4.6, per-model quotas, and a paid Google plan does NOT raise the limit),
OpenCode + OpenCode Zen. See [[studio-mcp-reconnect]] for the duplicate-listener
trap on 58741, which `start-studio.ps1` now warns about.

## GPT saying "bridge returned 404" (2026-11-01)

Studio and the local proxy were fine (`initialize` through 127.0.0.1:8788 returned 200). The ngrok session was dropping up to 45 times an hour on the UC-Secure Wi-Fi (`heartbeat timeout` in `studio-tunnel.log`), and nothing had reached ngrok for hours while GPT reported 404. ngrok most likely answers 404 while the endpoint is offline; not captured live. Added `heartbeat_interval: 20s` and `heartbeat_tolerance: 60s` to `%LOCALAPPDATA%\ngrok\ngrok.yml` (backup `.bak`). Killing ngrok does not make the runner restart it, start it by hand or use the Bridge app. If drops continue, the network is the cause: use a phone hotspot.

## "didn't come up - check the logs" was a FALSE ALARM (fixed 2026-09-07)

The bridge was healthy the whole time. `BridgeApp.ps1`'s Start button waited
only **15 seconds** for port 8788 + an ngrok process, and a measured cold start
on this machine is ~7s to proxy and **~14s to ngrok** -- plus the runner's own
network-check loop before it even reaches start-studio. So a working bridge
reported failure on any run that was a second slow. Budget raised to **90s**
with a visible countdown; it exits the moment both are up (measured 8s on a warm
restart). Nothing else was wrong: mutex free, task settings correct
(IgnoreNew, logon trigger, no repetition).

**`autostart.log` was UTF-16 and unreadable** -- PowerShell 5.1's `*>>` redirect
writes UTF-16, so the log the failure message tells you to go read came out as
`S t u d i o   c o n n e c t e d` with null bytes between every character.
autostart-runner.ps1 now pipes `*>&1 | Out-String -Stream | Out-File -Encoding
utf8 -Append` and `Note()` writes utf8 too. Old log archived as
`autostart.utf16.old.log`. Same family as the BOM trap already noted above.

**THE DIAGNOSTIC TRAP THAT COST THE MOST TIME HERE, twice:** scanning for a
process by command line from PowerShell **matches your own shell**, because your
command line contains the search string you just typed. `Get-CimInstance
Win32_Process -Filter "Name='powershell.exe'" | Where CommandLine -like
'*autostart-runner.ps1*'` reported 2 runners when there was 1, and I killed a
"duplicate" that was my own tool process (exit 255). Always
`Where-Object { $_.ProcessId -ne $PID -and ... }` -- BridgeApp.ps1 already does
this correctly and I did not copy it. Splitting the literal
(`$pat = 'autostart' + '-runner'`) also dodges it.

After editing BridgeApp.ps1 the OPEN window keeps running the old code -- close
and reopen the Studio Bridge shortcut for changes to take effect.
