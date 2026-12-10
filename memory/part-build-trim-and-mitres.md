---
name: part-build-trim-and-mitres
description: "Daniel's part-build rules from the Rodeo barn booth (2026-12-04): all trim one width and flush with the corner posts in one skin plane; roof and fascia bends need true mitres, not stretched rectangles."
metadata:
  node_type: memory
  type: feedback
  originSessionId: d9255040-ccd8-49d0-8625-d899aa3c554d
  modified: 2026-12-04T19:20:06.507Z
---

From the Rodeo egg-shop barn booth, 2026-12-04. Daniel circled every bend in the roof trim ("all these have joining issues"), asked "why are some fatter than each other?", and said the white X-braces and rails "protrude outer" when they should be "on the same protrusion as the 4 corners".

**Rules:**
- **Trim width:** one width for every trim member (corner boards, rails, frame, braces, fascia). I had 1.0 posts, 0.25 rails, 0.2 braces and 0.625 fascia.
- **Trim depth:** inset the walls by the skin depth (0.25), then put every trim member in that skin so its outer face is flush with the corners. Nothing stands proud of the corners. A corner is two boards, so each face shows the same width.
- **Bends:** a sloped band (roof planes, barge boards) bends with true mitres. Use an exact rectangle between the bend points, plus two right-angle WedgeParts per bend that meet on the bisector at the outer corner. Stretching rectangles by `t*tan(bend/2)` leaves notches on wider bands and overlaps underneath, and stepping depths to dodge z-fighting creates visible lips.
- **Before showing it, check:** coplanar same-facing overlaps between box parts, that the mitre tips coincide, and that trim sits flush. Same-colour joins in one plane (brace ends in rails, X crossings) are fine.
- **Wedges:** an unrotated WedgePart's tall side is local +Z.
- **Roof colour:** under the Tackle lighting a neutral charcoal reads navy. Warm it (74,66,62) so it lands on grey.

Builder code for the mitre band is in this session's booth build; the vault note is
`Markdown/90 - Research Inbox/2026-12-04 - Part Trim and Mitre Joints.md`.

Related: [[modelling-scope-and-joins]], [[no-default-bevels]], [[colour-scheme-law]], [[roblox-building-doctrine]]
