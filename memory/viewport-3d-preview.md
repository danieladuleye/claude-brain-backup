---
name: viewport-3d-preview
description: "ViewportFrame 3D preview laws (lighting, framing, pivot) plus the Studio MCP screenshot/click coordinate mapping that makes simulated clicks land."
metadata: 
  node_type: memory
  type: reference
  originSessionId: 183c9e02-6b46-4d02-a0e5-c1d8d675fd07
  modified: 2026-11-15T01:31:21.459Z
---

Measured while building the Backpack character preview in "dummy launch game" (place 131433461627595), 2026-09-07. Module lives at `ReplicatedStorage.DummyViewport`.

## ViewportFrame lighting — the whole toolkit is three properties
- **PointLight, SpotLight and SurfaceLight do NOTHING inside a ViewportFrame**, WorldModel or not. Confirmed by the DevForum feature request (open since May 2020, still unanswered). ColorCorrection and Highlight don't render either.
- Only `Ambient`, `LightColor`, `LightDirection` are read.
- They **add with no tonemapping**: final ≈ partColor × (Ambient + LightColor × ndotl) / 255. So the instinctive "crank both to ~200" clips to white and the model loses every edge — that is exactly why a preview looks flat and washed. Keep Ambient LOW.
- Working values for a grey R6 on a dark card: `Ambient = (96,100,116)`, `LightColor = (215,206,188)`, `LightDirection = Vector3.new(0.34,-0.56,-0.76).Unit`. Lit ≈ 155, shadow ≈ 48 on a 127-grey part.
- **Weight the light toward the camera, not straight down.** On a boxy rig the front faces are what you're looking at; a mostly-downward key (y = -0.86) lights the tops and leaves the face dull.
- **Neon renders self-lit in a viewport** — verified. It's the only way to fake a rim/backlight. Stacked Neon discs behind the model work, but evenly spaced layers **band into a visible bullseye**: ramp the radius quadratically (`r = base + t*t*span`) with ~16 layers at transparency 0.93→0.99. This is the natural hook for rarity colour.

## A ViewportFrame doesn't redraw when its meshes finish loading (2026-11-14, Ruin Christmas weapon wheel)
- Icons built from cloned MeshParts at spawn sat **blank** in a live client: 4 of 8, the ones whose meshes weren't cached yet. Nothing was wrong with them. Nudging each icon camera's `FieldOfView` (30 to 30.01) drew them all at once.
- So redraw on open and a second or two after building. Custom MaterialVariants DO render in viewports; an edit-mode test that seemed to show otherwise was just this redraw.

## Framing and pivot
- **Never refit the camera to the bounding box every frame.** An R6 is 4 studs wide and 1 deep, so the bbox changes as it spins and the model pulses in and out like a heartbeat. Solve the distance ONCE from a rotation-proof radius: `halfWidth = sqrt(X² + Z²)/2`.
- Fit against both axes with the frame's real aspect: `byHeight = halfH/tanV`, `byWidth = halfW/(tanV*aspect)`, take the max, divide by FILL (0.82 reads well in a portrait frame). Re-solve on `AbsoluteSize` changes — it's often 0 on the frame you just mounted into.
- **A default R6's PrimaryPart is the Head.** `PivotTo` then swings the whole body around the head like a wrecking ball. Set `model.PrimaryPart = nil` first, then `model.WorldPivot = CFrame.lookAt(bboxCentre, bboxCentre + flatFront)`. Verified: after that, `PivotTo(CFrame.Angles(0, math.pi, 0))` puts the model dead face-on with its bbox centre exactly at origin.
- `CFrame.LookVector == -ZVector`. Camera sits at +Z looking -Z, so yaw 0 = model's back, yaw π = face-on.
- Measure extents over **visible** parts only (Transparency < 1) so an invisible HumanoidRootPart doesn't pad the framing.
- Clones of a rig under PlayerGui **do run their scripts** — a cloned `Animate` will sit there flailing at a groundless Humanoid. Destroy every `LuaSourceContainer` in the clone.

## Studio MCP: why simulated clicks miss (this cost the previous session the whole task)
- `capture_screenshot` **is downscaled** despite the tool claiming 1:1. Measured 1009×568 for a real 1365×768 viewport — a factor of ~0.739. Reading coordinates straight off the image and clicking them lands nowhere near the target.
- `simulate_mouse_input` uses **`AbsolutePosition` space plus the 58px GuiInset** (`GuiService:GetGuiInset()`), even on a ScreenGui with `IgnoreGuiInset = true`. So: click at `(absPos.X + absSize.X/2, absPos.Y + absSize.Y/2 + 58)`.
- Always **query `AbsolutePosition`/`AbsoluteSize` at runtime and click that** — never read pixels off the screenshot. Large buttons forgive the 58px error and small ones don't, which is what makes it look intermittent.
- A test loop that re-pivots a model from its own `RenderStepped` will **fight the module's loop** and give nonsense readings. To hold a preview still for inspection, mount it with a `spinSpeed = 0` option instead.

Related: [[roblox-ui-craft]], [[studio-edit-persistence]], [[ui-scale-only]], [[rig-seating-and-anims]]
