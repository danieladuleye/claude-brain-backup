---
tags: [ui, assets, psd, nine-slice, pipeline]
status: Verified (tested on a 60-button PSD kit, 2026-11-20)
---

# PSD UI kit to Roblox PNGs

Related: [[AI UI Skills Research (Figma and Roblox)]], [[Image Generation and Image Making for Games]]

**psd-tools gets cartoony buttons wrong.** It renders strokes, drop shadows and colour overlays, but not bevel/emboss, inner shadow, satin or inner glow. A cartoony button kit leans on those, so the renders come out flat. It also treats a 0%-fill shape that gets its colour from an overlay as transparent, while Photoshop paints it solid. Tested on 2026-11-20.

**Photopea gets them right.** Opened through its iframe `postMessage` API, it rendered the same kit visually identical to Photoshop's saved composite (mean difference about 4/255, mostly from sub-pixel texture placement). `resizeImage` to 200% scales the layer effects cleanly, so you get true @2x renders without a Photoshop licence. One catch: it runs very slowly in a hidden or background browser tab.

**If you only need the labelled art**, there's a no-Photopea trick. Take the colour from the PSD's own saved composite, take the transparency from a psd-tools render (with fill opacity forced to 100% on overlay-filled shapes), and un-mix the background. That gives exact pixels for the labelled art, but it can't produce text-free versions.

**For extra sizes without stretching the look**, keep the end caps (about 0.42 of the body height). Give the extra width or height to columns or rows in proportion to 1/(local gradient)^2, measured across the full body. Plain areas absorb the stretch; stripes, shines and highlights keep their shape. Measuring only the middle columns stretched a corner highlight on a pill button, so measure across the full width. Repeat periodic textures such as studs by whole periods instead of stretching them. That matters because Roblox 9-slice can only stretch.

**Export rules:** cap the longest side at 1024 (Roblox's limit). Record a `SliceCenter` for each base image with `SliceScale = 0.5` for the 2x renders.
