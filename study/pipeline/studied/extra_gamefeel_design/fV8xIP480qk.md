STUDIED 2026-12-14
# Assigning Animations (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:37.1–01:23.4**: Sakurai's spec workflow for communicating moves to a large animation team: **1. Animation List** (`00:46.3` spreadsheet mapping Action -> Resource Name -> Startup/Active frames), **2. Written behavioral specs** (`00:55.5`), **3. Timing guide videos (`01:04.8` Inkling Side Smash Frame 0–32**: *"Attack Starts: Frame 16, Attack Ends: Frame 32"*), and **4. Loopable locomotion sheets** (`01:14.1`).
- **01:32.7–03:05.3**: Building key-pose spec sheets physically (`01:32.7–01:41.9`): **"Take Your Figure -> Photograph It -> Cut Shape -> Adjust the contrast"** to deliver ~250–300 crisp monochrome silhouette pose guides per fighter — showcased on Inkling Side Smash (`01:51.2`), King K. Rool Throws (`02:00.5`), Simon Side Smash (`02:09.7`), Incineroar Dodge (`02:19.0`), Joker Neutral Special (`02:28.3`), Byleth Smashes (`02:37.5`), Sephiroth Idling (`02:46.8`), and Pyra/Mythra Up Taunts (`02:56.1`).
- **03:14.6–04:28.7**: Practical exceptions and team review: importing legacy source poses (`03:14.6` Terry KOF -> SSBU), omitting visual poses for simple rigs (`03:23.9` Piranha Plant), leaving transition invention to animators on non-humanoid shapes (`03:42.4` Inkling Dash Turn squid form), handling mannequin joint limits (`03:51.7`), and inspecting **Spec Sheet vs In-Game adjustments** (`04:00.9–04:10.2` Midair Jump / Fall) together with all animators present (`04:19.5–04:28.7`).

## Technique (my words)
Never hand an animator vague adjectives like "fast cool slash" without frame-accurate specs and pose clarity. Lock the gameplay contract up front (`Startup frame`, `Active window`, `Recovery/End frame` + rough blockout timing), give high-contrast silhouette key poses (even photographed off a cheap action figure or dummy rig) to define line-of-action and weight, and leave room for animators to solve the in-betweens while reviewing final in-game renders together.

## What I take / fix
- Always write an explicit frame-budget table (`Startup / Active / Recovery` at 60fps) + rough key-pose silhouettes *before* authoring or animating combat moves in Blender/Roblox.
- Use simple blockout cylinders/mannequin screenshots with high-contrast silhouettes to lock pose readability before polishing secondary motion or VFX.
- Compare final in-game playback directly against the original spec sheet (`Spec vs In-Game`) so gameplay timing and camera read never drift during polish.
