STUDIED 2026-12-14
# 3D-to-2D animation shortcut in Blender: `Mixamo` Graph Editor tweaks -> `Grease Pencil` trace
5:32 (331.7s) long, 30 fps. Fast animation workflow (also indexed in `roblox_ui_tutorials`) importing Mixamo motion onto a base mesh, adjusting posture/speed in Blender's Graph Editor, and tracing stylized 2D line art in `Grease Pencil`.

## What the frames show
- **0:18–1:12 (Base mesh -> Mixamo / Rokoko mocap):** takes a low-poly base mesh (`0:18.0`), auto-rigs via `mixamo.com` (`0:36.0–0:54.0`, warning to check commercial licenses vs Rokoko `1:12.0`), and downloads the walk cycle FBX.
- **1:30–2:42 (Graph Editor posture, timing & exaggeration):** adjusts spine forward lean by dragging the rotation F-curve vertically (`1:48.0–2:06.0`), compresses speed to `30 frames` (animating on `3s`) by **scaling all keyframes horizontally** (`2:24.0`), and amplifies arm swing by scaling curves vertically (`2:42.0`).
- **3:00–5:24 (`Grease Pencil` roughs -> design -> clean ink):** traces structural key poses over the 3D mannequin on a `Grease Pencil` layer (`3:00.0–3:54.0`), layers costume features (`Batman` / character silhouette) using copy/sculpt tweaks (`4:12.0–4:48.0`), drops rough opacity, and draws clean gap-free ink + color (`5:24.0`).

## Technique (my words)
1. **Never treat Mixamo/mocap clips as rigid — reshape them in 10 seconds inside the Graph Editor:** vertical curve move = posture lean offset; horizontal keyframe scale = step tempo/fps; vertical curve scale = swing exaggeration.
2. **Use `Grease Pencil` over an animated 3D base strictly to lock proportions/foreshortening on your rough pass, then layer stylized costume + clean ink on a fresh layer.**

## What I take / fix
- **3 Graph Editor mocap modifiers (`vertical offset = lean`, `horizontal scale = timing/ones-twos-threes`, `vertical scale = amplitude`)** work directly for 3D Roblox Mixamo retargeting too, even without tracing 2D!
- Always verify Mixamo/third-party mocap license restrictions before commercial shipping.
