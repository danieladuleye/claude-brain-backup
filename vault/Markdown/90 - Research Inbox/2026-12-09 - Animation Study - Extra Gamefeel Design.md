---
tags: [animation, study, lesson-review]
status: active
date: 2026-12-09
---

# Animation Study - Extra Gamefeel / Design tier (extra_gamefeel_design, 22 videos)

Source: `D:\Assets\05 Guides and Research\Animation Study\studied\extra_gamefeel_design\`.
Method: no transcripts and no info.json titles in this tier. Each video got one contact sheet (about 4.5s of footage at 2 fps, or 135s at 0.067 fps for the 4 long ones), so notes are partial and titles are inferred from on-screen text. A large part of the tier is a Smash Bros. Ultimate developer talk on attack design (chapter titles are visible in the corner of the frames); those chapters are the strongest material here.

Reviewed from transcript: 0. Sheets only: 22. No data: 0.

## (a) Rules to apply

1. Hitstop ("Hit Stop"): freeze both fighters on contact; "Stop for Big Moments!" is a chapter title, and the with/without comparison made the point that big hits need the stop to read at all.
2. Shake the receiver more than the attacker during hitstop ("I make the one receiving damage shake more, while the one inflicting damage shakes less").
3. Screen shake moves the whole screen, UI included, not just the world camera; compare "empty space" with "standard screen position" to see it.
4. Hit marks / hit flashes (starburst plus freeze frame) land on the exact contact frame, drawn big and bright.
5. Too much is just right: when designing attack animations there is almost no such thing as "too far"; the usual problem is that it is not far enough. Exaggerate pose, range, trail and effect.
6. Always keep attack collision in mind: the visible attack (red sword in the video) is shorter than the hitbox, which is made to cover a wider range so it feels fair and generous.
7. Emphasize objects that have collision and de-emphasize those that do not (stage art is tinted/highlighted in the slide for the objects you can stand on).
8. Write the attack timing down: for each animation note total length and the frame the hit appears and disappears (examples read off a slide: jab 3 to 5, dash attack 8 to 14, strong attacks 8 to 11, smash 16 to 18). Tune windup/active/recovery in a table, not by eye.
9. Camera shake via trauma/noise: Godot example uses `shake_intensity`, `shake_decay = 5.0`, `shake_time_speed = 20.0`, FastNoiseLite sampling; shake amplitude decays rather than random jitter.
10. Unity example: a HitStop class with `Stop(float duration)` that sets `Time.timeScale` to 0 (`Time.deltaTime` autocomplete visible) then restores; plus Cinemachine Impulse Source with an Impulse Channel, Recoil shape and default velocity for hit-triggered shake. The same two systems: freeze + decaying impulse.
11. A countered/guarded hit in Soulcalibur VI changes the effect (blue lightning, orange sparks, text popups "Guard Impact", "Counter", "Break Attack"); each hit type gets its own colour and effect.
12. DMC5 shows style rank feedback ("Apocalyptic", S) with a flaming rank icon, sparks and a lightning beam on the big hit: reward big combos with a loud UI and VFX response, not just damage numbers.
13. Character shape language ("Principle of Shapes"): build characters from distinct big/medium/small shapes so the silhouette reads at once.
14. Gather reference before designing (armour reference boards by category such as helmets, gas masks, vests; Pixar story-room reference); it makes pieces consistent.
15. Frame-pause then white-out: a retro platformer clip drops the background to white while the sprite keeps moving: a focus/flash technique for a big moment.

## (b) Apply to Roblox

- Hitstop in Luau: on the hit marker, for both Humanoids call `track:AdjustSpeed(0)` for about 0.05-0.10s (3-6 frames), then restore the previous speed. Shake the victim's model with a small random CFrame offset on the rig's root visual (client) more than the attacker's.
- Don't use `task.wait` for tiny durations; use a Heartbeat accumulator or `task.delay`. Mind the 60 Hz tick when counting frames.
- Camera shake: a client module with trauma (0 to 1) added by hits, decayed by `dt * decay`, shake offset = trauma^2 * noise (`math.noise(t * speed, seed)`); apply a CFrame offset to `workspace.CurrentCamera` after the default camera runs (RenderStepped, priority after Camera). Apply the same shake to UI by offsetting a root Frame so the whole screen shakes (rule 3).
- Hit flash: a white or coloured full-screen Frame at 0.1-0.2 transparency for 1-2 frames; plus a starburst ParticleEmitter or Beam at the contact point.
- Hitbox generosity: server hitbox slightly bigger than the visible weapon (Region/Overlap or Raycast with a thicker shape); keep the visible effect and the hitbox in separate data (visual reach vs hit reach).
- Attack table: a ModuleScript with {startup, active start, active end, recovery} per move in frames, used by both the animation markers and the server hit window.
- Per-hit-type VFX: a lookup from hit type (normal, guard, counter, break) to colour, emitter count and sound.
- Highlighting: Highlight instance or a brightness bump on interactable platforms (stage objects with collision) and desaturated decor.

## (c) Per video

All entries: sheets only (one sheet each, title inferred).

216_5nu4aVQ — Retro platformer clip (Super Mario World style) [1 sheet]
Background washes to white while Mario keeps moving across empty space, then a block appears. Probably an effect/transition study.

21vAuOrAbt4 — Character design sketch in Clip Studio [1 sheet]
Rough drawing of a coat-wearing gunman, adding a second figure. Process of building a silhouette from loose forms.

2JXR7IASSog — Smash Ultimate talk: Screen Shake [1 sheet]
Slide titled "Screen Shake": "With the latter, the whole screen clearly shakes. That includes the UI as well". Rule 3.

B-P4ysHSjCg — Smash Ultimate talk: Hit Marks / Freeze [1 sheet]
Ice Climbers' hammer hit on Captain Falcon: starburst orange hit mark on the contact frame, ice shards and a freeze frame. Rule 4.

C949ILsyywg — Unity hitstop script [1 sheet]
VS Code `HitStop : MonoBehaviour` with `public void Stop(float duration)`, line `Time.deltaTime = 0.0f;` being edited with autocomplete of Time members (timeScale, fixedDeltaTime). Rule 10.

CgyLIWyDXqo — Unity 2D Cinemachine screen shake [1 sheet]
2D scene with a character and enemy; enemy has a "Cinemachine Impulse Source" component (Impulse Channel, Recoil, Default Velocity, test button); camera projection toggled to Orthographic. Rule 10.

CjiKlLE3NuI — Talking-head art/animation advice [1 sheet]
Presenter with anime posters and a mannequin; no technique visible in the sampled frames.

FfPN4ZGgBpo — Smash Ultimate talk: Emphasize Objects with Collision [1 sheet]
Stage image with the collision parts tinted red; "Objects with Collision", de-emphasize those that don't. Rule 7.

LqYnqUVEJI8 — Talking-head (studio, sunglasses) [1 sheet]
Presenter at a drawing tablet and speakers; no technique visible in the sampled frames.

ODPE91IFCVA — Soulcalibur VI combat clip [1 sheet]
Counter, Guard Impact and Break Attack popups; lightning and orange spark effects per hit type; slow readable combat camera. Rule 11.

OdVkEOzdCPw — Smash Ultimate talk: Stop for Big Moments [1 sheet]
Side by side "With Hit Stop / Without Hit Stop" of Ryu vs Captain Falcon; with hitstop the hit lands with lightning rings, without it the character is already across the screen. Rule 1.

_WjqzN_GTcU — Inside Pixar interview (story/design talk) [1 sheet]
Production designer discussing a shot, story room with concept art; a long video (about 5 h at 0.067 fps sampling). No technique extractable from the sheet.

fV8xIP480qk — Smash Ultimate talk: Assigning Animations [1 sheet]
Japanese animation list spreadsheet with animation length and attack timing columns (occur / vanish frames). Rule 8.

h04ctTuJqEo — Unreal material editor session [1 sheet]
Parameter-heavy material on a sphere preview; not game feel; ignore for this study.

mhB9McUjvgo — Character design: Principle of Shapes [1 sheet]
Flat shape-built warrior silhouette (red limbs, blue torso, green skirt). Rule 13.

pG4KGyxQp40 — Godot camera shake [1 sheet]
`camera_2d.gd` with `shake_intensity`, `active_shake_time`, `shake_decay = 5.0`, `shake_time`, `shake_time_speed = 20.0`, `var noise = FastNoiseLite.new()`. Rule 9.

rm0wi0afoKM — Photoshop concept painting livestream (about 58 h of footage at 0.067 fps sampling) [1 sheet]
Presenter webcam over a sketch of a warrior with a tiger-head shoulder piece. Low relevance.

rwwF_4blK-o — Smash Ultimate talk: Always Keep Attack Collision in Mind [1 sheet]
Link's sword swing with a pink hit volume far bigger than the sword; also a note about coordinate-based fast movement. Rule 6.

s4HKw7Hqqd0 — Devil May Cry 5 combat clip [1 sheet]
Boss hit with a purple lightning beam, sparks, flashes; rank icon turns to S on fire. Rule 12.

tycbMSjDDLg — Smash Ultimate talk: Eight Hit Stop Techniques [1 sheet]
Captain Falcon kick on Wario with "More shake" arrow on the victim and "Less shake" on the attacker, on a frame grid. Rule 2.

zNBKzLzDKtM — Smash Ultimate talk: Too Much is Just Right [1 sheet]
Kazuya's kicks with big white starburst and dust rings; caption "there's almost no such thing as too far". Rule 5.

zUATd5Lbo-w — Proko armour reference sets [1 sheet]
Reference collage of vests, helmets, gas masks being labelled. Rule 14.
