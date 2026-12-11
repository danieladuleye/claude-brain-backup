STUDIED 2026-12-10
# Pixel-art animation fundamentals: timing, planning, impact, easing, sub-pixel (a pixel artist's explainer)
6:50 long, 30 fps video. Everything is animated in pixel art inside fake OS windows.

## What the frames show (every ~10 s)
- **0:30–1:10:** a frame rate card; 3 frames of a robot shown side by side; **12 fps (on twos at 24)** recommended for pixel art.
- **1:20–1:40, a "pixels per frame" ruler:**
  - 16 px/frame (fast), 8 px/frame, 4 px/frame (slow) shown with an object stepping along;
  - **speed = distance moved per frame.**
- **1:50–2:30, planning:**
  - the same sprite with a red X (animating the polished sprite directly);
  - **a green check: a primitive shape version (a dot, then coloured limb shapes) animated first**;
  - **cloth as a chain of dots**, each reacting with a delay to the dot above, averaged into a curve.
- **2:40–3:00:** a bouncing object with its **parabola arc drawn first** (dotted path), then only speed to decide.
- **3:30–4:10, impact (an ogre swinging an axe, measured frame by frame at 30 fps):**
  - **idle:** axe on the shoulder;
  - **raise:** 3 frames (axe lifted behind the head);
  - **turn and wind:** about 3 frames;
  - **chop down:** 4 frames, the axe at clearly different angles with big jumps between them;
  - **impact pose held for about 13 frames:** body folded forward, axe flat on the stump;
  - shoulder to contact is about 10 video frames (about a third of a second), then a long hold;
  - labels appear for IMPACT, ANTICIPATION and SECONDARY (a nearby barrel or crate jolts on the hit).
- **4:20–4:50:** **easing**: a crate sliding with step spacing of 1–2 px at the ends and 8–9 px mid-move.
- **4:55–5:10:** **sub-pixel**: a 1 px bob made smooth by fading individual pixels' values across extra frames (animation anti-aliasing).
- **5:10–6:30:** overshoot on objects; "go big, not 1-pixel leg shifts"; design features the eye can track.

## Technique (my words)
1. **Speed = pixels moved per frame;** the frame is on screen much shorter than you think while drawing it.
2. **Plan motion with primitives first** (dots, limb shapes, a path arc), then reskin.
3. **Fast attacks: few frames,** with big spacing jumps (plus a smear if it's choppy), **then hold the impact.** Anticipation can be held as long as you want.
4. **Secondary animation sells weight:** light things react to a heavy hit.
5. **Ease in/out by spacing:** small steps at the ends, big in the middle.
6. **Cloth = a delayed chain.**
7. **Exaggerate the size of the motion.**

## What I take
- My axe or punch timing template at 30 fps:
  - raise about 3 frames, wind about 3, strike 3–4 frames with big jumps;
  - impact held 10–14 frames, with a secondary jolt on contact.
