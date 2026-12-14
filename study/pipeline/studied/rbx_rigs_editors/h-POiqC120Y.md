STUDIED 2026-12-14
# RunService procedural animation in Luau: Quadratic Bezier arcs, Springs, and Orbits
16:11 long, 30 fps. Explains where `TweenService` falls short and builds three reusable `RunService.PreRender` procedural motion patterns from scratch in Luau.

## What the frames show
- **0:00–1:43:** contrasts `TweenService` (straight A->B easing) against `RunService.PreRender` for arcs, physics-feel springs, and continuous orbital paths.
- **1:43–8:46 (Quadratic Bezier Projectile + OOP Module):**
  - 3 control points (`P0` start, `P1` apex/bend midpoint, `P2` target);
  - accumulates `t = math.clamp(t + dt / duration, 0, 1)` inside `RunService.PreRender`;
  - applies `pos = (1 - t)^2 * P0 + 2*(1 - t)*t * P1 + t^2 * P2` (`4:30`–`5:06`);
  - wraps it into a reusable `Bezier` ModuleScript (`Bezier.new(p0, p1, p2, duration, part)`, `:Play(onComplete)`, `:Stop()`) that disconnects its `PreRender` connection when `t >= 1` (`7:21`–`8:46`).
- **9:18–12:18 (Hooke's-Law Spring):** calls `spring(current, target, velocity, stiffness, damping, dt)` every `PreRender` frame (`force = (target - current) * stiffness`, `velocity = (velocity + force * dt) * math.exp(-damping * dt)` or linear drag, `10:16`–`11:51`). Demonstrates why low damping (`0.5`) oscillates forever vs `stiffness = 10, damping = 1.5` settling crisply (`12:18`).
- **12:45–15:49 (FPS-Independent Circular Orbit):** increments `angle += math.rad(90) * dt` (90°/sec), computes `x = math.cos(angle) * radius`, `z = math.sin(angle) * radius`, and sets `part.Position = center + Vector3.new(x, 0, z)` (`14:51`–`15:22`).

## Technique (my words)
1. **Always normalize `PreRender` motion with `dt`:** `t += dt / duration` for finite Bezier curves, `angle += math.rad(degPerSec) * dt` for continuous orbits, and pass `dt` into spring integration so 60/120/240 FPS players get identical speeds.
2. **Disconnect finished `PreRender` connections immediately** (`t >= 1`) inside a `:Stop()` / `onComplete` helper so projectile/VFX tweens never leak connections.
3. **Use Quadratic Bezier (`P0, P1, P2`) for lobbed projectiles, coin pickups, and pet leaps**, and **Springs** for UI/camera/follow-target smoothing.

## What I take / fix
- **Quadratic Bezier module + `onComplete` callback** is the exact pattern for arcing coins/eggs toward a player or leaping pets between points.
- **Note `RunService.PreRender`** is the modern replacement for `RenderStepped` on client visuals.
