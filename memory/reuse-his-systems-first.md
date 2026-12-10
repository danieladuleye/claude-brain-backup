---
name: reuse-his-systems-first
description: "Daniel's games are modular. Clone his existing system from another open place before writing one. Keep blockout props simple, make easy things at runtime, panels go in a parent frame called Frames."
metadata:
  node_type: memory
  type: feedback
  originSessionId: 463bd2dd-8812-41e5-8dbf-330b2f28fb0b
  modified: 2026-11-01T14:57:29.734Z
---

Before building any system, search the other connected places for his version and clone it, then adapt only what the new place needs. Notifications, for example, are `GUI.Notif` plus `NotificationController` in Tackle Soccer Stars and Card game thing.

**Why:** said 2026-11-01 ("90% of the games i make are modular... why do u have to spend time recreating systems when u can clone whats existing"), after I shipped a worse notification path through `SetCore` when his was already open in Studio.

**How to apply:**
- Grep and search his other places first ([[harvest-reusable-modules]], `C:\Users\Eriol\roblox-modules\INDEX.md`). Transfer with [[cross-place-gui-transfer]].
- Things easy to make in a script get made at runtime, not stacked up in Edit. This narrows [[edit-mode-parts-only]]: world geometry he edits stays in Edit, helpers do not. The staff door is one part in Edit and `DoorService` adds the hinge.
- Blockout means blockout. A "simple door" is one part, not 32 with sign, window and handles. No decoration unless asked.
- Use the real engine feature he names (he asked for `HingeConstraint`, not a tweened pivot).
- Panels and menus go in a parent frame called `Frames` (`HUD.Frames.Build` here).
- Don't guess engine conventions. Read the docs, then measure the sign or axis in a test before calling it done ("study, do research").
