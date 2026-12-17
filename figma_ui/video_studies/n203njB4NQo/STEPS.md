# Animate Roblox UI in 40 Seconds (Figma + Framewisp) (phoxik, 0:40 Short)
https://www.youtube.com/shorts/n203njB4NQo · final.png = last frame (4 buttons in Studio)

## Steps (1 fps)
- 0:00-0:04 Before/after: 2x2 square buttons SHOP / REBIRTH / INDEX / SETTINGS, rainbow-gradient tiles, thick white rounded border, big glossy 3D icons, white heavy text with dark stroke. "with effects" = hover glow, tilt.
- 0:04 Figma layers: Group 2 > Settings, Index, Shop, Rebirth. Select all 4, Framewisp plugin panel "Make it interactive", search tag `smooth` -> "_smooth: makes the button smoothly grow on hover and shrink on press". Hover scale 1.08.
- 0:09 Rebirth image -> `_lean` (tilts inner layer when its button is hovered; icon separate from button click handling).
- 0:15 Shop/Index/Settings icons -> `_jump` (one up-down hop on hover).
- 0:18 Select 4 text layers -> `_gleam` ("sweeps a light across editable text"). Settings: Sweep time 0.8 s, Pause between sweeps 2 s. Other tags seen: `_color`, `_grid`, `_toggle:Shop`, `_wiggle`.
- 0:27 Convert tab: Images go to my account, Send to Studio = Code, Baking = Optimized (vs Keep layers) -> Convert to Roblox -> import code (e.g. YMCC58) valid 24 h.
- 0:33 Studio: Plugins > Framewisp > Import, paste code, Import to Studio.

## Techniques
- Text shine = a gleam sweep every ~2 s lasting 0.8 s, not a permanent highlight. This is the "polished, not over-shiny" answer.
- Hover feedback = scale 1.08 + icon lean/jump; icon is a separate layer from the button base.
- Layer naming tags in Figma drive Studio animation (naming convention: Name_tag).
