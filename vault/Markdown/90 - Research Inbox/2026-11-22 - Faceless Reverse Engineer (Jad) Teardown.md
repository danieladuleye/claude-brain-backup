---
tags: [research, youtube, faceless, short-form, claude-code, blender, reverse-engineering, marketing]
status: Researched 2026-11-22. One video watched at 1 frame a second (overview grids every 5 s plus full-size key frames); transcript pasted by Daniel. Skool page read. Nothing joined, bought or installed.
---

# Faceless reverse engineer teardown (Jad M.H)

Related: [[2026-11-20 - Claude Code Tip Reels Teardown]]

Source: "I Reverse Engineered Any Faceless Channel (Full Walkthrough)", @Jad M.H | AI Automation (23.6K subs). Posted 2026-11-22, 9:19 long, about 1.5K views on the day I looked.
Sells: **Final Phase** (paid Skool, skool.com/finalphaseai, no price on the video) and **Next Phase** (skool.com/nextphase-5790, 36.8K members).

## The short version

1. **It's a sales video for a paid Skool tool.** The "faceless reverse engineer" is a tab in his "Final Phase" desktop app. You paste a video and Claude or Codex studies it and rebuilds it. The method is real and is worth copying. The product itself isn't needed: we already have most of it in `reel-study`.
2. **The useful part is the checklist of what to measure.** Picture, sound, script, then rebuild, then score the rebuild against the original's numbers.
3. **The useful script formula** (his findings on one story channel, 27 shorts):
   - Start from a fact that already went viral (often a Zack D. Films 3D short).
   - Retell it as a story whose **first line is a person doing something**, not a fact.
   - Use a "You see," pivot (it shows up in 18 of 27).
   - **Save the explanation for the end.**
   - **Never let the picture sit still**: a new picture every 2–3 s, and the camera moving 97% of the time.
   - About 58 s, about 220 words, about 226 words a minute.
4. **Several things he says don't match what he shows.** See Claims.

## Beat table

| Time | What's said | On screen |
|---|---|---|
| 0:00 **hook** | "157K subs, one short has 12M views. Views come from the format." | YouTube channel page with circled subs and views. Then "theirs" next to "mine, built in Minecraft". |
| 0:44 | Recap: his earlier reverse engineer for *editing* | Mockups of the editing tool (cuts, zooms, captions, sound hits) |
| 1:09 | "The four things it does" | Four numbered cards that fill in one by one: sees, hears, reads, rebuilds |
| 1:23 | Name and Skool plug | "my name is Jad" lower third, Skool logo |
| 1:44 | 01 Why faceless is harder: guess the method wrong and you waste weeks | The Final Phase app UI (sidebar: Winners, Scripts, Studio, Carousels, **Reverse Engineer**, Skills, Deals) |
| 2:25 | 02 What it sees: cut types, shot lengths, camera motion vs subject motion, contact sheets, the "fingerprints" of each method | Shot-length bars, two motion graphs, stacks of contact sheets, "27 of their shorts", a 97% ring |
| 3:34 | 03 What it hears: voice, music and SFX split into stems; hits timed to a cut, a word or a reveal; loudness matched | Three waveform lanes, then his sound list file (`ES_Handbell…`, `ES_Knocks…`, rooster, shovel…) |
| 4:10 | 04 What it reads: word timings, on-screen text (font, size, colour, position, pop-in), script stats, where ideas come from | 58 s / 220 words / 226 wpm cards, "14 of 27", "You see," 18 of 27, Zack D. Films → their short |
| 5:37 | 05 How it rebuilds: each shot type is routed to a maker (motion graphics in code, 3D in Blender). Minecraft look, scenes as block lists | `scenes/v004b_full.py`, with `v.ground(...)` and `v.fill(..., "stone")`. Script.md "What the Grave Bell Really Meant" |
| 6:35 **payoff** | Plays his result | A **Farlands** story ("What's at the Edge of a Minecraft World?"), labelled "made in Overnight, first 20 seconds" |
| 6:55 | 06 What it can't build: writes you an image prompt, then image → rigged 3D model; video prompts for AI-video shots | Claude chat bubble, T-pose cop image, then a skeleton. "half a credit, about 40 (cost), 5 minutes". "like Pixar: not code, not Blender" |
| 7:47 | Self-check against the original | Original 220/222/8 vs rebuilt 226/221/8 (words, words a minute, story beats) |
| 8:02 | 07 "Not steal-any-channel-in-60-seconds"; two tries | Side by side, his chat prompt "look at it side by side again…" |
| 8:36 **CTA** | "It gets you the look, sound, pacing, not the idea." Final Phase, link in description | Cards with three ticks and an X on "the idea", then Final Phase |

