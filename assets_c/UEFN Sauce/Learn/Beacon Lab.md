# Beacon Lab

**Beacon Raid** lives in the Test island under **Beacon Extraction**. Pick up an assault rifle or shotgun and ammo from the armory. Team Settings gives full starting shields and unlimited building resources. Wood, stone and metal also have pickup spawners. Use cover and builds to fight the security guards. Start the raid before your first elimination, then decrypt terminals 01, 02 and 03. Extract at the marked gate before time runs out. Clear time, guard kills and streak affect points. The timer tightens from 75 seconds to 60 and then 50 as the streak grows.

The Verse device controls per-player progress, validates the kill and terminal requirements, and updates the radio HUD. Fortnite devices handle weapons, ammo, AI, spawns, building and shields. In Roblox terms, the Verse controller is the server-side rules script. The device references in Details are its dependencies.

QA: check rifle and shotgun pickup, place a wood, stone and metal build, verify guards damage players, try extraction before getting a kill, then finish a valid run. Test timeout and retry separately. In a multiplayer test confirm a teammate's elimination does not increment your kill count.

[Fortnite weapons](https://dev.epicgames.com/documentation/en-us/fortnite/fortnite-weapons-primer)
[Building resources](https://dev.epicgames.com/documentation/fortnite/using-world-resource-items-in-fortnite-creative)
[Verse device interactions](https://dev.epicgames.com/documentation/fortnite/coding-device-interactions-in-verse)
