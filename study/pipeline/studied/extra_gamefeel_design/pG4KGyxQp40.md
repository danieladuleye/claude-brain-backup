STUDIED 2026-12-14
# Smooth Screen Shake Effect in Godot (Noise Texture & Lerped Decay)

## What the frames show
- **00:06.8–01:49.3**: Attaches a script to `Camera2D` defining six state variables (`shake_intensity`, `active_shake_time`, `shake_decay`, `shake_time`, `shake_time_speed`, and a `NoiseTexture` / `FastNoiseLite` resource). In `screen_shake(intensity, duration)`, calls `randomize()`, assigns `noise.seed = randi()` with frequency `2.0`, resets `shake_time = 0.0`, and stores the incoming intensity/duration.
- **01:56.2–03:18.2**: Inside `_physics_process(delta)`: while `active_shake_time > 0`, increments `shake_time += delta * shake_time_speed`, decrements `active_shake_time -= delta`, samples smooth gradient offsets from `noise.get_noise_2d()` for X and Y scaled by `shake_intensity`, and decays `shake_intensity = max(shake_intensity - shake_decay * delta, 0)`. Once `active_shake_time <= 0`, **`lerp`s `offset` smoothly back to `Vector2.ZERO` (`10.5 * delta`)** instead of hard-snapping to `(0, 0)` (noting you can parent `Camera2D` under a `Node2D` if `offset` is needed elsewhere).

## Technique (my words)
Replacing `randf_range(-1, 1)` jitter with continuous **2D Perlin/Simplex noise (`math.noise` in Luau)** removes harsh frame-to-frame teleporting while randomizing the noise seed per trigger keeps every hit feeling fresh. Decaying intensity linearly clamped with `max(..., 0)` *and* smoothly lerping any residual camera offset back to zero after the timer expires prevents jarring final-frame snaps.

## What I take / fix
- Drive Roblox camera shake via `math.noise(t, seedOffset)` along independent X/Y/Roll seeds rather than uniform `Random:NextNumber()` spikes so high-FPS and low-FPS clients feel smooth, frame-rate-independent motion.
- Always randomize the seed/offset on each `TriggerShake()` call and lerp residual offset back toward `0` over the tail frames instead of cutting `CameraOffset` to `Vector3.zero` abruptly.
