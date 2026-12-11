STUDIED 2026-12-10
# Hair, fur, cloth and tail motion in 2D (a cartoon creature-animation channel)
4:22 long. Line diagrams on white, with a fluffy cat-like character as the example.

## What the frames show (every ~8 s)
- **0:16–0:30, short stylised hair/fur:**
  - two keys: all the clumps leaning one way, then all leaning the other;
  - the in-betweens are bunched near each key (slow in/slow out);
  - the motion is a simple back-and-forth flutter.
- **0:45–1:05, wind on the cat's head fur (arrow labels):**
  - **wind from the side:** the left and right cheek tufts move in *opposite* directions (one up while the other goes down);
  - **wind from front or back:** they mirror each other (both up, then both down).
- **1:10–2:40, a long strand built from a single line attached to a dot:**
  1. an **S-curve** with a smaller top loop than the bottom;
  2. an invisible force **pulls the top** of the S outward, and the lower curve trails behind on a curved path;
  3. the pull travels downward and the whole strand becomes a **C-curve**;
  4. **a new pull starts at the top** in the other direction;
  5. it repeats, and the loop closes back to frame 1.
  - **The line length stays the same in every frame.** An arrow shows the pull direction.
- **3:00:** "Original" vs "Adjusted" loops: extra frames added where the strand should slow at its extremes.
- **3:10–3:40:**
  - the strand becomes a ribbon (with thin pieces breaking away), a braid and a cape;
  - a **full head of long hair** uses the same S-to-C motion, with breakaway strands and gaps inside the hair shape.
- **3:50–4:20:**
  - the cat's fur clumps grouped into big sections that share one motion;
  - long thick hair driven by **waves travelling down from the head**.

## Technique (my words)
1. **Short fur or hair:** two opposite keys plus eased in-betweens. Cheap and effective.
2. **Wind direction:** side wind makes opposite motion on each side; front or back wind makes mirrored motion.
3. **Long strand or cloth or tail loop:**
   - S (small top);
   - the pull grabs the top and drags it out;
   - the pull travels down, giving a C;
   - a new pull starts at the top in the opposite direction.
   - Keep the length constant and keep the anchor point fixed.
4. **Group clumps** so big sections move together. Never animate every tuft separately.
5. Add breakaway thin pieces and gaps for richness *after* the base motion loops.

## What I change
- **My scarf/cape loop:** use the pull-travels-down S→C cycle with a constant length and a fixed anchor, instead of a sine phase on a ribbon. That's a concrete loopable recipe for any trailing cloth on my characters.
