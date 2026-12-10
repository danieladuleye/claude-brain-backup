---
name: button-pack-psd
description: "Daniel's 60-style button pack (Green/Blue/Orange x 20, 8 sizes, labelled + blank) from Buttons.psd; where it lives, and the Photopea render bridge used to make it."
metadata:
  node_type: memory
  type: reference
  originSessionId: cf5ee44f-5c53-4b88-972e-cdcc7a24398d
  modified: 2026-11-20T19:39:11.075Z
---

Daniel gave me the pack on 2026-11-20. It lives at `Documents\Assets\04 Asset Library\UI and Icons\Button Pack - Green Blue Orange` (the PSD is in there too). The layout is `labelled|blank / base|W060|W150|W200|W300|H150|H200|W200H150 / <Colour>_<A|B><row>.png`, plus `<Colour>_A01_NoStud` (he asked for A01 without its stud texture). `slicecenters.json` gives 9-slice rects for the 2x base images. Everything is an exact 2x render, capped at 1024 px.

**Rendering PSD layer effects:** psd-tools can't draw bevel, inner shadow, satin or inner glow. Photopea can. The bridge is a local page that embeds the photopea.com iframe, plus a small Python server that serves the PSD and takes POSTed PNGs. Scripts go in with `postMessage`; `app.activeDocument.saveToOE("png")` sends back an ArrayBuffer. Fire off a job and poll it, because a single javascript_tool call times out at 45s. Photopea crawls while the browser pane is hidden, so the first calls can take minutes. `resizeImage(2x)` scales the layer effects cleanly. The scripts were in the session scratchpad (`tools/bridge.py`, `variants.py`) and are gone; rebuild them from this note.

**How the size variants work:** only the band between the end caps is resized. Columns or rows get extra size in proportion to 1/(local gradient)^2, measured across the full body, so plain areas take the stretch and stripes and shines don't. A strongly periodic texture (autocorrelation above 0.75) gets whole periods inserted instead of being stretched.

Related: [[ui-style-journey]], [[cartoony-ui-recipe]]
