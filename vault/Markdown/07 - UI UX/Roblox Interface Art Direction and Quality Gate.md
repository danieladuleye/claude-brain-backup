---
tags: [roblox, ui, ux, art-direction, accessibility]
aliases: [Roblox UI Design Playbook]
---

# Roblox Interface Art Direction and Quality Gate

Reviewed 2026-10-10. Use this alongside [[UI Development Context]], [[Responsive Roblox UI]], and [[UI Polish Checklist]] when building or reviewing a player-facing interface. This is a design and integration method, not a prescription for one visual style.

## Learn the product before drawing

1. Name the player goal and the single action the screen should make easier.
2. Inspect the live UI hierarchy, current style, game camera, topbar/insets, input mode, and the actual gameplay underneath.
3. Collect the supplied visual references. Separate the reusable design grammar (scale, spacing, contrast, shape language, information density, motion) from imagery or layouts that must remain original.
4. Identify the smallest viewport, supported languages, input methods, and player state that could break the flow.
5. Sketch hierarchy and state transitions before polishing. Reuse the game's actual component, token, and animation conventions.

## Build the visual system

- Lead with player intent: one prominent primary action, then the essential status and next goal.
- Establish a repeatable type scale, spacing rhythm, surface depth, color roles, icon style, corner/edge treatment, and feedback motion.
- Use color with labels, shape, or icons so meaning survives reduced contrast or color-vision differences.
- Keep essential text large enough to read at real device scale. Avoid shrink-to-fit text that becomes tiny.
- Use outlines, contrast, and spacing to separate content from busy or shifting 3D backgrounds.
- Make modal priority, stacking, escape/back, close behavior, loading, empty, disabled, error, success, and retry states explicit.
- Use Studio constraints and layout components for responsive structure. Use offsets deliberately for borders and touch targets, then test actual device profiles.
- Make camera, cursor, controls, and gamepad focus ownership reversible. Cancel animations and input captures when a modal closes, a player respawns, or a state transition is interrupted.

## Wire behavior to state

Build the permanent ScreenGui hierarchy in Studio or the project’s existing UI source workflow. Scripts should connect behavior, populate dynamic data, and update state. Each button must show what happens on press, prevent duplicate submission where needed, handle server rejection, and return the player to a usable state. Prefer one clear owner for open/close and modal focus. Do not leave invisible overlays intercepting input.

## Review like a player

Score each item 0 (fails), 1 (usable with friction), or 2 (clear and robust). A 0 on the primary flow blocks calling the UI done.

| Check | Evidence |
|---|---|
| Hierarchy | At one glance, the next action and important state are clear. |
| Legibility | Text, icon meaning, contrast, and line wrapping hold at native resolution. |
| Touch | Main actions are reachable without overlapping movement/jump controls. |
| Navigation | Keyboard/gamepad selection and back paths remain visible and predictable. |
| Resizing | Small phone portrait/landscape, tablet, desktop, and ultrawide remain composed. |
| Safe areas | Topbar/notch/inset behavior and modal position are correct. |
| Feedback | Press, loading, success, rejection, empty, and disabled states make sense. |
| Interruption | Close, respawn, cutscene, camera change, and network delay restore ownership. |
| Performance | Effects and motion stay smooth on a representative weaker device. |
| Integration | UI values match authoritative game state and cannot grant rewards locally. |

Capture equivalent before/after screenshots. Test the actual live flow with each supported input and device. A mockup, screenshot, or source review alone cannot prove that the UI works in play.

## Primary references

- Roblox UI/UX design: https://create.roblox.com/docs/production/game-design/ui-ux-design
- Roblox adaptive design: https://create.roblox.com/docs/production/publishing/adaptive-design
- Roblox accessibility: https://create.roblox.com/docs/production/publishing/accessibility
- Roblox interface positioning and sizing: https://create.roblox.com/docs/ui/position-and-size
- Roblox Studio device emulation: https://create.roblox.com/docs/studio/testing-modes

## Cursor bootstrap checks

Observed 2026-11-13 in an existing client: an off-screen 1x1 button at (-10,-68) had Visible and Modal enabled while MouseBehavior remained LockCenter. Do not use an off-screen modal button as a first-person cursor-release mechanism. Keep a persistent, enabled input ScreenGui and its modal button inside the viewport. Initialize the cursor action independently of authored HUD replication, and keep manual unlock separate from menu, chat and window-focus state. Late HUD arrival should attach through a bounded or event-driven path rather than preventing Alt from being bound.

A source audit or mocked cursor-state check cannot prove actual pointer behavior. Verify the real Alt/menu/close/focus sequence in an authorized session. Roblox documents the visible modal override and the right-mouse exception: https://create.roblox.com/docs/reference/engine/classes/GuiButton#Modal
