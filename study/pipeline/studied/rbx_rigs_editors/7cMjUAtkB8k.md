STUDIED 2026-12-14
# 3-hit Roblox fist combo in Studio Curve Editor (Kiryu reference -> combat script config)
3:21 long, 30 fps. Shows copying a Yakuza (Kiryu) 3-hit punch reference in Roblox's built-in Animation Editor + Curve Editor, chaining combo poses, and wiring into a combat module.

## What the frames show
- **0:00–0:25:** drops a default R6 rig on a baseplate and checks a **Yakuza (Kiryu) combat clip** as live timing/pose reference (`0:15`).
- **0:26–0:58 (blocking with holds):** blocks two main keys per hit — **windup pose** and **strike pose** — then `Ctrl+C` / `Ctrl+V` copies each key a few frames forward to create crisp holds, and tweaks the copied frames slightly in the **direction of the swing** (`right -> left` torso twist) so holds stay alive instead of freezing dead.
- **1:04–1:34 (Curve Editor):** switches to Roblox's **Curve Editor**, selects the Torso rotation/position curves (initially flat linear ramps), and drags handles into smooth S/fast-out curves, then repeats for the arms/legs.
- **1:40–2:15 (chaining hit 2 & hit 3):** uses the **end pose of Attack 1 as the starting windup for Attack 2** (tweaked slightly so it flows naturally). Because he blocked Attack 2 right after Attack 1 on the same timeline, he deletes Attack 1's keys, drags Attack 2 back to frame `0`, and exports it cleanly; repeats for Attack 3 with a return-to-idle stance.
- **2:27–3:15 (in-game test & config):** tests the 3-hit combo in an uncopylocked combat place (`ReplicatedStorage > Modules > ToolManager > ProcessSettings`) showing the combo parameters on screen (`3:08`): `anim_id`, `can_cancel_at` (combo cancel window), `walkspeed`, `cancel_into` (next attack name), `recover_into` (combo reset target), `force_power_climax` (>0 applies forward lunge/knockback force).

## Technique (my words)
1. **Moving holds on strikes:** copy the windup/strike pose a few frames forward, then nudge the torso slightly along the punch vector so the hold breathes instead of snapping to a statue.
2. **Chain combos on one timeline, export separately:** authoring Hit 2 right after Hit 1 guarantees seamless pose continuity; just delete Hit 1 and slide Hit 2 to `0:00` right before publishing each clip.
3. **Combo cancel metadata:** animations pair directly with `can_cancel_at`, `cancel_into`, `recover_into`, and `force_power_climax` lunge force.

## What I take / fix
- **Authoring Hit 1 -> Hit 2 -> Hit 3 back-to-back** on one timeline before splitting is way faster than guessing matching start/end poses across three separate files.
- **Nudge copied hold frames along the momentum vector** — simple fix for dead/frozen hit holds in Studio.
