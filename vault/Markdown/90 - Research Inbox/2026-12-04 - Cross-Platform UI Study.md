---
tags: [ui, cross-platform, console, mobile, scaling]
status: reviewed
date: 2026-12-04
---

# Cross-Platform Roblox UI — The Complete Study

How to build UI that works on mobile, console, PC, and VR without breaking. Drawn from official Roblox docs, DevForum threads, and general game UI principles.

---

## 1. The Golden Rule: Scale, Not Offset

**Use `UDim` Scale values for sizing and positioning. Offset is only for fixed-pixel elements (1px borders, icon padding).**

```
-- GOOD: 40% of parent width, 10% of parent height
Size = UDim2.new(0.4, 0, 0.1, 0)

-- BAD: fixed pixels, breaks on every screen
Size = UDim2.new(0, 400, 0, 100)
```

- Combine Scale with `AnchorPoint` for origin control (e.g., AnchorPoint = Vector2.new(1, 0) for top-right anchoring)
- Scale-based sizing can get TOO BIG on 4K TVs — combine with viewport-based adaptation (see section 5)

---

## 2. Screen Safe Areas (ScreenInsets)

The `ScreenGui.ScreenInsets` property controls what your UI avoids. Four options:

| Value | What it avoids | Use for |
|-------|---------------|---------|
| `None` | Nothing — full screen | Backgrounds, decorative fullscreen effects |
| `DeviceSafeInsets` | Hardware cutouts (notch, home indicator) | Fullscreen decorative UI that shouldn't clip into notches |
| `CoreUISafeInsets` | Hardware cutouts + Roblox top bar | **DEFAULT. Use for all interactive UI** |
| `TopbarSafeInsets` | Flexes with top bar content width | Special cases where you need to know top bar extent |

**Rule:** Leave interactive ScreenGuis on `CoreUISafeInsets` (the default). Only switch to `DeviceSafeInsets` or `None` for decorative/background layers.

**Warning:** If you set `ClipToDeviceSafeArea = true` while on `CoreUISafeInsets`, Roblox silently changes it to `DeviceSafeInsets`. Know this interaction exists.

For programmatic safe area queries: `GuiService:GetInsetArea(Enum.ScreenInsets.DeviceSafeInsets)` returns the actual pixel insets.

---

## 3. Text That Doesn't Break

### The TextScaled Trap

`TextScaled = true` makes text fill its container — but it creates problems:

- **On mobile:** text often shrinks to unreadable sizes
- **With AutomaticSize:** they CONFLICT. AutomaticSize wants to grow the container to fit content; TextScaled wants to shrink text to fit the container. Together, text shrinks instead of the container growing.
- **Many distinct sizes kill performance:** Roblox warns that too many unique computed font sizes (glyph × font × size combos) hurt rendering

### The Better Pattern

```
TextScaled = false
TextSize = 18  -- your base size
AutomaticSize = Enum.AutomaticSize.XY  -- container grows to fit

-- Add a UITextSizeConstraint for guardrails:
UITextSizeConstraint.MinTextSize = 12
UITextSizeConstraint.MaxTextSize = 28
```

**When you DO use TextScaled** (e.g., a large title that must fill a banner):
- Always pair with `UITextSizeConstraint` to set min/max
- Never combine with `AutomaticSize` on the same element
- Test on mobile — if the text goes below ~14px rendered, it's too small

### Roblox Text Scaling Setting

Roblox has a player-facing "Text Scaling" accessibility setting. Text with `TextScaled = true` ignores it. Text with a `UITextSizeConstraint` won't scale above `MaxTextSize`. Design your base sizes to work at 1x, and the accessibility scaling handles the rest.

---

## 4. Layout Components That Work Everywhere

### UIListLayout / UIGridLayout
- Use for rows, columns, grids. They auto-arrange children.
- `FillDirection` = Horizontal or Vertical
- `Padding` accepts `UDim` — use Scale padding so gaps scale with the screen
- Use flex layouts within UIListLayout to distribute/align/stretch items

### UIAspectRatioConstraint
- Keeps elements at a fixed width:height ratio regardless of screen shape
- **CONFLICT:** When a child has both a layout parent (UIListLayout) AND a UIAspectRatioConstraint, the constraint overrides the layout's sizing. This shifts positions. Put the constrained element inside a wrapper frame that the layout controls.

### UISizeConstraint
- Sets `MinSize` and `MaxSize` in pixels
- Use to prevent elements from getting too small on mobile or too large on 4K
- Example: a button that's 40% width but never smaller than 200px or larger than 600px

### UIScale (viewport-based)
- A single UIScale on a top-level container can adapt everything underneath
- The common pattern:

```lua
local camera = workspace.CurrentCamera
local function updateScale()
    local width = camera.ViewportSize.X
    if width < 600 then
        uiScale.Scale = 0.75
    elseif width < 1024 then
        uiScale.Scale = 0.9
    else
        uiScale.Scale = 1.0
    end
end
camera:GetPropertyChangedSignal("ViewportSize"):Connect(updateScale)
updateScale()
```

