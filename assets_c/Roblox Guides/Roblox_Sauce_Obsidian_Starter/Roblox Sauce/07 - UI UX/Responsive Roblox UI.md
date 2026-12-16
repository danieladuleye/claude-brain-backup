# Responsive Roblox UI

## Key rule
Scale is relative to parent size; Offset is pixel-based. Neither is universally superior. Use Scale for relative layout, constraints for stable proportions, layout objects for groups, and Offset when appropriate for touch target minimums, borders and pixel-specific control.

## Build process
1. Establish safe zones / topbar behavior; test `ScreenGui` inset and modal positioning intentionally.
2. Place containers with sensible AnchorPoint and Size; avoid deep uncontrolled nested scaling.
3. Add `UIListLayout` / `UIGridLayout` / `UIPadding` before manual slot positioning.
4. Add `UIAspectRatioConstraint` only where aspect ratio matters; watch for clipping.
5. Control text sizing with constraints and actual device testing, not blind `TextScaled` on every label.
6. Test small phone landscape, tablet, desktop ultrawide and console focus order.
7. Keep primary actions away from movement/jump touch-control zones.
8. Verify text contrast, gradients, line wrapping, localization and stacked modals.

## Polish test
Open/close repeatedly; interrupt during a cutscene; respawn with a modal open; confirm focus and cursor restoration; ensure transition cancellation cannot leave invisible layers intercepting input.

Source: https://create.roblox.com/docs/ui/position-and-size
Last verified: 2026-10-08
