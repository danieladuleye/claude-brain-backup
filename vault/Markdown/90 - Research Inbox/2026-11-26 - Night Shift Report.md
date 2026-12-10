# Night Shift Report 2026-11-26

## Goal progress
No goal was set (the goals note only has the placeholder).

## Top 5 chart findings (details in `2026-11-26 - Chart Report.md`)
1. The Great Build (#1 Up-and-Coming, 44k CCU) is a Roblox-made Thanksgiving event with no passes, so ignore it as demand. Its shared global counter with milestones is the only reusable format idea.
2. The Throw Food For Animals wave is huge (8 clones, 128k CCU) but the parent fell from 206k to 142k in 11 days and no new clone has reached the charts since Nov 11. Only the clone that changed the input (Throw a Seed, 30.7k) is a real branch.
3. Steal An Egg is deflating (about 1.17M on Oct 29 to 573k), still about 4x anyone else.
4. Dig Deep is Krillion renamed at 62.4% likes; copies of that format get punished.
5. Culture-specific nouns do well cheaply: Warnetopia (94% likes, one pass) and Night With Opah (98M visits in 37 days).
Median session across 265 games is 16 min.

## What I learned (craft: Studio building) and practised
- Wrote `Research Libraries/Self-Training/Studio Building.md` (23 references) and `Practice Build Plan - Studio.md` (106-part "Teal Awning Shop", 26x19 studs, exact part list).
- Practised by blocking it out headless in Blender. Previews: `C:\Users\Eriol\night-shift-practice\2026-11-26\studio-preview\preview_front.png`, `preview_back.png`, `preview_player_eye.png`.
- What went wrong: the roof is about 45% of the front view, the eave swallows the awning, the doorway is an empty hole, the gable wall is blank. Noted at the bottom of the plan.
- Key lessons: Roblox's modular kit snaps at 7.5 studs and multi-select averages pivots; a pitched roof needs an eave-filler wedge; mesh batching needs shared asset IDs; CSG output is capped around 20k triangles.

## Proposed skill edits (I edited nothing)
To `roblox-build-polished-structures`, add a short "Grid and roofs" section:
- Use a 7.5-stud module for modular kits (Roblox's own kit). Move pieces one at a time; multi-select averages pivots and breaks snapping.
- On pitched roofs, close the triangle between wall top and roof with an eave-filler wedge whose angle matches the pitch; 45 degrees fits the stud grid.
- Before building with wedges, place one test wedge and check which edge is tall; don't assume orientation.
- Keep the roof under about a third of the front silhouette, and check from a player-eye camera, not just orbit.

## Not done or unverified
- Top-30-per-chart study not completed; about 32 games covered.
- Player feedback is thin: YouTube transcripts and Reddit were blocked.
- Movement tables are only a 42-minute baseline; no overnight risers or fallers yet.
- Door and stair size numbers come from a search snippet (the DevForum page returned 403).
- The Studio practice was never built in Studio (off limits overnight); the wedge orientation is assumed.
- No pitches tonight.

## Questions for Daniel
1. Should nightly notes keep covering old giants, or focus on new entries and risers only?
2. Is a Warnetopia-style real-place nostalgia noun something you'd consider at all?
3. YouTube blocks transcripts from this machine. Try a different approach, or is thinner feedback fine?
