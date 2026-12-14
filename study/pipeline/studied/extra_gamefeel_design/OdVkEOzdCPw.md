STUDIED 2026-12-14
# Stop for Big Moments! — Hit Stop & Boss Stop (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:43.2–01:09.1**: Direct A/B comparisons in *Super Smash Bros. Ultimate* (`00:51.8–01:00.4` **"With Hit Stop" vs "Without Hit Stop"** on Ryu's heavy kick and KO blast) alongside **`"Boss Stop"`** (`01:09.1` `"GAME SET"` / `01:17.7` dramatic defeat freeze).
- **01:26.3–01:43.6**: Early NES implementation in *Kirby's Adventure* (`01:26.3–01:35.0` full-screen flash + brief freeze on boss kill, and `01:43.6` brief freeze when Kirby loses a life) proving hitstop works cleanly even on 8-bit hardware.
- **01:52.2–03:01.3**: Arcade shooter case studies — fast top-down/side-scrolling shmups where instant off-screen bullets cause *"Wait, how did I die?!"* confusion (`02:09.5`), solved in **1986 *Fantasy Zone*** (`02:18.1–02:35.4` brief collision freeze showing the exact overlapping shot) and **1980 *Defender*** (`02:52.7–03:01.3` explosion freeze).
- **03:18.6–03:53.1**: Four-stage layered A/B comparison bar at bottom of screen: **`No Effects`** (`03:44.5`) -> **`Stop`** (`03:27.2`) -> **`Stop + Shake`** (`03:53.1`) -> **`Stop + Shake + Slow Motion`** (`03:35.8`), illustrating how pausing, shaking, and post-impact slow-mo compound weight.

## Technique (my words)
Stopping the action isn't limited to fighting games — any genre where decisive impacts happen fast (boss kills, player deaths, parries, fatal projectiles) suffers if frames blow straight past the contact point. Adding a crisp **"Boss Stop"** or collision freeze right on impact gives the eye clear visual causality (*what* hit *who*, *where*), and stacking **Stop -> Screen Shake -> Brief Slow-Mo** turns routine hits into unforgettable peak moments.

## What I take / fix
- Add a brief "Boss Stop" / round-win freeze (pause physics/animators + hit flash + camera punch) on boss defeats, KOs, and final goals instead of immediately cutting to UI overlays.
- Pause briefly on fatal player hits or unexpected hazards so players see the exact projectile/hitbox that tagged them instead of feeling cheated.
- Stack impact escalation deliberately by tier: light hit = flash/spark; heavy hit = short stop + shake; KO/boss finisher = stop + shake + brief `0.25x` slow-mo decay.
