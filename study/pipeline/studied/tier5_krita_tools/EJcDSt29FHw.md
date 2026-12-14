STUDIED 2026-12-14

# Animating with Krita Animation Curves (`Transform Mask` Ball & Taco Run) — `8:22, 23.98 fps, Krita`

## What the frames show
- `00:16–02:14`: Opens `Window -> Workspace -> Animation` (`Animation Curves` + `Animation Timeline`), draws a circle on a Paint Layer, and proves why clicking **Add Keyframe directly on a Paint Layer** only allows **`Opacity`** animation (`02:14`).
- `02:30–05:35`: Adds **`Add -> Transformation Mask`** onto the ball layer (`02:30`), revealing `Position X/Y`, `Scale`, `Rotation`, and `Shear` channels in `Animation Curves`; keys `frame 0` -> `24` -> `12` downward drop (`03:21`), enables **Bezier Curve Interpolation** on `Position Y` handles (`03:54–05:01`) for smooth gravity hang/snap, and adds **`Scale` squash/stretch** at ground impact (`05:01`).
- `05:51–08:05`: Hybrid demo — draws a `4`-frame frame-by-frame **running Taco** (`contact`, `down`, `pass`, `up`), adds a `Transformation Mask` over it to slide `Position X` cleanly across the screen (`frame 0 -> 36`), and **copies/pastes the 4-frame run cycle keyframes** along the timeline so the sprite cycles while traveling (`07:15–08:05`).

## Technique (my words)
1. **Never try to curve-animate a bare Krita Paint Layer:** Paint Layers only expose `Opacity`; attach a **Transformation Mask** (`Add -> Transformation Mask`) whenever you need tweened position, scale, rotation, or shear.
2. **Isolate & curve-edit one channel (`Position Y`) at a time:** Toggling off unused transform channels and dragging Bezier handles turns stiff linear ball drops into weighted bounces cleanly.
3. **Combine short `4`-frame traditional cycles with a `Transform Mask` slide:** Repeating a hand-drawn 4-frame loop across a keyframed `Position X` mask avoids redrawing walk/run traversal frame-by-frame.

## What I take / fix
- Always separate looping frame-by-frame leg/arm drawings from screen traversal (`Position X` on a `Transform Mask`) in Krita so cycle speed and screen travel stay independently editable.
- Tune `Position Y` Bezier tangents steep into the ground contact keyframe and flat across the top apex to sell gravity without manual spacing charts.
