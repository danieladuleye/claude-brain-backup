STUDIED 2026-12-14
# Motor6D basics in Roblox Studio: animating held weapons and custom rigs
8:58 long, 30 fps. Shows how to attach a weapon bone (`ExtraHand`) to an R6 rig with Motor6D so weapons animate independently of the wrist, plus building a custom mini-rig from scratch.

## What the frames show
- **0:00–2:45 (animatable weapon bone):** spawns a blank R6 dummy and a sword/axe mesh. Inserts a small transparent `0.5` box inside the hand named `ExtraHand`, uses RigEdit to wire `Left Arm -> ExtraHand` (`Create Joints`), positions the joint pivot, and **welds the sword to `ExtraHand`** (`2:24–2:42`). Inside Moon Animator / Animation Editor, rotating `ExtraHand` spins/twirls the weapon independently of the hand.
- **3:00–4:30 (examples):** showcases custom multi-leg rigs and Motor6D-rigged animated wings (`3:18–4:12`) built with the same part-to-part joint method.
- **4:55–8:45 (custom mini-rig trap & fix):** inserts a default Block Rig, scales/moves the torso (`5:10`), and warns immediately: **moving/resizing parts after rigging breaks/removes existing Motor6D joints**. Shows the clean rebuild from scratch: resize all body parts *first*, add an invisible `HumanoidRootPart` (`Transparency = 1`) matching the torso position/size, then wire `HumanoidRootPart -> Torso`, `Torso -> RightLeg / LeftLeg / RightArm / LeftArm / Head` before opening the Animation Editor.

## Technique (my words)
1. **Weapon grips need an intermediate Motor6D bone (`ExtraHand`):** welding a sword directly to `Right Arm` freezes it to the forearm; parenting a tiny transparent anchor part via `Motor6D` lets you spin, toss, or flip the blade freely inside keyframes.
2. **Finish all part scaling and positioning *before* creating Motor6Ds:** dragging or resizing rigged parts afterward breaks joint offsets or strips Motor6Ds.

## What I take / fix
- **`Hand -> HandleGrip` Motor6D bone pattern** is essential for any combat weapon, tool spin, or held pet/prop animation in Studio.
- Never resize limbs in Explorer after running RigEdit; always rig last.
