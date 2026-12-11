STUDIED 2026-12-10
# Animation on ONES, TWOS and THREES compared
27 s with no narration. A classic studio pencil test (a character spinning a lasso) is replayed with the same drawings at 24 fps, retimed on ones, twos and threes.

## Frame-by-frame measurement (my own change detector: 1 = new drawing on that frame)
| frames | pattern | label on screen |
|---|---|---|
| 0–100 | `1111…` (a new image almost every frame) | ON ONES: 24 drawings/s |
| 101–200 | `1010…` | ON TWOS: 12 drawings/s |
| 200–290 | ones again | |
| 291–455 | `100100…` | ON THREES: 8 drawings/s |
| 456–550 | `0101…` | twos |
| 551–653 | ones | |

## What the frames show
- **Twos at 21 s, every frame:** pairs of identical frames. The lasso loop still reads clearly because each drawing has a strong silhouette: an open loop, a twisted figure 8, then a whip-out. The volume of the loop changes a lot between drawings, so the eye fills in.
- **Ones:** the rope gets the extra drawings. The body barely changes between consecutive frames; the rope travels far. The fast-moving secondary object is what needs ones.
- **Threes:** clearly steppy on the rope, but still readable for the slow body sway.

## Technique (my words)
- The frame rate stays 24; only how long each drawing is held changes.
- **Ones** go on fast arcs and thin trailing things (ropes, hair, smears).
- **Twos** are the default for body acting.
- **Threes** are only for slow or held moments.
- You can mix them inside one shot: the body on twos and the fast prop on ones.

## What I change
- My Krita stick anims were all on ones at 12 fps, which is effectively twos at 24 *everywhere*, including the fast run frames. Better: render at 24 fps, body on twos, fast limbs and smears on ones during strikes and skids.
- `run_poses.py`-style plans should list, per segment, `ones/twos/threes` next to the ease per gap.
