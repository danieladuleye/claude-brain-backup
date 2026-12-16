# Frame-by-frame breakdown: the three reference Shorts

Clips: `refs/01_sneeze_principal.mp4`, `refs/02_santa_dads_room.mp4`, `refs/03_scammer_dad.mp4`.
Every shot was cut out automatically (`tools/analyze_ref.py`) and viewed as a 6-frame strip
(`research/shots/<clip>/sheet_*.png`). The action beats were also viewed at 20 to 30 fps (`research/strips/`).
Narration was transcribed with word timings (`research/<clip>_words.json`).

## 1. Hard numbers

| | 01 Sneeze | 02 Santa | 03 Scammer |
|---|---|---|---|
| Length | 44.8 s | 46.8 s | 45.6 s |
| Format | 1080x1920, 60 fps | same | same |
| Shots | 48 | 52 | 54 |
| Mean / median shot | 0.93 / 0.90 s | 0.90 / 0.85 s | 0.84 / 0.84 s |
| Shortest / longest | 0.20 / 1.55 s | 0.15 / 1.95 s | 0.15 / 1.63 s |
| Words | 194 | 224 | 224 |
| Speech rate | 4.4 words/s | 4.8 words/s | 5.0 words/s |
| Words per shot (median) | 4 | 4 | 4 |

- Narration starts on frame 0 and ends about 0.3 s before the last frame. No intro, no outro, no title card. That way the video loops.
- Cuts land a median 0.05 s (3 frames) before the first word of the next phrase. 72 to 84 % of cuts sit within 0.15 s of a word start. **Rule: one shot per phrase, cut 3 frames early.**
- Almost no shot is ever still: the "still frames" share is 0 in 130 of 154 shots. **The camera always moves** (slow push-in or drift).

## 2. Story formula (all three)

1. **Hook line with the premise** in the first 2 s: "I sneeze every time I see the principal's head." / "Santa came to rob our house." / "A scammer called my dad."
2. **The rule of the world**, stated once: "nobody touches his PS5", "my sneeze can knock down a building", "he never talks and can smell food across the country".
3. **Escalating beats**, 3 to 5 of them, each one a fresh set: bully, Karen, robbers, zombies (01). Cloud, North Pole, moon (02).
4. **"I said, bro, ..." comeback** from the narrator kid, at least once per video. It's the signature line.
5. **Literal cutaway gags**: every exaggeration gets its own shot ("flew into next week" = a calendar flipping 24 → 28; "the only bear you beat was a gummy bear" = a boxing ring with a giant gummy bear; "throw him into the sun" = dad inside the sun).
6. **Twist and punchline** in the last 4 s that pays off the rule: the principal becomes a "national weapon"; a brand-new PS5 under the tree; the scammer locked in with the gorilla.

Recurring cast: **the narrator kid** (black hair, black zip hoodie, a different face per line), **Dad "Gorilla"** (huge muscle body, ginger hair, silent, always appears behind people), and a **one-off victim** (principal, Santa, scammer).

## 3. Shot grammar

The shot types, by share across all 154 shots (rounded):

| Type | Share | What it looks like |
|---|---|---|
| Medium close-up, talking or reacting | ~40 % | Chest-up, low angle, slow push-in, a face swap on the key word |
| Action / physics beat | ~20 % | Sneeze blast, launch, fly-away, crash, jump out of a window |
| Literal cutaway gag | ~15 % | Calendar, elf factory, Earth with a drawn orbit line, gummy bear ring, burnt noodles |
| Establishing wide | ~10 % | Building front, street, crowd shot (zombie horde crane-up) |
| Over-the-shoulder / reveal | ~10 % | Big back or head in the foreground; Dad standing behind someone who hasn't noticed |
| Extreme close-up insert | ~5 % | Hands passing a phone, a toy car losing a wheel, a sack with broken PS5 pieces |

Camera moves (every shot has exactly one):
- **Slow push-in**: the default, about 8 to 15 % closer over the shot, ease-out.
- **Drift / arc**: a small sideways slide around the subject.
- **Crane up / pull back**: reveals scale (thousands of zombies, a reveal behind someone).
- **Whip pan**: follows a flying body; the only shots with heavy motion blur.
- **Tracking**: alongside a flying character or sleigh, the background streams past.
- **Tilt reveal**: tilt down from the face ("tie with no shirt"), then whip up to the shirt spinning on the ceiling fan.

