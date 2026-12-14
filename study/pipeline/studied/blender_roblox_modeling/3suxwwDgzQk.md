STUDIED 2026-12-14
# Custom Blender skill + MCP pet workflow: reference turnaround -> `studify` + outline -> Studio walk test
1:24 (84.2s) long, 60 fps. Short before/after showcase comparing an unguided Claude + Blender MCP attempt vs a specialized pet-modeling skill (`studify 2.0`, cel outline, Studio verification).

## What the frames show
- **0:00–0:29 (Turnaround ref -> unguided failure):** uses a multi-angle Kitsune reference sheet (`ChatGPT`, `0:29.8`), showing how a bare MCP prompt outputs flat `"tails like tubes"` and broken proportions (`0:29.8`, right).
- **0:44–1:14 (Skill-guided build -> outline + `studify` + animation verification):** re-runs with a dedicated Blender modeling skill (`0:44.7`), then runs `"black outline in Blender"` + `"redo the studs using studify 2.0"` (`0:59.7`), and verifies `Walk` and `Idle` loops side-by-side inside Roblox Studio (`0:00.0`, `1:14.6`).

## Technique (my words)
1. **Bake exact style/proportion rules (`tails`, `ruff`, `stud` flats, `inverted-hull outline`, `Studio import`) into a dedicated modeling skill rather than prompting Blender MCP cold:** raw MCP prompts drift to generic primitives (`"tube tails"`).
2. **Always close the loop inside Roblox Studio with live `Idle`/`Walk` playback from front, side, and rear angles (`1:14.6`):** catches stud scale, outline thickness, and limb clipping immediately.

## What I take / fix
- Matches our `roblox-pet-modelling` + `blender-asset-qa` workflow directly: multi-angle reference turnaround + dedicated skill invariants + side-by-side Studio animation verification.
