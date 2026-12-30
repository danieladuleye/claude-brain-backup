# Roblox thumbnails and icons: rules of thumb (researched 2026-12-30)

## Specs
- Icon: square, at least 512x512. Thumbnails: 16:9, ideally 1920x1080. Video thumbnails: up to 3 rejected uploads count against a monthly quota.
- Design for the smallest size it will show at. Check the icon at about 150px and the thumbnail at phone-tile size before you ship.

## Composition and CTR
- Use one focal subject: a character, or a big reward or threat. Show the action or core fantasy, not a menu.
- Use big silhouettes, contrasting rim light, and a simple background (blur, gradient, or dark vignette).
- Faces with exaggerated expressions (shock, joy) usually beat faces without them. Point the eyes or gesture toward the focal object.
- Use saturated complementary colors (orange/blue, purple/yellow) so the tile stands out from what is around it on the Home page. Avoid muddy mid-tones.
- Text: 0-3 words, heavy font, thick stroke. Leave the title out of the image (Roblox already shows it under the tile). Keep text and key subjects out of the corners, where UI badges sit.
- The icon is more like a logo: one character or object, no small details, readable in grayscale.
- Keep it on brand across the icon, the thumbnails, and the first 10 seconds in game. A mismatch hurts qPTR and session time.

## Testing (Thumbnail Personalization)
- It runs automatically once the experience has 2 or more thumbnails (Creator Hub > Thumbnails > Home Page tab). It is a multi-arm bandit that moves impressions each hour toward thumbnails with higher qualified play-through rate (qPTR).
- In the test, the average lift was +8.5% qPTR, and some games saw +50%.
- Keep several distinct variants live rather than settling on one winner. Different groups of players respond to different variants. Vary the concept (character vs pets vs scenery vs PvP), not small tweaks.
- The system remembers previous winning thumbnails. An experimental Open Cloud API exists for managing variants and targeting groups of players.
- Measure qPTR, not raw clicks. A thumbnail that brings in players who leave right away loses.

## Policy
- Show authentic in-game content. Edits are fine as long as they don't misrepresent the core experience.
- Clickbait or misleading thumbnails can trigger low-quality content warnings and lower ranking. Never show features, items, or rewards the game doesn't have, and no fake Robux or admin claims.
- All media is reviewed against the Community Rules and Terms of Use.

## Links
- https://create.roblox.com/docs/production/promotion/thumbnails
- https://create.roblox.com/docs/production/publishing/experience-icons
- https://create.roblox.com/docs/production/promotion/promotional-thumbnails
- https://create.roblox.com/docs/cloud/reference/features/thumbnail-personalization
- https://devforum.roblox.com/t/live-now-personalize-your-thumbnails-to-attract-more-users/3257233
- https://devforum.roblox.com/t/5-tips-from-roblox-staff-to-get-the-most-out-of-thumbnail-personalization/3471689
- https://devforum.roblox.com/t/thumbnail-personalization-now-remembers-your-existing-winning-thumbnails/3793665
- https://devforum.roblox.com/t/creating-a-proper-roblox-icon-a-guide-based-on-my-preliminary-research/1774810
