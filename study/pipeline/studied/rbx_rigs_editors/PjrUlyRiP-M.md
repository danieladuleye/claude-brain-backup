STUDIED 2026-12-14
# "Altix / Ultiks balls" technique in Moon Animator: keeping feet planted with welded spheres + onion skin
1:14 long, 30 fps. Short Moon Animator trick for preventing foot sliding on R6 rigs without IK.

## What the frames show
- **0:00–0:22.5:** inserts two small Sphere parts and aligns one directly under each foot of the R6 rig.
- **0:27.0:** welds each sphere to its corresponding leg (`Left Leg`, `Right Leg`) and **makes sure `Animatable` / rig tracking is enabled** (or welded inside the rig so Moon Animator tracks them).
- **0:31.5–0:58.5:** turns on **Onion Skin (`B`)** in Moon Animator; as the torso moves/leans forward or rotates, the red onion-skin ghost shows where the foot-balls were on the previous frame, and the animator repositions the character/legs so the current foot-spheres land right back on top of the onion-skin spheres (`0:40.5–0:49.5`).
- **1:07.5–1:12.0:** final playback shows grounded foot placement with zero skating.

## Technique (my words)
1. **Visual pin markers under feet:** welding tiny temporary spheres under both feet makes tiny sub-stud foot drift immediately obvious against the baseplate grid and inside Onion Skin ghosts.
2. **Pin against Onion Skin (`B`):** during stance frames, adjust `Rig.CFrame` / leg rotation until the foot-sphere matches the previous frame's onion-skin sphere, then delete the spheres before final export.

## What I take / fix
- **Temporary foot-pin spheres + Onion Skin (`B`)** is the simplest possible Moon Animator anti-skate check for R6 idle shifts, combat steps, and walk cycles.
