# Game ideas research, 2026-12-17

Notes from the Dec 17 research pass: charts by section and device, the repos and vaults, and idea-finding videos.

- The full report is in "Roblox game ideas from the December 16 charts.md" (copy of the Claude Doc: https://claude.ai/artifact/XmX9DrgQ24kCbG7wGHiuxP).
- Data source: TrendWatch snapshots in vault/Markdown/91 - Chart Tracker (Dec 16, 18:01 UTC). Live Roblox chart API was not reachable from the cloud session.
- TrendWatch bug: the "phone-ca" key holds device=computer data. Valid device ids: computer, high_end_phone, low_end_phone, high_end_tablet, console.
- Top picks: Animal Control Simulator, Busk to a Million Fans, Lasso and Tame (build at most one of the two animal ideas).

## Dec 17 re-rank for a 500 to 1k CCU target (roterminal.co)

Daniel asked to always use roterminal.co for charts, study each game individually, and aim for a 500 to 1,000 CCU game.

- Full report: "Roblox ideas for 500 to 1k CCU.md" (also the first tab of the Claude Doc above).
- Raw notes per chart section, the band study, lane checks and videos: roterminal_notes/.
- New top 3: Animal Control with a Sanctuary (Lasso and Tame folded in as its big-animal tool), street musician where the crowd is the score (keep "busk" out of the title), Be a Bouncer! (2-day greybox test only).
- Key finding: old evergreen games sit in the 500 to 1k band as a floor; new 2026 games mostly pass through it on the way down. Plan for a 2 to 5k launch spike in a lane with a proven floor, then settle.
- Not measured: device and country splits (roterminal.co API only), game loops (no descriptions on its pages).
- roterminal.co tips: every page has a .md version (/charts/{name}.md, /g/{universeId}.md, /trends/{word}.md, /search.md?q=). Universe ids are not place ids.

## Dec 17 v3: ideas from live trends

Daniel said the earlier picks were empty-lane ideas with only a title and loop. This round starts from the trend families that hold players on roterminal.co and judges each idea on money, day 7 to 10 return, spending and friend invites.

- `Roblox ideas from live trends.md`: the report. Top 3: Roll a Rescue Crew (job sims plus roll an army), Grow a Kaiju (grow family plus destruction), Build a Getaway Car (road trip co op plus build a machine).
- `trend_notes/trend_families_and_curves.md`: player totals, 7 day growth, curve shapes and copy survival per family (live reads Dec 17).
- `trend_notes/monetization_teardowns.md`: pass ladders, dev products and Top Earning ranks for about 30 games.
- `trend_notes/retention_spend_virality.md`: what brings players back on day 7 and 10, what triggers purchases, and Roblox's invite and referral rules.

## Dec 17 v4: cash games with live ops

Daniel's brief: short-lived cash games (2 to 3 months) that are updatable, with live events, admin abuse and odds boosts, a clear fantasy, a clickable title, a small map (no open world), and a check on audience, session length and retention. Grounded in Tizzy's videos and roterminal.co.

- `Roblox cash games with live ops.md`: the v4 report. Picks: Stomp to Grow Giant!, Mine a Meteor, Build a Snowman Army. Includes the live ops kit and a 12-week calendar.
- `trend_notes/tizzy_teachings.md`: 24 Tizzy videos with YouTube and transcript links, sorted into 10 themes.
- `trend_notes/live_events_admin_abuse_lifecycle.md`: admin abuse schedules, measured CCU effects, spend levers, cash game lifecycle and revenue ranges, signals for spotting trends early.

## Dec 17 v5: variety check
- Daniel: snowmen all look the same, collectibles need visual variety. Build a Snowman Army cut.
- New idea 3: +1 Magic Wand Forge (the +1 Forge family sits at 450 to 1,200 players; wands plus spells give the most variety with no rigs).
- Stomp to Grow Giant! uses the player's own scaled avatar with skin, rigid add-ons and stomp effects, so no custom rigs.
- Mine a Meteor: cores replaced by uniquely shaped space relics.
- See "Roblox cash games variety check.md".

## Dec 17 v6: failed copy check and familiar nouns

Daniel said the v5 ideas had been done many times and that players won't click nouns like "meteor". Every idea now has to pass a failed copy check on RoTerminal.

- Cut: Mine a Meteor (10 tries, best 1), Stomp to Grow Giant (12 stomp tries, best 24), +1 Magic Wand Forge (no proof of demand).
- Rule: 8 or more tries with no winner means the lane is closed. A lane with a winner over 500 players is open to a better-made version, because in 3 of 3 identical-title pairs the dead copy launched first.
- Nouns that carry lanes: cars, animals, footballers, dorm or home, cake. Nouns that don't: supercars, meteor, planet, gaming setup.
- Pick: win cars from port containers, then race them on a 201m strip. Watch list: decorate a room, footballers, animals (banned list).
- Leif (l_eif) lessons in leif_notes.md. His front page stream wasn't found; asked Daniel for the link.
- Report: Roblox ideas failed copy check.md

## Dec 17 v7: progression check and an animal pick

Daniel wants visible progression and a loop that isn't repetitive, and he opened animal ideas back up.

- The charting "For Animals" games share one loop: fixed line, catch goes into a pen slot that earns, train range, better tool, farther zones. New zones and admin abuse events keep them fresh.
- Progression check: something on your plot gets visibly bigger; sessions differ through luck, choice, skill or other players; goals for day 1, 7 and 30; weekly zone updates.
- New top pick: net sea animals for your own aquarium (Throw a Net for Sea Animals 832 and breaking out, Grow an Aquarium 1,941 after 5 months). Cars pick is second.
- Closed animal lanes: lasso, ride, dart, dinosaurs, dragons (12 tries each, none over 213).
- Report: Roblox ideas progression check.md

## Dec 17 v8: solo, fast action and broad genre check

Daniel cut the cars pick (needs friends, dies in the ad phase) and the sea animal aquarium (the whole fish and sea genre is full). Three rules added to every check: fun solo from minute one, count saturation across the whole broad genre, and the player reaches the action within seconds.

Pick: a fix and flip shop, riding the Flip for Profit wave (16,696 players on Dec 17). Only 5 games across flip, resell, thrift, junk, pawn and yard sale hold 500 or more players. Copies that reused "for Profit" or "Flip a X", and every pawn shop try, sit under 100. Cleaning, decorate, license, "for Powers" and Be a Doctor or Vet were checked and cut. Full report: "Roblox ideas solo fast action check.md". Sources: roterminal.co game and search pages listed in the report.

## Dec 17 v9: reading the numbers to call what blows up next

Daniel cut the flip shop and asked for a deeper read of the charts plus l_eif's front page stream. Built a curve method from 31 RoTerminal games (early rise, peaking, event spike; best tell is Monday to Tuesday growth after a weekend) and added outside signals (Pretrend theme counts, Roblox 2026 Replay, RoLearn trending study). Picks: Be a K-pop Star (Be a [role] breakout plus the early K-pop theme) and Cheat Every Obby (Be a Cheater's 95% like fantasy moved into the early "Obby but" format). Leif's stream was found on Twitch ("researching top 100 roblox games", Dec 14) but no replay or transcript could be read. RoTerminal started refusing automated reads around 5 PM ET on Dec 17. Full report: "Roblox ideas trend prediction v9.md"; raw notes in v9_research_notes/.

