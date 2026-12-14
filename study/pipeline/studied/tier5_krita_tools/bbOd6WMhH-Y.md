STUDIED 2026-12-14

# Transform All Krita Animation Frames at Once (`Transform Mask` -> `Flatten Layer`) — `2:35, 60 fps, Choknator / Krita`

## What the frames show
- `00:00.0–00:46.7`: Shows Krita's classic transform pain: using `Ctrl+T` directly on an animated character layer only moves the single active frame (`00:31.2–00:46.7`), leaving every other drawing stuck at the old position.
- `00:51.9–02:15.0`: Right-clicks the animated layer -> **`Add -> Transform Mask`** (`00:57.1`), runs `Ctrl+T` on the **Transform Mask** instead (`01:07.5–01:12.7` moves/scales the fighter seamlessly across the entire timeline!), and shows **perspective/skew warping** (`01:49.1–02:09.8`) preserving looping motion (`useful for animated flickering TV screens or swaying foliage props`).
- `02:20.2–02:30.6`: Final cleanup (`02:20.2`) — right-clicks the parent layer and selects **`Flatten Layer`** (`NOT Flatten Image!`), baking the transform permanently onto every animation frame while deleting the temporary mask (`02:25.4–02:30.6`).

## Technique (my words)
1. **Reposition, resize, or perspective-skew whole animated sequences in one edit via `Transform Mask`:** Avoid tedious frame-by-frame lasso nudging when matching character scale against another actor or fitting an animation loop onto a tilted TV screen (`01:49.1`).
2. **Use `Flatten Layer` (never `Flatten Image`) to bake the transform clean:** Merges the temporary Transform Mask down into the underlying animation cells permanently without collapsing unrelated layers.

## What I take / fix
- Never reposition a finished multi-frame Krita animation frame-by-frame; attach a temporary `Transform Mask`, position/scale/skew once, verify playback, and run **`Flatten Layer`**.
- Use skewed `Transform Masks` on twinkling lamps, TV screen animations, or swaying plants instead of animating distorted frames in perspective by hand.
