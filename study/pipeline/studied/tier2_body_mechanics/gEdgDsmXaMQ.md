STUDIED 2026-12-10
# A visualisation technique for looping wave animation (tails, hair, cloth)
22:15 long. A Photoshop screen recording at 12 fps, building a looping tail wave with peak/trough tracking marks.

## What the frames show (every ~41 s)
- **0:00–1:20:** the finished looping wave (a tail) with its guide overlays.
- **1:30–4:00, a quick timing/spacing chart crash course:**
  - a horizontal line = time;
  - ticks = frames (1 and 9 the ends, 5 the middle, 3 and 7 the quarters);
  - spacing between the ticks = how far the object moves per frame.
- **4:00–8:00, the trick:**
  - **a row of guide waves for every frame on one page**: the wave line copied and *shifted right by a fixed step* each frame;
  - **peaks and troughs marked with small circles and labels,** so you can see each crest marching along the line;
  - the shift step × number of frames = one wavelength, so the last frame lines up with the first and **the loop is seamless**.
- **9:00–11:00:** a "TIMING / SPACING" note card and charts for the loop.
- **12:00–20:00, the actual tail:**
  - the **root is attached** (to the cat's rear) and can't move;
  - each frame, the visible part of the tail follows the shifted guide wave;
  - **near the root the wave is clamped to the fixed attachment**, so the segment next to it just bends up and down;
  - crests travel outward to the tip;
  - red guide waves under each drawing show the underlying wave; the tail is drawn over its own frame's guide.

## Technique (my words)
1. **For a looping wave:**
   1. decide the wavelength and the frame count;
   2. step = wavelength ÷ frames;
   3. draw one guide wave per frame, each shifted by the step;
   4. mark the peaks and troughs on every frame.
   - The last frame + 1 step = the first frame, so it loops cleanly.
2. **Attached objects:** follow the guide wave everywhere *except* at the anchor, which stays put. The first segment only rises and falls; crests appear to emerge from the root and travel to the tip.
3. **Interpolate the invisible parts:** only the visible segment must follow the guide.

## What I change
- **A procedural-but-correct recipe for my scarf, tails and capes:**
  - a travelling sine with a fixed root;
  - amplitude growing toward the tip;
  - step = wavelength ÷ frames, so it loops.
  - This is the frame-accurate version of what I improvised before.
