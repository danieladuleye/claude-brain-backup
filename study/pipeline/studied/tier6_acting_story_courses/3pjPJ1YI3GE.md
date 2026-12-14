STUDIED 2026-12-14
# Auto Lip-Sync in Adobe Animate (Visemes, Symbols & Fine-Tuning) — `7:26, 29.97 fps, Chit Chad`

## What the frames show
- **01:29.2–02:43.5:** Shows a complete pre-built **viseme mouth chart** (`Ah/Ee/Oh/Oo/L/R/M-B-P/Th/F-V/Ch-J-Sh/Neutral`, with subtle jaw-shift variants) alongside a character rig, then selects all mouths -> `Convert to Symbol` (`Graphic`).
- **03:13.2–04:12.7:** Inside the Mouth symbol's embedded timeline, places each viseme onto its own keyframe aligned to a head-guide position and **labels every keyframe (`close`, `EE`, etc.)** in `Properties -> Label` for instant lookup.
- **04:42.4–05:56.7:** Imports voiceover audio onto its own scene layer (`File -> Import to Stage`), extends frames (`Insert Frame` across the timeline so waveform shows), selects the Mouth symbol, clicks **`Lip Syncing` in `Properties -> Object`**, maps each viseme sound slot to its keyframe using the **`Frame Picker` popup (`05:27.0`)**, selects **`Sync with audio in layer`**, and lets Animate auto-key the entire dialogue track.
- **06:26.4–06:56.2:** Scrubs back through the voiceover (`"This voiceover is meant to test..."`) and overrides mis-guessed keyframes via **`Properties -> Object -> Frame Picker`** (`06:26.4`) and drops the rigged head into a full scene (`06:56.2`).

## Technique (my words)
1. **Build one labeled Viseme Graphic Symbol per character rig:** Put all ~12 standard phoneme mouths (`Neutral, Ah, D, Ee, F, L, M, Oh, R, S, Uh, W-Oo`) aligned to the exact same head anchor point inside one symbol and label each keyframe.
2. **Automate the 80%, polish the 20% manually:** Let Animate's `Lip Syncing -> Sync with audio in layer` lay down initial phoneme timing and labeled keyframes automatically, then scrub syllable peaks and swap wrong mouths in 2 clicks using `Frame Picker`.
3. **Include slight jaw displacement inside the mouth shapes (`stylistic`):** Baking subtle chin drops on `Ah/Oh/Oo` visemes gives rigs lively talking weight without needing a separate jaw-bone track.

## What I take / fix
- Always extend the main scene timeline (`F5` / `Insert Frame`) *after* importing dialogue audio onto its layer—with only 1 frame visible, Animate cuts off the audio waveform and mis-syncs detection.
- Keep head outline as a locked guide layer inside the mouth symbol during alignment so mouths don't drift sideways when auto-swapping.
