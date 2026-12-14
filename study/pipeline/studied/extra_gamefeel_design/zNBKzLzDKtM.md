STUDIED 2026-12-14
# Too Much is Just Right (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:05.9–01:04.5**: Inspects Kazuya's *Smash Ultimate* triple spin kick where torso twist pushes bone weights near breaking (`00:05.9–00:11.7` red arrows matching *Tekken* source `00:29.3–00:35.2`). Contrasts **`NOT ENOUGH` vs `JUST RIGHT` (`00:58.7–01:04.5`)** uppercuts: when an attack looks "fine" in preview, pushing the twist/extension way further is almost always what reads strongly at real gameplay speed and camera distance.
- **01:10.4–02:20.8**: Contrasts *Smash 64* rigid-shoulder dummies (`01:16.3–01:22.2` locked upper-arm origins incapable of sliding shoulders forward/back) against modern flexible rigs (`01:45.6–01:51.5`), warning directors **not** to sand off pose breakage caught on freeze frames at the expense of live momentum — citing *Virtua Fighter* (`01:57.4–02:20.8`) twisting upper and lower body nearly 180° opposite.
- **02:26.7–02:44.3**: **Overshoot & Settle (`Kirby's Adventure` NES Needle Frame 3 -> Frame 4)**: linear/snap animations push slightly *past* their target extreme (`Frame 3`), then pull back one notch (`Frame 4`) for tactile pop.

## Technique (my words)
Attack animations fail far more often from timidity than from exaggeration. Because gameplay moves fast on small screens and distant cameras, **"anatomically polite" twists read limp** — push shoulders forward beyond sockets, counter-rotate hips vs chest aggressively, overshoot linear snap poses by one frame before pulling back, and judge animations *in real-time motion*, never by sterilizing freeze-frame mesh distortion.

## What I take / fix
- Always push Roblox R6/R15/custom attack extremes 20–30% past what looks "reasonable" in Blender's viewport, and unlock subtle torso/clavicle translation on strikes rather than rotating elbows/shoulders from stiff locked pivots.
- Build a 1–2 frame **overshoot -> settle** snap on fast thrusts, needle pops, and UI/weapon pullouts instead of linear ease-out stops.
- Never let freeze-frame joint pinching scare you into toning down peak smear/strike frames if live 60fps playback sells the kinetic hit.
