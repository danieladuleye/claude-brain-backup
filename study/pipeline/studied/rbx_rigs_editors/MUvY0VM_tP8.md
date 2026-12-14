STUDIED 2026-12-14
# Roblox FloatCurve & FloatCurveKey in Luau: custom non-linear procedural motion
7:15 long, 30 fps. Bloxademy workshop explaining `FloatCurve` and `FloatCurveKey` as a custom-curve replacement when `TweenService` easing styles aren't flexible enough.

## What the frames show
- **0:13–1:43 (anatomy of a `FloatCurve`):** maps `X = Time (seconds)` -> `Y = Value`. Each `FloatCurveKey.new(time, value, Enum.KeyInterpolationMode.*)` supports three modes: `Constant` (stepped hold until next key), `Linear` (straight ramp), and `Cubic` (smooth curve with optional `LeftTangent` / `RightTangent` slope overrides).
- **1:57–2:55 (why not `TweenService`?):** `TweenService` only gives single-segment presets (`Linear`, `Sine`, `Quad`, `Bounce`, etc.). A `FloatCurve` handles multi-peak procedural bounces, custom sound volume fades, camera shake/blur envelopes, or complex rise-dip-rise paths in one asset (`3:00` shows a 12-key bumpy climb from `0` to `5`).
- **3:54–4:57 (Luau API):**
  - `local curve = Instance.new("FloatCurve")` (no parent needed)
  - `curve:SetKeys({ FloatCurveKey.new(0, 0, Enum.KeyInterpolationMode.Cubic), ... })` (or `:InsertKey(key)`)
  - `curve:GetValueAtTime(t)` returns the interpolated float at timestamp `t` (returns `table`? No, returns `number?` — shows `1.6328125` at `t = 3.5`).
- **5:05–7:12 (runtime loop):** tracks `elapsed = tick() - startTime` inside a `while task.wait() do` loop until `elapsed > duration`, samples `local v = curve:GetValueAtTime(elapsed)`, and applies `part.Position = Vector3.new(0, v, 0)` over the 10-second multi-bounce climb.

## Technique (my words)
1. **Use `FloatCurve` whenever `TweenService` can't express multi-beat timing:** recoil curves, custom bobbing, hover oscillation, or camera FOV punch-and-settle.
2. **Batch keys with `SetKeys({...})` and sample with `GetValueAtTime(elapsed)`** inside `Heartbeat` (or `task.wait()` loop) so time stays frame-rate independent.
3. **`KeyInterpolationMode.Constant` gives stepped "on twos" procedural curves** in Luau without extra quantization math.

## What I take / fix
- **`FloatCurve` + `KeyInterpolationMode.Constant` or `Cubic`** is a clean built-in Roblox primitive for custom procedural animation curves (especially squash/stretch scale envelopes, camera shake decay, or staggered hover motion on pets) without hand-rolling Bezier math.
