# roblox FINALLY added particles to UI.. (gfxcomet, 6:32)
https://www.youtube.com/watch?v=2OLi_QAH5Nc · frames: C:\Users\Eriol\Downloads\ui_study_2OLi_QAH5Nc\frames (392 @1fps) · final.png = f_0135 (finished Blade Ball Stats UI)

Not a tutorial: a news walkthrough of the Studio beta ParticleEmitter2D, demoed on his "Blade Ball Stats 2.0" UI (free on gfxcomet.com).

## Steps
- 00:00-01:00 DevForum post "[Studio Beta] UI Particles". ParticleEmitter2D = UI modifier that emits 2D particles from any GuiObject. Beta: cannot publish live games with it yet.
- 01:00 File > Beta Features > tick "UI Particles", restart Studio.
- 01:11-01:50 Explorer of the stat card (exact names): `Body` (ImageLabel) > `Sweep` (UIGradient), `Flash`, `Shadow`, `Tag` > `TagText`, `Echo` (TextLabel), `Number` (TextLabel) > `Burst` (Frame) > `Bits`, `Echo`, `Star` (three ParticleEmitter2D), `Sub`. Siblings `Heading_Abilities`, `Heading_Stats`, `List`.
- Bits properties (zoom in sheets/particle_props_zoom.jpg): Appearance Blend 0, Brightness 1, Color 255,255,255, Size NumberSequence, Squash 0, TextureContent rbxassetid://969320..., Transparency 0, ZIndex 22. Emission EmissionAngle 0, EmissionMode Point, EmissionOffset 0,0, EmissionSpread 0,0, Enabled true, Lifetime 0.5, Rate 7, Rotation 0,360, RotSpeed -260,260, Speed 380,620, SpreadAngle 180. Flipbook props exist (FlipbookFramerate, Layout, Mode, StartRandom).
- 02:00 Play test: opening Stats fires a white star/sparkle burst out of the 60% number.
- 02:20-03:10 Plug for gfxcomet.com (Blade Ball Stats 2.0 free, Samurai Weapon Wheel $19, Weapon Profile UI $19, Critical Health HUD $19, icon packs).
- 03:20-05:30 Forum sections: Emission Region (Point vs BoundingBox, EmissionOffset, EmissionSpread), Motion & Physics (Speed, Acceleration, Drag, coin-arc), size/transparency over lifetime, Squash, Flipbook textures (hand-drawn animation on UI). Ideas: flaming / ice hit vignettes.

## Visual breakdown of the finished UI (f_0135), useful for Kek-style inventory
- Header: flat cyan (#18A0F0-ish) parallelogram bar, skewed ~8deg, with a darker navy offset copy below-right (hard drop, no blur). Title "STATS" white heavy italic sans, dark stroke.
- Close: white bold X on a small dark skewed square, sitting OUTSIDE the panel corner, slightly overlapping.
- Body panel: royal blue with a dense dark halftone dot field fading across the panel (dots, not squares; same hue darker, not a different colour). Vertical ghost text "PERSONAL RECORD" in darker blue.
- Section headings: small white label + huge outlined/ghost repeat of the word behind it ("STATS", "ABILITY") at low opacity — echo text.
- Stat cards: white slanted card with black number, coloured left edge strip per stat (green, purple, blue, orange, red), each card has a Shadow image and a Flash image and a Sweep UIGradient (the shine is a moving gradient, not a static gloss).
- List rows: dark slanted rows, numbered tab, thin underline bar.
- Shine approach here = UIGradient "Sweep" animated across the card + occasional white "Flash" overlay + particle burst. No static glossy highlight blobs.
