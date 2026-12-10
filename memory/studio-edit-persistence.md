---
name: studio-edit-persistence
description: "Roblox Studio MCP: execute_luau Source writes get rolled back by a playtest stop; find_and_replace_in_scripts survives. Also grep_scripts returns false negatives."
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 09e71787-47a3-4d60-928d-8902da44721f
  modified: 2026-11-14T12:27:39.579Z
---

Two Studio MCP traps that both cost an hour in the **Steal** session ([[steal-game]]):

**1. `execute_luau` Source writes do not survive a playtest stop.** Setting `inst.Source = ...` from `execute_luau` lands in a copy that a `solo_playtest` stop can roll back  -  including whole new ModuleScripts created that way. `find_and_replace_in_scripts` writes persist. Symptom: the running client throws `attempt to call a nil value` on a function you can see in the editor, and the reported line number matches an *older* version of the file.

**How to apply:** use `find_and_replace_in_scripts` for surgical edits. `execute_luau` is fine for authoring a whole new module, but **re-verify every touched script after any playtest stop**  -  check a marker string per feature and re-apply what's missing before blaming the code. Keep an audit snippet handy that greps one marker per feature across every file; a silent partial revert looks exactly like a logic bug (a function present in the editor, `attempt to call a nil value` at runtime, and a reported line number that matches an *older* copy of the file).

**A stale session makes working code look broken.** Twice now a feature has read as "the data is right but nothing happens" purely because the running playtest predated the edit. Before diagnosing ANY client-side behaviour, restart the playtest and re-check  -  and if a value is correct in the module but has no effect, suspect the session before you suspect the logic. Exposing the internal table on the module (`Controller.RenderedForTests = rendered`) is worth the one line: it turns "is this even running" from archaeology into one read.

**Watch out for the mirror trap:** `s:sub(1, nil)` returns the WHOLE string, so `select(2, s:sub(1, found):gsub("\n",""))` silently reports the file's total line count when `found` is nil. That reads as "present at line 1181" when the thing is actually missing.

**THE VERIFICATION IS ALSO POISONED.** Confirmed again in the **split slimes** session ([[split-slimes]]), where this cost most of an hour twice over. Checking a marker with `execute_luau` reads the *same doomed copy* the write landed in, so it reports OK and then the marker is gone after the next playtest stop. A patch verified clean four times in a row was still absent from the running server.

**The only trustworthy check is `get_script_source`** (or `grep_scripts`, with its own caveat below). Diagnose from **`get_runtime_logs`**, not from a source read: a stack trace whose reported line number does not match what the editor shows at that line is the rollback, every time. And prefer `find_and_replace_in_scripts` for *everything*, including inserts  -  anchor on a unique nearby line rather than reaching for `execute_luau` because the edit is awkward.

