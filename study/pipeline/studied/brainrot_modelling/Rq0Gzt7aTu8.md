STUDIED 2026-12-14
# Stud-style Roblox models via Blender MCP + Claude: the 5 rules & director feedback loop
5:56 (356s) long, 60 fps. Full workflow driving Blender with Claude Code (via Blender MCP + `uv`) to generate crisp Roblox Stud-style creatures, islands, and modular articulated rigs.

## What the frames show
- **0:00–1:21 (Showcase & setup):** shows stud-style floating castle, war elephant (`0:27.2`), Blender MCP setup via `uv` (`0:54.5`), and a raw unguided Claude attempt (`1:21.8`) that uses noisy 3D bump studs and blocky slabs.
- **1:49–2:16 (The 5 Stud Style Rules displayed on screen):**
  1. `Studs are a flat texture on the big faces. Never 3D bumps.`
  2. `Blocky, not smooth. Boxes, wedges, tapers, a tiny bevel.`
  3. `Lots of small tilted blocks beat a few big ones.`
  4. `One mesh per colour.` (export cleanly so Roblox assigns real materials per color)
  5. `Three to five bright colours and one accent.` (glow only on elements that truly glow)
- **3:10–4:32 (Iterative render critique & articulated parts):** refines a sea-turtle island (`3:10.9–4:05.4`) by directing *what*, *where*, and *instead* (e.g., bigger head, stepped dome shell, sideways eyes instead of front-facing eyes) and splitting moving limbs/blades into separate pivoted meshes ready for animation.

## Technique (my words)
1. **Enforce all 5 Stud rules upfront before generating geometry:** flat stud textures (never 3D bump cylinders), tiny bevels to catch highlights, clusters of small tilted blocks for organic charm, one mesh per color/material for Studio import, and disciplined 3–5 bright colors + 1 accent.
2. **Critique renders specifically (`what + where + replacement`):** instead of saying "make it better," state exact anatomical/proportion fixes (e.g., eye placement on sides of head, 2x head size, step-domed shell).
3. **Keep movable limbs (`head`, `flippers`, `tail`, `blades`) as separate pivoted meshes before FBX export.**

## What I take / fix
- **The 5 Stud Style Rules** are directly reusable as a checklist for any stud-style Roblox prop, pet, or environment asset we build through Blender MCP.
- Exporting **one mesh per color/material** (or clean material slots) makes applying Roblox `MaterialVariant` / Stud textures in Studio automatic.
