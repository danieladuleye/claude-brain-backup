# Blender curriculum (set by Daniel, 2026-12-17)

Method for every lesson:
- Pick a real tutorial (beginner first).
- Study it frame by frame at 1 fps and follow the transcript; write STEPS.md with exact values.
- Script it 1:1 in Blender.
- Compare renders against the tutorial's views: front, side, 3/4 and back.
- Grade strictly, run blender-asset-qa, and write NOTES.md.
- Time-box each lesson to about 20 minutes; if a lesson isn't done by then, note where it stopped and move on.

Done: L01 10-min basics, L02 pine tree, L03 vase scene, L04 Blender Guru donut.

Order:
1. **Stylised nature assets:** trees, rocks, bushes, grass, mushrooms.
2. **Simple stylised builds:** a well, fence, small hut, crates.
3. **Other styles:** low-poly, hand-painted, toon/NPR, voxel.
4. **The pet style:** the blocky pack animals we reverse-engineered (`roblox-pet-modelling` skill, `blender_animals/`).
   - Learn the rules behind the style, not just copy it.
5. **Cars:** stylised and low-poly vehicles, hard surface.
6. **Structures in Blender:** modular buildings and kits.
7. **Complex, weird and unique pieces:** creatures, odd props, from pictures only.

Next lesson: L11. Done so far: L05 barrel, L06 tree, L07 rocks, L08 well, L09 hand-painted plank, L10 treasure chest (hand-painted).

## File rule (Daniel, 2026-12-17)
All lessons live in ONE file: `lessons.blend`, one collection per lesson. Build scripts render to out/; `add_lesson.py` appends or replaces one lesson collection in it (merge_lessons.py was the one-time initial merge). No per-lesson .blend files.
