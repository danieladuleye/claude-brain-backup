# Video study summary (5 videos, 2026-12-17)

Honest headline: only 2OLi_QAH5Nc and n203njB4NQo are about Roblox UI. None of the five shows a metallic header, a pen-tool splat, or a two-layer close button being built. The other three are a building plugin, AI anime video prompting, and AI 3D models.

**2OLi_QAH5Nc, gfxcomet, "roblox FINALLY added particles to UI".** A news walkthrough of the Studio beta ParticleEmitter2D, shown on his free Blade Ball Stats 2.0 UI. The most useful part is the UI itself and its Explorer tree. Each stat card is built as Body, then a Sweep UIGradient, a Flash image, a Shadow image, a Tag, an Echo text and a Number, with a Burst frame holding three ParticleEmitter2D (Bits, Echo, Star). The exact particle values are in STEPS.md. The panel uses a skewed cyan header with a hard navy offset copy, a white X on a dark skewed tab outside the corner, a same-hue darker halftone of round dots that fades across the panel, and ghost echo text behind headings.

**n203njB4NQo, phoxik, Figma + Framewisp Short.** Tags in Figma layer names drive Studio animation: `_smooth` (hover scale 1.08), `_lean`, `_jump`, and `_gleam` (a light sweep across text taking 0.8 s, with a 2 s pause between sweeps). You then convert with Optimized baking and import into Studio with a code. This answers the "too shiny" problem: the shine is a short timed sweep, not a permanent gloss.

**qyYtrChfg54, Wevrith, PolyMap Short.** The PolyMap plugin by Stravant moves vertices of ordinary Parts like a mesh and adds polys. Not relevant to UI.

**vHxcw_Vio70, K.D.Wilson, Kling 4.5 AI anime.** A structure for anime fight prompts: style line, named characters, start frames, optics (8 / 16-24 / 35-50 / 85-100 mm), camera moves, shot list, impact frames, smears, animating on twos. Relevant to the inventory only for anime vocabulary such as inverted impact frames.

**yBP5wqh-2GY, slinkygood, AI Roblox models.** Claude with the ForgeGUI MCP, or Claude with Blender MCP, and always attaching reference images. Useful at most for placeholder item icons.

## Techniques ranked for the Kek-style anime inventory
1. **Button shine (most useful).** Drop the static gloss and rim. Use a narrow white diagonal UIGradient "Sweep" (in Figma, a rotated linear-gradient strip at about 20-35% opacity, clipped to the button). It plays for 0.8 s every 2-3 s (Framewisp `_gleam` values). Add an occasional white "Flash" overlay on press. Give the static state at most a subtle top-to-bottom gradient of the base hue. (Sources: n203 and the 2OLi card tree.)
2. **Hover depth.** Scale the button 1.08 on hover. The icon is a separate layer that leans or jumps. A hard Shadow image sits offset below with no blur. This makes it read as 3D without gloss. (n203, 2OLi)
3. **Header.** Use a skewed parallelogram bar with a hard offset darker copy behind it (same shape, shifted down-right, no blur) and heavy italic white title text with a dark stroke. No video showed a metallic header. The nearest technique is a sweep gradient plus the offset copy. Metallic banding has to come from another tutorial. (2OLi)
4. **Close button.** The 2OLi close is a white X centred on a dark skewed tab that overlaps the panel corner. This supports Daniel's request: the same irregular shape duplicated, white copy behind, rotated a few degrees negative, red on top, X clipped inside the top shape. No video showed it being pen-traced. (2OLi, partial)
5. **Halftones.** Use round dots, never squares. Use the panel's own hue darkened, not a separate blue. Use a size or opacity gradient so it fades across the panel. Put the field inside the panel body behind the content. Also use ghost echo text (a huge outlined word at low opacity behind each heading). (2OLi f_0135)
6. **Glimmers.** Use a ParticleEmitter2D star burst from the number or title on open. Bits values: Lifetime 0.5, Rate 7, Speed 380-620, RotSpeed -260 to 260, SpreadAngle 180, ZIndex 22. It is a Studio beta and cannot go in live games yet. In Figma, fake it with 3-5 small 4-point white stars near the corners. (2OLi)
7. **Anime flavour.** Inverted black/white impact frames and two-tone cel shading as accent motifs. (vHxcw)
8. **Placeholder item icons.** ForgeGUI generation with reference images. (yBP5)
