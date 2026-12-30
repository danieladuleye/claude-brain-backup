# Game visuals and art direction: rules of thumb (2026-12-30)
(General craft knowledge. No new web sources for this file. Check against the existing game-visuals and tackle-lighting skills.)

## Art direction
- Write a 1-page style guide: 3 adjectives, a palette (60/30/10), shape language (round = friendly, square = sturdy, triangle = danger), and material rules. Every asset must fit it.
- Stylized beats realistic on Roblox. It hides low-poly geometry, reads well on phones, and ages better.

## Color
- Value comes before hue. The game should still read in grayscale. Gameplay elements (pickups, enemies, interactables) get the highest contrast and saturation. The environment stays lower in saturation and value.
- Use a limited palette with one accent color reserved for "important or interactive".
- Warm colors advance and cool colors recede. Use this for depth and to guide players along paths.
- Keep color-blind safety in mind: don't rely on red vs green alone. Add shape or icon cues.

## Readability
- Silhouette test for characters and props. Use the squint test on screenshots.
- Layer the scene into foreground, midground (gameplay, high detail), and background (low detail, hazier).
- Use lights, color, and lines to lead the eye to objectives.

## Stylized lighting (Roblox)
- Use Future lighting tech. Use one strong key light (sun) with a tinted ambient fill (complementary to the key: warm sun, cool shadows).
- Use Atmosphere for depth haze, and set its density/offset per biome. Use a gradient sky that matches the palette.
- Use a few local PointLights or SpotLights as accents. Shadows off for small lights (performance).

## Post-processing
- ColorCorrection: small amounts of saturation and contrast plus a tint. Bloom: low intensity, high threshold. DepthOfField only in menus or cutscenes. SunRays: subtle.
- Grade toward the palette, not on top of it. Test on a low-end phone. Post effects that look great on PC can wash out on mobile.

## Links
- https://create.roblox.com/docs/environment/lighting
- https://create.roblox.com/docs/environment/atmosphere
- https://create.roblox.com/docs/environment/post-processing-effects