**`set_script_source` (the MCP tool) SURVIVES playtest stops**  -  verified in split slimes: a 223-line full-file rewrite via set_script_source was intact after stop. So the safe write paths are find_and_replace_in_scripts and set_script_source; the doomed one is `execute_luau` writing `.Source`. And `execute_luau` READS can also be stale with no write involved (it showed SplitService's month-old text while get_script_source showed truth)  -  **never trust execute_luau for source reads either.**

**2. `grep_scripts` returns false negatives.** It searched 188 scripts and reported zero matches for `staggerUntil` and `function RaidService.Stagger` when both were unambiguously in the source. Its `searchPath` parameter is unreliable too. Trust `execute_luau` reading `.Source` and doing `string.find`  -  that is always right.

**3. Never `task.wait(20+)` inside `eval_server_runtime`.** It blocks the bridge thread past the timeout and kills the plugin connection (which then needs the port-58741 fix from [[studio-mcp-reconnect]]). Spawn the long watch on its own thread into a `_G` table and poll it with a second short call.

**4. Do NOT assume a reverted instance property means a Studio rollback  -  check whether Eriol edited it by hand.** In the Place1 hotbar session (2026-09-02) a `Size` I set via `execute_luau` kept coming back "wrong" after playtests, and I wrote it up as an `execute_luau` property-write rollback. **That conclusion was wrong.** Eriol was resizing the tiles directly in Studio between turns; the arbitrary values (`0.13255`, `0.104723/0.710082`) were the tell  -  engine rollbacks restore *previous* values, they do not invent new arbitrary ones. Confirming `AutomaticSize = None` everywhere ruled out the engine and pointed straight at hand-authoring.

**How to apply:** when an instance property does not match what you set, first ask whether the value looks *hand-dragged* (odd, non-round, plausible as a mouse drag) versus a *restored old value*. If hand-dragged, the user is authoring  -  stop writing that property from code entirely and let the authored value win. Generally: **never have a script normalise or overwrite authored geometry at startup.** It silently stomps Eriol's own edits and reads as a bug. Capture authored values as a base and only ever multiply back out from them. `set_properties` (the MCP tool) also **cannot express UDim2**  -  it rejects tables, arrays and strings with "UDim2 expected, got table".


**5. It happened AGAIN, twice in one session: a "wrong" value was Eriol retuning it.** `SELECTED_SCALE` was 1.18 when verified; a later measurement read exactly 1.0500 and looked like a tween bug. It was 1.05 in the file - Eriol had retuned it in Studio mid-session. Earlier the same session, a Toggle `Size` "reverting" was also hand-authoring. **Before investigating any value that does not match what you last set: re-read the source/property first.** A suspiciously round number (1.05) or an odd draggy one (0.13255) is a person, not a bug. Wasting a diagnosis on it is the single most repeated mistake in this project.


## `execute_luau` RUNS IN ITS OWN LUAU VM - ON THE SERVER TOO (2026-09-02)

`require()` from `execute_luau` does NOT return the running game's module instance. It builds a **second copy with its own state**, on client AND server. Confirmed three separate ways in one session:

- `_G` set by a LocalScript is invisible to `execute_luau` (and vice versa), so a `_G` test hook is useless.
- `require(HudController).open("Shop")` returned false for EVERY panel including ones that should pass, because that second copy's `panels` table was empty - not a bug in the gate.
- `require(DataService).Get(player)` returned nil forever on the server, because that copy had loaded no profiles.

**Instances ARE shared** - creating a Tool on the server and parenting it to `plr.Backpack` showed up on the real client immediately. So the rule is: **drive tests through Instances, attributes and properties, never through required module state.**

Working idioms found:
- Drive a client controller by writing the property it watches: setting `frame.Visible = true` exercised the real reconcile watcher; setting the replicated `IndexJson` attribute drove the real Index UI copy.
- `GuiService.SelectedObject = button` fires a real SelectedObject listener, which is how the hover panel got tested when VirtualInput could not raise MouseEnter.
- **DataStoreService is a real service, not module state**, so wiping a profile works from `execute_luau`: `GetDataStore(STORE):RemoveAsync("u_"..userId)`. Stop the playtest FIRST or the shutdown save writes the profile straight back. Studio uses a separate store name from live (`..._Studio_...`), so a Studio wipe cannot touch player data.


## RESETTING A LIVE PLAYER PROFILE TAKES THREE GUARDS, NOT ONE (2026-09-02)

Built `!reset <player>` for Split a Slime so testing stops meaning "bump STORE_NAME", which wipes EVERY player and strands another dead DataStore (that key already carried three rounds of it). Getting a clean wipe took three passes, each failing in a way that LOOKED like success:

1. **Clear the profile table, then save** -> came back with 1,000,294 coins and 2 slimes. `save()` runs the BeforeSave hooks first and they snapshot the LIVE session straight back in.
2. **Skip the hooks for that player** -> still came back with 500,519 coins and an upgrade. Services also write to the profile CONTINUOUSLY outside the hooks (income banks every tick), so the wiped table refilled itself before the write landed.
3. **Write a SNAPSHOT captured at reset time** instead of the live profile -> clean. This is the one that works, because it is immune to anything the running session does between the reset and the disconnect.

Plus: **kick the player.** 37 services seeded their state from the profile at join and none of them watch for it being emptied, so the only honest re-seat is the join path. Save explicitly BEFORE the kick (a `DataService.Save` had to be added; only a private `save` existed) rather than racing the disconnect. **Keep the purchase ledgers** (`receipts`, `giftReceipts`, `slimeTransferReceipts`, `outgoingSlimeTransfers`) -- those are records of real money, not progress.

General law: **a "reset" that goes through the normal save pipeline is not a reset.** Anything that snapshots live state on the way out will undo it.

## PACING A REPEATING ACTION HAS A FLOOR AND A CEILING

Auto-roll was 10s. The floor is the animation (Reel 3.68 + Cooldown 1.20 + Flight 0.90 = **5.78s**); below it the reel gets cut. The ceiling is the ECONOMY: a roll costs `RollCostSeconds` (6) seconds of income, so the interval sets what share the player keeps -- `retained = 1 - 6/interval`. At 6s they keep **nothing** and can never bank for an upgrade or a rebirth. Landed on 8s (7.5 rolls/min, 25% retained). Always work out both bounds before changing a repeat rate; the tempting number (6s, "one roll per cost period") is exactly the one that zeroes progression.

## AN OPEN SCRIPT TAB BEATS `.Source` (measured 2026-11-01)

If a script is open as a ScriptDocument in Studio, Play runs the tab's text, not `.Source`. `execute_luau` read back my new Config and the editor copy looked right, yet the server's `require` kept returning the old module through two restarts. Check with `ScriptEditorService:GetScriptDocuments()` and write with `ScriptEditorService:UpdateSourceAsync(script, fn)`, which updates the tab too. Proof at runtime: read a new field from a real `require` in `eval_server_runtime`.

**It bit again 2026-11-14 (Ruin Christmas weapons, [[open-all-the-presents]]), worse:** pushing whole files by setting `.Source` left the open tabs stale. The client tab still held the OLD client, and the Throw and Viewmodel tabs were EMPTY (length 0). Play runs the tab, so every playtest of that round ran the old code. Then a later `UpdateSourceAsync(script, function(src) ... end)` patch got the STALE TAB TEXT as `src`, patched it, and wrote the old client over the new one. **Rules:** (1) after any push, check `GetEditorSource(s) == s.Source` for every open document and resync the mismatches; (2) when patching, build from a known-good copy (the local file, fetched over the bridge) and ignore the callback's argument; (3) a length mismatch of exactly the line count is only CRLF to LF, not a real difference.

## TWO MORE PLUGIN-VM TRAPS (measured 2026-09-07)

**1. `execute_luau` INSTANCE edits are rolled back by a playtest cycle**, not just
Source writes. Creating, destroying or re-parenting instances in edit mode via
`execute_luau` and then pressing Play/Stop silently reverts all of it. I lost two
cloned buttons and a template this way and only noticed because the runtime
DataModel was missing children the edit DataModel had shown a minute earlier.

THE FIX: wrap the edit in a ChangeHistoryService recording so Studio treats it as
a real, undoable edit rather than a transient plugin scribble.

    local CH = game:GetService("ChangeHistoryService")
    local rec = CH:TryBeginRecording("WhatIAmDoing")
    ...make the instance changes...
    if rec then CH:FinishRecording(rec, Enum.FinishRecordingOperation.Commit) end

Verified: the same clone survived a full start/stop playtest cycle afterwards.
`edit_script_lines` / `set_script_source` (UpdateSourceAsync) already survive on
their own -- this is only needed for INSTANCE work.

**2. The plugin VM caches `require`.** After editing a ModuleScript, calling
`require(thatModule)` from `execute_luau` returns the OLD module for the rest of
the session, so a test can "prove" a fix does nothing when the fix is fine.
Nearly made me revert a correct change.

THE FIX: require a CLONE, which is a distinct instance and therefore a fresh
require:

    local temp = original:Clone() ; temp.Parent = original.Parent
    local M = require(temp)   -- runs the edited source
    ... test ...
    temp:Destroy()

A live playtest's server VM is also a fresh cache, but only if the playtest was
STARTED AFTER the edit.
