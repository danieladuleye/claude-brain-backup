# Morning report: 2026-11-26 (Claude)

## Quick look
- `03 Blender and 3D\Treasure Chest\renders\review_sheet.png`: the chest from four angles.
- `03 Blender and 3D\Treasure Chest\renders\anim_strips.png`: the open and idle animations, frame by frame.
- In Studio ("roblox shi"): `StarterGui.DesignShowcase.Frames` has 7 new screens. They're hidden; set one Visible to look.

## 1. Seven UI screens, built natively in Studio (no images)
Stud **Shop** (tabs, gold VIP, Starter Pack, 6 gamepasses with Gift buttons, 6 cash packs in a real ScrollingFrame), cartoony **Inventory**, **Upgrade tree** with real hexagons, **Daily Rewards**, **Settings** (toggles and a slider), a **"You got!"** popup and a **kit sheet** (every button colour, tabs, toggles, badges, progress bars and hex states).
- Every piece is a separate Frame, TextLabel or TextButton with UIStroke, UIGradient and UICorner, so it can all be edited and animated.
- Text uses your Shadow and Double setup.
- Hexagons are built natively: three bars inside a CanvasGroup, so gradients run seamlessly, and they recolour freely.
- Every design passes an automatic check: nothing leaves its parent's padding and nothing overlaps. That's the rule from your "buttons hugging the bottom" note.
- There's still one universal shine: each block has an empty `ShineMask`, and the code slides the shine through it.
- Checked by screenshot in Edit mode.

## 2. Animations for all the UI (`ReplicatedStorage.UIAnim` + `StarterPlayerScripts.UIController`)
- **Menus:**
  - Opening styles: Pop, Slide, Drop (bounce), Zoom and Burst (spinning rays).
  - Grid items pop in one after another.
  - One menu at a time, with a dim behind it; tap the dim to close.
- **Buttons:** grow on hover (HUD ones also tilt), squash when pressed and spring back. Shine sweeps on hover and every few seconds on HUD and buy buttons. "!" badges breathe.
- **Wiring:**
  - StudUI's HUD opens its own menus, as before.
  - TintHUD's Store, Index, Rebirth, Gifts and Settings open the new Shop, Inventory, Upgrade tree, Daily Rewards and Settings.
  - In Studio only, keys **1 to 7** open each new screen.
- **Not playtested** (your rule). It compiles and type-checks, and an Edit-mode test measured the slide: scale 0.90 to 1.01 to 1.00, ending exactly home in 0.42 s.

## 3. Treasure Chest in Blender (learned from a tutorial, frame by frame)
- **The chest:** cartoony, with gold trim, planks, a hex lock and ring handles. 4,860 tris, 3.9 x 2.7 x 2 studs, one 64 px palette texture.
- **Rig and animations:** a Root plus a Lid hinge, with **ChestOpen** (squash, pop, overshoot, settle) and **ChestIdle** (looping hop and lid peek).
- **Checks:** QA passed (no z-fighting, ground contact, normals, scale).
- **Files:** `TreasureChest.blend` and `export\Chest.fbx`, `ChestOpen.fbx`, `ChestIdle.fbx`.
- **Not yet imported into Studio.** Import size, skinning and the animation import still need checking.

## 4. Antigravity (Gemini) handoff, ready for you to send
`05 Guides and Research\Antigravity Handoff\`:
- **START HERE:** who you are and what to read.
- **HOUSE RULES:** every correction you've given us.
- **THUMBNAILS AND ICONS training plan:** what makes a good thumbnail and icon, measured from your references, plus a study loop with hard fails and scoring.
- **SETUP CHECKLIST:** for when you're awake.

`SHARED_CREATIVE_WORKFLOW.md` now names Gemini as the third worker.

## 5. Figma bridge: found why it kept dying, and fixed it
- **The cause:** Figma's "save version" call never returns while the window is hidden. The plugin runs jobs one at a time, so one hung save blocked everything behind it. That's why calls kept timing out.
- **The fix:**
  - Each job now has a deadline.
  - Autosave only saves a Figma version while Figma is visible. Local JSON snapshots keep running regardless.
  - The poll loop runs in a background worker.
  - New `figcall.js` for long calls.
  - Tests pass.
- **To load the fix:** close the MCP Bridge plugin and open it again. Opening Figma from the "Figma (Claude bridge)" desktop shortcut should stop it pausing in the background (untested).
- **Figma itself:** it was stuck all night, so the new screens exist in Studio but not yet in Figma. The same recipe files can send them to Figma once the plugin is reopened.

## Only you can do these
1. Reopen the Figma MCP Bridge plugin, ideally from the new desktop shortcut.
2. Say when I can playtest the UI animations, or press Play and try keys 1 to 7 yourself.
3. Import `Treasure Chest\export\Chest.fbx` into Studio (or tell me to try), and the two animation FBXs through the Animation Editor.
4. Download and open Antigravity, then hand Gemini the handoff folder (`03 SETUP CHECKLIST.md`).

## Where the lessons went
- Vault `90 - Research Inbox\2026-11-26 - Figma designs to native Studio UI (converter, hexagons, text sizing).md`.
- Vault `08 - 3D Modeling\Treasure Chest - stylized rigged prop (lessons 2026-11-26).md`.
- Recipes and Studio scripts: `C:\Users\Eriol\figma-mcp\recipes` (and `recipes\studio`).
