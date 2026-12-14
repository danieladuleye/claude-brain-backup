STUDIED 2026-12-14
# Roblox story shorts in Blender (`roblox-shorts`): real rigs, 28 face stickers, and text-to-motion
7:06 (426s) long, 30 fps. Breakdown of an end-to-end Claude + Blender pipeline producing cinematic Roblox short-form story animations (`hide-and-seek` / `target fixation`).

## What the frames show
- **0:00–1:49 (Blender vs Studio & real Roblox rigs):** shows cinematic Blender shots (`0:00.0`, `1:49.0`) replacing Studio-only animation so scenes get real lighting, motion blur, and camera moves, starting from pre-built authentic Roblox rigs rather than AI-assembled block approximations.
- **2:16–3:38 (2D face sticker swapping & prop/environment fixes):** reveals the `28` flat 2D facial expressions (`2:16.3` green sticker sheet + R6 dummy: shocked, worried, angry, side-eye) swapped like stickers on the head front (`2:43.6`), paired with a 3D street outside bedroom windows (fixing flat sky cards), downsized laptops, and open-source text-to-motion clips (`3:10.9–3:38.1`) driving 36 shots + 57 SFX (`~1%` weekly Opus 5.5 medium usage per short).

## Technique (my words)
1. **Use flat swapped 2D expression decals ("28 face stickers") on blocky Roblox heads instead of complex 3D mouth rigs:** keeps iconic Roblox charm while giving instant, readable comic reactions per beat.
2. **Start from verified authentic Roblox R6/R15 rigs and build true exterior 3D depth outside windows:** avoids "sloppy AI block proportions" and flat skybox seams during dynamic camera pans.
3. **Pair a text-to-motion model for broad acting beats with Blender camera/lighting polish + heavy SFX density (`~57` SFX per short).**

## What I take / fix
- **`28-expression` 2D decal swap sheet on R6 heads** is awesome both for cutscenes/trailers and reactive in-game character HUD/emotion states.
- Good validation for our own pipeline: build modular reusable character templates + expression sheets rather than re-modeling every shot.