## Dec 17 v10: Confiscate Everything! (school setting, new verb)

- Daniel cut v9: K-pop needs licensed Korean vocals (music in general is fine), obbies give no reason to return.
- Lesson: Roblox's search feed (apis.roblox.com/search-api/omni-search) gives live player counts for 40 games per word. Checking 25 words showed almost every simple "Verb a Noun" idea already has 5 to 15 recent attempts at 0 to 30 players (abduct, tow, dentist, rodeo, cheat at X). Test: is the setting rising, and did copies fail because they were straight copies?
- Pick: Confiscate Everything! School games under 4 weeks old hold 1.6K to 10K (Be a teacher! 10,390; Cheat During The Test 3,674; No More School! 3,592); straight teacher copies died (75, 17); no title uses "confiscate".
- Full write-up: Roblox ideas trend prediction v10.md in this folder.

## v11 (Dec 17, about 5:20 PM Regina)
- Daniel cut v10 (school idea). He says animal and ragdoll trends are too far along to enter. A friend's tip about pixel and Minecraft-style games was checked: both lanes are flooded with copies (about 15 "One Block Horror but X" in days), so skipped.
- Lesson: rotrends.com/game/<universeId> pages are readable and give created date, peak, 7-day vs 14-day averages, session length and favorites per 1,000 visits. Good stand-in while RoTerminal blocks automated reads.
- Lesson: the rising lane is one satisfying action on a familiar object at absurd scale (Feed a Million People 9.5K, up 2,570% in a week; Hammer Million Nails 7.9K; Eat 1 Million Cookies 4.7K at 98%). Copies of a used object die at 0 to 22 (Unscrew One Million Screws 0, Shred 1 BILLION DOLLARS 22, piñata and wrap presents copies at 0). Sources: https://www.rotrends.com/game/10779812821 , https://www.rotrends.com/game/10776574667 , https://www.rotrends.com/game/10775760200
- Pick: Microwave Everything! No microwave incremental exists (search "microwave": only an old dinner game at 80 and a 2025 hamster game at 10).
- Second pick: ship Daniel's existing Firework Incremental before Dec 31. Firecracker Sim (Nov 2) is 4.7K and still rising, https://www.rotrends.com/game/10774418142
- Watch: emergency job sims, where copies still land at 1K to 2K (Ski Patrol Sim 1,679, My Ambulance 1,455).
- Full write-up: Roblox ideas trend prediction v11.md in this folder.

