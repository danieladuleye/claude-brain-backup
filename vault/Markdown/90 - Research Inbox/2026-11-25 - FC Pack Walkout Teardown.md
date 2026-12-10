---
tags: [research, fc, fifa, pack-opening, walkout, cutscene, camera, vfx]
status: Researched 2026-11-25 from 6 YouTube clips at 1 to 2 frames a second (no audio analysis). Built as the walkout in the walkout test place, Edit mode only, not playtested by me.
---

# FC pack walkout teardown (FC 27, FC 26, FC 25, FIFA 23)

Related: [[2026-11-01 - Card shop prototype goal and research]]

Clips studied (frames only, no transcript):
- FC 27 reveal, Bellingham TOTW 91 (YouTube YLSLSGpF5OA, 34s)
- FC 27 double walkout, base gold 85 and 87 (SryCTKXTsvc, 47s)
- FC 27 beta pack animation (4h_5t5X0oq0)
- FC 25 Icon walkout, Puyol (j_J6aum_rX8, 24s)
- FC 25 TOTY Vinicius (IcI7ngawVIY)
- FIFA 23 walkout explained (f7Ooy3CAmJI, 25s)

## FC 27 beat sheet (the current template)

| Time | Beat | Camera | What is on screen |
| --- | --- | --- | --- |
| 0 to 4s | Arrival | Low on the pitch, slow tilt up | Night stadium, gold roof halo, thousands of phone lights twinkling in the stands. A gold streak (the pack) flies over at 0.5s. Its colour is the first rarity tell. |
| 4 to 8s | Position | Looking straight up, slow drift | Drones assemble the position letters ("RM", "ST") in the sky as a dot matrix. A few drones fly across the frame. |
| 8 to 10s | Nation | Pan to a hanging LED screen | Nation flag fills the screen. Drones keep flying past. |
| 10 to 18s | League, then club | Push to the main FUT screen | League banner (FC 26/27 base packs show it as a separate beat), then the club crest slams onto the big gold screen. Smoke rolls at the screen base. |
| 18.5 to 19s | Wipe | Dive into smoke | Grey smoke fills frame, hard transition to the podium. |
| 19.5 to 23.5s | Card | Locked on the card, spotlights sweeping | Card on a lit podium: stats, flag and badges visible, face is a black silhouette, no name, OVR counts up (66, 83, 85, 87, 88, 90, 91) while a value counter ticks. The count eases out: the last numbers hang. |
| 24 to 26s | Walk out | Static | The player walks in from the side in front of the card. The face and name appear on the card as he arrives. |
| 26s on | Hold | Static | Player stands beside his card. Ends on input. |

Other versions:
- **FC 25 Icon**: same order (position "CB", flag, Icon badge) but in a dark sci-fi tunnel the camera flies through, the silhouette walks towards camera inside the tunnel, then the white Icon card and a celebration.
- **FIFA 23**: gold ring podium. Card rises, OVR climbs with the flag, position letters on side banners, then the face, then the player runs in.
- **Double walkout (FC 27)**: two cards, both players walk out and celebrate together.
- **Board pack (no walkout)**: no stadium show, the card just drops in.

## What makes it work
- **Three information beats before the payoff.** Position, nation, club. Each narrows who it could be. The player is guessing the whole time, and that is the dopamine, not the effects.
- **The rarity tell comes first and is colour only** (the streak). Everything after is a slow reveal.
- **The silhouette beat:** you see the stats and rating before the face. The count-up eases out.
- **Night lighting, gold accents, everything else dark.** Light lives in the screens, phone lights, halo and spotlights.
- FC 27 is about 30s. It is skippable and the community knows the tells (the "how to tell if it's a double walkout" videos exist).

## How we built it (Roblox)
- Order kept: flare, drones spell the position, flag on the hanging screen, edition on the main screen (Empire has no club crests, so the third beat falls back to the edition art and name), smoke wipe, silhouette card with the rating count-up, the rig walks out of the tunnel behind the card, reveal, cheer.
- About 16s, any input skips straight to the end state, and a 45s watchdog restores the camera and HUD.
- **Drones:** a 5x7 dot font, each lit pixel a 2x2 cluster of neon balls, moved with goal plus exponential smoothing through `workspace:BulkMoveTo`. At a pixel size of 3.4 with a 1.1 stud ball, the letters read from about 100 studs.
- **Studio edit-camera trap (confirmed 2026-11-25):** setting `workspace.CurrentCamera.CFrame` from a plugin in Edit mode drifts back towards the old `Focus`. Set `Camera.Focus` in the same call or the preview screenshot shows the wrong angle.
- **Streaming trap (confirmed 2026-11-25 in Daniel's test):** a cutscene stage far from spawn is not on the client under StreamingEnabled. The client threw `Card is not a valid member of Podium`. Fix: `Model.ModelStreamingMode = Persistent` on the stage, plus `WaitForChild` on the parts the client indexes.
- **Skin tones:** pixel sampling the portrait failed. The Icon art is sepia and the promo art is full body, so the face region is wrong. We set each card by eye against a 7-step palette.
- Unverified: audio mix (no crowd or firework sound picked yet), timing feel in a real run, mobile layout of the prompts.

## Daniel's verdict and the rebuild (2026-11-25, same day)
- He rejected the stadium plus drones version as "hot ass": it was an unpolished 1:1 copy of FC 27, the stadium build looked bad and the rigs looked ugly. **Lesson: use a reference to learn what makes it work (the tells, the silhouette, the slow reveal), then design our own. Never rebuild the reference's set.**
- He also rejected Empire's 2D pack art as slop. Use the plain pack mesh and recolour it per pack type.
- Rebuilt as our own design, a dark light tunnel:
  1. The pack drops in and the player taps to open it.
  2. Two shakes leak the rarity colour, then it bursts.
  3. Tier-coloured pillars ignite towards the camera.
  4. Position, nation and edition slam in on screen.
  5. The gate flares and the player walks out as a silhouette (the rig is tinted near-black, then its colours flood back).
  6. A key light hits him and the 3D card spins in beside him.
- Silhouette trick: Roblox will not backlight a light-coloured rig into a silhouette, even at Ambient 36. Tint the body parts near-black and hide the face decal, then tween back at the reveal.
- TextScaled caps at 100px, so big title text is laid out small and scaled up with a UIScale based on viewport height. A CanvasGroup blurs when scaled, so a plain Frame is faded per element instead.

## Third build: the walkout inside the opener (2026-11-25)
- The tunnel was rejected too: no juice, no innovation, and a tap during the pack drop skipped the whole sequence.
- **What worked was starting from Daniel's own opener** (Empire PackOpenAnim: three smacks with ring bounce, hit stop, flap tear, edge shards, tease by power) and putting the new idea inside it.
- A walkout card dives into the lens and becomes a giant glowing doorway in a black void. Three tells hit the card (shards off its edges, hit stop, FOV kick, rising pitch). It burns white, the player walks out through the card as a silhouette, and the card spins to show its face behind him.
- Confirmed in Studio stills: SurfaceGui glow images need Brightness 3 to 4 to read in a dark scene, and Atmosphere density above about 0.3 eats them.
