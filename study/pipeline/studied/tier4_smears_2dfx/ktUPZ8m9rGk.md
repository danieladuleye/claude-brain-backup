STUDIED 2026-12-10
# Impact frames: what, how they're built, when to use them (an animator's explainer)
3:37 long, 30 fps. Talking head plus anime-style examples (not reproduced) and his own stick figure demo.

## What the frames show (every ~5 s)
- **0:10–0:40, the types:**
  - **solid white or black flashes**;
  - **black and white with the character as a silhouette or shadow** (a punch with jagged white speed lines on black);
  - **inverted** (all black, only the light parts of the character);
  - **painterly**: a brushy, high-contrast rendering in a different style;
  - a **smear and impact hybrid** (a white background but the character keeps the show's style, with a painterly brush);
  - **graphic**: typography and shapes in the background (a big "PUNCH"-style word on radiating stripes).
- **1:40–2:20, step-by-step setup with a stick figure throwing a ball at a wall:**
  1. **animate the action normally first**;
  2. **find the collision frame**;
  3. **add an animation layer on top and push the following drawings later** on the timeline to make room;
  4. insert the impact frames: **a black frame with only bits of the ball/highlights, then a white frame with only the shadow shapes**; radial black and white lines burst from the wall point.
- **2:30:** side by side: "impact frame", "longer impact frame" and "no impact frame" versions of the stick throw. Compare and decide the length.
- **2:50:** a minimal stick figure example from a well-known action anime style (a calm figure).

## Technique (my words)
1. **An impact frame is a light flicked on and off:** action, then the impact frame(s), then the follow-up action.
2. **Build it after the motion works:** insert at the frame *after* first contact, shifting the rest of the timeline later.
3. **Typical pair:**
   - black with highlights only, then white with shadows only (or the reverse);
   - radial lines from the contact point.
4. **Length is a creative choice** (1–4 frames). A/B test with and without.
5. **Style contrast boosts it:** painterly or traditional impact frames inside a digital show.

## What I take
- **In Krita:**
  - keep impact frames on their own layer;
  - insert 2 frames (black with white highlights; white with black shadows) right after contact, with radial lines aimed at the contact;
  - then shift the follow-through later by 2 frames.
