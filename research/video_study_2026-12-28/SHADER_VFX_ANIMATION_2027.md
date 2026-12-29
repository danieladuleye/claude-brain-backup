# Shaders, VFX, Animation & Game Feel Reference (2026–2027)

## 1. The Single-Hit Game Feel Stack (60 FPS Timeline)
| Time | Layer | Exact Spec |
|---|---|---|
| **0 ms** | **Hit Flash + Audio + Trauma** | Flash target white/red (2–3 frames); fire transient SFX (±8–15% pitch jitter); add Camera **Trauma** (`+0.25` jab, `+0.55` heavy, `+1.0` explosion). |
| **0–80 ms** | **Hitstop** | Freeze attacker/target `Animator` (`40–60ms` jab, `80–120ms` heavy, `150–200ms` finisher). Never freeze UI tweens or input buffers. |
| **60–80 ms** | **Release & Squash/Stretch** | Apply knockback + FOV kick + volume-preserving squash/stretch (`xzScale = 1 / sqrt(stretchY)`). |
| **0–400 ms** | **Quadratic Shake Decay** | `Intensity = Trauma^2`; sample smooth Perlin noise for X/Y/Rotation and decay Trauma linearly. |

---

## 2. Essential GPU Shader Primitives (HLSL / Godot / Unity / Roblox SurfaceAppearance)
1. **Hit Flash:** `finalColor = lerp(texColor, float4(1,1,1,texColor.a), _FlashAmount)`
2. **Fresnel Rim Glow:** `fresnel = pow(1.0 - saturate(dot(N, V)), _RimPower)` — great for shields, damage states, and silhouette separation.
3. **Noise Dissolve with Burn Edge:** Sample `NoiseTex.r`; `discard` below `_Threshold`, and emit `_BurnColor` between `_Threshold` and `_Threshold + _BurnSize`.

---

## 3. Roblox VFX 5-Layer Recipe
Never build effects out of bare neon Parts ("plastic" look). Layer textured `ParticleEmitter`s:
1. **Flash** (1-frame bright core)
2. **Core / Body** (flipbook or shaped alpha sprite)
3. **Sparks / Debris** (high-velocity directional)
4. **Smoke / Ring** (expanding, fading `Size` & `Transparency` curves)
5. **Ground Mark / Light** (brief `PointLight` + ground decal/ring)

---

## 4. Animation & Audio Craft
- **3D/2D Combat Timing:** Snappy **anticipation** (readable windup), minimal-frame **impact** (with smear/trail), and controlled **follow-through** (recovery).
- **Audio Layering:** Every heavy SFX = **Transient** (click/snap, 0–30ms) + **Body** (mid punch, 30–180ms) + **Tail** (sub/reverb, 150ms+). Duck background music briefly (`AudioCompressor` / fader) on boss hits or UI level-ups.
