# Football Card Portrait Composition

Use one shared renderer for every card surface: Index, inspect view, pack reveals, featured displays, sell/trade UI, and world cards. A visual fix is not complete until each consumer calls that renderer with the card's real data.

For source artwork, validate the image contract before upload: exact target dimensions/aspect ratio, expected transparency at all four outer corners when the design calls for it, and a visual check at actual in-game card size. An image that looks square-cornered in a preview can still have partially opaque corner pixels.

Keep two portrait layouts instead of forcing every image into the same box:

- Headshots: a smaller `ImageLabel` with `ScaleType.Fit` so the face and shoulders keep their proportions.
- Action art: a wider canvas centered on the card. Let the source edge land at or beyond the card edge so cropped arms do not end on a visible vertical seam inside the design.

The useful runtime QA loop is:

1. Build one temporary audit screen with representative base, special, Hero, and Icon cards.
2. Use `ContentProvider:PreloadAsync` on every unique portrait and check `ImageLabel.IsLoaded`.
3. Inspect at least one headshot and several action poses at the same size as the real inspect view.
4. If Roblox will not load an asset, replace that roster entry with a suitable player that has verified art. Do not silently show a placeholder or the wrong player's face.
5. Remove the audit UI before stopping the playtest and check Output for renderer errors.

For small identity rails, prefer rating, position, and country. If club or league marks do not add enough value, hide their legacy nodes inside the shared renderer rather than deleting them from every saved template.

### Source-image preflight example — 2026-10-03

A card background export was checked programmatically at `1060 x 1484`, an exact 5:7 ratio, with alpha `0` at all four outer corners. This validates that file's dimensions and corner transparency only; uploading and moderation status are separate checks.

## Verified Soccer Card Shop pass — 2026-10-09

- A full runtime audit of all 150 catalog entries rendered every portrait, country flag, and card-family background without a missing visual or client error.
- Catalog integrity checks found no duplicate `CardId` values and no duplicate `Name + CardType` variants.
- The ten card families were balanced at 15 entries each: Bronze, Silver, Gold, Team of the Week, Ones to Watch, Destined for Glory, Hall of FUT, Hero, Icon, and Team of the Year.
- For action cutouts, overscan the portrait until source-image wrist, elbow, or shirt edges sit behind the card border. The verified shared-renderer values were `1.60 x 1.10` for Team of the Week, `1.40 x 1.08` for Team of the Year, and the wider shared ACTION preset for other families.
- Keep headshot families on the smaller special-card preset. Runtime comparison confirmed this prevents Hero, Hall of FUT, and Icon faces from crowding their names and stats.
- Pack icons should be tested in their real consumers, not only on a contact sheet. The final ten-icon pass was checked at runtime in Online Orders and Daily Rewards, with each `ImageLabel.IsLoaded` returning true.
