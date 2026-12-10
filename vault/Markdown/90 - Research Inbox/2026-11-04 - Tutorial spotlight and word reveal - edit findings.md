---
tags: [roblox, ui, tutorial, studio-verified]
status: edit-mode-verified
reviewed: 2026-11-04
---

# Tutorial spotlight and word reveal - edit-mode findings

Verified in an empty connected Studio place through edit-mode screenshots and direct effect previews; no assistant-started playtest. The owned Roll a Slime Army tutorial was inspected read-only as a reference.

- A transparent focus Frame can use one large outer UIStroke for the dimmed area, plus a thin white inner UIStroke for its rim. Set explicit stroke ZIndex values. For ScaledSize, a dim thickness of twice the viewport's longest edge divided by the focus frame's shortest edge covered the viewport in the observed edit preview. Four rectangular dim panels were unnecessary for this construction.
- Keep the tutorial instruction above the spotlight's parent stacking layer; child ZIndex alone is insufficient to establish a separate parent layer under Sibling ordering.
- Short word reveals can measure the authored FontFace with TextService:GetTextBoundsAsync, then animate paired face/shadow words together with a damped spring. Disconnect the frame event after settling, cancel obsolete measurements and animations with a generation token, and rebuild layout when the text slot resizes. This was exercised in edit previews, not validated on devices.
- Generated Decal upload IDs and underlying image texture IDs differed. Loading the owned uploaded Decal with InsertService exposed its Texture for Beam/ImageLabel use. Both uploads returned Approved/Active, and artwork rendered in edit mode.
- The user explicitly corrected the new tutorial to neutral white/black/grey styling, no visible step counter, a simple flat white cursor with black outline, and a single-frame large-stroke spotlight. Scope: this tutorial kit.

Sources: live Studio hierarchy and direct previews; official UIStroke and Beam references retrieved via the Studio docs tool. Relevant docs: https://create.roblox.com/docs/reference/engine/classes/UIStroke and https://create.roblox.com/docs/reference/engine/classes/Beam.

Beam direction correction, 2026-11-04: an overhead edit-mode comparison showed a right-facing chevron texture pointing sideways across the beam even after attachment reversal. A vertically up-facing chevron, with target at Attachment0, player at Attachment1, and negative TextureSpeed, visibly pointed along the beam toward the block. Verify the bitmap orientation against the beam UV axes from an overhead camera; attachment swapping only addresses a 180-degree reversal. The target now has a dedicated persistent white Highlight for the world step, separate from the transient arrival flash. Final runtime progression was not playtested.

Cancellation edge checks: cancelling a reveal must also invalidate pending asynchronous font measurements, not only disconnect the animation event. Direct edit-mode checks passed for immediate cancellation, a newer instruction replacing an older one, and cleanup. Spotlight fade completion uses its own generation token so an old fade cannot hide a newly focused target; this interruption was exercised in edit mode. No runtime input/device claim follows from these checks.
