---
tags: [roblox, lighting, reference]
reviewed: 2026-11-01
status: studio-measured
---

# Tackle Soccer Stars Lighting

Standing rule from Daniel (2026-11-01): any new place or game gets this lighting, with exact children and properties. The `tackle-lighting` skill holds the script that applies it.

**Evidence:** read from Tackle Soccer Stars in Studio Edit mode. Not checked in play or on devices.

## Lighting service

| Property | Value |
|---|---|
| Ambient | 108, 116, 132 |
| OutdoorAmbient | 148, 160, 176 |
| Brightness | 2 |
| ClockTime | 10 |
| GeographicLatitude | 0 |
| ExposureCompensation | 0 |
| EnvironmentDiffuseScale | 0.35 |
| EnvironmentSpecularScale | 0.25 |
| GlobalShadows | true |
| ShadowSoftness | 0.2 |
| LightingStyle | Soft |
| PrioritizeLightingQuality | true |
| ColorShift_Top and Bottom | 0, 0, 0 |
| Fog | 192, 192, 192, start 0, end 100000 |

## Active children

| Child | Values |
|---|---|
| Atmosphere `Atmosphere` | Density 0.16, Offset 0, Color 220,242,255, Decay 118,146,170, Glare 0.16, Haze 0.22 |
| Sky `s` | Bk 16573631102, Dn 16573631950, Ft 16573632795, Lf 16573633258, Rt 16573633908, Up 16573634370; sun size 21, moon 11, stars 3000 |
| BloomEffect `Bloom` | Intensity 0.45, Size 24, Threshold 1.05 |
| ColorCorrectionEffect `ColorCorrection` | Brightness -0.1, Contrast 0.12, Saturation 1, Tint 242,250,255 |
| SunRaysEffect `SunRays` | Intensity 0.045, Spread 0.82 |
| DepthOfFieldEffect `DepthOfField` | Disabled; Far 0.1, Focus 0.05, Radius 30, Near 0.75 |

`Folder OldShi` also holds 18 older effects. Full values are in the skill's script.

## Why it looks the way it does

- **Saturation at 1 is the signature.** Colors are pushed hard, and Brightness -0.1 with Contrast 0.12 keeps them from washing out.
- **Cool and even:** high, blue-grey ambient and a 10am sun, so shadow sides stay readable. This matches [[Cutscene Direction Laws]], which found generous ambient beats a dramatic low sun.
- **Soft haze:** density 0.16 with a light blue color separates distance without hiding it.
- **Restrained glow:** Threshold 1.05 means bloom only catches bright surfaces.

## Limits when copying

- The game's weather scripts change this at runtime, and they aren't copied. This is the base look.
- Sky asset IDs may not load in another owner's experience, so check visually.
- Saturation 1 suits the bright cartoony style. A place with a different art direction may need Daniel's call.
