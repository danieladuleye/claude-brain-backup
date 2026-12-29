# Cross-Device Front-Page Audit: PC vs. US Mobile vs. Console (2026-12-29)

**Captured:** 2026-12-29, 08:53 to 10:04 UTC (via Roblox Explore Sorts API, 27 official chart categories per device, Roblox HTTP server clock).
**Raw data:** `data/frontpage_pc_all.md`, `data/frontpage_mobile_us.md`, `data/frontpage_console_all.md`, `data/cross_device_diff.txt`.
**Visual thumbnail walls:** `media/pc_thumbs_breakouts.jpg`, `media/mobile_us_thumbs_breakouts.jpg`, `media/mobile_us_thumbs_printers.jpg`.

## 1. Macro Snapshot Comparison

| Platform Slice | Unique Games | Full Enriched | Breakouts (`<=21d`) | Silent Printers (`<=10K CCU` on Top Earning) | Median CCU | Median Age |
|---|---:|---:|---:|---:|---:|---:|
| PC Global (`computer/all`) | 948 | 848 | 51 (6.0%) | 38 (39.6% of Top Earning) | 2,191 | 229d |
| US Mobile (`high_end_phone/us`) | 933 | 883 | 57 (6.5%) | 37 (37.0% of Top Earning) | 2,294 | 276d |
| Console Global (`console/all`) | 966 | 866 | 61 (7.0%) | 46 (46.5% of Top Earning) | 1,886 | 285d |

**Chart overlap across devices (out of ~100 titles per chart):**
- `top-earning`: PC & US Mobile share **63** titles. PC & Console share **64**. Mobile & Console share **71**. Roughly a third of Top Earning changes by device.
- `top-trending`: PC & US Mobile share only **49** titles. Half of Trending is device-specific.
- `up-and-coming`: PC & US Mobile share **62** titles. PC & Console share **60**.
- `top-revisited`: PC & US Mobile share only **38** titles. PC & Console share **36**. Long-term player habits split sharply by hardware.

## 2. Biggest Surprise: Console Is a High-ARPDAU Goldmine for Brawlers, Sports and Driving

Nearly half (**46 of 99**) of Console `top-earning` titles run at `<=10,000` CCU. Several mid-sized games jump 20 to 80 spots higher on Console Top Earning than on PC Top Earning:

| Game | PlaceId | CCU | Age | Like % | PC Top Earning | US Mobile Top Earning | Console Top Earning |
|---|---|---:|---:|---:|---:|---:|---:|
| Practical Basketball | [80681221431821](https://www.roblox.com/games/80681221431821) | 21,267 | 626d | 92.3% | #25 | (lower) | **#3** |
| Drill City: Chicago | [74600544691853](https://www.roblox.com/games/74600544691853) | 5,282 | 72d | 98.4% | #44 | #56 | **#7** |
| NFL Universe Football | [2338325648](https://www.roblox.com/games/2338325648) | 4,619 | 3,030d | 90.4% | #93 | #28 | **#10** |
| Half Punch | [73547227876007](https://www.roblox.com/games/73547227876007) | 16,494 | 64d | 91.9% | #51 | #30 | **#12** |
| Patrol Sim | [99890824883215](https://www.roblox.com/games/99890824883215) | 21,874 | 93d | 94.2% | #32 | (lower) | **#17** |
| fight in a town | [8839087061](https://www.roblox.com/games/8839087061) | 9,796 | 1,777d | 93.3% | #37 | #65 | **#28** |
| Carolina Leaners | [118580801709155](https://www.roblox.com/games/118580801709155) | **774** | 90d | 96.5% | OUT | #49 | **#31** |
| BuckSight | [82966392757943](https://www.roblox.com/games/82966392757943) | **745** | 30d | 90.7% | OUT | OUT | **#42** |
| fight in a school | [17698425045](https://www.roblox.com/games/17698425045) | 2,750 | 941d | 79.4% | (lower) | #75 | **#47** |
| MXL | [124002194384692](https://www.roblox.com/games/124002194384692) | 6,517 | 13d | 90.6% | OUT | OUT | **#63** |

**What this means (observed + inference):**
- Observed: Controller-friendly sports, driving, open-world crime, and physics fighting games (`Half Punch` #12, `fight in a town` #28, `fight in a school` #47) outperform their CCU rank dramatically on Console Top Earning.
- Observed: `Half Punch` (`73547227876007`, 64d old, 16.5K CCU) also sits at **#75 on Console Top Revisited** and **#12 on Console Top Earning**, while `Half Ragdoll` (`123731982401408`, 16d old, 42.7K CCU) is **#1 in Console Trending in Action**.
- Inference: Shipping clean gamepad bindings on day one (L2/R2 punches, face-button interact, D-pad backpack slots) is not optional polish. It unlocks the highest-ARPDAU slice of Roblox fighting and sports players.

## 3. US Mobile vs. PC Divergences

**Games surging on US Mobile (`high_end_phone/us`) vs. PC (`computer/all`):**
- **Top Earning surges:** `Brookhaven RP` (Mob #10 vs PC #40), `Dress To Impress` (Mob #13 vs PC #33), `Baddies` (Mob #14 vs PC #43, only 7.8K CCU!), `Thrift Off!` (Mob #24 vs PC #45, 30d old, 97.5K CCU), `Half Punch` (Mob #30 vs PC #51), `Welcome to Bloxburg` (Mob #38 vs PC #76), `Flip for Profit [Auctions]` (Mob #42, 39d old, 9.4K CCU), `Ragdoll Wars!` (Mob #76, 73d old, 7.0K CCU).
- **Up-and-Coming surges (one-thumb / instant-read mobile winners):**
  - `Realistic Parkour` (`118806259653756`, 15d, 11.1K CCU): Mob #10, PC OUT.
  - `Clean the Driveway!` (`94630599769845`, 17d, 7.9K CCU): Mob #11 vs PC #36.
  - `RagDoll Airplane` (`111575944099243`, 17d, 9.5K CCU): Mob #12 vs PC #38.
  - `Superhero Sim` (`126076748899817`, 16d, 20.3K CCU, 94.0% likes): Mob #13 vs PC #34.
  - `Become The Popular Girl!` (`97146000860835`, 10d, 6.2K CCU): Mob #19, PC OUT.
- **PC-heavy games that miss US Mobile:** Anime TD (`Anime Adventures` PC #10 vs Mob #44, `Tower Defense X` PC #19 vs Mob #55), hardcore RPGs (`Bloodlines` PC #23 vs Mob OUT, `Grimwilds` PC #24 vs Mob OUT, `Eleons` PC #28 vs Mob #79), and keyboard-heavy physics/strategy (`One Armed Drivers` PC U&C #3 vs Mob OUT, `Phonk Chess` PC U&C #6 vs Mob #26, `Custom Tank Combat` PC U&C #21 vs Mob OUT).

## 4. Top-Earning Genre Mix Across Platforms

- **PC Top Earning:** Battlegrounds & Fighting (11), Action RPG (7), Tycoon (6), Tower Defense (6), Open World Action (6), Deathmatch Shooter (5), Life RP (5). (17 uncategorized.)
- **US Mobile Top Earning:** **Battlegrounds & Fighting (13)**, Vehicle Sim (11), Life RP (9), Tycoon (7), Incremental Sim (6), Tower Defense (6), Action RPG (4).
- **Console Top Earning:** Vehicle Sim (13), **Battlegrounds & Fighting (9)**, **Sports (7)**, Tycoon (7), Open World Action (6), Action RPG (5), Deathmatch Shooter (5).

**Bottom line:** `Action / Battlegrounds & Fighting` is the ONLY genre in the top 3 earners across all three platforms (PC #1 among categorized, US Mobile #1, Console #2).

## 5. Recurring Title Words (Active Momentum Check)

Across Trending + Up-and-Coming + Top Earning on US Mobile (`mobile_us/frontpage_report.md`):
1. **`ragdoll` (11 titles):** `#1` title keyword on US Mobile AND Console (`8` titles). Sample: `Half Ragdoll`, `RagDoll Airplane`, `Realistic Ragdoll City`, `Fight 100 Ragdolls`, `Ragdoll Soccer`, `Ragdoll Wars!`, `Ragdoll Prison`.
2. **`realistic` (6 titles):** `Realistic Parkour`, `Realistic Cheese Pull Playground`, `Realistic Ragdoll City`, `Realistic Basketball`.
3. **`half` (3 titles, all huge):** `Half Ragdoll` (42.7K CCU, 16d), `Half Punch` (16.5K CCU, 64d), `Half Blade`. All three riff on Steam indie hit *Half Sword*'s physics combat.
4. **`fight` (3 titles, all high earners or breakouts):** `Fight 100 Ragdolls` (13.4K, 16d), `fight in a town` (#28 Console / #37 Global Earning), `fight in a school` (#47 Console / #75 US Mobile Earning).

## 6. Direct Alert for Daniel's `rule-a-country` Project

On Console `up-and-coming`, **`Run a Country`** ([75607901520618](https://www.roblox.com/games/75607901520618), Zero Theory) appeared at **#17** (OUT on PC Up-and-Coming!):
- **Created:** 2026-12-18 (11 days old, literally one day before `Start Your Own Country!` was approved in the vault).
- **Live stats:** `8,201` CCU, `890,033` visits, `68,294` favorites (**76.7 favorites per 1K visits**, very strong), **85.8%** likes, `MaxPlayers = 3`.
- **Packaging (`media/run_a_country_thumb01.png`, `thumb02.png`):** Zero text on thumbnail. Angry Bacon Hair president signing a giant golden scroll with a huge gold pen (thumb 1), and Bacon Hair walking down Air Force One's red carpet flanked by 6 sunglasses Secret Service agents (thumb 2).
- **Why it clicks:** It wraps the president tycoon in **physical comedy + fail-state tension** ("Annoying visitor? LAUNCH them out of your office!" and "If your people get too unhappy, they protest, they riot... and they KICK YOU OUT!"), backed by 13 low-friction passes (`19 R$` Starter Pack to `299 R$` All Passes, including `Giant Statue of You 69 R$`, `Air Force One 99 R$`, `Nuclear Silo 99 R$`).

## 7. Visual Packaging Patterns (Observed on Thumbnail Walls)

Inspected `media/mobile_us_thumbs_breakouts.jpg` and `media/mobile_us_thumbs_printers.jpg`:
- **Breakouts (`<=21d`) win on instant 0.2-second visual gags, almost zero UI text:**
  - `Last Warzone` (46.2K, 15d): Classic `-3 / x2` red-vs-blue gate dilemma.
  - `Half Ragdoll` (42.7K, 16d): Hand-drawn black-and-white doodle figure smashing another with a bright red hammer. Breaks the glossy 3D render sameness of the whole feed.
  - `Surf Giant Wave` (18.1K, 9d, 97.3% likes): Tiny bright-red surfer carved inside a colossal dark-blue wave wall. Pure scale contrast, zero words.
  - `Fight 100 Ragdolls` (13.4K, 16d): Diagonal `BEFORE / AFTER` split of a quiet diner vs. chairs/burgers/purple-splattered ragdolls flying everywhere.
  - `Drive An Uber` (15.1K, 13d): First-person steering wheel POV + panicking passenger in rear-view mirror holding a `1%` phone battery.
- **Silent Printers (`<=10K CCU`) sell clear identity/status fantasies:**
  - `Flip for Profit [Auctions]` (9.4K, 39d, #42 US Earning): Hands holding a phone displaying a car marketplace grid (`$215,000`, `$265,000`) inside a garage. Instant hustle premise with minimal 3D modeling on the card.
  - `Drill City: Chicago` (5.3K, 72d, #7 Console Earning): Dark moody street pose, wristwatch flex, `DRILL CITY` block stamp.
  - `Baddies` (7.8K, #14 US Earning): Dramatic hair-pulling slap fight mid-expression.