Lenses: wide-ish with low angles on characters (looking up at faces), shallow depth of field (background soft), warm/bright exposure, Roblox Future lighting with soft shadows.

## 4. Character animation

- **R6 blocky rigs.** Dad uses a muscle body mesh package. Everyone else is plain R6 with layered clothing textures and accessories.
- **Pose-to-pose and snappy.** Reactions snap in 4 to 8 frames (0.07 to 0.13 s) with ease-out, then a "moving hold": a slight drift so the frame never freezes.
- **Deliberate moves are slow on purpose**: "Dad turned around, slowly" is a 0.8 s eased 180° turn (`strips/v2_s20_dad_turn_20fps.png`).
- **Big physical moves have a 3-frame anticipation**: Dad crouches, then jumps and rotates to horizontal in about 6 frames (`strips/v3_s16_jump_window_30fps.png`).
- **Launches are rigid tumbles.** Hit characters spin as one stiff body along a ballistic arc toward the horizon until they're a dot (bully, Karen, car, zombies). No ragdoll.
- **Props are held stiffly** in the hand: photo frame, phone, banana shake, PS5, sack, socks.
- Common poses: hold up an object, point, arms crossed, flex, phone to ear, hand on chin, sit, kneel/beg, scream with hands on head, run with arms up, superman fly, sleep in a sleigh.

## 5. Faces (the main acting tool)

- Faces are **2D decals swapped instantly** (on a single frame), timed to the stressed word. A talking close-up typically swaps 1 to 3 times in under a second.
- The style: thick black outlines, white eyes with small pupils, heavy brows, big teeth. The core set: smug half-lids, shocked circle eyes, screaming open mouth, angry teeth, deadpan line mouth ("bro"), big grin, sneeze scrunch, dizzy, goofy tongue, terrified.
- The kid has the widest range. Dad has about 3 faces (blank, glare, yelling). Victims get 4 to 6.

## 6. VFX catalog (all simple, all 2D-feeling)

| Effect | Look | Where |
|---|---|---|
| Sneeze blast | White translucent puff spheres plus long white streak lines, growing forward over ~4 frames, then fading | 01 throughout |
| Shine glint | White 4 to 8 ray star that pops and spins on a bald head | 01 |
| Emphasis rays | Thick yellow strokes radiating around a head, pulsing | 01 (head), 02 (PS5 sack) |
| Dizzy stars | Yellow 8-point stars bobbing around the head | 02 (Santa), 03 (scammer KO) |
| Speech bubble "..." | White round bubble that pops in, then shrinks or shatters into white shards | 02 |
| Landing crack | Black crack lines on the floor plus white dust puffs at the feet | 03 |
| Smell trail | Green wavy line snaking across a map | 03 |
| Highlight ring | Expanding white circle outline around a face | 03 |
| Anger lines | Black spiky marks around a shouting character | 03 |
| Aura | Light-blue ground ring plus glowing parts ("ultimate technique") | 01 |
| Orbit line | Dashed white circle drawing itself around the Earth | 02 |
| Sun / explosion | Full-frame orange-yellow glow with a silhouette | 03 |

Plus props as effects: a building tipping over, a flipping calendar, a tie flying off, a shirt spinning on a ceiling fan, broken PS5 shards bursting out of a sack.

## 7. Captions and post

- **One word at a time**, all caps, white, heavy rounded sans with a thick black outline, centred about 15 % from the top. Word height is about 3.5 % of the frame. No animation, no colour highlights.
- The caption changes exactly with the voice, so it's driven by word timestamps (CapCut auto-captions or similar).
- Motion blur appears only on whip pans and fast impacts, so it's added in post (Roblox renders none).
- Sound: the narrator voice plus cartoon SFX (sneeze, whoosh, crash, slurp). No music bed is audible under the voice.

---

## 8. Shot logs

Format: `#  start  length  what happens  (camera)`. "Kid" is the narrator.

