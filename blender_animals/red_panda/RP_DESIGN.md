# Red panda (RP2): custom pet design (2026-12-17). Written BEFORE building.

## Antigravity's earlier red panda (collection `RedPanda`, RP_*) failed because
- every cube was bevelled into a puffy generic block (the pack is crisp and unbevelled);
- the eyes were on the sides (pack eyes are front plates with proud pupils);
- the tail was not ringed in a readable way and the build was not studied from a pack animal.
That collection is left alone. Ours is `Custom_RedPanda`, objects named `RP2_*`.

## Real red panda (reference: Animal Diversity Web, Smithsonian National Zoo)
- **Coat:** russet/rust on top; legs, chest and belly BLACK; soles furred.
- **Face:** pale/white muzzle, white cheek patches that flare out (fluffy cheek ruff), white spots above the eyes, and a rust "tear" stripe from each eye down to the mouth corner. Small black nose.
- **Ears:** big, triangular, pointed, upright; white rims and white interior, rust behind.
- **Tail:** long (about body length), thick and bushy, about 12 alternating rust and buff rings, carried low or level; not prehensile.
- **Build:** stocky, low and long-bodied on short thick legs, with a round broad head.
- **Behaviour:** the threat display rears up on the hind legs with the forelegs spread wide; it washes its face with a forepaw; it curls its tail.

## Closest pack animal by BUILD
- **Cat (Animalcat1):** right size and head grammar (trapezoid head with no chamfers, front eye plates, tilted cheek pads, triangle ears, hex paws). But it is too slim and long-legged.
- **Bear (Animalbear1):** gives the stockiness. Legs are about 45% of the body width, the body is wide and low, and the paws are slabs.
- **Plan:** the cat's head and face construction on a bear-like low, wide body with short thick column legs.

## RP2 plan (our own design: no pack part copied)
- **Ground:** G = -1.45.
- **Head:** a trapezoid box, 1.32 wide at the bottom and 1.16 at the top, y -0.3 to 0.82, front face at z -1.95. Knife cut at y 0.28: rust above, a white lower face below.
- **Eyes:** front white plates (0.28 x 0.32, 0.03 proud) with black pupils 0.02 prouder. White eyebrow plates above them, and a rust tear streak (flush plate) running from the eye down beside the muzzle.
- **Muzzle:** a tapered white block that sticks out 0.33, with a wide black trapezoid nose on the top front and a raised ⊥ mouth. The small chin block under it is the jaw (hinged at the back, closed at rest).
- **Cheek ruffs:** the signature. White faceted two-spike wedges flaring sideways out of the lower head sides (the camel-hair idea: zig-zag points, crisp facets, not a lump).
- **Ears:** big triangles (0.6 base, 0.68 tall, 0.2 thick) on the top corners, splayed 14 degrees and yawed 12 degrees. The front face is inset into a cream bowl with a white rim; the back is rust.
- **Body:** a low, wide 9-point side prism, ±0.6 wide, y -0.85 to 0.35, z -1.25 to 1.1. Knife cuts make the chest and belly black.
- **Legs:** short thick black columns (0.32 x 0.45). Hind legs get a dark rust thigh plus a black shank. A knife ring at the knee (y -1.0).
- **Paws:** a black palm slab plus 3 split toes sticking forward (their own islands).
- **Tail:** 6 ringed segments (chamfered octagon sections), each its own island and bone (tail_1..tail_6). It runs rust, buff, rust, buff, rust, dark tip. Buff rings are 7% narrower so every ring reads as a step in the silhouette. Length about 2.2 (as long as the body), dipping slightly and then rising.
- **Palette (own):**
  - RUST #c4562a, RUSTD #93391b, BUFF #e8ad72, WHITE #f6f0e6
  - BLACK #2b2220, PAW #1d1716, NOSE #1a1414, PUPIL #140f0e, EARIN #efe0c8, CHIN #e6ddd0
- **Paint:** pack_tone, then uv_and_paint(painted="flat", rim=True).

## Animation
- **Walk (RP2_Walk):** an fk trot, quick and short-stepped. The tail flows as an S-wave down the 6 bones with the tip lagging; the head bobs slightly and the ears swivel.
- **Idle (RP2_Idle):**
  - looks around, then rears up into the threat pose (hind legs, forelegs spread wide, tail as a prop);
  - drops down and washes its face with the right forepaw (rubbing strokes);
  - ends with a slow tail curl and an ear flick. Ground-locked.
