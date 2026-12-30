# Roblox UI notes (2026-12-30)

## Rules of thumb
- Size containers with Scale + UIAspectRatioConstraint; use Offset (or UIScale) for things that must keep pixel thickness. Mixed: Scale for layout, a single root UIScale driven by viewport size for global sizing.
- UIStroke does not scale with Scale sizing; it looks thicker on small screens. Fix: one root UIScale (strokes scale with it), or script `Thickness = base * viewport.X / BASE_WIDTH`. Check the Improved UIStroke properties (beta) before writing a script.
- Cartoony/simulator style: thick dark UIStroke (Contextual for text, Border for frames), UICorner 0.15-0.3 scale, a 2-stop vertical UIGradient (light top, darker bottom), a drop-shadow frame offset 4-6 px, bold rounded fonts (Fredoka One, Luckiest Guy, Gotham Black).
- Buttons: hover = scale 1.05 tween, press = 0.95, 0.1 s Quad/Back. Give big hit areas (at least 44 px on touch).
- Keep the top 36-58 px and corners free for the CoreGui and the Roblox menu buttons; use ScreenGui.ScreenInsets (CoreUISafeInsets / DeviceSafeInsets) for notches.
- Figma to Roblox: build frames with auto-layout -> map to UIListLayout/UIPadding; export icons/9-slice art as PNG at 2x; rebuild strokes, corners and gradients as native instances, not baked images, so they stay crisp and recolorable. Note the Figma frame size (e.g. 1920x1080) and divide to get Scale values.
- Test in Device Simulator: phone portrait/landscape, tablet, 4K, console 10-ft (bigger text, gamepad focus via GuiService.SelectedObject).
- Switch prompts with UserInputService.PreferredInput, not TouchEnabled.

## Links
- https://create.roblox.com/docs/ui/appearance-modifiers
- https://create.roblox.com/docs/reference/engine/classes/UIStroke
- https://devforum.roblox.com/t/how-to-scale-ui-strokes-across-all-devices/2513254
- https://devforum.roblox.com/t/uicorners-and-uistrokes-break-on-different-screen-resolutions-and-other-ui-struggles/2767673
