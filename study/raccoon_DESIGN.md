# Raccoon Design: Written After Reference Study, Before Building

## Real Raccoon (Reference Anatomy)
- **Silhouette:** Compact, slightly hunched/rounded back, broad hindquarters, short nimble legs, large head (~1/3 total height) with a pointed-yet-chunky triangular muzzle.
- **Face Mask (Signature):** Broad dark charcoal/black "bandit" mask wrapping across both eyes and cheeks, framed above by crisp off-white/cream brow arcs and below by a bright white muzzle/cheek fur split.
- **Nose & Mouth:** Small dark rounded-block nose at the tip of the white muzzle; upper muzzle overhangs a narrower tapered lower jaw with a real recessed dark mouth gap visible from front and 3/4.
- **Ears:** Medium-tall rounded-cupped ears (thick outer grey/charcoal rim leaf rooted wide into the skull top corners, recessed warm-cream/pink inner bowl).
- **Tail:** Thick, bushy, slightly curved-up cylindrical/chamfered tail sunk deep into the rump, divided into 5 alternating **knife-cut** dark-charcoal and warm-grey rings ending in a dark tip.
- **Body & Limbs:** Plump two-shell chamfered torso (warm grey-brown back shell + recessed cream-grey belly/chest panel + subtle shoulder ruff). Chunky upper-leg shoulder/hip blocks over dark-charcoal lower legs and nimble split-toe dark paw pads.

## Pack Construction Study (Wolf, Kitsune, Bear, Pig)
- **Head:** Big chamfered block (~1/3 total height, nearly as wide as body).
- **Eyes:** Sitting on a FLAT front-angled/front-facing plane inside the dark mask: **irregular slanted/trapezoid white plate** (like Pig/Bear) with **inset dark pupil** and even white border, **NO catch-light/glint dot**.
- **Jaw:** Overbite upper muzzle overhanging tapered lower jaw with recessed dark mouth gap along front & sides.
- **Texture:** Per-part painted sRGB texture (vertical gradient + soft AO darkening + warm/cool variation, normalized so base color is the average, converted to sRGB).

## Build Plan (`Custom_Raccoon`)
- **Collection:** `Custom_Raccoon` at `Y=480.0` (`RC_Model` at `X=7.0`, `RC_Rig` Idle, `RC_Model_Walk` at `X=12.5`, `RC_Rig_Walk` Walk).
- **Rig:** Clean FK rig (`root`, `body`, `neck`, `head`, `jaw`, `ear_L`, `ear_R`, `tail_1`, `tail_2`, `tail_3`, `fleg_L`, `fshin_L`, `fleg_R`, `fshin_R`, `bleg_L`, `bshin_L`, `bleg_R`, `bshin_R`) modeled after Claude's `CM_Rig_Walk` / `PG_Rig_Walk` (zero IK pole flipping, crisp knee fold on swing, nose-sniff & tail-sway idle, 20f nimble trot!).
