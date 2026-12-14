STUDIED 2026-12-14
# First Roblox R15 animation in Blender: origin `(0,0,0)` rule, Roblox Blender add-on, and export
9:11 long, 30 fps. Beginner walkthrough of the classic Roblox-to-Blender Rig Exporter / Animation Importer workflow for R15 rigs.

## What the frames show
- **0:00–1:39 (setup & critical origin rule):** installs the Roblox `Blender rig exporter/animation importer` plugin in Studio and the matching Python add-on in Blender (`Edit -> Preferences -> Install`). Inserts a default `R15 Block Rig`, **sets its origin/position strictly to `(0, 0, 0)`** (`0:45–1:00`, repeats twice that non-zero origins break Blender import), then exports rig `.obj` and deletes leftover `MetaParts` in Studio.
- **1:57–2:55 (rebuilding rig in Blender):** `File -> Import -> Roblox Rig (.obj)`, presses **`N`** -> `Rbx Animations` sidebar -> clicks **`Rebuild Rig`** (`2:33–2:55`) which generates the animatable bone armature with control shapes.
- **3:13–6:40 (blocking a kick at 60 fps):** sets frame rate to 60 fps, sets Keying Set to `Location & Rotation`, keys initial rest pose (`I`), lifts knee (`R -> X`), extends leg at frame `25`, then copies rest pose back at the end — catches and fixes a **trailing toe/foot interpolation glitch** (`5:24`) by adding intermediate keys on the lower leg/foot.
- **6:58–7:25 (export back to Studio):** trims timeline `End` frame to `35` (warns **never leave default `250`**, or Roblox plays 4 seconds of dead air!), clicks `Export animation` (copies baked text to clipboard), goes back to Studio plugin -> `Import animation`, pastes (`Ctrl+V`), and uploads to Roblox.

## Technique (my words)
1. **Always zero the rig to `(0, 0, 0)` before exporting from Studio** to the Blender Rig Exporter add-on, and clean leftover `MetaParts` afterward.
2. **Trim Blender's timeline `End` frame to your exact last keyframe** before clicking `Export animation` — otherwise you bake empty frames to clipboard.
3. **Key all bones (including feet/toes) on rest holds** so unkeyed child bones don't drift through the floor during kicks.

## What I take / fix
- **Origin `(0,0,0)` + trim `End` frame + clean `MetaParts`** are the three gotchas in the classic Roblox Blender Rig Exporter workflow.
