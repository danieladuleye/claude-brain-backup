---
name: target-all-platforms
description: "Standing rule: every game must work on console, VR, and mobile — mobile is the priority platform"
metadata: 
  node_type: memory
  type: feedback
  originSessionId: 46cc1ce3-a532-4caa-a3a8-244161623214
---

Eriol's games must always be console, VR, and mobile compatible, with mobile as the PRIORITY platform (2026-07-09, stated during Break the Dummy work: "ALWAYS remember that").

**Why:** most Roblox players are on mobile; console/VR support widens reach for free if designed in from the start instead of retrofitted.

**How to apply:**
- Interactions: prefer ProximityPrompt (auto-adapts to touch/gamepad/VR) over ClickDetector or keyboard-only input. Never bind raw keyboard keys without ContextActionService touch buttons + gamepad bindings.
- UI: scale-only UDim2 ([[ui-scale-only]]), touch-target sizes generous, test with the mobile device simulator before calling UI done.
- Camera: guard Scriptable-camera takeovers with `VRService.VREnabled` — skip cinematic/follow cams in VR (motion sickness), let VR players keep default comfort camera.
- Check gamepad selection (GuiService.SelectedObject / Selectable) on custom menus.
- Related project: [[break-the-dummy]].
