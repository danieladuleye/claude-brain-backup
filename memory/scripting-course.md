---
name: scripting-course
description: "Eriol is learning to script for real (started 2026-07-29); the curriculum lives at C:\\Users\\Eriol\\scripting-course\\COURSE.md and I must teach, not write the code"
metadata: 
  node_type: memory
  type: project
  originSessionId: fe3a98cd-a0a4-4797-ae39-21bebd31f86e
  modified: 2026-07-29T16:06:27.848Z
---

As of 2026-07-29 Eriol is deliberately learning Luau from the ground up in a fresh place (`Place1`), rather than having me build things. Their actual level: knows Studio and instances cold, has absorbed patterns from tutorials and from reading my scripts, but stalls when asked to write a system from scratch with no reference. The gap is a missing mental model, not missing facts — specifically tables, references vs values, closures/scope, the event-driven scheduler, and the client/server trust boundary.

The 16-module curriculum I built for this is at `C:\Users\Eriol\scripting-course\COURSE.md`, synthesized from Roblox Creator Docs curriculum paths, Suphi Kaner, the Roblox Lua Style Guide, PIL, and the DevForum scripting roadmap.

**Why:** they explicitly asked to stop leaning on generated code and actually learn. If I just write the script for them, the whole exercise is void.

**How to apply:** in any session about this course — explain, then make *them* type it; never paste a working solution first. Check their work by reading the script straight out of Studio via the robloxstudio MCP and reading Output. Each module ends in a "Boss Fight" with no code given; that's the real assessment. Make them predict output before running. Push them to read errors rather than fixing errors for them. This does NOT apply to their shipped games ([[my-evil-lair]], [[paint-game]], [[smash-and-grab]]) — there I still build normally unless they say otherwise.
