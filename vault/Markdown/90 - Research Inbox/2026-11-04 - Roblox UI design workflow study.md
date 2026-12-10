---
tags: [roblox, ui, figma, workflow, skills, unvalidated]
---

# Roblox UI design workflow study

Reviewed November 4, 2026 after the user rejected generic-looking UI attempts.
Research only; construction remained stopped. No downloaded toolchain was
installed or executed. The revised method has not yet produced a user-accepted
design and must not be treated as proof of improved output quality.

## Findings to carry into the next task

- A change to light/dark theme, corner radius or shadow is not a complete visual
  direction. Composition and typography need product-specific reasons.
- Assess the layout without relying on imported artwork to supply its identity.
  The current user's staging instruction is no icons/images yet, with custom
  vectors later; do not turn that temporary instruction into a universal ban.
- Define the leading element, grouping, density, type roles and shape language
  before assembling repeated boxes. Compare actual visual weight, not just
  matching dimensions.
- Componentization and auto-layout preserve a system; they do not invent one.
  Editable frames and clean renders are technical evidence, not aesthetic proof.
- Separate visual critique from font/geometry/overflow checks. A warning-free
  build can still be generic or visually weak.
- For later custom vectors, establish a coherent family of silhouettes, stroke
  behavior and negative space, preserve editable geometry, and inspect at final
  sizes. Optical balance can require adjustments to mathematical centering.

## Sources and adoption scope

- [Anthropic frontend-design](https://github.com/anthropics/skills/tree/ca45fc496a3436251f191354091d557da31c15b5/skills/frontend-design):
  use the design planning and self-review method; do not transfer web styling
  habits mechanically into Roblox.
- [Figma MCP skills](https://github.com/figma/mcp-server-guide/tree/19be8d51c6a2f8ca949d33e5cd8e9662c5d243e8/skills):
  source-font discovery, reusable instances and verification. Remote helper APIs
  are not automatically available in the local bridge.
- [Impeccable](https://github.com/pbakaus/impeccable/tree/5af4319c4e7a7ee3e5e2b9fe899bcfb21c6190cb):
  useful critique and layout vocabulary. Browser detection and command-driven
  concept/review machinery were not adopted as a Figma quality test.
- [Taste Skill](https://github.com/Leonxlnx/taste-skill/tree/9b4bf937a1f69348126959c15d2f99a73e65699b):
  the reviewed revision targets websites and requires real imagery/icons. Poor
  direct fit for the user's staged custom-vector brief; not installed wholesale.
- [NN/G visual principles](https://www.nngroup.com/articles/principles-visual-design/)
  and [critique guidance](https://www.nngroup.com/articles/design-critiques/):
  vocabulary for diagnosing hierarchy and discussing a design against its goals.
- [Figma vector networks](https://help.figma.com/hc/en-us/articles/360040450213-Vector-networks),
  [booleans](https://help.figma.com/hc/en-us/articles/360039957534-Boolean-operations)
  and [optical alignment tutorial](https://help.figma.com/hc/en-us/articles/18894664907287-Create-a-responsive-card-with-auto-layout-and-constraints):
  native construction and inspection methods for the later vector phase.

Detailed project files: `C:\Users\Eriol\figma-mcp\DESIGN_WORKFLOW.md` and
`research\design-workflow-study\RESEARCH_DIGEST.md` in that project. The archive
contains pinned source revisions, individual license files where available,
download manifests and explicit evidence limits. Twenty-seven source/reference
files and nine documentation pages were saved; relevant sections were read
selectively. No claim of having watched the linked tutorial videos was made.
