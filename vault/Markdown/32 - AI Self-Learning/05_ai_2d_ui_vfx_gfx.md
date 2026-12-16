---
tags: [research, vfx, ui, 2d, pixel-art, gfx]
status: findings
date: 2026-12-15
---
# AI for VFX, UI, 2D art and GFX (any engine)

## VFX: matches Daniel's "layered textures" tip (vfx/TIPS.md)
- **Video → flipbook route.** An image-to-video model draws the effect on a **pure black background** with a fixed camera and a timeline for each second. ffmpeg then packs the frames into an 8×8 sheet (64 frames from 5 s), crops it, and applies a levels step to clean the black. The engine plays it as a flipbook with additive blending (Roblox: `ParticleEmitter.FlipbookLayout` and `LightEmission`). Source: [Atlas Cloud video-to-sprite-sheet](https://www.atlascloud.ai/blog/tips/video-to-sprite-sheet) (vendor blog).
  - Make the **last frame black** so one-shot effects fade out. **Repeat the first frame** at the end so loops are seamless.
  - Why video beats particles here: particles can only scale, fade and scroll a texture. A video model can **morph** fire into smoke inside one silhouette.
  - `effekseer-vfx-skill` is an open-source agent skill that reportedly added a video flipbook route in v0.3 (Oct 2026). **Check the repo before using it.**
- Our stack:
  - Paint the layers (core, glow, streaks, smoke, ring) in Krita or PhotoCraft MCP, **or** generate a flipbook from a video model.
  - Pack the frames with ffmpeg `tile=8x8`.
  - Stack the layers as separate emitters with offsets in timing.
  - Check the result at game camera distance.
  - Skill to update: `roblox-vfx`.

## 2D, sprites and pixel art (outside-Roblox sauce)
- **PixelLab** is strongest for animated characters. It animates from a **poseable skeleton**, which keeps one character consistent across poses, and does 4- and 8-direction rotation and tilesets. It has an Aseprite plugin.
- **Retro Diffusion** runs locally inside Aseprite as a one-time purchase, generates on a real pixel grid, and handles palettes.
- Others: Ludo (frame sets), Sprite AI (sheet export, palette transfer), Scenario (custom-trained style models for a game).
- Shared advice: **generate on the real pixel grid**, never downscale a blurry image, and fix individual frames in Aseprite.
- The consistency trick everyone uses is a **style reference plus a skeleton/pose** for each frame, never prompt-only.

## Game UI and HUD
- **Figma MCP** passes *design context* (components, variables, styles) to the agent instead of screenshots. Rule: anything reused becomes a component (buttons, cards, inputs). See the [Figma MCP guide](https://raw.githubusercontent.com/figma/mcp-server-guide/HEAD/README.md) and [Figma blog: design systems and MCP](https://www.figma.com/blog/design-systems-ai-mcp/).
- Icon and HUD workflow:
  1. Block out the UI in Figma with placeholder shapes.
  2. Batch-generate icons with **one fixed style prompt and reference**.
  3. Export transparent PNGs.
  4. Build a Figma component library whose **names match the engine's folder structure**.
  5. Generate at native resolution.
- Write the **style guide first**: palette, type, base components. AI output is a first draft and always gets a consistency pass.
- We already have a Figma MCP, `roblox-ui-styles` and `roblox-ui-packs`. The missing piece is a locked style reference sheet per game that every generation must match.
- Unity's AI assistant has a Figma → UI import path, which confirms the pattern is used across the industry.

## GFX (thumbnails and promo)
- Existing skills: `roblox-thumbnail(s)`, `walroo-freakify`, and Krita for generation and finishing.
- The same discipline applies: reference first, layers, measure against the top thumbnails in the niche (the `look.py` palette and busyness check).
