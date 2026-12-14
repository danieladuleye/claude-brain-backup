STUDIED 2026-12-14
# Simple Walk Cycle in Blender 5.0 (`Pierrick Picaut`): `Contact/Passing/Up/Down`, `Shift+E` Breakdowner, and single-controller rule
19:05 (1145.3s) long, 30 fps. Clean Blender 5.0 walk-cycle blocking lesson using `P2Design` rigs without touching the Graph Editor yet.

## What the frames show
- **0:02–0:04 (Blender 5.0 Library Override & Action Slots):** links rig from Asset Library -> `Library Override -> Make Selected & Content` (`02:14.3`), applies `Ctrl`-mirrored hand poses from Pose Library, creates a new Action + Blender 5 Slot (`04:28.6`), enables **`Only Insert Available`**, uses `K -> Whole Character`, and solos torso/arms/legs collections.
- **0:06–0:11 (Contact & Passing poses + `Ctrl+Shift+V` mirror):** builds **`Contact`** (`1, 13, 25`: contrapposto opposing hips/chest, torso forward lean, feet slightly tucked inward, elbows angled slightly out) and **`Passing`** (`7, 19`: weight shifted over straight supporting leg, raised supporting hip, hips/chest X-rotation zeroed via `Alt+R`, **delayed arm drag**, `06:42.9–08:57.3`), toggling `T -> Constant` + color-coding key types (`R`, `11:11.6`).
- **0:13–0:17 (`Up` & `Down` poses + `Shift+E` Breakdowner + foot yaw):** centers planted foot linearly using **`Shift+E` (Breakdowner at 0%)** on `Up` (`10, 22`: highest apex, heel roll `13:25.9`) and `Down` (`4, 16`: lowest weight absorption, trailing arm ease-out `15:40.2`), then adds subtle Z-axis foot yaw on heel strike flattening as the foot plants (`17:54.6`).

## Technique (my words)
1. **Use `Shift+E` (Breakdowner at neutral 0%) on the grounded foot between Contact and Passing:** guarantees constant linear foot-slide speed so feet don't jitter or skate on the floor.
2. **Strictly rotate feet with ONLY the Heel controller (never mix Foot + Heel controllers on the same roll):** prevents counter-rotating tangles when polishing curves later.
3. **Add `Arm Drag` on Passing and slight foot outward-yaw before Contact:** breaks robotic symmetry while blocking with `Constant` interpolation.

## What I take / fix
- **Block walks strictly at `Contact (1,13,25) -> Passing (7,19) -> Up (10,22) -> Down (4,16)` using `Ctrl+Shift+V` mirror paste + `Shift+E` linear ground-foot breakdown** before ever opening the Graph Editor.
- Remember **`Only Insert Available`** in Blender Preferences so `K -> Whole Character` doesn't pollute Actions with unlocked channels.