### 01 Sneeze Principal
```
00  0.00 0.83  Hallway wide, kid sneezes: white puff explosion + flying shards (push-in)
01  0.83 1.03  Principal walks in; cut to close-up, smug face, white glint pops on head (push-in)
02  1.87 0.70  Principal ECU, big white star glint burst on "so" (drift)
03  2.57 1.10  OTS over bald head, kid in sunglasses, yellow shine rays around head (push-in)
04  3.67 0.82  Kid low angle in corridor, face grimace -> sneeze scrunch (push-in)
05  4.48 0.98  Glassworks Tower hit by sneeze wind, tips over and falls (static wide, building falls)
06  5.47 1.10  OTS bully (red cap), kid face grin -> shocked -> deadpan, milk carton (push-in)
07  6.57 0.87  Principal walks toward camera, glint on head (track back)
08  7.43 0.63  Sneeze blast hits bully, bully launched, whip pan into cafeteria (whip)
09  8.07 1.35  Bully bursts out the school window, tumbles away over the city skyline to a dot (static wide)
10  9.42 0.85  Kid walks in city, pulls out framed photo of principal (push-in)
11 10.27 1.13  Close-up of the framed photo with glint (slow push)
12 11.40 0.63  Tony's Pizza establishing, high then medium (cut-in)
13 12.03 1.55  Karen screaming at pizza guy, face angry -> screaming x2 (push-in)
14 13.58 0.73  Kid from behind holds photo up; face neutral -> sneeze (push-in)
15 14.32 0.62  Pizza shop wide: blast hits Karen, she launches up and away (static)
16 14.93 1.05  Karen tumbles through sky past calendar billboard 24 -> 27 -> 28 NEXT WEEK (track)
17 15.98 1.32  Bank front, robbers with money bags run to black car (push-in)
18 17.30 0.65  Kid holds photo, sneeze cloud bursts, face smug (push-in)
19 17.95 0.72  Robbers' car tumbles down the street toward police station (static)
20 18.67 1.02  Police officer; car smashes into wall behind him, bricks fly (static)
21 19.68 0.75  Zombie close-up walking at camera, horde behind (push-in)
22 20.43 1.20  Crane up from street to aerial: thousands of zombies (crane)
23 21.63 0.72  Kid holds photo up, faces glasses -> teeth -> sneeze (push-in)
24 22.35 0.68  Kid tiny sneeze puff, derp face (push-in)
25 23.03 0.95  One zombie tips over stiffly (static)
26 23.98 0.92  Kid with photo, face shocked, turns away (push-in)
27 24.90 1.17  Kid walks through the horde, angry face (track back)
28 26.07 0.93  Office: soldiers burst through the door (pan)
29 27.00 0.67  Principal pops up from behind desk "PRINCIPAL" nameplate, scared (push-in)
30 27.67 0.67  Principal crosses arms, soldiers flank (push-in)
31 28.33 1.30  Wide, principal shouting with arms crossed (slow push)
32 29.63 1.33  Soldier slaps his head with a sock, face squint (push-in)
33 30.97 1.40  Soldiers polish his head with socks, face pleased (push-in)
34 32.37 0.92  Head close-up: giant white star glint + yellow rays (push-in)
35 33.28 0.65  Sunflower turns toward the shining head (static)
36 33.93 0.93  Street wide, soldiers present the principal, rays on head (slow push)
37 34.87 1.17  Kid spins 180 to camera, light-blue aura (push-in)
38 36.03 0.73  Kid ECU intense face, blue glow lines (push-in)
39 36.77 0.77  Principal low angle, star glint + yellow rays burst (push-in)
40 37.53 0.75  Kid with aura ring sneezes, blast rolls into the horde (static)
41 38.28 1.02  Hundreds of zombies launched up as a wall (static)
42 39.30 0.88  Zombies fall back and stick into the ground (static)
43 40.18 1.50  Principal on red-blue podium, medal, pulsing yellow rays (push-in)
44 41.68 0.88  Podium ceremony wide, soldiers, US flag (slow push)
45 42.57 0.85  Soldiers in a row holding socks (slow push)
46 43.42 1.12  Principal ECU with medal, glints as socks rub (push-in)
47 44.53 0.20  (tail frames, end of loop)
```

