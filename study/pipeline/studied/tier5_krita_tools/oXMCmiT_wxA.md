STUDIED 2026-12-14
# Krita Animation Basics & Fireball Bounce Setup — `14:15, 29.97 fps, Winged Canvas / Josh`

## What the frames show
- **00:57–03:30:** Sets up a `1920x1080 @ 100 ppi` custom preset (`"Save"` predefine, noting `300 ppi` slows playback), switches to the `Animation` workspace, and restores missing `Color Wheel Picker` and `Brush Preset` dockers via `Settings -> Dockers`.
- **03:45–05:13:** Breaks down Krita timeline cell states: gray empty cells vs **diagonal-striped blank frames with blue border** vs **solid blue drawn cells**; flips frames with **arrow keys** and explains the **orange scrub marker** (`Stop` snaps playhead back to playback origin like frame 3, while `Pause` holds at the current frame).
- **06:10–10:50:** Uses `Skip Forward/Back` to jump strictly between drawn keys (fast spacing onto 2s), toggles `Drop Frames` ON for real-time blocking and OFF for polish, sets **Onion Skin** (`10` max before/after, advises keeping `1–3`, `74%` tint, individual + master opacity bars, custom colors), adds `Import Audio` (`speaker` icon), and compares **`Auto Key Blank`** vs `Auto Key Duplicate`.
- **11:23–13:46:** Animates a **50-frame bouncing fireball** and shows an `FFmpeg`-free export workaround: export as a PNG Sequence -> Windows Photos / Video Editor (`Ctrl+A -> Create a new video -> Place in storyboard -> Set duration 0.03s -> Export`).

## Technique (my words)
1. **Use 100 ppi at 1920x1080 for animation:** High print DPI (`300 ppi`) bloats memory and chokes timeline scrubbing without adding screen pixels.
2. **Pause vs Stop playhead behavior:** Use `Pause` when inspecting a specific broken frame mid-playback; hit `Stop` when you intentionally want to snap back to the loop start frame.
3. **Keep Onion Skin lean (1–3 frames):** Maxing out 10 ghosts clutters silhouettes; rely on distinct previous/next tint colors and `Auto Key Blank` for straight-ahead redraws vs `Auto Key Duplicate` for minor facial/mouth edits.

## What I take / fix
- Customize the default `Animation` workspace once (`Color Wheel` + `Brush Presets` restored) so switching layouts doesn't hide painting tools.
- `Skip Forward/Back` across drawn keys is the fastest way to step through stepped 2s/3s animation without counting empty hold frames.
