# Responsive Roblox UI

## Key rule
Scale is relative to parent size; Offset is pixel-based. Neither is universally superior. Use Scale for relative layout, constraints for stable proportions, layout objects for groups, and Offset when appropriate for touch target minimums, borders and pixel-specific control.

## Build process
1. Establish safe zones / topbar behavior; test `ScreenGui` inset and modal positioning intentionally.
2. Place containers with sensible AnchorPoint and Size; avoid deep uncontrolled nested scaling.
3. Add `UIListLayout` / `UIGridLayout` / `UIPadding` before manual slot positioning.
4. Add `UIAspectRatioConstraint` only where aspect ratio matters; watch for clipping.
5. Project default, set by Daniel 2026-11-01: use `TextScaled` with no `UITextSizeConstraint`. Size each label's box so the text stays readable, and check for tiny text on small devices.
6. Test small phone landscape, tablet, desktop ultrawide and console focus order.
7. Keep primary actions away from movement/jump touch-control zones.
8. Verify text contrast, gradients, line wrapping, localization and stacked modals.

## Polish test
Open/close repeatedly; interrupt during a cutscene; respawn with a modal open; confirm focus and cursor restoration; ensure transition cancellation cannot leave invisible layers intercepting input.

Source: https://create.roblox.com/docs/ui/position-and-size
Last verified: 2026-10-08

## First-person cursor release: reference review, 2026-11-13

The current GuiButton reference states that a visible button with `Modal=true` prevents mouse lock unless the right mouse button is held. For an explicit cursor toggle in a first-person interface, keep the manual cursor preference separate from menu/modal state, make the release button visible while either requires a free cursor, and update MouseIconEnabled and MouseBehavior together. Hide the release button when returning to locked input. MouseBehavior alone can be overwritten by the camera controller.

Source: [GuiButton.Modal](https://create.roblox.com/docs/reference/engine/classes/GuiButton#Modal), retrieved through the Studio documentation bridge (reference updated 2026-11-12). This addition is a documentation review and source-inspection finding; it is not a claim that the toggle was runtime tested in the current project.

## 2026-10-12 Studio check: card cutscene odds labels and audio

In the isolated Soccer Card Shop `Place1` hatch lab, the rarity counter reads clearly below each physical card with a transparent BillboardGui, Fira Sans ExtraBold (family asset `12187374954`), a vertical rarity-tier gradient, a contextual dark stroke, and a small offset shadow. A `250x74` BillboardGui fit the displayed `1 in N` labels without clipping in the desktop capture. Set `TextWrapped` before `TextScaled`; the runtime kept `TextScaled=true` and the labels rendered correctly. The counter scales briefly at reveal and at the final count.

Cutscene sound copies live in the lab's `ReplicatedStorage.SCS_3D_Hatch.CutsceneSFX`; the LocalScript clones cues into client-local `SoundService` and stops them when a replay starts or the controller is destroyed. The main game's opening controller uses `RodeoCrack` for the early pack shakes and `RodeoCrackFinal` on the final hit. For the cutscene pass, omit the early crack and `RodeoOpen` egg layer; retain only `RodeoCrackFinal`. Studio runtime confirmed cue instances played during the client cutscene.

The 2026-10-12 production integration in place `118444757719309` exposed two reusable conflicts that the empty lab did not contain. A full-screen `BlurEffect` blurs the foreground pack and cards along with the map, so suspend and restore every production `BlurEffect` while the cutscene runs and keep only the cutscene `DepthOfFieldEffect` (`FocusDistance=14`, `InFocusRadius=6`) active. UI controllers may also turn their ScreenGuis back on immediately after the cutscene disables them. Avoid `Enabled` property callbacks for suppression because competing callbacks can recurse and stall Studio; use one late `BindToRenderStep` pass during the cutscene, then unbind it and restore the captured GUI states during cleanup.

The same production test confirmed that camera cleanup must stop the render owner before returning control. A render callback that continues branching on a stale `finished=true` flag can force `CameraType=Scriptable` again every frame after cleanup. Clear the active/finished state first, make inactive render callbacks return immediately, set `PackOpeningActive=false` rather than restoring a captured `true`, restore `CameraSubject` to the current Humanoid, return the camera to `Custom`, and re-enable PlayerModule controls. Verify recovery with an actual movement input after the cutscene, not only by checking WalkSpeed or an empty Output log.


## SurfaceGui scrolling canvas sizing, verified in Edit mode 2026-11-13

A fixed-canvas SurfaceGui test showed that ScrollingFrame.CanvasSize scale resolved against the surrounding GUI dimensions, while row scale resolved against the scroll canvas. A scroller occupying 0.58 of its parent height produced a 6,994-pixel canvas when CanvasSize.Y.Scale was set to 50/7. Multiplying that value by the scroller height scale produced a 4,057-pixel canvas for a 568-pixel viewport. Fifty rows at Y positions (rank-1)/50 and height scale 0.126/(50/7) then kept roughly seven rows visible and the final row fully inside the viewport at the bottom. Inspect AbsoluteCanvasSize, AbsoluteWindowSize and the final row bounds instead of assuming these scales use the same reference box.

For interactive world displays, keep the authored SurfaceGui template for Edit-mode preview and use a client-owned SurfaceGui in PlayerGui with Adornee set to the display part, Active enabled and the display queryable. The client-copy pattern was source-reviewed here; wheel, touch and controller interaction was not runtime-tested.

Sources: https://create.roblox.com/docs/reference/engine/classes/ScrollingFrame and https://create.roblox.com/docs/ui/in-experience-containers .
