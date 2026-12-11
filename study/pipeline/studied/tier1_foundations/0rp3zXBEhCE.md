STUDIED 2026-12-10 (a 58-minute demo; sampled sheets plus targeted frames at 3:05 and 23:40)
# SBW: In-betweening and Timing Charts Demo (TV Paint)
57:56 long. The character is a fan-submitted mouse; the action is a side step, a dip into a pose, then an air punch and a second pose. Keys and breakdowns were already tied down before recording.

## What the frames show
- **3:05, every 2nd frame:** at this point he is rolling the tied-down keys. The canvas shows one drawing held while he talks; the timing chart sits in the top-right corner of each drawing (a circled letter).
- **23:40 onwards (every 10 s), point-to-point:**
  - the canvas starts nearly blank: **only a few dots and short tick marks** placed where the in-between's accents will be (eye corners, the snout tip, where the head meets the neck, fur tufts, ear tips);
  - then contour lines are drawn connecting those dots;
  - the light table is turned *off* while connecting, so he sees arcs and not a traced overlay;
  - the next tiles show the finished mouse in-between, with the old key faint.

## Technique (my words)
1. **Order:**
   1. time the keys and breakdowns on the timeline;
   2. write a chart on each key;
   3. draw the in-betweens in chart order (the middle first);
   4. flip constantly between previous and next while drawing.
2. **Point-to-point (dot-to-dot):**
   - before any lines, mark the accent points: sharp turns, direction changes, feature corners;
   - place each dot on its own arc between the two keys;
   - then connect the dots;
   - it trains you to see the hidden arcs and keeps the performance consistent.
3. **Big gaps with rotation:** don't halve the snout position. Rotate the head as a 3D form, so the snout follows its circular path.
4. **Trust your gut:** sometimes the correct in-between is a new drawing that doesn't literally sit between the keys.
5. **Use the light table only where the spacing is very tight** (almost overlapping drawings). Elsewhere, draw from understanding.
6. Two timing charts can affect one drawing (for example a head on one chart and an arm on another). Handle each part separately.

## What I change
- **This is the method I should use when drawing by mouse:**
  1. compute or mark accent points for the new frame on arcs between keys (head centre, hip, hand and foot tips, elbow, knee);
  2. draw the contours through them.
- That's literally what `run_poses.py` did at joint level. The missing part is arcs (I used linear angle interpolation) and accents on the drawing *shape*, not just the skeleton.
