---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (target-all-platforms)
---

# Target All Platforms

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

Daniel's games must always be console, VR, and mobile compatible, with mobile as the PRIORITY platform (2026-07-09, stated during Break the Dummy work: "ALWAYS remember that").

**Why:** most Roblox players are on mobile; console/VR support widens reach for free if designed in from the start instead of retrofitted.

**How to apply:**
- Interactions: prefer ProximityPrompt (auto-adapts to touch/gamepad/VR) over ClickDetector or keyboard-only input. Never bind raw keyboard keys without ContextActionService touch buttons + gamepad bindings.
- UI: scale-only UDim2 ([[UI Scale Laws]]), touch-target sizes generous, test with the mobile device simulator before calling UI done.
- Camera: guard Scriptable-camera takeovers with `VRService.VREnabled` — skip cinematic/follow cams in VR (motion sickness), let VR players keep default comfort camera.
- Check gamepad selection (GuiService.SelectedObject / Selectable) on custom menus.
- Related project: `break-the-dummy`.