---

## 5. Viewport Display Size (NEW API)

`GuiService.ViewportDisplaySize` returns a `DisplaySize` enum:
- **Small** — most phones, tablets, handhelds
- **Medium** — most laptops and monitors
- **Large** — most TVs (console)

Listen for changes. Use this to swap layouts (e.g., collapse a sidebar on Small, show it on Medium/Large).

### Style Queries (UI Style Editor)
Roblox supports intrinsic selectors:
- `@ViewportDisplaySizeSmall`, `@ViewportDisplaySizeMedium`, `@ViewportDisplaySizeLarge`
- `@PreferredInputTouch`, `@PreferredInputGamepad`, `@PreferredInputKeyboardMouse`

These swap style tokens automatically — no code needed for basic responsive changes.

---

## 6. Console / Gamepad UI

### Detection

**DON'T use `IsTenFootInterface()`** — it's deprecated and hardcoded to return true on all consoles regardless of input. Instead:

```lua
local UIS = game:GetService("UserInputService")

-- Check current preferred input
local preferredInput = UIS.PreferredInput
-- Listen for changes (player plugs in controller on PC, etc.)
UIS:GetPropertyChangedSignal("PreferredInput"):Connect(function()
    -- swap UI mode
end)

-- For gamepad specifically:
local hasGamepad = UIS.GamepadEnabled
```

### Gamepad Navigation Properties

| Property | What it does |
|----------|-------------|
| `Selectable` | Whether D-pad/stick can land on this element |
| `NextSelectionUp/Down/Left/Right` | Explicit navigation links (override auto-detection) |
| `SelectionGroup` (on GuiBase2D) | Restricts navigation within a container |
| `SelectionBehaviorUp/Down/Left/Right` | What happens when trying to leave a SelectionGroup |
| `GuiService.GuiNavigationEnabled` | Master on/off for gamepad UI navigation |
| `GuiService.AutoSelectGuiEnabled` | Auto-select first element when gamepad Select is pressed |
| `GuiService.SelectedObject` | The currently selected UI element (read/write) |

### Gamepad Navigation Rules

1. **Let defaults work for simple layouts.** Roblox's auto-navigation handles straightforward grids and lists.
2. **Add explicit NextSelection links when:**
   - Elements are in separate containers or SurfaceGuis
   - Elements toggle visibility (hidden elements break auto-nav chains)
   - You need a custom navigation flow (e.g., shop tabs → item grid)
3. **Use SelectionGroups to contain focus.** A shop popup should trap navigation until the player closes it. Set SelectionGroup on the popup's container.
4. **To leave a SelectionGroup:** set `GuiService.SelectedObject` directly, or set NextSelection on a button inside the group pointing outside.
5. **Hidden elements break chains:** When you hide a UI element that has NextSelection links pointing to it, UPDATE those links in code. Roblox won't auto-skip `Visible=false` elements.
6. **Occlusion matters:** A non-interactive frame sitting on top of a selectable button blocks selection. Keep Z-order clean.

### Console Safe Zone

Console TVs have overscan. Roblox handles some of this via ScreenInsets, but the general rule: **keep all interactive UI within 90% of the screen area** (5% margin on each side). Don't put critical buttons at the extreme edges.

### Button Prompts

Show the right button icons per platform:
```lua
local UIS = game:GetService("UserInputService")
-- Get platform-correct icon for a keycode
local icon = UIS:GetImageForKeyCode(Enum.KeyCode.ButtonA)
-- Get the string label
local label = UIS:GetStringForKeyCode(Enum.KeyCode.ButtonA)
```

Use `InputActionLabel` pointed at an `InputAction` for no-code prompt icons that auto-update per device.

---

## 7. Mobile-Specific Rules

### Touch Targets
- **Minimum 44px rendered size** for any tappable element
- **56px for important or destructive actions** (purchase, delete)
- Test in Studio's mobile emulator, but verify on a real phone — emulator sizes lie

### Don't Collide With Mobile Controls
- The jump button, thumbstick, and mobile chat occupy screen edges
- Use `CoreUISafeInsets` to avoid the top bar
- Keep interactive UI away from the bottom-right (jump) and bottom-left (thumbstick)
- Test with the mobile control overlay visible

### Design Mobile-First
Build for the smallest screen first. UI that fits on a phone generally works on tablet, PC, and TV. The reverse is not true.

---

## 8. Input Detection (The Right Way)

Don't detect devices. Detect **input type.** A PC can have a gamepad. A console can have a keyboard. A tablet can have a mouse.

```lua
local UIS = game:GetService("UserInputService")

-- Modern way: PreferredInput
-- Updates automatically when player switches input method
UIS:GetPropertyChangedSignal("PreferredInput"):Connect(function()
    local input = UIS.PreferredInput
    -- Swap UI prompts, button hints, layout
end)

-- For initial setup:
local function getInputMode()
    if UIS.PreferredInput == Enum.PreferredInput.Touch then
        return "touch"
    elseif UIS.PreferredInput == Enum.PreferredInput.Gamepad then
        return "gamepad"
    else
        return "keyboard"
    end
end
```

