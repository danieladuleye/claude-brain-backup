---
tags: [roblox, field-tested]
status: imported
imported: 2026-11-01
source: Claude memory (guide-beam-recipe)
---

# Guide Beam Recipe

Copied from Claude's memory on 2026-11-01. Findings came from real builds on the dates given, and were not re-tested on import. Engine behavior may have changed, and per-game examples are examples rather than rules.

The guide beam used for tutorials and hints. Proven in Paint a Celebrity (`place:82610042832716`, `StarterPlayerScripts.PaintClient`), reused in **Steal**.

```lua
beam.Attachment0 = targetAttachment   -- THE TARGET
beam.Attachment1 = playerAttachment   -- THE PLAYER
beam.Width0, beam.Width1 = 2, 2
beam.CurveSize0 = 6
beam.Texture = "http://www.roblox.com/asset/?id=6399401493"
beam.TextureMode = Enum.TextureMode.Static
beam.TextureLength = 5
beam.TextureSpeed = -2
beam.FaceCamera = true
beam.LightEmission = 0.7
beam.Transparency = NumberSequence.new(0.15)
beam.Color = ColorSequence.new(Color3.fromRGB(140, 235, 170)) -- mint = tutorial, gold (255,203,70) = hint
```

**The gotcha:** the arrow texture points toward **Attachment0**, so the TARGET goes in slot 0 and the player in slot 1. Getting this backwards makes every arrow fly at the player instead of leading them. It was a real bug there, fixed and commented twice.

**How to apply:** attach a0 to the torso (`UpperTorso`/`Torso`/`HumanoidRootPart`), a1 to an anchored invisible part you reposition to retarget — moving the anchor is much cheaper than rebuilding the beam. Rebuild only when the character respawns (check `beamTorso ~= torso`). Give hint beams a deadline (~25s) so they lead rather than blink.

