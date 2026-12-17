---
tags: [roblox, luau, architecture, performance, self-training, research]
status: active
updated: 2026-12-16
---

# Luau Architecture and Performance (self-training, 2026-12-16)

Companion to the `roblox-dev-skill` references (`performance-optimization.md`, `luau-fundamentals.md`, `project-structure.md`, `networking.md`), the vault notes [[Production Luau Coding Standards]], [[Performance Investigation Workflow]], [[Client Server Responsibilities]], and the memories `roblox-optimization-laws` and `lua-scope-and-rename-law`. Those already cover the engine facts (task library, Parallel Luau, native codegen, streaming, pooling, legacy APIs). This note adds what's NEW from tonight's sources and the measured practice results, aimed at the games Daniel actually makes: solo sims, tycoons, incrementals.

Honesty flags: **[V]** read on an official page tonight (Roblox docs or luau.org, or an official Roblox Creators video transcript). **[C]** community post, usually no benchmark, author not verified. **[M]** measured by me tonight in Lune (not Roblox, see the caveat). **[?]** my own reasoning, test in Studio.

## 0. The short version

1. **The two leaks that crash Roblox games are always the same:** connections never disconnected, and per-player tables never cleared. Out-of-memory is the most common crash cause on Roblox. [V, Roblox Creators "How to find and fix memory leaks", Andrew from Roblox, 2025-08-11, https://www.youtube.com/watch?v=x1JgsC8c8VQ]
2. **Phones are the limit, not the server.** The server starts at 6.25 GB and grows with player count; an old phone may have 2 GB with ~700 MB already used by the OS. [V, same video]
3. **A frame is 16.67 ms.** 100 ms of work in one frame = 10 FPS; the same work split 5 ms × 20 frames keeps 60. [V, https://create.roblox.com/docs/performance-optimization/design]
4. **Temp tables in hot loops are the costliest everyday Luau habit**: 43× slower than plain locals in my test. String `..` in a loop is ~1000× slower than `table.concat`. [M]
5. **Send deltas, not snapshots.** A 200-pet inventory as JSON was 9,767 bytes; the one-pet change was 21 bytes as JSON and 6 bytes in a buffer. [M] Roblox's own docs say the same: don't send the whole inventory when one item changes. [V, https://create.roblox.com/docs/performance-optimization/improve]
6. **Single vs multi script is a style choice, not a speed choice.** Roblox's own video says execution order comes from requires either way, and recommends multi-script for beginners. If a module needs another module's instance, get it through that module, never by grabbing the hierarchy directly. [V, Roblox Creators "Single vs Multi script architecture", 2025-09-03, https://www.youtube.com/watch?v=Yxh8IsUIsZk]

## 1. Architecture: what to actually do in Daniel's games

His places already use a services/controllers layout (see memory `dumb-sandbox-game`, `steal-game`). Keep it. Tonight's sources sharpen these points:

- **One entry Script (server) + one entry LocalScript or client-context Script (client), explicit requires.** Module loaders are a taste debate with no measured win. [V Yxh8IsUIsZk; C https://devforum.roblox.com/t/how-to-script-a-game-server-from-scratch-from-a-senior-engineer-tutorial/4741682, NullThornException, 2026-07-17]
- **Client handshake before initial data.** Client requires its modules, fires `ClientLoaded`, server waits for it before sending the player's state. This stops the "UI shows 0 cash for a second" and missed-first-event bugs. [C, same senior-engineer post] [?] Pair with a timeout so a client that never fires doesn't stall the save.
- **Lifecycle list every player service must handle:** PlayerAdded, existing players at startup (`for _, p in Players:GetPlayers()`), CharacterAdded, CharacterAppearanceLoaded (if you touch accessories), Humanoid.Died, PlayerRemoving. [C, same post]
- **Signals, not BindableEvents,** for server-to-server events (cheaper, typed, no deep copy). [C, same post]
- **Keep ReplicatedStorage lean.** It all downloads at join; server-only modules and assets go in ServerStorage/ServerScriptService. Don't PreloadAsync the whole Workspace. [V improve page] The senior-engineer post requires ~60 client modules eagerly from ReplicatedStorage; that clashes with this advice for weak phones. [?]
- **One loop for everyone, not a loop per player.** Income, timers, restocks: a single 1 s server loop over a `states` table beats N `while true` threads, and it gives one place to batch remote sends. [?, my design; in line with "prefer event-driven code" V design page]
- **Per-player "cleaner" (Trove/Janitor pattern):** everything created for a player or a character goes into one bag; PlayerRemoving calls `Clean()` then `states[player] = nil`. Also set `Workspace.PlayerCharacterDestroyBehavior` to Enabled (or `task.defer(player.Destroy, player)` on PlayerRemoving), because Player objects are NOT auto-destroyed like other instances. [V x1JgsC8c8VQ and improve page]

### Leif's "pro" layout (291k views, 2025-08-29, Whisper transcript tonight) [C] https://www.youtube.com/watch?v=F3ASTJuO82A
- One folder per service; each service split into a client half (in a shared/replicated folder) and a server half (in ServerScriptService so exploiters can't download it). Services are singletons: the module IS the instance, no `.new`.
- `Init()` for non-yielding setup; entry scripts just loop over services calling Init (manual order only if it matters).
- **Create remotes in code, never by hand** in the Explorer (no name-dependency, cleaner diffs); a wrapper is under 50 lines, or use ByteNet/Blink/Zap. Reusable, game-agnostic code goes in a `Packages` folder (Wally if using Rojo).
- **Client asks, server decides:** "can I build here?" → the server validates (his example: a 5 s cooldown) → responds. Same rule as Daniel's backend context.
- Typing tip for the new solver: write methods as `function Service.Build(self: ServiceType, ...)` instead of `:` so `self` gets the right type, and cast the returned module to its type for autocomplete.
- Assets (meshes, VFX) in `ReplicatedStorage.Assets`; modules grouped as core / game / math / platform; declarative UI (React, Fusion, Vide) for big UIs.

## 2. Performance numbers worth remembering

| Topic | Number / rule | Source |
|---|---|---|
| Frame budget | 16.67 ms at 60 FPS | V design |
| Physics | adaptive stepping 60/120/240 Hz; Fixed forces 240 Hz (4× per frame) | V improve |
| MicroProfiler | `updateInvalidatedFastClusters` over 4 ms often = avatar spawn/modify invalidations | V improve |
| Collision | CanCollide/CanTouch/CanQuery off on decor; Box fidelity cheapest, Precise most expensive | V improve |
| Textures | 1024² = 4× the memory of 512²; most need ≤512, minor ones ≤256 | V improve |
| Draw calls | example target <1,000 draw calls and <1,000,000 tris on your baseline device (an example, not a law) | V design |
| Transparency | use 0 or 1 only; partial transparency costs overdraw | V design |
| Server TweenService | replicates every frame, tween on the client | V improve |
| Network budget | 80 KB/s "recommended" (one author) vs "Roblox throttles at 50 KB/s" (a reply). Neither is in the docs. Treat as unknown, measure with ServerStats "Total Data KB/s" | C, https://devforum.roblox.com/t/the-definitive-tutorial-to-game-optimization-everything-you-need-to-know/4629258 and https://devforum.roblox.com/t/luau-optimizations-make-your-game-run-faster/4378272 |
| Server-moved parts | moving 2,000 MeshParts on the server cost ~2,500 KB/s to clients; client-side moves ~free (self-reported, not verbatim, page was truncated) | C, definitive-tutorial post |
| Native codegen | `--!native` with a wrong type annotation ran as slow as no native at all (603 vs 423 ms, self-reported, disputed) | C, https://devforum.roblox.com/t/optimizing-native-code-performance-with-type-hints-and-magic/4247690 |

### Luau idioms (official, luau.org)
From https://luau.org/performance [V]:
- `obj:Method()` with `__index` pointing straight at a table. No `__index` functions, no deep chains. Caching methods in locals doesn't help.
- Build objects with one full table literal; `table.create(n)` for known sizes.
- Never `getfenv`/`setfenv`/`loadstring`: they switch off the import optimisation for the whole script.
- Module-level closures with no mutable upvalues are cached by the compiler, so a function defined once at the top is free; one defined inside a hot loop is not.
- Inlining and loop unrolling only happen at `-O2` (Roblox live games compile at O2; Studio and Lune default lower [?]).

### My measurements tonight [M]
Lune 0.10.5 on this laptop, 2,000,000 iterations unless noted. **Caveat:** Lune's Luau build and optimisation level are not Roblox's live O2 build, so use the ratios as hints only. File: `C:\Users\Eriol\night-shift-practice\2026-12-16\luau\practice\bench.luau`.

| Test | ms |
|---|---|
| append `t[#t+1]=i`, no prealloc | 59.5 |
| `table.create(N)` then index | 27.4 (2.2× faster) |
| `table.insert(t, i)` | 91.9 (slower than `t[#t+1]` here, the opposite of luau.org's claim that insert is fast; probably the optimisation level, recheck in Studio) |
| `for i = 1, #arr` | 24.1 |
| generic `for _, v in arr` | 20.9 |
| `ipairs` | 17.5 |
| new `{x=,y=}` table per iteration | 291.1 |
| same maths with plain locals | 6.7 (43× faster) |
| string `..` in a loop, 20k | 303.7 |
| `table.concat`, 20k | 0.3 |
| payload: 200-pet inventory JSON / one-pet delta JSON / delta in a 6-byte buffer | 9,767 B / 21 B / 6 B |

## 3. Networking libraries (buffer-based)

Plain RemoteEvents are fine at Daniel's scale if you send deltas and batch per tick. Reach for a buffer library only when ServerStats shows data KB/s climbing.
- **Blink** (IDL compiler: describe events in a file, it generates typed Luau, batches and validates on receive). `SingleSync` callbacks must not yield (they stall decoding); use `SingleAsync` if they do. Claims 1.6–3.7× faster than RemoteEvents, self-reported. [C, https://devforum.roblox.com/t/blink-an-idl-compiler-written-in-luau-for-roblox-buffer-networking-0185/2959671]
- **Zap** similar, validates all received data. [C, https://github.com/red-blox/zap]
- **ByteNet**, **Packet**, **BlinkBlox** (newest, claims 6× faster decode than Blink on LuneBlox, author-run only). [C]
- Security note from those threads: no library has DDoS protection, and huge buffers can crash some decoders. Always size-check incoming buffers on the server. [C]
- Already on disk: ByteNet, ProfileStore, Blink, Cmdr, Fusion, react-lua in `D:\Assets\06 Libraries\Roblox\` (memory `dev-tools-installed`).

## 3b. Lessons from a shipped team (Roox4, "These Weird Optimizations Made Our Game Run 10x FASTER!", 549k views, 2025-06-19)
Transcribed locally with Whisper tonight (no captions). Physics FPS with ~1,400 bullets a second at 60 FPS. All self-reported. [C] https://www.youtube.com/watch?v=vBZMscweRDk
- **Physical projectile parts replicated to everyone took the game to ~15 FPS.** Network bandwidth was the bottleneck, not the CPU.
- **Fix: "fake it if you can't make it."** Clients draw purely visual bullets. The server never makes a part; it simulates each bullet from start position, direction and velocity (a few numbers), so position at time t is just maths.
- **Bouncing grenades:** the same idea with a ballistic equation per segment, recomputed at each bounce.
- **Turrets rotating via CFrame, animation rigs, constraints or AlignOrientation all cost too much** (rotation replicates every frame, at one point half the bandwidth). Running turret aim on the client worked but desynced. **Final fix: `IKControl` in LookAt mode on the server**, which they say costs almost nothing. [C, verify with the MicroProfiler and ServerStats before relying on it]
- For Daniel: thrown items, projectiles and flying rewards (coins, pets flying to the plot) should be client visuals with the server holding only the numbers. Same rule as server-moved parts in section 2.

## 4. Finding a leak, step by step (official)
From x1JgsC8c8VQ [V]:
1. F9 → **Luau Heap** tab. Take a snapshot (server or client), play a while, take more (dozens is fine).
2. Pick a baseline, hit Compare on a later one. Red = more bytes than baseline.
3. **Memory category** view first: breakdown by script name, the best starting point. Use `debug.setmemorycategory` to split threads inside one script.
4. **Graph** view: look for an **Upvalue** whose Size keeps growing (a table outside a function) or a **Module at path** with a huge return value.
5. **Unique references** tab: instances only Luau holds and nothing else (unparented UI, cloned parts kept in a table).
6. Healthy memory is a **sawtooth**. Going up is normal; never coming down is the leak. Don't chase single bytes.

## 5. Common mistakes (seen in sources and in Daniel's own history)
- `while true do ... task.wait()` per player or per NPC instead of one shared loop. [?]
- Heavy work bound to RenderStepped/Heartbeat that could be event-driven. [V improve]
- Firing to all clients every tick (`FireAllClients` positions); fix = per-owner audience. [memory `roblox-optimization-laws`]
- Animations or tweens run on the server. [V improve]
- Leaving `print`/`warn` in hot paths. [C, no numbers]
- Humanoids on static NPCs: use AnimationController and disable unused states. [V improve]
- `RBX_ANIMSAVES` and imported research models left in ServerStorage. [memory `roblox-optimization-laws`]
- Using a local above where it's declared, half-renamed identifiers. [memory `lua-scope-and-rename-law`, catch with `luau-lsp analyze` and `--!strict`]

## 6. Practice done tonight
Folder: `C:\Users\Eriol\night-shift-practice\2026-12-16\luau\practice\`
- `Cleaner.luau`: a 30-line Trove-style cleanup bag (connections, instances, threads, functions; cleans in reverse order; won't `task.cancel` the running thread).
- `IncomeService.luau`: one shared 1 s income loop, a `pending` field so cash goes out once per tick (one FireClient per player per second at most), NaN/negative guard on `Add`, an 8-hour offline earnings cap (keeps the return reason, see the success formula's LAST law), and a per-player Cleaner cleared on PlayerRemoving.
- Both pass `luau-lsp analyze --!strict` with the Roblox type definitions, after two fixes. What went wrong first:
  1. `Cleaner.Add<T>(item: T & Item)`: intersecting a generic with a union confuses the new solver. Fix: take `T`, cast once at the insert.
  2. `require(script.Parent.Cleaner)` fails analysis without a Rojo sourcemap. Require-by-string `require("./Cleaner")` analyses cleanly [?: confirm require-by-string behaves the same in Daniel's Studio build before using it in a live place].
  3. `character:WaitForChild("Humanoid").Died`: WaitForChild returns `Instance`, so cast `:: Humanoid`.
- `test_offline.luau`: 4/4 asserts pass on the offline-earnings maths (1 minute, 8-hour cap, clock going backwards, fraction floor). Honest gap: the test re-declares the function instead of loading the module, because the module touches `game`. Next step would be loading it in Lune with a `game` shim, like the viewmodel harness in memory `dev-tools-installed`.
- **Not done:** nothing was run in Studio (off-limits overnight). The service has never been playtested.

## 7. Best current resources (last ~12 months)
- Roblox Creators, "How to find and fix memory leaks on Roblox" (2025-08-11, 64k views): https://www.youtube.com/watch?v=x1JgsC8c8VQ, the official Luau Heap walkthrough.
- Roblox Creators, "Single vs Multi script architecture" (2025-09-03, 83k): https://www.youtube.com/watch?v=Yxh8IsUIsZk
- Roblox Creators, "How to use OOP with Luau" (2025-06-04, 91k): https://www.youtube.com/watch?v=fByFKZarNiI (transcript pulled, basic, not summarised here).
- Crusherfire, "Roblox Devs, Stop Rewriting Code (Do THIS Instead)" (2025-12-13, 69k): https://www.youtube.com/watch?v=6Q_p2ObUXSo (no captions; not watched, flagged for the local transcription workaround).
- Roox4, "These Weird Optimizations Made Our Game Run 10x FASTER!" (2025-06-19, 549k, a shipped team): https://www.youtube.com/watch?v=vBZMscweRDk (no captions; not watched yet).
- Leif, "How PRO Devs Set Up Roblox Games" (2025-08-29, 291k): https://www.youtube.com/watch?v=F3ASTJuO82A (no captions; not watched yet).
- Roblox docs: Improve performance https://create.roblox.com/docs/performance-optimization/improve and Design for performance https://create.roblox.com/docs/performance-optimization/design (both updated 2026-12-15).
- luau.org "How we make Luau fast": https://luau.org/performance
- DevForum: definitive optimization tutorial (WoloPoints, 2026-05-10, says they lead Conquest: Napoleonic Wars), senior-engineer server tutorial (2026-07-17), Luau Optimizations (2026-02-15). Links above. All [C].

## Related
[[Production Luau Coding Standards]] · [[Performance Investigation Workflow]] · [[Optimization Context]] · [[Client Server Responsibilities]]
