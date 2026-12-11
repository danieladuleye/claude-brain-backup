STUDIED 2026-12-10
# A procedural "hand-drawn" cartoon explosion in a compositing app (a motion-design tutorial)
14:27 long, 25 fps. No frame-by-frame drawing; everything is built from shapes and effects.

## What the frames show (every ~27 s)
- **0:00:** the final effect: a white cartoon cloud explosion with an outline.
- **0:50–2:30, the core trick:**
  - a **white circle scaling 0 to 100 from its bottom-right anchor** with a **fast-out ease** (punches in, then settles slowly);
  - **a second, black circle on top scaling slightly later and slower** that **eats the white circle**, leaving a crescent that thins and vanishes. That's the "cloud puff appears and dissipates" shape.
- **2:30–4:30:**
  - pre-comp cropped tight;
  - **duplicated many times, rotated and scaled around a shared anchor**, so the puffs bloom out of one point in a lumpy cloud silhouette;
  - front puffs layered above back ones so they overlap like a drawn cloud.
- **4:30–6:00:** made to look hand-drawn: the edges roughened with a turbulent noise displacement (a grey noise frame is shown); **"posterise time" to step it at 12 fps** (on twos).
- **6:00–9:00:** an outline pass (a stroke around the cloud alpha) and inner line details.
- **9:00–14:00:**
  - colour: a toon orange/yellow fill with darker shading at the bottom;
  - a white flash at the start;
  - the final looping explosion on a transparent background.

## Technique (my words)
1. **Puff = a white circle grows, a black circle grows slightly later and eats it.** The leftover crescent is the dissipating edge. Ease: very fast start, long slow settle.
2. **Cluster many puffs from one anchor** with random rotation and scale.
3. **Fake the hand-drawn look:**
   - noise displacement on the edges;
   - **step the time to 12 fps**;
   - an outline stroke.
4. **Toon colour:** a flat fill, a darker bottom shade, an initial white flash.

## What I take
- **The grow-then-eat circle** is a great procedural method for Roblox too. A ParticleEmitter or a UI/beam texture can't do it directly, but **a flipbook baked from this method** gives cheap cartoon smoke.
- **Stepping procedural animation to 12 fps** is what makes it feel drawn. Remember this for any code-driven VFX: quantise the time.
