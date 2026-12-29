# Advanced Luau, ECS, Parallel Actors & Server Authority

*Deep craft & loop study — harvested 2026-12-29.*

## 1. Stewiepfing — How Roblox Uses Multiple CPU Threads (Parallel Luau) | Roblox Studio (`_99zdTIqXFc`)
- **Duration:** 20m59s | **URL:** https://www.youtube.com/watch?v=_99zdTIqXFc
- In today's video, we're going to talk about Roblox's multi-threading feature known as parallel luau, which allows
- desynchronize along with task.synchronize. And when you call tasks synchronize the
- [music] the actor's name and we're going to say that it received the greeting string. So I'm just going
- our raycast from that. And so then we check if we have a raycast result. And if we do we then check if we hit a part
- grids or cubes [music] to store material and data for our terrain. And so for example, if we were to call this, we

## 2. XDmav — Всё о многопоточности и параллельном Luau - Roblox Studio (`bChV_nGpXVs`)
- **Duration:** 16m08s | **URL:** https://www.youtube.com/watch?v=bChV_nGpXVs
- *(No captions available; cataloged by title/channel for visual/manual review.)*

## 3. CoodSlayer — Entity Component System for Roblox - Part 1 (`KosPUaA3ZN8`)
- **Duration:** 8m19s | **URL:** https://www.youtube.com/watch?v=KosPUaA3ZN8
- Composition over inheritance sounds fancy, right? But it's actually about something very simple. Building things
- systems make those abilities work. Fundamentally, ECS applies the same principle on a different level. In ECS
- Based on the requirements, we will prepare the function signatures. [Music]
- [Music] The reason we pass the entity as a parameter in both events is the
- [Music] And I want this to be a server component.

## 4. maeriil — ECS IN ROBLOX! | Beginner's Tutorial | Core Concepts (`HV9e6pJ3WtQ`)
- **Duration:** 17m53s | **URL:** https://www.youtube.com/watch?v=HV9e6pJ3WtQ
- *(No captions available; cataloged by title/channel for visual/manual review.)*

## 5. Dual-Wielding Dad — Rollback Netcode Explained in 3 Minutes (`7yVrUcav6DI`)
- **Duration:** 3m19s | **URL:** https://www.youtube.com/watch?v=7yVrUcav6DI
- Rollback netcode is a sophisticated method used to synchronize online multiplayer games, most importantly
- based on the last known animation and adjusting onscreen actions accordingly. For example, if a character starts to
- gives rollback little to do. Rollback is just filling in the gaps on what would otherwise be a pause in
- rollback, if the walker keeps moving forward and a lag spike occurs, the rollback netcode continues playing the
- As he winds up and goes airborne, lag occurs. With delay-based netcode, you'll see Ryu pause for the duration needed to

## 6. Marc D Wyz — Rollback Netcode: Quick Basic Concepts for Beginners (`883pxh7UMK0`)
- **Duration:** 26m34s | **URL:** https://www.youtube.com/watch?v=883pxh7UMK0
- question for you i managed to finally catch you why my friend and i are considering net roll
- game would normally be running at essentially i probably always say it would be around your minimum
- over the rendering and the update loop i mean those are really the big ones i think
- and what i'm doing is um i'm taking unity's animation clip and i'm deconstructing it into a fixed math
- but that one's turning into a real chore so i i guess man i guess that's the basic tenets of it

## 7. Beyond The Blox podcast — Server Authority is changing how you code on Roblox (`Z02JANMJpDw`)
- **Duration:** 64m02s | **URL:** https://www.youtube.com/watch?v=Z02JANMJpDw
- Welcome back to Beyond the Blocks. This week, we've got a deep dive into server authority, Roblox's answer to cheating,
- anyone who does that can mess around with the physics. They can add whatever body mover they want and they can make
- their code is erroring when they when they add a weight or a score. &gt;&gt; Absolutely. Yeah, I I think historically
- and I haven't added any extra lag here. &gt;&gt; I am the data center. Exactly. And yet there's still just that little bit. It
- things can be. The server is the only one that actually decides where it should be. Um and this might force

## 8. BloxBasics — Roblox Developers Want This Setting ON! Here's Why (`eaOCU1k6JZI`)
- **Duration:** 2m35s | **URL:** https://www.youtube.com/watch?v=eaOCU1k6JZI
- Roblox just released a new setting that can eliminate entire categories of exploits from your game. I'm talking
- have failed to fix over the years. So, if the client has authority over the character, an exploiter might be able to
- something natural that happened in the game. It doesn't even have to be an exploit for your scripts to kick people
- character's over here now." With server authority, the client says, "Oh, I pressed the forward button." And then
- hack after it happens. It's removing the exploiters authority to actually fly in the first place. If you want your game

## 9. Roblox — Mastering Server Authority to Build Competitive Multiplayer Games | RDC 2026 (`9IqNHhYXK0s`)
- **Duration:** 28m03s | **URL:** https://www.youtube.com/watch?v=9IqNHhYXK0s
- *(No captions available; cataloged by title/channel for visual/manual review.)*

## 10. Ajackster — How To Do Client Prediction [Unity Tutorial/C#] (`TFLD9HWOc2k`)
- **Duration:** 11m46s | **URL:** https://www.youtube.com/watch?v=TFLD9HWOc2k
- *(No captions available; cataloged by title/channel for visual/manual review.)*

## 11. Code Mystics — Code Mystics Explains Netcode: Input Delay vs. Rollback (`1JHetORRpfQ`)
- **Duration:** 4m34s | **URL:** https://www.youtube.com/watch?v=1JHetORRpfQ
- *(No captions available; cataloged by title/channel for visual/manual review.)*

## 12. Roblox Creators — Reliable vs Unreliable RemoteEvents on Roblox (`n5uOVlCIUjI`)
- **Duration:** 9m16s | **URL:** https://www.youtube.com/watch?v=n5uOVlCIUjI
- Effective communication between the server and&nbsp; clients is a critical part of building a Roblox&nbsp;experience. As such, understanding the different&nbsp;mechanisms for network
- a lot of things need to go right. If anything&nbsp; goes wrong, our data might become corrupted or&nbsp;&nbsp; might not even reach its destination. So if we&nbsp;
- is the order. Standard or reliable remote events&nbsp;&nbsp; may use a bit more data since there is a bit of&nbsp; back and forth over the wire to ensure things are&nbsp;&nbsp;
- if you are sending a stream of data,&nbsp; such as bits of data at a high frequency,&nbsp;&nbsp; then unreliable remote events might be a&nbsp;
- every frame or at least when the player's laser&nbsp;&nbsp; pointer moves. Two, the amount of data is&nbsp; pretty small, just position and direction&nbsp;&nbsp;

