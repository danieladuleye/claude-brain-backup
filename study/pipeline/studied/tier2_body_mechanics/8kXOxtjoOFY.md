STUDIED 2026-12-10
# The wave principle, two ways (an industry 2D animator)
14:06 long. Clip Studio diagrams, then the creator analysing their own pieces and professional anime cuts (studied for technique only; no characters reproduced).

## What the frames show (every ~26 s)
- **0:50–1:30:** definitions on the canvas: **a force moving through a subject changes its shape into a wave.**
  - Water: the swimmer is the force, the water is the subject.
  - Flag: wind is the force.
  - Whip: the force is the momentum travelling down the line itself.
- **1:45–2:40, "The first way: Circles":**
  - the subject is split into sections;
  - **two coloured circles (the visible force) slide along it**;
  - each frame, the line bends up over one circle (peak) and down at the other (trough);
  - this makes the invisible force visible.
- **2:40–4:10, "The second way: wavy tail, overlapping action":**
  - start with an **upside-down pendulum** swinging with easing on an arc;
  - add a second section that **drags behind** the first;
  - add a third that drags more, then a fourth;
  - coloured segments (yellow, green, blue) show the chain. **The wave appears by itself, built only from drag and follow-through;**
  - putting the force circles back on shows the same wave.
- **4:10–6:00:** applied to longer chains; coloured dot paths mark where each segment's tip travels, as offset arcs.
- **6:30–9:30, analysing their own animation:**
  - a character's skirt/coat hem and hair swinging, with blue circles drawn over the moving masses to track the "force";
  - **the hem lags the hips, then overshoots.**
- **9:30–12:00, frame-by-frame breakdowns of professional cuts:**
  - very rough black-and-white key drawings of hair and cloth whipping;
  - red marks over them showing where the wave crests are;
  - the shapes are huge and simplified, and the strands break into a few big clumps.

## Technique (my words)
1. **Wave = a force travelling through a subject.** Identify the force (wind, momentum, a swimmer) and where it enters.
2. **Method A (force circles):** move the circles along the subject; peaks over one, troughs at the other. Good for flags and water.
3. **Method B (overlapping chain):** animate the root as an eased pendulum; each next segment copies the previous one, delayed. The delay accumulates down the chain, so the wave emerges. Best for tails, hair, capes and arms.
4. Track the force with drawn circles on your rough to check the crest positions frame to frame.
5. In professional sakuga cloth, crests move fast and the shapes are exaggerated and clumped.

## What I change
- **Method B is how my secondary chains should be computed:**
  - root = eased pendulum or follow of the body;
  - segment i = segment i−1's angle from k frames earlier, plus damping.
  - That gives a natural wave without hand-tuning sine phases.
