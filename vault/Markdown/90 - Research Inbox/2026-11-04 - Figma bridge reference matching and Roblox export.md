---
tags: [tooling, figma, ui, roblox, unverified]
---

# Figma bridge reference matching and Roblox export

Status: locally implemented and exercised with stand-in Figma/engine tests on
2026-11-04. Follow-up live Figma inspection, clone/render comparison and raster
export checks passed that evening. Roblox Studio fidelity remains unverified.

The local Figma bridge now has detailed inspection, raw design tokens, geometry
measurement, editable SVG import, text-range formatting, component variants,
same-size PNG comparisons and local Roblox export. Use the bridge's WORKFLOW.md
for its current tool contract; do not treat tool availability as visual proof.

Reusable workflow: inspect a source reference without rounding away geometry or
reducing gradient/effect data to labels; render at matching dimensions; compare
the overlay and difference regions; correct the largest differences first;
then compare actual Studio captures at the same crop and resolution.

The exporter keeps supported shapes and text native, with Scale geometry,
TextScaled/TextWrapped and scaled strokes. Complex visuals become explicit PNG
assets. Flattened subtrees lose editable text and child interactions, so keep
effects separate from dynamic labels and controls when possible. Auto-layout is
resolved geometry rather than a dynamic Roblox layout. Font fitting and clipping
still require Studio comparison. The builder rejects missing image/font mappings
before parenting a GUI; no assets are automatically uploaded.

Evidence limits: automated tests exercise transport routing, detailed data
preservation, comparison metrics, export manifests, generated Luau execution
against a stand-in engine, mapping failures and cleanup. They cannot establish
live Figma API behavior, image access, Studio appearance, device responsiveness
or runtime input behavior. No playtest or publication was performed.

Follow-up live evidence: the existing bridge was opened in Figma; detailed
inspection and token reading succeeded. An owned frame and its clone produced
identical 800x500 PNGs at zero comparison tolerance. The real exporter produced
a complete bundle with one effect-padded raster asset. This is a tool-path check,
not evidence that a new UI matches a supplied image. The actual user reference
was still pending at that check.

Figma's current official remote MCP now supports native canvas writes; older
guidance claiming the official MCP is read-only is outdated. The local bridge
remains a separate workflow for local asset access and custom Roblox exports.
See [current official MCP documentation](https://developers.figma.com/docs/figma-mcp-server/).

References:

- [Figma Plugin API types](https://github.com/figma/plugin-typings)
- [Roblox UIStroke](https://create.roblox.com/docs/reference/engine/classes/UIStroke)
- [Roblox UICorner](https://create.roblox.com/docs/reference/engine/classes/UICorner)
- [Roblox Font](https://create.roblox.com/docs/reference/engine/datatypes/Font)
- [[07 - UI UX/Roblox Interface Art Direction and Quality Gate]]
