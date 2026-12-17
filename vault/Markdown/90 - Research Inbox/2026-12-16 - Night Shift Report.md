---
tags: [night-shift, 2026-12-16]
status: active
---

# Night Shift Report: 2026-12-16

The run started late (fired at about 12:00 instead of 02:00) and got cut off by the usage limit, so it's shorter than planned. There was no goal in the goals note.

## Top 5 chart findings (full report: [[2026-12-16 - Chart Report]])
1. **Anime Pixel Legends' 1.3M CCU is mostly bot and alt farming**, driven by level-gated codes plus trading. Judge charts by Top Earning and favourites per visit, not by CCU. [[Anime Pixel Legends]]
2. **The For Animals noun-swap clones died within 3 weeks.** Only the games that changed the input survived: Snipe at 203k, Egg into Space at 71k. [[_Wave - For Animals clones]]
3. **Visible world progress gets favourites.** Flood a House has water rising room by room and is at 96% likes. Dig the Desert is at 53.5 favourites per 1k. [[Flood a House]] [[Dig the Desert]]
4. **Two egg games are at about 71k each this week**, which contradicts your 11-05 "eggs are dead" call. Each one changed a rule about the egg. FYI only, not a pitch. [[Chop a Tree and Grow an Egg]]
5. **Advanced Engine Simulator** (95% likes, probably a solo dev) fits the most of your rules in the whole physics wave. It's built around one object, many parts, a dyno button that pays, and a risk of blowing it up. [[Advanced Engine Simulator]]

There were no pitches. Nothing passed every rule; the two near-misses are in the chart report.

## Craft: Luau architecture and performance
Note: `Research Libraries\Self-Training\Luau Architecture and Performance.md`.
- **Sources:** the official Roblox Creators videos on memory leaks and on single vs multi-script, the Roblox perf docs, luau.org, Whisper transcripts of the Roox4 and Leif videos, and DevForum posts.
- **Practice** (`C:\Users\Eriol\night-shift-practice\2026-12-16\luau\practice\`):
  - Benchmarks in Lune: a temp table per loop is 43× slower, and string `..` in a loop is about 1000× slower than `table.concat`. A whole-inventory payload is 9.7 KB against 6 bytes for a delta.
  - A `Cleaner` module and an `IncomeService`: one shared tick, batched sends, an 8-hour offline cap, and cleanup when a player leaves. Both pass `luau-lsp --!strict`.
  - An offline maths test passed 4/4.
  - None of it has been run in Studio.
- No Blender practice tonight; it isn't this craft.

## Proposed skill edits (not applied)
- `roblox-dev-skill/references/performance-optimization.md`: add "Luau Heap compare workflow" (section 4 of the note), plus "server simulates projectiles as maths, clients draw them" (section 3b).
- `roblox-dev-skill/references/project-structure.md`: add "create remotes in code" and the ClientLoaded handshake.

## Not done or unverified
- The second snapshot was still running at cutoff, so there are no session lengths.
- Agents B and G were still writing game notes at cutoff; check whether their notes exist.
- The Crusherfire architecture video wasn't transcribed.
- YouTube transcripts got IP-blocked partway through, and Reddit was blocked all night.

## Questions for you
1. Does the egg data change your egg ban, or does it stay closed?
2. Is "one object, many parts, a test button" a shape worth pitching with a noun you like?
3. Can I apply the two skill edits?
