---
tags: [roblox, ftue, tutorial, research-inbox]
status: verified-in-studio
verified: 2026-11-02
---

# FTUE pattern and client-moved prompts

Source: Daniel's Card Game Thing `CardShopTutorialController` and Tackle `SoccerTutorial` (read in Studio), then a full first session played on a wiped Studio save of the card shop.

## What both reference games do

- Kit: `Quest` text, `Pointer`, `GuideBeam`, target highlight. Progress bar hidden.
- One order at a time, worded per input device.
- Side buttons are hidden until the end and slide in afterwards. Cash stays visible.
- A short reward beat after the first pull ("Nice pull") before the next order.
- The player is only sent to the counter once a buyer is actually waiting.
- Finish: "Tutorial complete +cash", confetti, a closing line, then the HUD returns.

## Confirmed failures

- A ProximityPrompt on a part only the client moves: the server copy stays put, and in the test server `Triggered` never fired away from the start point. Fire a remote from the client prompt and validate distance on the server.
- A reset that kicks the player runs the shop close and leave save, which writes live shop state over the blank save. Block writes after the wipe is saved.
- Test a tutorial on a wiped save only. Hired staff and old stock in a played save make steps jump and hide real bugs.
- A guide beam to a target behind a wall needs doorway waypoints.
