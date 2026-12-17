# Kek cartoony INVENTORY! trace (z16zs2v-FNI)

Study: 1 fps frames (2513) in `study/frames`, per-minute sheets in `study/sheets`, transcript from the audio (Whisper small.en, CPU; CUDA cuBLAS DLL missing).

## What his frames showed that I had wrong in v1
- Glimmers (13:20-14:52): two white bars (one wide, one thin), near vertical, inside the group mask, blend **Soft light at 100%**. Not white at 25% opacity.
- Halftone (14:58-15:55): round-dot vertical fade from ui-resources.com = `KekUIEssentials/kek_circle_halftone_3.png` (500x461, same aspect as his 244x225). Placed bigger than the card (244x225 on 179x209), top edge at mid card, Soft light.
- `kek_zoomed_halftone_1.png` is a speed-line burst, not a halftone. Never put it on a header.
- Pet icon: use the ResourceHub Free Icon Pack (D:\Assets\04 Asset Library\BuiltByBit\Roblox UI\Free Icon Pack). Antigravity's 1:1 vectors of Bunny/Cat/Dog are in figma_vectors_1to1/build_ugc_batch5_8icons.js (exported to figma-mcp/assets/pet_vectors_traced). Don't hand-draw icons that already exist.
- Bridge: create_nodes on a 1920 frame times out but still lands; find the frame by name afterwards.

## Versions
- v1: layout right, glimmers/halftone/icon wrong.
- v2: Daniel's pasted dog image cloned into cards, Soft-light glimmers, his halftone at his scale. `v2_vs_kek.jpg`.
- v3: glimmers placed by centre (rotation pivots top-left, which made them drift left), header = halftone | slanted bars (40 deg) | halftone, buttons thick+skinny bars at 35 deg, cards centred at 22 deg.
- v4: card glimmers 70%, header left halftone softer (even grid at 60%), title 50px. compare_renders 17.6% (v1 18.9%); remaining = different dog art + upscale blur. `v4_vs_kek.jpg`.
- v5: header halftones rotated -40 deg to follow the glimmer slant (Daniel). Rotation pivots top-left, so re-place by eye after rotating; keep dot size near his (patch ~340px wide).
