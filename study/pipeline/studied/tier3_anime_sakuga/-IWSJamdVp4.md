STUDIED 2026-12-14

# Clip Studio Paint Anime Compositing & Color Integration (Manu Mercurial) — `14:15, 24 fps, Manu Mercurial / Clip Studio Paint`

## What the frames show
- `00:58.5–01:57.0`: Cleans line art on OC Xeraphine seated in a train car; runs `Auto Select (Refer all layers)` outside the silhouette, inverts selection, fills a solid silhouette base, and uses `Ctrl+Click` on the layer thumbnail to mask flat local colors cleanly.
- `02:24.0–03:22.5`: Integration pass demo — duplicates the flats (rasterized), runs **Colorize** with an ambient brownish-orange tint, sets to `Multiply` at lowered opacity, and shows the side-by-side comparison at `03:22.5`: `"Colorize All Local Colors (Highlights stay bright - Shadows stay dark)"` versus `"Single Color on top (Values have been crushed)"`. Masks the character folder behind the train armrest.
- `04:21.0–05:24.0`: Clips soft `Multiply` and `Add` gradient layers above the character folder (citing the CSP Blending Modes docs table at `04:52.5`), then demonstrates fading cel shadows/highlights (`05:24.0`) by softly erasing the interior via a Layer Mask so the outer cel shadow edge remains sharp.
- `05:51.0–08:46.5`: Builds a fast rim light (`06:22.5–06:49.5` warm sunset, `08:19.5–08:46.5` cool moonlight) by duplicating the flat base on top, hue-shifting reddish (`Ctrl+U`), duplicating & offsetting one copy, `Ctrl+Clicking` the non-offset copy to delete from the offset, then switching to `Add` + `Gaussian Blur`.
- `09:18.0–09:49.5`: Uses *Lackadaisy* Freckle fanart to prove color is relative — the red-lit shirt color-picks close to normal warm orange once the value range is pushed dark enough before painting light.
- `10:16.5–13:43.5`: "Quality in a can" bloom (`10:16.5–12:13.5`) via `Merge Visible into New Layer` -> `Tone Curve` S-curve crushing shadows to pure black while lifting highlights (`11:46.5`) -> `Blur` -> `Add Glow` (`12:13.5`); then applies the same Colorize/Soft-Brush/Bloom pass to the background (`13:12.0–13:43.5`).

## Technique (my words)
1. **Colorize instead of flat fill for ambient Multiply:** Colorizing the flat base preserves value separation between bright highlights and dark shadows instead of crushing contrast with one solid tint.
2. **Sharp outside, soft inside cel shadows:** Paint hard-edged cel shadows, then put a Layer Mask on the shadow layer and airbrush away the interior center so the terminator stays crisp while planes feel dimensional.
3. **Offset-silhouette rim light:** Copy flat silhouette, offset by a few pixels toward the light, subtract the unshifted silhouette, blur, and set to `Add` for consistent animation-friendly rim lighting.
4. **Tone-curved bloom + unified BG grade:** Crush darks to black with a Tone Curve on a merged copy before blurring and setting to `Add Glow`, and run the exact same atmospheric grade on the background so character and set share one light space.

## What I take / fix
- Do not waste time over-rendering volumetric shading in 2D animation frames — motion sells volume; crisp cel shapes + soft masked interiors + cheap offset rim + `Add Glow` bloom give studio composite polish without killing frame output.
- Always lock the dark end of the value scale before judging saturated bounce or rim colors.
