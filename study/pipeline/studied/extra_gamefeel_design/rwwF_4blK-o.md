STUDIED 2026-12-14
# Always Keep Attack Collision in Mind (Masahiro Sakurai on Creating Games)

## What the frames show
- **00:21.5–00:48.3**: Shows *Smash Ultimate* Link's forward sword hitbox (`00:26.8–00:32.2` red capsules ballooning well past the blade mesh), explaining why fast coordinate-based games need **generous hitboxes** larger than visuals or attacks frustratingly whiff constantly.
- **00:53.7–01:42.0**: Demonstrates the **Median Line (`00:59.0` red center axis)** with **"OK" vs "Not OK" (`01:20.5–01:25.9` Zelda / Fox swings)**: if an animator swings off the fighter's centerline, a designer forcing hitboxes back onto center creates glaring **visual-vs-hit dissonance**.
- **01:47.0–02:08.8**: Highlights **"Clean-Hit" finishing poses (`01:47.0` crimson-flash zoom)** and sword hitbox timing (`01:56.1–02:03.5`): active collision waits until the weapon has visibly swung into an emphatic, dynamic follow-through pose (`"Here!"` `01:36.6–01:42.0`) rather than spawning on awkward windup frames that would freeze awkwardly during hitstop.

## Technique (my words)
Attack animations are gameplay geometry, not isolated cutscenes. Animators must sweep active weapons cleanly across the character's **centerline/target plane** so generous gameplay hitboxes match player expectations, and designers should activate hit windows specifically on **heroic extension poses** — because hitstop and finishing slow-mo will literally freeze the camera on that exact frame!

## What I take / fix
- Audit every Roblox melee swing from both side and top views so weapon arcs sweep decisively through the character's forward center plane instead of drifting wide on stylized angles.
- Synchronize Roblox hitbox/shapecast active frames strictly with the committed **extended strike pose**, never early startup/windup poses, so hitstop freezes showcase crisp power silhouettes.
- Expect hitboxes to be slightly larger than sleek meshes for snappy game feel, but rely on centered swing arcs + trailing slash VFX to hide the margin honestly.
