STUDIED 2026-12-10
# Hit impact VFX with a particle system (a game VFX tips channel, engine particles)
7:06 long, 30 fps. Engine editor footage with yellow cursor highlights; the transcript covers only the first part.

## What the frames show (every ~13 s)
- **0:00:** the final effect: an orange fire burst with sparks on a stylised character hit.
- **0:50–1:40:** **all the textures and materials are created first** (fire flipbook, spark, glow, ring), named to match.
- **1:40–3:20, the fire particle system:**
  - a **9-frame fire flipbook** (optimised for mobile; more frames are smoother);
  - **random start lifetime** so particles don't spawn and die together;
  - a sphere emitter with a small radius (the hit point is small);
  - **limit velocity over lifetime** for a fast burst that brakes;
  - **burst emission with zero delay**.
- **3:20–5:20:** sparks added (streaked, gravity), then a flash (a big soft quad for a few frames).
- **5:20–6:30:**
  - a 2×2 fire flipbook ("random between 4 frames");
  - a ring or shockwave;
  - **a point light added** for a flash on the scene.
- **6:50:** final composite: fire burst, sparks, flash, light, smoke.

## Technique (my words)
1. **Plan the texture list first:** fire flipbook, spark streak, flash glow, shockwave ring.
2. **Layer the effect:**
   - **flash** (1–3 frames, big);
   - **core burst** (fire flipbook, burst emission, velocity limit for a punch-then-stop);
   - **sparks** (stretched, gravity);
   - **ring**;
   - **smoke**;
   - plus a **light flash**.
3. **Randomise the lifetime, rotation and flipbook start frame** so it doesn't look mechanical.
4. **Optimise:** few flipbook frames for mobile.

## What I take (Roblox, directly)
- **A hit VFX for Roblox:**
  - one Attachment with emitters for a flash (very short lifetime, large), a fire/burst flipbook (Burst via :Emit, Drag for the velocity braking), sparks (Squash / velocity-stretched, Acceleration downward) and a ring (a ParticleEmitter or a growing Beam/mesh);
  - plus a PointLight tweened up and down over about 0.1 s;
  - randomise Rotation, Lifetime and the flipbook start (FlipbookStartRandom).
