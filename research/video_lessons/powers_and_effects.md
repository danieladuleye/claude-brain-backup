# Powers and effects (VFX)

Open this when you make a power, a hit, an explosion, an aura or a trail.

Sources: the effects artist of inFAMOUS Second Son ([inFAMOUS 0:02](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=2s)), four artists on stylized games, Fortnite among them ([stylized VFX 0:04](https://www.youtube.com/watch?v=x30j-PUN1G4&t=4s)), and a Roblox tutorial ([Develuper 0:02](https://www.youtube.com/watch?v=TkNZETIu0CM&t=2s)). **Checked** means it's in [Roblox's particle docs](https://create.roblox.com/docs/effects/particle-emitters).

## Look first, tool second

### 1. Give each power its own way of moving, not just its own colour
**How they did it** ([inFAMOUS 15:26](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=926s)):

| | Smoke | Neon |
|---|---|---|
| Path | Many small swirls | Few, big, flowing curves |
| Edge | Drifts off in the wind | Stays inside a shape, under control |
| Leaves behind | Embers | Long light trails |

**Do:** write three words per power before you touch a particle. If two powers share all three, one of them is a recolour.
**Same idea elsewhere:** Gigantic asks who the character is first (jumpy, clumsy, bookish) and then picks shapes ([stylized VFX 13:56](https://www.youtube.com/watch?v=x30j-PUN1G4&t=836s)).

### 2. Make it look like it would hurt
Smoke alone felt harmless. A friend's cigarette smoke in your face is annoying, the hot end is not. So the force became hot, bright ash, and smoke was only what's left behind ([inFAMOUS 3:18](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=198s)). It also made the power visible at night.
**Do:** every attack gets one hard, bright core. The soft stuff follows it.

### 3. The hero controls it
Their rule: the power is another character, and the hero steers it, it doesn't just appear ([inFAMOUS 26:08](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=1568s)). In the dash, the same ash that leaves the body comes back and forms it again. One movement, start to end ([inFAMOUS 4:06](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=246s)).
**In Roblox:** start from the hand or the body, not from a point in front of it. End on the body too.

### 4. Build it in layers, then move their start times
Layers: gathering energy, flash, main shape, smoke, sparks. All at once looks like a mess. Shift each one a little and you get a build up, a hit and a fade ([stylized VFX 47:32](https://www.youtube.com/watch?v=x30j-PUN1G4&t=2852s)).
**Do:** if an effect looks cheap, change the timing before you add particles.

### 5. Break apart, don't fade out
Old cartoons had no see through paint. Things split into pieces and vanish. Three of the four teams do that on purpose, with a hard edge that eats the shape away ([stylized VFX 20:18](https://www.youtube.com/watch?v=x30j-PUN1G4&t=1218s)), ([stylized VFX 34:51](https://www.youtube.com/watch?v=x30j-PUN1G4&t=2091s)), ([stylized VFX 43:33](https://www.youtube.com/watch?v=x30j-PUN1G4&t=2613s)).
**In Roblox:** you can't write your own shaders. Use a flipbook where the shape breaks up, or shrink pieces quickly. Keep the transparency jump short, not a long fade.

### 6. Bold from far away
Blood in Agents of Mayhem was too fine to read at a distance, so the shape gets harder the further away you are ([stylized VFX 44:19](https://www.youtube.com/watch?v=x30j-PUN1G4&t=2659s)).
**Do:** look at every effect from 100 studs, on a phone sized screen. Can you tell what happened?

### 7. Bright at noon and at night
A bolt that's right by day was the sun at night and blinded the screen, and the night version was invisible by day. They set brightness by hand per time of day ([inFAMOUS 41:17](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=2477s)).
**Checked:** `Brightness` only works when `LightInfluence` is 0. So for powers set `LightInfluence` to 0, and for dust and leaves above 0.

### 8. A few soft lights, not many small ones
Bigger, softer lights at a lower count looked better and ran better ([inFAMOUS 21:00](https://www.youtube.com/watch?v=o2yFxPY2b1o&t=1260s)). **In Roblox:** one PointLight per hit, short, no shadows.

### 9. It must not hide the fight
With 16 characters, everyone's effects together became noise ([stylized VFX 17:04](https://www.youtube.com/watch?v=x30j-PUN1G4&t=1024s)). Keep the hero and the enemy readable: effects bright, streets calm, and something you'll still like the thousandth time you see it.

### 10. One master, many uses
Fortnite and Gigantic both made one good smoke material and used it everywhere ([stylized VFX 21:57](https://www.youtube.com/watch?v=x30j-PUN1G4&t=1317s)), ([stylized VFX 36:25](https://www.youtube.com/watch?v=x30j-PUN1G4&t=2185s)). **Do:** build five good pieces (flash, ring, sparks, smoke puff, streak) and make every power out of them. It also gives the game one style.

## How to run them in Roblox

### The settings that matter
**Checked** in the docs:
- Rate: at most 400 a second per emitter, 100 on phones. Keep it low and use size.
- Big see through particles on top of each other cost the most. Fewer and larger isn't free either, so test.
- Flipbooks: 4, 16, 64 or custom frames, up to 30 a second. Phones with little memory may switch them off, so the effect has to work without.
- `LightEmission` 1 makes it glow and hides the dark parts of a grey picture.
- `Squash` stretches, `ZOffset` decides what's in front.
- `VelocityPerpendicular` lays a particle flat to its path, good for rings.

### Burst, don't leave it running
Emit a set number at the exact frame, not a looping emitter ([Develuper 2:24](https://www.youtube.com/watch?v=TkNZETIu0CM&t=144s)). Put an event in the animation on the frame of the hit, and start sound and particles from it ([Develuper 2:57](https://www.youtube.com/watch?v=TkNZETIu0CM&t=177s)).

### Where the video is wrong for us: who draws it
The tutorial draws hits on the server so everyone sees them ([Develuper 4:10](https://www.youtube.com/watch?v=TkNZETIu0CM&t=250s)). The common advice on [Roblox's forum](https://devforum.roblox.com/t/vfx-fire-from-client-recommended-why-or-server-ok/3660009) is the other way: the server decides that a hit happened, tells the clients, and each client draws it. Reasons given there: server effects look choppy, a new effect can miss its burst if it's emitted right after it's created, and you pay for sending it.
**Do:** you draw your own at once, the server checks, everyone nearby gets a short message (what, where, which way) and draws it from a pool. There's a starting point in `../../templates/luau/ClientVFXPool`. I didn't test it.

**His server script also trusts the aim position the player sends,** and the part he shows has no cooldown or distance check. Add both, or cheaters can fire as often and as far as they like. (My reading of the code on screen at 4:50.)

### Auras
Build them on an empty rig with the same body part names, then copy each part's effects onto the player ([Develuper 5:49](https://www.youtube.com/watch?v=TkNZETIu0CM&t=349s)). Good way to keep fifteen auras in order.

### When it lags
A real case: during a live event in Steal a Brainrot, phones and tablets dropped frames. The cause was the particle emitters in certain events. They fixed those and kept the event ([RDC performance 9:24](https://www.youtube.com/watch?v=bVU69VImiEc&t=564s)). How to find that is in `measuring.md`.

## What doesn't carry over
Fluid simulations, motion baked into textures, shaders per material, tens of thousands of particles. Those are the engines of these studios. Take the thinking: shape, timing, layers, one style.
