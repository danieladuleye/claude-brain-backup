---
name: tutorialkit-input-icons
description: TutorialKit 3.2 — inline per-platform button icons in tutorial text; uploaded Kenney sheet ids and the flipped-Y atlas gotcha
metadata:
  node_type: memory
  type: project
  originSessionId: f9a80705-4eae-422e-ba6c-890894a1ae1a
  modified: 2026-12-05T01:00:09.251Z
---

TutorialKit 3.2 (2026-12-04) lives in Place1 `ServerStorage.TutorialKit32_Package` (source kit was 3.1 in My Soccer Card Empire). Adds `Runtime.InputIcons` + `Runtime.RichLine`: "Press {Jump} to jump" builds text runs + icon ImageLabels, swaps live on device change, Text may be a per-platform table.

Uploaded Kenney input-prompt sheets (default 64px): Keyboard 135453473353320, Xbox 134847750132774, PlayStation 137083092845765, Touch 87010791767677.

Gotcha: the Kenney sheet XML counts y from the BOTTOM of the png — flip with sheet height (1024/640/768/320).

Uploading images: official Roblox_Studio `upload_image` takes http URLs only, so serve the folder with `python -m http.server`. The robloxstudio plugin's upload_asset needs an Open Cloud key we don't have. Pushing big script sources: write a .rbxm as rbxmx XML and `import_rbxm` it (works, unlike [[cross-place-gui-transfer]]'s note) — use LF line endings.