### 02 Santa in Dad's Room
```
00  0.00 1.27  Santa steps out of fireplace, wide -> close-up, smug face (push-in)
01  1.27 1.02  Santa sneaks down hallway, arms forward, googly face (track)
02  2.28 0.70  Santa picks lock on DAD / KEEP OUT door (static wide)
03  2.98 1.37  Dad low angle, hand on chin, kid at frame edge (push-in)
04  4.35 1.03  Dad and kid; "..." speech bubble pops in and shrinks (push-in)
05  5.38 0.15  OTS from kid, bubble remnant (flash cut)
06  5.53 0.52  Kid reaches for PS5 on velvet-rope pedestal, Dad glares (push-in)
07  6.05 0.45  Same, closer (push-in)
08  6.50 0.78  Santa enters, angry face, PS5 in foreground (push-in)
09  7.28 0.72  Behind Dad, Santa grabs the PS5, BEAST MODE poster (push-in)
10  8.00 1.15  Santa stuffs PS5 into his red sack (push-in)
11  9.15 0.15  Santa flash cut
12  9.30 0.58  Kid deadpan "bro" face (push-in)
13  9.88 1.17  Elf factory conveyor with presents (slow push)
14 11.05 1.33  Santa seen past Dad's arm (slow push)
15 12.38 0.73  Santa turns to run with the sack (static)
16 13.12 1.12  Santa ECU smacks into "wall", cheek squashed, yellow pain stars (push-in)
17 14.23 1.28  Santa dazed, yellow stars bobbing, Dad's arm in foreground (push-in)
18 15.52 0.73  Wide: the wall was Dad's back (push-in)
19 16.25 0.82  Same, tighter (push-in)
20 17.07 1.22  Dad turns around slowly, glare (slow push, low)
21 18.28 0.78  Santa screaming face, arms up (push-in)
22 19.07 0.85  Santa runs in panic across snow, jumps into sleigh (static)
23 19.92 0.77  Low angle under sleigh as it takes off into black sky, shrinks (tilt up)
24 20.68 0.15  Sleigh close (flash)
25 20.83 0.63  Santa in sleigh, clouds whipping past (track)
26 21.47 0.58  Same (track)
27 22.05 1.38  Santa relaxes in sleigh on a cloud (drift)
28 23.43 1.07  Wide reveal: Dad already sitting in the sleigh, kid on his back (push-in)
29 24.50 0.82  Kid big grin riding Dad (push-in)
30 25.32 0.80  Sleigh and reindeer fly over snow to North Pole (track)
31 26.12 0.80  Santa hides between present boxes, scared (push-in)
32 26.92 1.28  Dad in workshop wearing an elf hat, kid on back (slow push)
33 28.20 1.32  Santa on the Moon, Earth in sky, turns to look (slow push)
34 29.52 0.95  Dad on the Moon in elf hat eating cookies (push-in)
35 30.47 0.72  Close: Dad eating cookies, kid on back (push-in)
36 31.18 1.95  Earth in space, dashed orbit line draws around it (slow push)
37 33.13 1.25  Santa looks at Dad on the Moon (slow push)
38 34.38 1.00  Santa drops to his knees (static)
39 35.38 0.93  Dad hands Santa a gift (push-in)
40 36.32 0.77  Santa opens gift, lid lifts (push-in)
41 37.08 0.85  Insert: coal in the box (push-in)
42 37.93 1.25  Dad with kid; "..." bubble, then kid's bubble shatters into shards (push-in)
43 39.18 0.83  Dad yells MERRY CHRISTMAS, angry face (push-in, light shake)
44 40.02 1.00  Top-down into sack: broken PS5 shards burst out (static)
45 41.02 1.25  Dad offers a cookie plate, Santa kneeling (push-in)
46 42.27 0.98  Santa nods fast (push-in)
47 43.25 0.77  Santa's beard falls off, gift with green bow (push-in)
48 44.02 0.85  Morning living room, tree, new PS5 box (slow push)
49 44.87 0.78  PS5 box close-up (push-in)
50 45.65 0.85  Dad and kid by the tree (slow push)
51 46.50 0.22  (tail frames)
```

