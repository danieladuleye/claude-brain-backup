STUDIED 2026-12-14
# Adobe Animate CC Crash Course in 21 Minutes — `21:13, 23.98 fps`

## What the frames show
- **00:42.4–04:14.5:** Creates a `1920x1080 @ 12 fps` document, draws a rough bouncing circle with Brush (`B`) + `F7` blank keyframes + Onion Skin (extending the `Loop` range bracket back to frame 1), and fills frames with Paint Bucket (`K` using **`Close Large Gaps`**, stepping frames quickly with `,` and `.`).
- **04:57–08:29.1:** Locks completed layers (`Layer 1` flower petals -> `Leaves` hold -> `Stem` straight-ahead) using `F5` (extend hold) / `Shift+F5` (delete frames), compares **`SWF` (`Ctrl+Enter`, preserves vector, hard to share)** vs **`Export Video/Media -> H.264` via Media Encoder (`07:46.7`, warns Media Encoder must be open beforehand so it doesn't glitch)**.
- **09:11.5–16:15.8:** Converts a flower face to a **Graphic Symbol (`Modify -> Convert to Symbol`)** and steps through frames with `F6` (`duplicate keyframe`), then swaps the face inside the symbol once and watches every frame update (`09:53.9–10:36.4`). Demonstrates **`Edit Multiple Frames` (`11:18.8`)** to scale/re-center every frame simultaneously, **`Convert Layers to Symbol`** + **`Ctrl+D`** to make 3 flower clones (`12:43.6`), offsets their **`Frame Picker -> First Frame` (`frame 1, 3, 6`, `13:26.1`)** so they don't bounce in unison, and cleans up leaves using `Line Tool` bent with `V` (`15:33.3`) while marking the rough sketch layer as **`Guide` (`16:58.3`)** so hidden layers don't render.
- **17:40.6–20:30.3:** Creates a **Motion Tween** on a Sun symbol (`layer turns yellow`), drags the end position and bends the green motion path with `V` into an arc (`19:06.5`), then adds a counter-rotating `little face` Motion Tween inside the Sun symbol (`Ctrl+Shift+V` paste in place) so the face appears to turn smoothly toward the flowers as it passes overhead.

## Technique (my words)
1. **Desync duplicate Symbols with `First Frame` offsets:** Instead of making 3 separate background props/crowds, duplicate one `Graphic` symbol (`Ctrl+D`) and set `Frame Picker -> First Frame` to `1`, `3`, `6` so every copy cycles organically out of phase.
2. **`Guide` layers vs hiding eye icon:** Hiding visibility in Animate CC still exports that rough sketch in `SWF`/video renders unless you right-click the layer and mark it `Guide`.
3. **Bendable `Line Tool` for fast vector cleanup + fake 3D turn:** Drag straight strokes with Line Tool and curve them with Selection (`V`) instead of wrestling Bezier Pen handles; pair an arc Motion Tween on a head with an opposing nested Motion Tween on facial features (`counter-rotation`) for cheap 2.5D head turns.

## What I take / fix
- Always keep `Edit Multiple Frames` in mind before converting multi-layer hand-drawn shots into a symbol if the whole shot drifted off-center on stage.
- Remember the `,` / `.` step keys while clicking `K` with `Close Large Gaps`—turns coloring 24 vector frames into a 20-second pass.
