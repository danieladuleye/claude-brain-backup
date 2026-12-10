---
tags: [modeling, style-guide, thumbnails, ai-tools, roblox-platform]
status: active
date: 2026-12-09
---

# Research Inbox — Dec 9

## Brainrot Block Style (Pi3mnt/@Pi3mnt)
Portfolio showing the Lego/stud blocky character style dominating Roblox front page.

**What it looks like:**
- Box-primitive segments with hard seams (no Blender Subdivision)
- Pixel-style faces: white square eye socket, tiny dark square pupil
- Stud/brick surface texture implied by geometry or normal map
- 3–4 flat colors per character, slight specular only
- Roblox-proportioned: thick limbs, big head, short torso (R15 form factor)
- Also does smooth (pool floats) — knows when to use each style

**How it's made (from visual evidence):**
1. Blender: box primitives, loop cuts for segment dividers
2. Array modifier or manual copy for stud rows on key faces
3. Flat-shaded or smooth-shaded depending on the asset
4. Export at low poly, clean topology

**Accounts to study:** @Pi3mnt, @Luke_o_0 (liked the post), @baig_shaya (mentioned in prior X research for stud-style builds)

**Learn this:** find rigged brainrot-style character on Toolbox, export to Blender, reverse engineer. Then build one from scratch.

---

## Gemini Neon for Thumbnails / Game Icons (HitachiVisuals/@HitachiVisuals)
Post went 74x reach with 0.44 bookmarks/likes — extremely high signal for thumbnail designers.

**The workflow shown:**
- Upload reference thumbnail (style target, usually from a popular creator)
- Upload hand-drawn sketch (layout: subject positions, text placement, composition)
- Prompt: "Create: @img1 is reference, @img2 is sketch, generate thumbnail for [title]"
- Gemini generates a finished thumbnail in Neon model

**Output quality:** photorealistic dramatic composition, real typography, faces of public figures work in some versions. Some replies say non-celeb faces fail. Faces for cartoony game thumbnails (Roblox style) would be safer.

**Limitations:**
- Cannot fine-tune Gemini on your style (consumers don't get training access)
- Public figure faces are inconsistent — sometimes refused
- Substitute: use your own characters / game screenshot as the face subject

**For Daniel:** You have Gemini subscription. Workflow:
1. Find 3 reference thumbnails matching your game's vibe
2. Sketch layout (rough boxes/shapes even) on paper or Krita
3. Upload both to Gemini Neon, describe the subject
4. Iterate on the edit — Neon does multi-turn edits
5. For game page icon: same process but square crop, single character, bold background

**Antigravity vs Gemini:** Antigravity has LoRA fine-tuning so you can train a custom style. Gemini Neon is faster and free with your sub for iteration. Use Gemini for quick drafts, Antigravity if you want it locked to one exact style consistently.

---

## Roblox Observability Tools (RobloxCreators)
**Launched Dec 7, 2026.** Creator Hub → Monitoring → Observability

**What's new:**
- **Sessions tab:** browse player sessions, read client logs, filter by FPS/device/memory/place version/custom events
- **Server Management** merged in — same as before but unified location
- **Player Support links** (early access only, general availability early 2027): player reports link directly to their session logs

**The killer use case:** player files a bug report → you open their session → you see the exact client error log line and place version → find and fix the bug. No more asking "can you send your client log."

**MCP/Open Cloud API access** available — you can pull session data into your own tools or dashboards.

**Planned for 2027:** Microprofiler + Scene Analysis aligned to session timeline, Microprofiler dumps on Player Support reports.

**For Rodeo:** not urgent pre-launch. Opt into early access when available once you have players.
