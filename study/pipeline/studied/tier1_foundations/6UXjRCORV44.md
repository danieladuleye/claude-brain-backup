STUDIED 2026-12-10
# The #1 Animation Principle (How To In-Between): timing and spacing
12:40 long. Screen recording in Clip Studio with a tablet-cam inset. The demo shot is a hammer-slam character (planned from 8:00 to 11:45).

## Frame-by-frame observations
- **2:24–2:56 (contact sheet):** a pencil circle sits at frame 1 on the left and frame 24 on the right, with a 1–24 tick ruler under it. A ghost circle appears halfway between them to show an in-between. A second ruler shows ticks bunched at both ends and wide in the middle: that is an ease in/out spacing chart drawn as a ruler.
- **10:00–11:45 (every 72nd frame), the timeline view:**
  - the keys drawn are A (the character holding the hammer up), the A-extreme (deep wind-up) and B (the slam);
  - the timing-chart ruler is drawn right on the canvas next to the character, with the frame number written at each tick;
  - only after the chart exists are the in-betweens drawn: 3, 7, 9 and 13.
- **11:43, 40 frames at every frame:** this is him drawing with a tablet, not playback. The canvas never changes between consecutive frames. Lesson: in a process video, the information is in the chart and the keys, not in the playback.

## Technique (my words)
- **Timing vs spacing.** Timing is *which frame* a drawing lands on; spacing is *where* it lands. The frame rate is fixed at 24; drawings per second is a choice.
  - Ones are for fast actions: a 5-frame run needs 5 poses.
  - Twos halve the work and stay smooth.
  - Threes are fine if the spacing is good.
  - More drawings does not mean smoother.
- **Four motion types:** constant motion (equal gaps), ease in, ease out, ease in/out. Anything can be built from these four.
- **Workflow:**
  1. Act the move out with a stopwatch, then frames = seconds × 24. His slam acted out at just under 1 s, so he used 17 frames.
  2. Place keys, extremes and breakdowns on the timeline first.
  3. Write a **timing chart** for every gap: ease in, ease out, both, constant, or none.
  4. Name each in-between by the frame it lands on.
  5. Draw them in chart order.
- **Three ways to split a gap:**
  - **halves:** smooth; use when there are many frames to fill;
  - **thirds:** snappier; momentum builds or dies quickly;
  - **favours:** snappiest; the drawing sits just a little off the key it favours. When you only have about 4 frames, favour both keys.
- **The hammer slam chart:**
  - A → A-extreme: a single ease (one in-between, frame 3);
  - A-extreme → B-extreme: two in-betweens, both *favouring A*, so it starts slow and then the hit snaps;
  - B-extreme → B: one in-between favouring B, so the motion settles into B.

## What I change
- My stickman runs and fights used even spacing between code keys (smoothstep everywhere). Real impact needs **favours toward the wind-up, then a 1-frame jump to the contact**.
- Write a timing chart (key, extreme and breakdown frames, plus ease per gap) *before* drawing. That is also what my run_poses.py should express.
- Act the move with a stopwatch to set the frame count instead of guessing.
