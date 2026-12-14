STUDIED 2026-12-14
# Scalable Camera Shake via Cinemachine Impulses & ScriptableObjects (Sasquatch B Studios)

## What the frames show
- **00:22.4–04:06.7**: Configures a `Cinemachine 2D Camera` with a **`CinemachineImpulseListener`** extension and attaches per-enemy **`CinemachineImpulseSource`** components (`Recoil / Bump / Explosion / Rumble` shapes plus a **Custom Animation Curve** at `01:52.1`, `Default Velocity` `(0, -1, 0)`, noting Z-velocity only shakes Perspective cameras, not Orthographic). Triggers shakes globally via a `CameraShakeManager.Instance.CameraShake(impulseSource)` singleton.
- **04:51.6–10:50.4**: Layers secondary procedural **`6D Shake` Noise Profile** on the listener (`04:51.6` tuning Amplitude Gain, Frequency Gain, and Listener Duration), then cleanly refactors everything into **`ScreenShakeProfile` `ScriptableObject` assets (`05:36.4–07:28.6`)** storing ImpactTime, ImpactForce, DefaultVelocity, Custom Curve, and Listener Amplitude/Frequency/Duration — applied dynamically in `SetupScreenShakeSettings()` to `impulseSource.m_ImpulseDefinition` and `impulseListener.m_ReactionSettings` so each enemy or crate gets distinct shake tuning from data assets with zero duplicated code.

## Technique (my words)
Separating **impulse emission** (the hitter/explosion specifying direction, force, and envelope curve) from **camera listening** (how the camera responds with secondary 6D noise and attenuation) keeps shake code decoupled from gameplay logic. Wrapping those parameters into data-only profile assets (`ScriptableObject` / ModuleScript presets) lets designers tune light jab vs boss slam vs crate break independently without touching the camera script.

## What I take / fix
- Store Roblox screen-shake presets in a single data dictionary / ModuleScript (`LightHit`, `HeavySlam`, `Explosion`, `Parry`) with fields for `Amplitude`, `Frequency`, `Duration`, `DirectionBias`, and decay curve instead of hardcoding magic numbers in combat scripts.
- Support directional camera kick (`DefaultVelocity` bias toward impact vector) layered over high-frequency micro-noise rather than pure directionless jitter.
