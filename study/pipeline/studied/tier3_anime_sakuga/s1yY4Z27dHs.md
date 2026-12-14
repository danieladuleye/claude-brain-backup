STUDIED 2026-12-14

# How I Animate a Scene from Beginning to End (*Negapose Angler*, Dong Chang) — `20:31, 24 fps, Dong Chang / CSP`

## What the frames show
- `00:00.0–04:47.4`: Breaks down Kozue's 4-second walk-and-talk cut from *Negapose Angler*: reads `Ekonte` storyboard (`03:25`), acts out Kozue's teasing/pouting delivery before drawing, imports a studio **3D CG room layout render** (`04:06`), and keeps character model sheets open on a second monitor (`A1` initial pouting rough at `04:47.4`).
- `05:28.5–11:38.1`: Blocks **walk-toward-camera** keys on **`3s`** (`18 frames/step`) guided by pre-recorded dialogue on the timesheet (`06:50–07:31`), alternating **High Passing (`A3/A5/A7/A9/A11`)** and **Low Down (`A4/A8/A12`)** beats, breaking robotic loop symmetry with `A6` eyes-closed anticipatory crouch (`09:00`), growing **exponentially in scale** as she nears the lens, and shifting head tilt subtly on every key (`10:57–11:38`).
- `13:00.2–19:50.8`: Adds **delayed opposite-direction hair secondary action** (`A4` downward step -> hair fans up/out) on a separate top layer, masking hidden face/body lines underneath in **orange** via Lock Transparency (`13:00–16:25`), runs reference `iro-wake` shading + optional light-yellow body contrast wash (`15:44`), animates an independent **`A-cell Skip Pan + BG Track Back` (`A->B->C`)** in CSP (`17:47.6`), and fills the timesheet lip-sync column with Japanese vowel codes (**`Nagaguchi` half-open, `Akiguchi` full open, `Tojiguchi` closed**, `19:09.7`).

## Technique (my words)
1. **Walks toward camera scale exponentially and need unique head angles every key:** Linear growth or holding one static head tilt makes a character-acting walk look like a sliding sticker.
2. **Use `High Passing` <-> `Low Down` (`18f/step` on `3s`) + one mid-walk anticipation break (`A6`):** Two keys per step carry a relaxed acting walk cleanly once punctuated by a nod or dip.
3. **Separate hair onto an upper layer & tint hidden anatomy orange:** Makes overlapping follow-through dead easy to adjust and keeps tie-down/douga readable.
4. **Mouth out every syllable to assign `Nagaguchi` / `Akiguchi` / `Tojiguchi` on inbetweens:** Locking mouth shapes per frame directly onto the timesheet keeps lip-sync snappy after cleanup.

## What I take / fix
- Act out dialogue lines physically in a mirror before blocking a single acting key, and drop a quick Blender 3D room greybox as the layout layer whenever walking across furniture.
- Break any 3+ step acting walk in the middle with a downbeat eye-close / subtle head-tilt shift (`A6`) so the cadence reads alive instead of cyclic.
