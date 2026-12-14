STUDIED 2026-12-14
# Catmull-Rom Splines in Roblox Luau: smooth paths, camera flythroughs, and UI trajectories
17:54 long, 30 fps. Builds a reusable `CatmullRom` spline module and applies it to real-time 3D visualizer paths, part movement, camera fly-bys, and `UDim2` UI animations.

## What the frames show
- **0:00–2:24 (spline types & Catmull-Rom):** contrasts Linear, Bezier, **Catmull-Rom** (passes directly through `P1` and `P2` while `P0` and `P3` shape entry/exit tangents), and B-spline; displays the Catmull-Rom polynomial (`1:48.0`).
- **3:00–7:21 (real-time path visualizer):** samples `Spline.CatmullRom(P0, P1, P2, P3, t)` for `t = 0..1` step `0.05` (20 dots) or `0.01` (100 dots), and rebuilds dots inside `RunService.PreRender` as control parts move.
- **7:52–10:39 (object travel along spline):** computes `alpha = math.clamp((time() - startTime) / duration, 0, 1)` in `PreRender` and sets `part.Position = Spline.CatmullRom(P0, P1, P2, P3, alpha)`.
- **11:05–12:54 (smooth spline camera):** moves `CurrentCamera.CFrame = CFrame.new(pos, points[4])` (or `CFrame.lookAt`) along the curve while aiming at a target point, and **disconnects `connection` when `alpha >= 1`** (`12:22`).
- **13:25–17:19 (`UDim2` UI spline motion):** passes `.X.Scale` and `.Y.Scale` of four `UDim2` waypoints separately through `Spline.CatmullRom` to curve a GUI Frame along an S-arc or swoop path (`Frame.Position = UDim2.new(x, 0, y, 0)`).

## Technique (my words)
1. **Catmull-Rom = `P1 -> P2` guided by `P0` and `P3`:** unlike Bezier (where midpoint control points aren't touched), Catmull-Rom passes cleanly *through* `P1` and `P2`, making multi-waypoint chaining effortless.
2. **Same 1D/3D math works for UI `UDim2` scales:** splining `X.Scale` and `Y.Scale` gives smooth curved loot/coin popups and tutorial prompts in ScreenGuis.
3. **Clean up `PreRender` connections at `alpha >= 1`.**

## What I take / fix
- **Catmull-Rom on `UDim2` X/Y scales (`15:40`)** is a great polish trick for currency flying into HUD counters or animated reward popups.
- Remember to pool parts rather than destroying/creating them every frame if visualizing live splines in-game.
