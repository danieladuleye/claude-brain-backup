---
tags: [roblox, vfx, ui, tooling, card-shop]
status: confirmed-in-studio
verified: 2026-11-01
---

# Pack reveal juice, rain particles, Studio MCP notes

Label: Confirmed in a Studio solo playtest unless marked otherwise.

## Pack reveal

- A `ColorCorrectionEffect` used to dim the world also dims anything drawn on parts close to the camera, cards included. Darken with a transparent black part behind the stage instead.
- `Enum.Material.Foil` on a plain grey booster mesh gave crinkled foil with no texture work. Metal-style reflectance looked see-through against the sky.
- Stage parts near the camera: setting a part's size once and capturing straight away can show a SurfaceGui with its images missing. Re-posing for a second showed it normal, so judge frames from a running loop.
- Community observation, one developer's tuning: flash and hit stop around 50 to 100 ms read best. [Easton Dev](https://eastondev.com/blog/en/posts/dev/20260521-game-feedback-feel/), [AppScale](https://appscale.blog/en/blog/game-feel-juice-hitstop-screenshake-easing-2026). Ours uses 30 to 90 ms, scaled by rarity.

## Rain from ParticleEmitter

- 0.08 stud particles were invisible at gameplay distance. `Size` 0.1 with `Squash` 3, `Orientation` VelocityParallel and a downward `Acceleration` gives streaks.
- In Studio only a handful showed even at a rate of 600. Graphics level may be throttling them. Not tested on a real device.

## Scrolling lists

Rebuilding rows every second eats clicks made during the rebuild. Compare a signature of the data, rebuild only when it changes, and update countdown labels in place.

## Studio MCP

- `simulate_mouse_input` coordinates matched viewport pixels, not the screenshot, despite the tool's message. With a 991 wide viewport and 1239 wide screenshot, multiply screenshot coordinates by 0.8. IgnoreGuiInset UI is AbsolutePosition plus the 58 pixel inset.
- `edit_script_lines` takes `old_string` and `new_string`, not line numbers. Plain find and replace through `execute_luau` handles many edits in one call.
- Prompts behind the camera don't respond to their key, so aim the camera at them when testing with simulated keys.
- `capture_device_matrix` needs a device already active. `set_device_simulator` with a preset id before starting the test also gives `TouchEnabled` true on the client.