## How the video itself is built (his own house style)

- **47 cuts, average shot 11.6 s**, but nothing on screen is static: inside each shot, animated cards slide, count up and draw on. He follows his own "never sits still" rule by animating inside long shots, not by cutting more.
- **Layout:** cream paper background, a big serif headline with **one accent word in terracotta**, a webcam picture-in-picture at bottom right, UI mockups in rounded cards, small pill labels ("● the cuts"), and a section tag at top left ("02 what it sees"). It looks generated from code (Remotion-like) and is consistent all the way through.
- Real face cam with a real voice. Every chapter is a question that matches a YouTube chapter.
- Pacing device: list cards that fill in one item per sentence (the 1, 2, 3, 4 rules).

## Claims, checked

- **Channel numbers don't match the screen.** He says "about 157,000 subscribers" and a 12M grave-bell short. The channel page he circles is **Skytro, 740K subscribers**, with Gus iron-golem shorts at 43M, 20M and 14M views. Either he showed a different channel from the one he studied, or the numbers are mixed up. The real source channel is never named. I couldn't find Skytro by web search, so its numbers aren't checked either.
- **"Same story" doesn't match the demo.** The script on screen is the grave-bell story, but the result he plays at 6:35 is a **Farlands** story, labelled "made in Overnight". I couldn't find what "Overnight" is. It's probably another product of his, or an unnamed third-party tool.
- **Zack D. Films bell short, "about 109M views"**: not confirmed. The fact itself is real history (safety coffins, 18th–19th century), but there's no record of one ever saving anyone.
- **The SFX are Epidemic Sound** (`ES_` file prefix). That's a paid subscription, which the video doesn't mention.
- **Image → rigged 3D model for "half a credit"** is real as a category (Meshy, Tripo and similar). He doesn't name the tool. We already have the Meshy plugin.
- **"Two tries"** is the marketing line. He admits that sometimes there's "a little more back and forth".
- **"I couldn't find a single channel telling these stories in a Minecraft look"**: the Minecraft-story lane is huge (Skytro itself is one). What may be empty is *fact-to-story retellings* in a Minecraft look.
- **Skool pages:**
  - The Next Phase about page says "Free" but also has refund terms for monthly and annual members.
  - The person shown on the page is "Amine Hn" and the sales copy mentions "Jason", so who runs it is unclear.
  - Final Phase isn't mentioned on that page at all.
  - Normal "free group upsells to a paid group" funnel. No comment-bait, no DM gateways.

## What's worth stealing for Daniel

1. **Upgrade `reel-study` with his measurement list.** We already do contact sheets, cut times and the transcript. The missing pieces:
   - Split stems (voice / music / SFX) and time each SFX hit against the cuts.
   - Camera motion vs subject motion: a motion graph of the whole frame vs inside it.
   - Script stats: words a minute, first-sentence type, pivot phrase, where the explanation sits.
   - On-screen text specs: font, size, colour, position, pop-in.
   - A "rebuild scorecard" that compares our version's numbers with the original's.
2. **A story-short formula for Roblox game ads and TikToks:**
   - Take a fact or event people already proved they love.
   - First line: a person (or Roblox character) doing something.
   - Use the "You see," pivot.
   - Put the explanation or payoff last.
   - New picture every 2–3 s; the camera always drifting.

   This fits ads for whatever we build: open on a player doing the thing, not on the game's name.
3. **The scenes-as-code idea fits our stack.** His `v.fill(x1,y1,z1,x2,y2,z2,"stone")` builds voxel scenes in Blender from a block list, lit like a film, with depth of field. We can do the same with Roblox-style parts in Blender (the blender-* skills) or straight in Studio, to make cinematic ad shots without hand-animating.
4. **His explainer layout** (cream paper, one accent word, card inserts, PIP face) is a clean template for devlog or "how I made this" TikToks if Daniel ever goes face-cam.
5. **Don't buy Final Phase for this.** Everything shown can be done with what's installed: reel-study + ffmpeg + Claude for picture and script, Demucs-type stem splitting for sound, and Blender MCP for the rebuild.

**Done 2026-11-22:** point 1 is now in `reel-study`:
- motion split (camera / subject / still), sound hits timed against cuts and words, LUFS, script stats with pivot positions
- `timeline.png` for each video
- `compare.py`, the rebuild scorecard

Stem splitting with Demucs is optional and not installed (it needs torch).

Frames and video were in the session scratchpad (`reels/9iE6cgFgAac`), which can be wiped. This note is the record.
