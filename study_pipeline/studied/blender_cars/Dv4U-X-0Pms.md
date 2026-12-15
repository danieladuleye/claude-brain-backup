---
video_id: Dv4U-X-0Pms
title: "Blender 3D - Easy Lowpoly Car - Beginners Tutorial"
channel: Keelan Jon
duration: "22:12"
url: "https://www.youtube.com/watch?v=Dv4U-X-0Pms"
car_slot: 01_stylized_compact_car
studied_date: 2026-12-15
---

# Study Note: Keelan Jon — Easy Lowpoly Car (`Dv4U-X-0Pms`)

## Keyframes Inspected
- `frame_001.png`: Default cube scaled into lower chassis slab (`X=1.0, Y=1.936, Z=0.333` relative proportion).
- `frame_002.png`: 2 loop cuts across Y; center top face extruded up for cabin; top face scaled inward for sloped A/C pillars and side tumblehome; hood longer than rear trunk.
- `frame_003.png` & `frame_004.png`: Cylinder Boolean (`Difference`) used to cut clean semicircular front and rear wheel arches; wheel cylinder inset & extruded inward for tire rim recess.
- `frame_006.png`: 2 vertical loop cuts on cabin side to form B-pillar; windshield, rear glass, and side windows inset and recessed.
- `frame_008.png`: Front/rear lower bumpers extruded out; rectangular headlights with amber corner indicators.
- `frame_010.png` & `frame_012.png`: Side mirrors on stalks, 8-spoke radial wheel rims with center hubcap, `Tire` (dark rubber) + `Chrome` (metallic) materials.
- `frame_014.png` & `final_ref.png`: Vibrant purple body paint, light-blue-grey windows, white/silver bumpers, yellow-tan license plate, studio backdrop plane with 2 area lights, Cycles render.

## 1:1 Build + Craft Enhancements for `01_stylized_compact_car`
- Match the exact compact proportions, purple paint + periwinkle studio look, bumpers, headlights/amber indicators, taillights, side mirrors, license plates, and 8-spoke wheels.
- Enhance with subtle beveled body edges (`Bevel` modifier `0.02m, 2 segments`) + weighted normals, plus **pierced windows** with semi-transparent glass revealing interior seats, dashboard, and steering wheel.
- Render V1 -> V2 -> V3 in Cycles OptiX GPU (front 3/4, rear 3/4, side profile) and build `comparison_01_stylized_compact_car.png` against `final_ref.png`.
