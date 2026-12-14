STUDIED 2026-12-14
# Procedural 2D smoke and cartoon burst in Alight Motion (circle-eats-circle on mobile)
4:54 long, 30 fps. No frame-by-frame drawing — replicates the After Effects grow-and-eat circle puff trick in Alight Motion (by @MR CONCEPTER).

## What the frames show
- **0:06–0:08 (dense pass, every 4 frames):** two demo bursts on a light grey ground:
  - `+16` to `+44` (0:06.0–0:06.9): an upward flame/splash plume with white inner lobes and a grey outer rim that breaks into curling droplets and thins away.
  - `+52` to `+88` (0:07.2–0:08.5): a clustered white cartoon cloud puff with a darker grey offset shadow underneath; pops from a tiny dot (`+52`), swells into a lumpy silhouette (`+60`–`+72`), splits into three round puffs (`+76`–`+80`), then gets eaten from the inside out into thin crescent wisps (`+84`–`+88`) and vanishes.
- **0:25–0:55:** creates `Circle 1`, **moves its pivot point to the bottom-right edge** of the circle so it scales outward from an anchor instead of its center.
- **1:03–1:11:** keys Circle 1 scale from tiny to ~368, then opens the **cubic bezier easing** editor and pulls the curve into a **steep fast-out / long slow-out** arc (explosive snap at frame 0, long settle).
- **1:48–2:15:** duplicates Circle 1 as `Circle 1 Copy`, fills it black, offsets its timing slightly later, then selects both and merges them into **`Group and Mask 1`** (subtract/mask mode), leaving only a thin white crescent that shrinks and disappears.
- **2:16–3:35:** duplicates `Group and Mask 1` five times (`Copy`..`Copy 4`), rotates (`-24°`, `-76°`, etc.) and offsets/scales each copy around the cluster center, then groups all five into `Group and Mask 2`.
- **3:48–4:10:** adds **Roughen Edges** (`Strength ~1.000`, `Detail 1.00`) to `Group and Mask 2` so the clean vector arcs break into organic bumpy smoke contours, then plays back the burst.

## Technique (my words)
1. **Single puff = two circles masked:** a white circle scales up fast-out from an edge pivot; a slightly delayed black copy masks it out from behind, leaving a thinning crescent.
2. **Cluster from copies:** duplicate the masked group 5+ times with varied rotation and scale so overlapping crescents read as one billowing cloud.
3. **Organic breakup without drawing:** add `Roughen Edges` (`Strength ~1.0`) over the parent group so the vector rings look hand-drawn as they split apart.

## What I take / fix
- Same core engine as the After Effects smoke tutorial (`w8mHmW6GgHM`), proved in a lightweight layer/mask tool: fast-out scale ease + delayed subtract mask + cluster copies + edge displacement.
- For Roblox flipbooks or UI puffs, remember the **offset drop-shadow silhouette** seen at `0:07`: a single flat grey offset copy behind the white puff gives instant volume without shading every lobe.
