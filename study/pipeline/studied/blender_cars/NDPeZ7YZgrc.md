---
video_id: NDPeZ7YZgrc
title: "How to Model Cars in Blender (Aryan 3D)"
channel: Aryan
duration: "10:44"
url: "https://www.youtube.com/watch?v=NDPeZ7YZgrc"
car_slot: 03_jdm_sports_coupe
studied_date: 2026-12-15
---

# Study Note: Aryan 3D — Subdivision-Surface Sports Coupe (`NDPeZ7YZgrc`)

## Keyframes Inspected
- `frame_003.png`: Orthographic blueprint setup (Side, Front, Rear, Top views).
- `frame_006.png`: Edge-by-edge poly-strip tracing along fender crest & hood line in Top Ortho.
- `frame_009.png`: Clean quad-strip fender arch topology extruded and curved in 3D with `Subdivision Surface` (`Levels=2`).
- `final_ref.png`: Completed multi-panel Subdivision-Surface sports coupe body (separate hood with vents, sculpted front/rear fenders, recessed front intake & headlight cutouts, glossy metallic copper-red clearcoat paint).

## 1:1 Build for `03_jdm_sports_coupe`
- Use true `Subdivision Surface` (`Levels=2`, `Render=2`) + `Mirror` + weighted edge creases for crisp panel seams and smooth organic curvature:
  - Sculpted fastback JDM sports coupe body with flared front/rear fenders, hood power bulge, recessed front intercooler & side brake-duct intakes, and GT rear wing with endplates.
  - Multi-spoke forged JDM rims with **drilled brake discs & red brake calipers** visible behind the spokes.
  - Glossy metallic copper-red clearcoat car paint (`Metallic=0.65, Roughness=0.14, Coat Weight=1.0`) under dramatic automotive studio rim lighting.
  - Iterated V1 -> V2 -> V3 in Cycles OptiX GPU + `comparison_03_jdm_sports_coupe.png`.
