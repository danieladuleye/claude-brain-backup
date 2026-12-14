STUDIED 2026-12-14
# Eight Hit Stop Techniques (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:44.3–02:23.9**: First four *Smash Ultimate* rules illustrated directly on frame rulers: **1. Vibrate defender strongly, attacker lightly** (`00:44.3`); **2. Never move hit/hurtboxes during shake (`01:28.5`)** — shake only the visual model; **3. Ground = Horizontal-only shake; Air = All directions (`01:39.6–02:01.7` Ground Shake vs Aerial Shake)** so grounded fighters' feet never clip below the floor; **4. Converge shake amplitude smoothly to zero (`02:12.8–02:23.9`)** by dividing across precomputed hitstop frames.
- **02:46.0–04:58.8**: Techniques 5–8: **5. Multiply hitstop by attack flavor & sweetspots (`02:46.0–03:08.1`)** — Marth's *Sword Base* vs *Sword Tip* multiplier makes tippers feel devastating beyond raw damage delta, while Kazuya vs Ryu (`03:08.1`) keeps source-game tempo; **6. Blend defender over ~4 frames into hit pose (`03:30.3–03:38.2` DK Frame 4)** instead of dead-frozen limbs or harsh 1-frame pops; **7. Sub-frame cutting creep on attacker (`04:03.5–04:14.5`)** advancing sword swing `< 1 frame` during hitstop so blades feel like they slice through meat/metal; **8. Scale visual vibration by camera distance (`04:47.7–04:58.8` Far Away vs Close Up Kirby)** so distant hits still pop cleanly.

## Technique (my words)
AAA hitstop feels alive because it breaks pure stillness subtly: **only visuals shake** (horizontally on ground to prevent floor clipping, all axes in air), shake decays evenly across the known hitstop duration, defenders interpolate smoothly over ~4 frames into their damage pose while attackers micro-creep forward on slicing hits, and vibration amplitude scales with camera distance so zoomed-out battles retain crisp feedback.

## What I take / fix
- **Ground vs Air Shake Rule**: On grounded Roblox rigs, jitter victim visuals purely on `X/Z` horizontally during hitstop; unlock `Y` jitter only when airborne (`HumanoidStateType.Freefall`) so feet stay planted above ground!
- Scale hitstop duration with explicit **sweetspot/critical multipliers** (not linear damage) and scale visual rattle offset proportionally to `Camera` distance from the target.
- Interpolate victim characters smoothly (~0.06s / 3–4 frames) into recoil/hit poses inside hitstop, and keep slicing weapons creeping forward a tiny fraction during freeze frames before resuming.