**Input Action System** (the modern pattern):
- Define actions ("Jump", "Sprint", "OpenShop") with multiple bindings
- Bind keyboard, gamepad, and touch inputs to the same action
- `InputAction.PreferredBinding` reports which binding matches the current device
- No per-platform code needed for input handling

---

## 9. Common Mistakes That Break UI

| Mistake | What breaks | Fix |
|---------|-------------|-----|
| Offset-based sizing | Everything shifts on different resolutions | Use Scale |
| Mixing Offset and Scale in same element | Unpredictable on resolutions you didn't test | Pick one per axis |
| TextScaled + AutomaticSize | Text shrinks instead of container growing | Use one or the other |
| TextScaled without UITextSizeConstraint | Text becomes 2px on phones, 200px on TVs | Always pair them |
| Designing on PC, testing on PC | Mobile and console are broken on launch | Design mobile-first, test on emulator |
| UI at screen edges on console | Overscan hides buttons on TVs | 5% margin on all sides, use ScreenInsets |
| Forgetting mobile controls exist | Buttons hidden behind jump/thumbstick | Test with mobile overlay visible |
| UIAspectRatioConstraint inside UIListLayout | Layout breaks, elements shift | Wrap constrained element in a frame |
| `IsTenFootInterface()` for console detection | Deprecated, unreliable | Use PreferredInput / GamepadEnabled |
| Hardcoding button prompts | Shows "Press E" on console | Use GetImageForKeyCode / InputActionLabel |
| Not updating NextSelection when hiding UI | Gamepad navigation chain breaks | Update links in code when visibility changes |
| Using Offset padding in layouts | Gaps too big on mobile, too small on TV | Use Scale padding in UIListLayout |

---

## 10. The Practical Checklist

For every UI screen you build:

- [ ] All sizing uses Scale (Offset only for 1px borders or fixed decorations)
- [ ] ScreenGui.ScreenInsets = CoreUISafeInsets for interactive UI
- [ ] Text uses either TextScaled+UITextSizeConstraint OR fixed TextSize+AutomaticSize (never both scaling systems)
- [ ] Touch targets are >= 44px rendered on mobile
- [ ] Interactive UI avoids bottom-left (thumbstick) and bottom-right (jump)
- [ ] All buttons are Selectable for gamepad
- [ ] Button prompts use GetImageForKeyCode or InputActionLabel
- [ ] Tested in Studio mobile emulator AND controller emulator
- [ ] No UI at extreme screen edges (5% console safe margin)
- [ ] UIAspectRatioConstraint elements wrapped in frames if inside layouts

---

## Sources

- [Roblox Adaptive Design Guidelines](https://create.roblox.com/docs/production/publishing/adaptive-design)
- [Roblox Cross-Platform Development](https://create.roblox.com/docs/projects/cross-platform)
- [ScreenInsets Enum Reference](https://create.roblox.com/docs/reference/engine/enums/ScreenInsets)
- [ScreenGui Reference (ClipToDeviceSafeArea)](https://create.roblox.com/docs/reference/engine/classes/ScreenGui)
- [Size Modifiers and Constraints](https://create.roblox.com/docs/en-us/ui/size-modifiers)
- [AutomaticSize Documentation](https://create.roblox.com/docs/ui/automatic-sizing)
- [UIAspectRatioConstraint Reference](https://create.roblox.com/docs/reference/engine/classes/UIAspectRatioConstraint)
- [GuiService Reference (IsTenFootInterface deprecated)](https://create.roblox.com/docs/reference/engine/classes/GuiService#IsTenFootInterface)
- [Gamepad UI Highlight Improvements (DevForum)](https://devforum.roblox.com/t/gamepad-ui-highlight-improvements/1582185)
- [New Gamepad UI Selection APIs (DevForum)](https://devforum.roblox.com/t/new-gamepad-ui-selection-apis/1791278)
- [Improvements to Directional UI Selection on Gamepad (DevForum)](https://devforum.roblox.com/t/introducing-improvements-to-directional-ui-selection-on-gamepad/3864317)
- [Notched Screen Support Release (DevForum)](https://devforum.roblox.com/t/notched-screen-support-full-release/2074324)
- [Device Detection API (DevForum)](https://devforum.roblox.com/t/device-detection-api-enums/3893333)
- [Cross-Platform UI Detection Tutorial (DevForum)](https://devforum.roblox.com/t/programming-cross-platform-compatible-ui-by-detecting-input-peripheral-changes/392682)
- [Designing UI Tips and Best Practices (DevForum)](https://devforum.roblox.com/t/3074034)
- [Console-First Multi-Platform UI (Game Developer)](https://www.gamedeveloper.com/design/secretly-console-first-a-better-approach-to-multi-platform-game-ui-design)
- [Unity Mobile UI Best Practices](https://blog.unity.com/en/games/mobile-ui-design-best-practices-part-1)
- [Apple Human Interface Guidelines for Games](https://developer.apple.com/design/human-interface-guidelines/designing-for-games)