### 03 Scammer Called My Dad
```
00  0.00 1.17  Scammer at desk with headset, wide -> close-up, sly face (push-in)
01  1.17 0.77  Kid shocked eyes, Dad behind (push-in)
02  1.93 1.15  Dad flexing, white highlight ring expands (push-in)
03  3.08 0.80  Dad standing silent, turns away (slow push)
04  3.88 0.85  OTS Dad's back sniffing, green smell wisp (push-in)
05  4.73 0.70  Aerial map, green smell trail snakes across the country (slow push)
06  5.43 0.67  Scammer "hello sir" goofy face (push-in)
07  6.10 1.00  Insert: toy car on desk, wheel falls off (push-in)
08  7.10 0.92  Dad silent (slow push)
09  8.02 0.97  Dad's huge back, "background" (push-in)
10  8.98 0.82  Scammer slurping a banana shake, goofy tongue face (push-in)
11  9.80 1.05  Same, tighter, banana peel visible (push-in)
12 10.85 1.03  Dad sniffs the phone, eyes change (push-in)
13 11.88 0.72  Insert: burnt noodles on stove, scam script on monitor (push-in)
14 12.60 0.45  ECU hands: Dad passes the phone (push-in)
15 13.05 0.33  Kid's hand takes it (push-in)
16 13.38 0.78  Dad crouches, jumps out the window; kid turns, shocked (static)
17 14.17 0.75  Dad superman-flying over countryside (track alongside)
18 14.92 0.15  Dad flies into the office (flash)
19 15.07 0.42  Dad lands: floor cracks + dust puffs (static)
20 15.48 0.73  Wide: Dad stands behind the scammer, unnoticed (slow push)
21 16.22 0.53  Scammer "who is this" suspicious face, Dad looming (push-in)
22 16.75 0.88  Wide two-shot (push-in)
23 17.63 0.77  Kid on phone, bored face "he's busy" (push-in)
24 18.40 0.55  Scammer stands up from chair, angry (push-in)
25 18.95 1.33  Scammer brags, arms out; Dad flexing behind (push-in)
26 20.28 0.85  Monitor with map pin "I know where you live" (push-in)
27 21.13 1.02  Kid on phone "bro" (push-in)
28 22.15 0.83  Scammer close-up, tilt down: tie, no shirt (tilt)
29 22.98 1.13  Whip up to the ceiling fan, shirt spinning on it (whip)
30 24.12 0.97  Scammer pumps fists "beat up a bear" (push-in)
31 25.08 1.63  Kid on phone holding a red gummy bear (slow push)
32 26.72 0.68  Boxing ring: scammer vs giant gummy bear (push-in)
33 27.40 1.03  Scammer KO'd on the mat, yellow dizzy stars (push-in)
34 28.43 0.55  Scammer smug "your dad is a coward" (push-in)
35 28.98 1.50  Scammer angry; Dad sips shake behind (push-in)
36 30.48 0.45  Dad silhouetted inside the sun (static, glow)
37 30.93 0.97  Wide: Dad sips behind him (slow push)
38 31.90 0.78  Dad close-up drinking banana shake, happy eyes (push-in)
39 32.68 1.12  Scammer "stop slurping", black anger marks (push-in)
40 33.80 0.88  Kid on phone, shocked "I wasn't slurping" (push-in)
41 34.68 0.85  Scammer talking (push-in)
42 35.53 1.05  Scammer "fit him in my pocket" (push-in)
43 36.58 0.92  Scammer sits down onto Dad's lap (static)
44 37.50 0.68  On Dad's lap, camera tilts up (tilt)
45 38.18 1.25  Kid yelling "bro you're sitting on him" (push-in)
46 39.43 0.53  Scammer looks down (push-in)
47 39.97 0.82  Worm's-eye: he looks up, Dad above, face terrified (tilt)
48 40.78 1.12  Scammer screams, hands up (push-in, shake)
49 41.90 0.63  His tie flies off and lands on the floor (follow)
50 42.53 0.98  Zoo: Dad walks the scammer to the cage (track)
51 43.52 0.72  Gorilla walks out of the cage (push-in)
52 44.23 1.05  Scammer locked in, gorilla outside (push-in)
53 45.28 0.20  (tail frames)
```