## v12 (Dec 17, ~6:30 PM Regina): every action earns something
- Microwave Everything! was cut because the action had no purpose or reward and gave players no reason to come back.
- Lesson: today's risers make the action produce a kept item.
  - The item has a visible rarity.
  - It earns offline.
  - It has a second use, such as a fight, a goal or a story.
  - Examples: Pull a Potato (98.3%, 18.6 min, https://www.rotrends.com/game/10775666172) and Throw Magnet For Treasure (92.1%, 59 fav per 1k, https://www.rotrends.com/game/10777448171).
- Copies of the verb die: "Pull a" copies, magnet copies and "+1 X for Treasure" copies sit near 0.
- Picks:
  1. Cut a Kite, Keep the Kite. The kite-fight lane is rising: Brazilian Kites at 3,775 (https://www.rotrends.com/game/10779245079) and Pipa PVP up 365% over 7 days.
  2. Be the Tooth Fairy. Only a horror take exists.
  3. Firework only if it ships before Dec 31.
- Full write-up: Roblox ideas trend prediction v12.md

## v13 (Dec 17 evening): plot loops that grow while you're away

Daniel cut kite and Tooth Fairy. New core rule: every idea needs the Grow a Garden / Steal a Brainrot / Steal an Egg loop (collect, place on your plot, offline growth or earnings, visibly growing collection, strong comeback reason, relaxing).

- Pick: Grow a Diamond Mine. Ore seeds from a mine cart, planted on your plot, grow into glowing blocks offline and pay cash per second. Grow Crystals did 62.5M visits with this loop (Dec 2024) and is dead now, so the lane is empty. Block-style sandboxes are rising (24K and 12K average) with weak ratings.
- Idea 2: Bake a Giant Cookie. Cookies are hot (Eat 1 Million Cookies 98.1%, rising).
- Idea 3: Terraform Your Planet. Plant grass on Mars 13M visits in a month but 63% rating.
- Lesson: Grow-a-X copies on a loved noun (crystals, candy) made tens of millions of visits, then faded in a few months. That suits a 2 to 3 month cash game.
- Lesson: when a trend has high clicks and low ratings (Mars grass, block sandboxes), the gap is a keep loop.
- Sources: https://www.rotrends.com/game/6951473456 https://www.rotrends.com/game/10777472158 https://www.rotrends.com/game/10776404377 https://www.rotrends.com/game/10775760200

## v14 (Dec 17 evening): loops that stay fresh and let you flex

Daniel cut diamond mine (mining repetitive, The Forge fell from near 1M), cookie and planet (one-time). New rules: action fresh over weeks, endless, social flex.

- Pick: Build a Dream Team. Shots win footballers, stadium plot earns offline, your squad plays auto-matches vs other players' saved teams, league ladder, trading.
- Idea 2: Sky Show (fireworks in everyone's sky, nightly vote), reuses Firework Incremental.
- Idea 3: Claw Prize Room (Tokyo Claw Machine 146M visits, fading).
- Lesson: today's giants use a skill action that varies every time (aim, timing meter, physics) to decide rarity: Snipe For Animals 204K avg, Throw An Egg Into Space 73K avg.
- Lesson: collect-only games fall once the base is full (Kick for Footballers 25.1K peak to 2.4K in a month). An endless second use (matches) is the fix.
- Lesson: "Snipe for X" has about 40 copies, most dead within weeks.
- Sources: https://www.rotrends.com/game/10776692342 https://www.rotrends.com/game/10775691788 https://www.rotrends.com/game/10777424285 https://www.rotrends.com/game/10766972131

## v15 (Dec 17 evening)
Full restart after Daniel called v14 slop. Rule learned: be the first version of a new input or situation; copies of the same input die (lasso, clean). Picks: Animal Control Simulator, Catch a Fairy. File: Roblox ideas trend prediction v15.md
- v16 (Dec 17 evening): Animal Control explained (small street of calls next to your plot), scored on click, thumbnail, money, comeback, progress, playtime, QPTR; robot, AI copy, rocket, drone, PC, tow lanes checked and dropped. See v16_animal_control_scored.md
- v17 (Dec 18): Light a Firework to the Moon, firework lane rising with no plot loop; For Animals wave fading. See v17_firework_to_the_moon.md
- v18 (Dec 18): Race to Win Cars, built from a study of 22 front page games (fantasy, title, loop, why they stay). Firework cut. Car plot lane is live (Roll for Cars 13K, Snipe For Cars 7K and exploding) but the broad car collect genre has many faded copies; flagged honestly. Lesson: every loved noun has dead copies, so test 'is the noun hot now and is my input new for it'. See v18_race_to_win_cars.md
- v18 update (Dec 18, final check): Race to Win Cars dropped. Its exact loop already died several times (Collect Cars and Race 2 playing after 3.58M visits, Race and Collect Cars 0, Throw Key for Cars 130 after 9.2M visits). Lesson: plot makers flood a hot noun with every input within weeks (cars: roll, snipe, throw, dig, fish, rope, race). Be first onto a noun that is just heating up. Always search the exact loop ("collect X and race", "<verb> for X") before pitching. Source: Roblox omni search sessions 85 and 86.
- v18 lead after the drop: engines (theme up 353%, Advanced Engine Simulator 10.9K since Nov 28, Bike Engine 18K). No collect engines plot game found yet. Leader already pays offline with 17 engines; ship fast or it floods. Not yet a full pick.

- v19 (Dec 18): every "Steal a ___" and "___ for ___" lane tested is flooded with dead copies; winners pair a proven collectible with a brand new verb (Snipe, Throw Into Space, Spider Arms). Source: apis.roblox.com omni search, roterminal.co Up and Coming.
- v19 pick: Steal a Pixel Hero. Anime Pixel Legends is #1 on Roblox (1.24M CCU, made Nov 5); no game yet puts pixel heroes on the steal plot loop (Roblox search, Dec 18). Source: roterminal.co/g/10774764208
- v24_my_gaming_cafe.md: airport rejected (too spacious); My Cookie Factory work-then-hire study; pick My Gaming Cafe (Build an Internet Cafe up 25 to 75%)
- v25_my_speaker_shop.md: gaming cafe already shipped (28M visits); lesson: check visits of faded hits; pick My Speaker Shop (car audio install, work then hire)
- v26 (Dec 18): Run a Cinema! after speaker shop cut as niche. Lesson: every broad noun is taken in Dec 2026; live waves are Run a ___! (Run a Restaurant 143M) and Build an AI (40.6K playing, 34 days). See v26_run_a_cinema.md
- v26b (Dec 18): Run a Cinema! passed; round 2 checked 8 more broad places, none passed. See v26b_shortlist_and_round2.md
- v27 (Dec 18): Run a Dojo! (Football Academy loop remade on martial arts). See v27_run_a_dojo.md
- v32_build_and_test_pass.md: Dec 19 fresh pass with the new check; pick is Build a Gun (engine sim format moved to guns)
- v33_dig_after_build_a_gun.md: Dec 19 dig with new and sponsored checks; nothing passed, every fresh noun already copied
- v34_hard_to_copy_pass.md: Dec 19 hard to copy pass; closest is factory automation like Industrialist; backpack auto battler has dead Roblox copies
- v35_name_first_pass.md: Dec 19 name first pass; every clickable name already made, often dead; suggests a better version of a rising 16+ hit
- v36_stats_restart.md: Dec 19 stats restart; older players pick realistic versions of real things; closest is realistic 8 ball pool
- v37_mid_tier_band.md: Dec 19 study of the 500 to 10K band; fishing launches keep landing 1.7K+; duels, vehicle sims and sports also hold the band
- v38_band_lanes_after_fishing.md: Dec 19; mobile puzzle ports land 2.4K to 7.8K; unported puzzles all have dead copies; asked about the dead copies rule
- v39_match_everything.md: Dec 19 pick under the new live games rule; 3D triple match puzzle with a shop plot and server races
- v40_brew_anything.md: Dec 19; drop anything into a cauldron, drink the potion, avatar changes; combine and use loop is rising (Weapon Craft, Make Anything!)
- v41_baby_to_billionaire.md: Dec 19; fully UI life sim (BitLife style) with a shared town, server events and a family legacy plot; BloxBit proves the lane at 2.2K and growing
- v42_teach_a_ragdoll_to_walk.md: low-asset pass after Baby to Billionaire was cut; physics meta and ragdoll learning pick
- v43_ragdoll_loop_routes.md: 3 core loop routes for Teach a Ragdoll to Walk, recommended hybrid, rivals Fight and Quake
- v44_build_your_skatepark.md: chart sweep of 149 new games by lane after ragdoll was dropped; build-and-ride lane, Build Your Skatepark pick
- v45_paid_attraction_arcade.md: real paid attractions checked after skatepark cut; Build an Arcade with playable machines
- v46_satisfying_core_first.md: new method from the satisfying core action; dominoes, marble race tower, bowling
- v47_satisfying_round_2.md: round 2 from satisfying cores; siege, pinball, pottery
- v48_player_fantasies.md: top 500 fantasy and noun study from the player side; sneakers, gaming setup, graffiti
- v49_sneaker_customs_plan.md: full Sneaker Customs game plan (Daniel picked it Dec 19)
- v50_sneaker_demand_check.md: sneaker demand check; thin on Roblox, options to widen to streetwear, ad test, or drop
- v51_make_and_serve_shops.md: make-and-serve tycoon lane; ice cream, coffee, burger
- v52_open_make_and_serve.md: fried chicken and smoothie lanes open, tacos and hot dogs thin, factory copies appearing weekly
- v53_phone_rich_markets.md: phone charts in rich vs poor markets, what trends where, bakery earns low per player
- v54_smoothie_saturation_check.md: smoothie lane empty, Build a Bakery owns the hire plus recipe book formula, donut and diner weak
- v55_dead_lanes_revived.md: 8 dead lanes revived into hits and what changed, smoothie past demand, car wash and movie theater lanes
- v56_business_to_empire.md: empire rule, car wash cut (verb names missed), smoothie rechecked, honey cheese candy taken, energy drink thin
