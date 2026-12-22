---
name: cross-check-before-doing
description: "STANDING RULE (Daniel 2026-12-17): before any task, assume I've done something like it before - read memory, skills, examples, git notes and reuse the approved method; never invent a fresh generic system"
metadata:
  type: feedback
---

Before starting ANY task (especially rigging/animating/modelling), first check what my previous self already did: memory notes, the matching skill and its examples, the claude-brain-backup git repo notes, earlier scripts in the live blend. Reuse the approach Daniel APPROVED, and re-read the notes on what he REJECTED. Cross-check the result against those notes again before showing him.

**Why:** 2026-12-17 I rigged all 84 brainrots with a new generic auto-rig (one bone per mesh island, roles guessed by bbox) instead of the hand-measured pet method (pivot at the shared vertex ring, narrow joint blends, knees, level paws, FK walk per species, signature behaviour, playback review). Result: parts flying everywhere, "trash", ~5/86 acceptable. The pet method was sitting in roblox-pet-modelling + pack-pet-design-rules the whole time.

**How to apply:**
- First tool calls of a task: grep memory + skills + repo notes for the topic; write down the approved method and the rejected pitfalls in one or two lines before building.
- One item at a time, verified (playback strip, all angles) before the next; never batch 80 untested.
- Brainrots are fictional mash-ups (kettle, chimp-banana, cup-headed ballerina): rig the body plan the character actually has, animate it creatively per character.
Related: [[pack-pet-design-rules]], [[animation-quality-gate]], [[pet-rebuild-rejected-2026-12-15]], [[study-before-building]].
