# Style bible (measured from the reference Shorts)

Source: three of the channel's Shorts broken down shot by shot (`research/BREAKDOWN.md`, 154 shots).

## Numbers
- 1080x1920, 60 fps, about 45 s. Narration from frame 0 to about 0.3 s before the end (it loops).
- About 50 shots per video: mean 0.9 s, range 0.15 to 1.95 s, median 4 words per shot.
- Cuts land about 3 frames before the phrase's first word (`tools/shotlist.py` does this).
- Speech 4.4 to 5 words/s. No music bed; cartoon SFX on actions.
- 130 of 154 shots never hold still: the camera always moves.

## Shot mix
| Type | Share | SkitKit |
|---|---|---|
| MCU talking/reacting, low angle, push-in, face swap | ~40 % | `shot = "MCU", tilt = 8..14, move = "push"` |
| Action beat (launch, crash, blast, jump) | ~20 % | `launch`, `hop`, thrown props, `puff`, `shards`, `shakes` |
| Literal cutaway gag | ~15 % | its own set or prop, often an insert (`from`/`at`) |
| Establishing wide | ~10 % | `shot = "WIDE"` or `from`/`at`, slow push or crane |
| Over-the-shoulder / reveal behind someone | ~10 % | `over = "a", on = "b"` or a wide with the second actor behind |
| Extreme close insert (hands, object) | ~5 % | `on = "<prop>", dist = 2..5, dir = ...` |

Camera moves: slow push-in (default, 8 to 15 %), drift, crane/pull for scale, whip pan to follow a
flying body, tracking alongside a flyer, tilt reveals. One move per shot.

## Characters and acting
- R6 blocky rigs, bright flat colours, accessories. Dad is huge (muscle body).
- Pose-to-pose: snap in 4 to 8 frames then a "moving hold" (SkitKit adds life noise automatically).
- Deliberate moves are slow on purpose ("turned around, slowly" = 0.8 s eased turn).
- Big moves get 3 frames of anticipation (crouch before a jump).
- Hit characters fly off as a rigid tumble along an arc until they're a dot.
- Props are held stiffly in the hand.

## Talking
Whoever speaks nods their head on the beat of the words (`talk = true` on that actor). Shouting = `talk = 1.6`.

## Faces
Swapped instantly on the stressed word; 1 to 3 swaps per talking shot. Thick black outlines, white
eyes, small pupils, heavy brows, big teeth. The kid's default is `deadpan` ("bro" face).

## Effects
Sneeze/air blast = white puff spheres + streaks. Bald shine = white glint + yellow rays.
Pain/dizzy = yellow stars. "..." bubble that pops in and shrinks out. Landing = floor crack + dust.
Smell = green dotted trail. Anger = black shake marks. All simple and 2D-feeling.

## Captions
One word at a time, ALL CAPS, white, heavy rounded font, thick black outline, centred ~15 % from
the top, no animation, each word held until the next. `tools/post.py` renders exactly this.
