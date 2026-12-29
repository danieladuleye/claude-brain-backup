# Roblox UI Styling (`StyleSheet`/`StyleQuery`), Battle Pass Pacing & `EditableImage` (2026–2027)

## 1. Roblox `StyleSheet`, `StyleRule` & `StyleQuery`
Instead of hardcoding colors/sizes in dozens of scripts or giant `CanvasGroup`s:
- Author a **`StyleSheet`** in `ReplicatedStorage` and attach **`StyleLink`** to each `ScreenGui`.
- Use **`StyleRule`** selectors (`"TextButton"`, tags, `>`) + `:SetProperties({...})`.
- Use **`StyleQuery`** (`@PreferredInputGamepad >> TextButton`, `@ViewportDisplaySize`) so UI adapts automatically to Gamepad, Touch, and Reduced Motion without manual polling loops.

---

## 2. Battle Pass & LiveOps Pacing (GDC Standard)
- **Psychology:** Combines prepaid commitment (sunk cost), seasonal loss aversion, and the endowment effect (seeing uncollected premium rewards next to free drops).
- **The Golden XP Rule:** Tune the XP curve so a moderate player finishing **60%–80% of daily/weekly missions** hits max tier with **1–2 weeks left** in the season.
- **Self-Sustaining Loop:** Returning enough premium currency inside the paid track to fund the next season drives multi-season lifetime retention.
- **LiveOps Rescue Lever:** Watch cohort XP velocity mid-season; deploy Double XP weekends if players fall behind the curve.

---

## 3. `EditableImage:WritePixelsBuffer` Pattern
For runtime minimaps, procedural noise, or dynamic decals:
- Create via `AssetService:CreateEditableImage({ Size = Vector2.new(32, 32) })`.
- Read/write RGBA `buffer` (4 bytes per pixel: `R, G, B, A` via `buffer.writeu8`) and flush via `editableImage:WritePixelsBuffer(Vector2.zero, size, buf)`.
- Bind to `ImageLabel.ImageContent = Content.fromObject(editableImage)` (or `MeshPart`).
