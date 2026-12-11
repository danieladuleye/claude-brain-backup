STUDIED 2026-12-10
# Principles of animation: follow-through and overlapping action (an animated explainer)
2:08 long, silent apart from music. Cartoon examples with "with / without" comparisons.

## What the frames show (every ~3 s)
- **0:06–0:20:** a character with a **cape jumps down a step**. A caption notes that the cape follows through and settles after the body comes to a stop.
- **0:22–0:45:**
  - a **carrot with leafy greens** swinging;
  - "Termination part of an action": the carrot body stops first, and the leaves keep going (blue arrow), overshoot, then settle;
  - labels "Follow through" and "Overlapping action".
- **0:47–1:00, a girl character hopping, "with" vs "without":**
  - with: her ponytail and dress lag and then settle after the landing;
  - without: everything stops dead at once (stiff).
- **1:03–1:10:** the carrot again; the leaf drags and then flips to the other side as the body reverses (a red reference line marks the body's position).
- **1:10–1:25, two pendulums labelled STIFF vs TAIL/FEATHERS:** the stiff rod swings rigidly; the flexible one **bends back at the tip** as it changes direction.
- **1:25–1:30:** **an arm holding a mug**: the forearm bends in a wave and the cup lags. A red arc marks the drag at the wrist.
- **1:32–1:45, stick figures "without offset" vs "with offset":** both arms raised; with offset, the forearms and hands trail the upper arms by a couple of frames, so it looks loose.
- **1:45–1:58:** the cast (a pig, a robot, a blue animal) all moving with overlapping parts.

## Technique (my words)
1. **Follow-through:** loose parts keep moving after the main body stops, then settle. That's the "termination" of an action.
2. **Overlapping action:** different parts move at different rates. The hair, cape, leaves and hands lag the core.
3. **Offset:** delay the child parts (forearm, hand, held prop) by 1–2 frames from their parents. The same pose sequence suddenly looks organic.
4. **Rigid vs flexible:** a stiff object swings as a unit; a flexible one bends against the direction of travel at reversals.

## What I change
- **"Offset" is a cheap, huge improvement for my stick figures:** compute each child joint from its parent's angle *k* frames earlier (forearm k=1, hand k=2), with a small overshoot at stops.
