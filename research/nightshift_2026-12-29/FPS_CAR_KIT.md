# Apex GT FPS Sports Coupe and Roblox Driving System

Date: 2026-12-29
Dedicated private repository: `danieladuleye/roblox-fps-car-kit`

## What Was Built

1. **5-Part Modular Stylized-AAA Sports Coupe (`Apex GT`) in Blender 5.3 (RTX 5060 OPTIX)**
   - Built with native Roblox glTF/FBX axis alignment (`+Y` nose in Blender maps to `-Z` forward in Roblox, `1 stud = 0.28 m`, left-hand drive at `-X`).
   - Proportions aligned to the reverse-engineered road-car bands in `cars/reverse_engineer/README.md` (`4.36 m` long, `1.95 m` wide, `1.25 m` tall, `2.60 m` wheelbase, `0.68 m` tires, true circular wheel-arch cutouts, continuous A-to-C pillar open cabin greenhouse).
   - **5/5 `blender-asset-qa --profile roblox` PASS (`0` errors)**, every mesh strictly below Roblox's 10,000-tri `MeshPart` cap:
     - `SM_Car_Body_Exterior`: `9,804 tris`
     - `SM_Car_Interior_Cockpit`: `7,256 tris` (dual-UV setup: `UV_Screen` for razor-sharp dashboard cluster/infotainment displays + non-overlapping `UVMap` for clean 1K PBR baking)
     - `SM_Car_SteeringWheel`: `2,264 tris` (centered at `(0,0,0)` for `Motor6D` spin, crimson 12-o'clock marker + paddle shifters)
     - `SM_Car_Glass`: `864 tris` (separate curved windshield, fastback rear glass, and side glass)
     - `SM_Car_Wheel`: `3,212 tris` (centered at `(0,0,0)`, concave 5-twin-spoke alloy rim + treaded tire + brake rotor, instanced 4x)
   - Exported to `.blend`, 5 `.glb` (`roblox_gltf`), 5 `.fbx` (`roblox`), 20 `1024x1024` Cycles-baked `SurfaceAppearance` PBR maps (`BC`, `N` OpenGL `+Y`, `R`, `M`), `car_rig_anchors.json`, and 1080p OPTIX studio + FPS POV renders.

2. **Modern Constraint-Based Roblox FPS Car Driving System (`--!strict` Luau)**
   - Zero deprecated BodyMovers or legacy APIs. Uses `CylindricalConstraint` (suspension travel + front Ackermann `Servo` steering), `SpringConstraint` (stiffness and damping computed directly from `AssemblyMass`), `HingeConstraint` (`Motor` drive), and `PhysicsService:RegisterCollisionGroup` (`VehicleChassis` vs `VehicleWheels` non-colliding).
   - **True FPS Driver Cockpit Camera**: locks `CurrentCamera` to `DriverCameraEye`, hides local avatar head/accessories cleanly via `LocalTransparencyModifier`, supports right-click / right-stick free-look head turn, respects `GuiService.ReducedMotionEnabled`, rotates `SM_Car_SteeringWheel` in real time via `Motor6D`, updates a physical in-car 3D `SurfaceGui` speedometer/RPM/gear display, and toggles instantly to smooth 3rd-person Chase Cam with `C` / Gamepad `Y`.
   - Unified PC Keyboard + Console Gamepad + Mobile Touch controls.
   - Server-authoritative `CarVehicleService` handles `SetNetworkOwner(player)` on sit, `SetNetworkOwner(nil)` + parking brake on exit, and cooldown-gated `FlipCar` upright recovery.
   - Compiled ready-to-drop **`dist/RobloxCarSystem.rbxm`** via Rojo `7.8.1`.

## Verification Evidence

- Blender Asset QA (`--profile roblox`): **5/5 PASS (`0` errors)**
- Lune `0.10.5` unit tests (`tests/run_tests.luau`): **6/6 PASS**
- Selene `0.31.0` (`std = "roblox"`): **0 errors, 0 warnings, 0 parse errors**
- StyLua `2.5.2`: clean formatting pass
- Rojo `7.8.1`: compiled `dist/RobloxCarSystem.rbxm`
- Visual inspection: all 4 hero/catalog renders (`Car_Exterior_3Q_1920x1080.png`, `Car_Rear_3Q_1920x1080.png`, `Car_FPS_Driver_POV_1920x1080.png`, `Car_Parts_Showcase_5Panel.png`) and `pbr_car_preview.png` inspected directly.
- Note: Live Roblox Studio playtest feel tuning (suspension feel, drift friction, mesh scale confirmation on Studio import) was not executed because live Studio playtests are skipped unless explicitly requested.

## Archived Renders in This Folder

- `Car_Exterior_3Q_1920x1080.png`
- `Car_Rear_3Q_1920x1080.png`
- `Car_FPS_Driver_POV_1920x1080.png`
- `Car_Parts_Showcase_5Panel.png`
- `pbr_car_preview.png`
