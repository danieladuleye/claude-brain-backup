# Roblox design research library

October 29, 2026. Built for Daniel's small, affordable, solo-start Roblox projects.

This edition contains **918 distinct checked resources**, including **508 non-game resources** and **410 game listings**. Another 81 limited-access or video leads are identified separately and excluded from that number. There are 19 chart surfaces, including 14 genre-trending sorts. These are breadth counts; they do not imply every source was studied line by line or every game played.

Open **index.html** for the offline reader, searchable resource catalogue, and chart browser. All source and chart data also comes in CSV and JSON. The Markdown chapters work in Obsidian or any text reader.

## Start with the decision

The best production strategy for these constraints is a compact game with a clear appealing action, reusable rules that change later situations, worthwhile saved investment, and a complete one-player loop. Test the expensive uncertainty before promising a large catalogue. The research does not validate a new game concept or authorize production.

## Chapters

1. [Design bible](01-DESIGN-BIBLE.md) — psychology, repeat play, progression, ownership, onboarding, economy, randomness, social play, monetization, and discovery.
2. [Charts and genre atlas](02-CHARTS-AND-GENRE-ATLAS.md) — 19 dated tables and genre-by-genre production implications.
3. [Case studies](03-CASE-STUDIES.md) — advertised mechanics, interpretations, and hidden costs across Roblox and independent games.
4. [Solo production and prototypes](04-SOLO-PRODUCTION-AND-PROTOTYPES.md) — ranked design spaces, three bounded test formats, competitor checks, and greenlight gates.
5. [Playtest and economy workbook](05-PLAYTEST-AND-ECONOMY-WORKBOOK.md) — twelve-session map, observation diaries, funnels, economy and RNG math, and test cards.
6. [Method and limits](06-RESEARCH-METHOD-AND-LIMITS.md) — sampling, source classes, deduplication, and unresolved evidence.
7. [Video and learning path](07-VIDEO-AND-LEARNING-PATH.md) — viewing queue, analysis sheet, and practice sequence.
8. [36 practical patterns](08-PATTERN-LIBRARY.md) — when a pattern helps, how it fails, and a cheap test.
9. [Full source catalogue](09-SOURCE-CATALOGUE.md) — labeled resources, study questions, and access scope.

## Evidence boundaries

Three complete video transcripts were newly reviewed, with timestamped analysis in chapter 7. No new game playthroughs, human playtests, private analytics, or full audiovisual viewing were performed. Videos with unavailable transcripts remain further viewing. The older local transcript synthesis was reviewed as a dated secondary source. Current counter snapshots are not retention, revenue, profitability, or a growth time series. See audit.json for exact counts and source fields for inspection depth.

## Use the Success Formula

EXPLODE: a readable promise and first enjoyable action. LAST: an appropriate variation engine, desired progress, and a reason to return. EARN: appreciated optional value that preserves the free loop. One player must be able to start and complete play. Every proposed prototype names what remains unproven.


# Roblox game design bible for a small developer

Research edition dated October 29, 2026. Written for Daniel: small maps, little custom modeling, a complete game with one player, strong progression, and a workload that one developer can maintain.

The most useful conclusion is to search for a desirable fantasy and a satisfying action whose rules can create changing situations. Progression should make those situations worth pursuing. Art production, networking, touch controls, and updates must fit the developer's actual capacity. These are four separate tests. A concept can pass three and still be unsuitable.

This library combines current official documentation, original psychology research, practitioner essays, community failure reports, chart snapshots, and advertised game mechanics. It does not contain private competitor retention or revenue, newly conducted human playtests, or a claim to have watched every indexed video. The source register records inspection depth. Read the methodology before treating a hypothesis as a rule.

## 1. What the two research chats actually establish

The requested chats, **Research Roblox Game Ideas** and **Roblox Roulette System**, were retrieved and reviewed. They show a consistent preference: appealing fantasies, broad age accessibility, small scope, useful progression, and changing experiences. They also show rejected directions: conventional crafting workshops, generic factories, restoration, several physics activities, and Make a Viral App. Those rejections matter more than an assistant's enthusiasm for its previous pitch.

The chats' strongest insight is that a player wants the experience an upgrade permits. A speed upgrade might open a route with different danger and rewards. A new rug technique might change what the player can make. A new weapon might alter positioning. A bigger number can communicate progress, but the question is what the player anticipates doing or owning next.

Three qualifications improve that insight. Repetition can itself be enjoyable; familiar actions need not change every minute. Collection and incremental audiences may enjoy accumulation with modest mechanical complexity. And a game with an ending can be successful. The particular ambition of sustained population makes return behavior important, but does not establish that every game needs endless content.

Earlier advice in this chat also needs a correction: removing every currency and upgrade from a prototype can remove the appeal being tested in an incremental game. A minimal economy can belong in the prototype when it closes the intended loop. Conversely, a menu game can be excellent if its decisions, uncertainty, feedback, and consequences are satisfying. The useful test is whether players care about the decisions, not whether gameplay uses menus.

The older chats' downloadable ZIPs were named in their messages, but the actual Round 1–3 ZIP contents were not present in Downloads. Their claimed source counts were not added to this edition's count. The existing October 15 local library was read selectively and its leads rechecked.

## 2. Design the experience from several layers

MDA distinguishes mechanics, resulting dynamics, and experienced aesthetics. It is a design vocabulary rather than an empirical success predictor. For example, a rule that slows a player carrying loot can produce an escape dilemma, which can produce suspense. Merely adding the slowdown does not ensure the suspense feels fair. [Hunicke, LeBlanc and Zubek, MDA](https://aaai.org/papers/ws04-04-001-mda-a-formal-approach-to-game-design-and-game-research/)

Use six layers when describing a concept:

| Layer | Question | Evidence to seek |
|---|---|---|
| Promise | What appealing experience does someone expect? | Unprompted interpretation of a title and image |
| Action | What will their hands repeatedly do? | Input, response, and attempt observations |
| Situation | What makes a later attempt worth considering? | Different decisions, discoveries, constraints, or performances |
| Investment | What survives and matters? | Ownership, capability, knowledge, identity, or relationships |
| Distribution | Why will the intended audience encounter and choose it? | Source-specific acquisition and early play |
| Production | Can we deliver and maintain this promise? | A tested slice, asset inventory, and realistic work log |

A missing layer creates a recognizable failure. A strong promise with weak action produces disappointment. Enjoyable action without enough future interest can make a good short game but a weak long-running service. Interesting systems with unclear packaging are hard to introduce. A brilliant design requiring a full art team is a poor fit for this project.

Roblox's core-loop documentation separates immediate interactions, repeated actions, and the progression engine. That is useful for designing the relationship among layers. Its examples should not be read as proof that formal upgrade trees are required in chess, word games, or social roleplay. [Roblox core loops](https://create.roblox.com/docs/production/game-design/core-loops)

## 3. Psychology begins with what a player wants

The original video-game work applying self-determination theory connects perceived competence, autonomy, and relatedness with enjoyment and future play. This is a useful way to ask design questions. It does not prove that adding one feature for each need will increase Roblox D1 retention. The original studies and later HCI critique have different purposes and limitations. [Ryan, Rigby and Przybylski, 2006](https://selfdeterminationtheory.org/SDT/documents/2006_RyanRigbyPrzybylski_MandE.pdf), [critical review of SDT in HCI games research](https://arxiv.org/abs/2405.12639)

Competence means the player can understand a result and improve. An obstacle should communicate why a jump failed. A business simulator should expose enough cause and effect to make a better product. A collector can experience competence through planning and knowledge even if catching the rare item includes chance.

Autonomy concerns meaningful control. Four buttons that lead to identical outcomes offer little strategic choice. Two routes with different risks can offer plenty. Expressive choice also matters: a player may value choosing the appearance of a room without seeking an optimal answer.

Relatedness concerns meaningful connection. Taking turns, helping, recognizing a regular player, making something together, or showing a personal achievement can support it. A leaderboard alone does not guarantee connection. Nor does being placed in a crowded server.

Yee's research distinguishes overlapping motivations, including achievement, social activity, and immersion. Quantic Foundry supplies a more granular practitioner model. These help describe target audiences; their survey populations are not a census of today's Roblox players. Avoid turning a taxonomy into fixed personality boxes. [Yee's original paper](https://www.nickyee.com/pubs/Yee%20-%20Motivations%20%282006%29.pdf), [Quantic Foundry model development](https://quanticfoundry.com/2015/07/20/how-we-developed-the-gamer-motivation-profile-v2/)

For each concept, select a primary attraction and a supporting attraction. Examples include discovery plus collection, creative expression plus public recognition, skill improvement plus competition, or satisfying transformation plus ownership. Asking one small game to satisfy every motivation creates scope and positioning problems.

## 4. Anticipation, reward, and the dopamine myth

Reward research distinguishes wanting, liking, and learning. Reward-prediction research studies differences between expected and received outcomes. Neither is a direct instruction to add more flashing lights, expensive random rolls, or compulsory waiting. A player continuing to click does not establish that they enjoy the experience. [Berridge and Robinson](https://pubmed.ncbi.nlm.nih.gov/9858756/), [Berridge and colleagues on reward components](https://pmc.ncbi.nlm.nih.gov/articles/2756052/)

For design, distinguish four moments: the player understands a desirable possibility; they take an action; they receive an understandable outcome; the outcome changes what they can attempt or care about. A rare reveal strengthens that sequence when the item has value. The same reveal repeated for useless duplicates can become exhausting.

Anticipation can come from skill and information. A nearly solved puzzle, a risky shortcut, an uncertain opponent, an unfamiliar creature silhouette, or a visible machine nearing completion can all create it. Random rarity is one tool among many.

Be precise about “surprise.” Hidden information that changes a decision differs from a hidden formula that makes the player feel powerless. Give players a way to learn. In a collection game, let them target a category, accumulate useful progress during bad luck, or choose a risk tier. In a strategy game, show the rules needed to evaluate the next move.

Let presentation scale with significance. Common pickups need quick readable confirmation. Major discoveries can deserve a richer reveal. If a four-second mandatory animation happens 1,000 times, it consumes over an hour. Test whether it remains enjoyable, and provide sensible ways to speed up repeated interactions.

## 5. Curiosity works when the question matters

Information-gap accounts of curiosity suggest that knowing enough to notice a gap can motivate investigation. This is a theory of curiosity, not a retention guarantee. A clue must be relevant and reachable; vague mystery surrounding an uninteresting task can fail. [Loewenstein's original review](https://www.cmu.edu/dietrich/sds/docs/loewenstein/PsychofCuriosity.pdf)

Show a specific incomplete possibility: a locked movement ability used in a visible route, a missing collection silhouette with a known habitat, a strange door behind a familiar work station, or an upgrade that visibly changes the tool. “There are 900 more things” communicates quantity. Showing one desirable thing communicates a reason to continue.

Balance the known and unknown. A player should understand the action and the broad stakes while remaining curious about outcomes. Mystery can concern what happens later; it should rarely concern whether the interface registered a tap or whether a purchase succeeded.

For low-cost design, recontextualization can be efficient. A familiar room can become different when the light changes, one rule changes, or the player gains a new capability. But the writing, audio, readability, and testing still cost time. Procedural variation should produce useful situations, not merely shuffled decoration.

## 6. Learning, challenge, and game feel

Skill acquisition offers a useful lens: players act, interpret feedback, update a mental model, and try again. Daniel Cook's skill atoms describe that cycle as a practitioner model. The application is to make outcomes interpretable and later attempts informative. [The Chemistry of Game Design](https://lostgarden.com/2021/03/13/the-chemistry-of-game-design-2/)

A player who fails should usually have an answer to “what could I try differently?” That might be timing, route selection, order of operations, equipment, or a different strategy. If the only answer is “wait for a higher random roll,” be clear that the attraction is chance and accumulation. Do not describe it as a skill system.

Challenge depends on the audience. A comfortable routine can suit a relaxing game. A difficult execution test can suit a mastery game. GameFlow provides a structured enjoyment model, but “always keep difficulty exactly matched to skill” is too crude to design a whole experience. Contrast, rest, mastery demonstrations, and self-selected goals also matter. [GameFlow research overview](https://openresearch-repository.anu.edu.au/items/7c1da302-bcb8-444c-acf1-adbb10503309)

Game feel is the quality of the interaction itself. Consider input response, motion, contact, consequence, sound, camera, and return of control. A delayed hit confirmation changes the perceived action even if the server eventually awards the correct score. Decorations surrounding a poor action cannot answer that problem.

Test the action with sound muted, modest graphics, and a small screen. Its outcome should remain legible. Then use sound and effects to enrich it. Separate an immediate local response from the server's authoritative reward; perceived responsiveness and correct authority can coexist.

## 7. Seven ways to create replayable variation

| Variation source | What changes | Cheap starting point | Common failure |
|---|---|---|---|
| Execution | Timing, accuracy, efficiency | One action with a visible personal best | More attempts teach nothing |
| Decisions | Tradeoffs, resources, order | A few interacting choices | One choice dominates indefinitely |
| Situations | Layouts, hazards, objectives | Reusable authored modules | Shuffled layouts play identically |
| Discovery | Knowledge and revealed possibilities | A small system with learnable interactions | Secrets require arbitrary guessing |
| Expression | What the player creates | Bounded combinations of simple parts | Combinations have no meaningful identity |
| Social play | Opponents, cooperation, reputation | Optional comparison or shared objective | The game is unusable when empty |
| Collection | Desired objects and useful combinations | A coherent small set with distinct roles | A giant asset treadmill or worthless duplicates |

Choose one primary generator and at most one supporting generator for the first slice. Each has engineering costs. Generating a map is easy compared with ensuring readable, fair, and enjoyable maps. User creativity creates content but requires a usable editor. Multiplayer supplies variation but introduces population, networking, and moderation problems.

Spelunky's design history is useful for studying interacting rules and readable hazards. It does not imply that randomizing any room creates its depth. Learn from the relationships between systems rather than the mere presence of procedural generation. [Derek Yu interview](https://www.gamedeveloper.com/business/road-to-the-igf-derek-yu-s-i-spelunky-i-), [procedural generation design discussion](https://www.gamedeveloper.com/design/how-to-effectively-use-procedural-generation-in-games)

Use the 12-session worksheet in this package. It asks what changes, what the player chooses, and what must be produced. A session can revisit a familiar enjoyable situation. The warning is a design that can describe later sessions only as larger costs and larger payouts while claiming new experiences.

## 8. Progression needs value the player can anticipate

There are several different progression types: greater efficiency, new capabilities, expressive options, access to new situations, collection completion, and mastery. They can coexist. Label an upgrade according to what it actually does.

A numerical upgrade can be meaningful. A larger inventory can make a risky longer expedition possible. Faster research can change a portfolio plan. Extra reach can make a previously impossible route feasible. A percentage bonus becomes weak when it changes neither experience nor an appreciated sense of accumulation.

Show the next consequence before purchase and demonstrate it afterward. A tool could visibly reach more targets. A newly unlocked rule could change the next run. A business upgrade could expose a genuinely new product decision. Giving a player a complex stat sheet and hoping they infer the value is an expensive teaching strategy.

Separate immediate goals, session goals, and lasting goals. The next minute needs direction. A session needs an achievable arc. Lasting investment might live in a collection, creation, capability, reputation, or relationship. The appropriate mix differs by genre.

Do not make every new item obsolete the old one automatically. Horizontal alternatives can preserve attachments and create choices. They also require balance. A tiny team should begin with a few clearly distinct roles before promising dozens of interacting classes.

## 9. Ownership is earned through usefulness and identity

An owned thing becomes memorable when the player can recognize it, influence it, use it, or connect a story to it. A name alone does not guarantee attachment. A useful old tool, a room they arranged, a creature with a role, or a difficult achievement can have continuing meaning.

The IKEA-effect research studies valuation of self-made objects under specific experimental conditions. It supports investigating the relationship between effort, successful creation, and valuation; it does not show that making a Roblox tutorial longer increases attachment. [Norton, Mochon and Ariely](https://dash.harvard.edu/entities/publication/73120378-ce76-6bd4-e053-0100007fdf3b)

Practical ownership tests are simple: after a break, can the player identify something of theirs? Do they choose to use or improve it? Can another player understand what is distinctive about it? If everything is automatically replaced by the next multiplier, collection size may conceal weak attachment.

Give players a durable artifact where the genre supports it. It can be a compact display, a saved configuration, a personal route record, a specimen journal, or a creation. Decide where it appears and how it is preserved before adding a trading system.

## 10. First sessions sell an experienced promise

The opening needs to answer: what can I do, why would I want to, how do I begin, and did it work? This does not mean every system must be understood immediately. Teach the next necessary action when the player has a reason to learn it.

Roblox documents contextual instruction, visual direction, and timed hints. Their usefulness depends on the obstacle. An arrow may help someone find a tool; it cannot create desire for an uninteresting task. [Onboarding techniques](https://create.roblox.com/docs/production/game-design/onboarding-techniques)

Build an opening around a visible opportunity and a safe first attempt. A new player should have an affordable next step and a clear sign of what that step changes. Offer help after hesitation; avoid beginning with a menu of explanations. Preserve tutorial progress and test a clean profile.

Measure loading separately from instruction and play. A forum discussion about a mining game reported exits before its tutorial and responders identified a long loading screen. That is an anecdotal diagnostic example, not evidence that every early exit is loading-related. [Developer discussion](https://devforum.roblox.com/t/stuck-on-low-retention-players-leave-before-playing-the-tutorial/4557364)

Our first-ten-second objective is a design target for immediate legibility and action. It is not a documented universal Roblox cutoff. Published Roblox guidance also discusses getting to enjoyable play within minutes. Test the real opening rather than defending an arbitrary timer.

## 11. Social play with a complete one-player game

For Daniel's projects, one player must be able to begin, complete the core loop, and progress. That is a product requirement, not a claim that every successful Roblox game is solo. The cost of meeting it differs by genre: a timed puzzle may need no bots; a sports duel may need convincing opponents.

Friends can improve an already complete loop through comparison, helping, shared goals, spectator reactions, optional races, showing creations, or meaningful cooperation. Each should emerge near an action the player already enjoys. A generic friend bonus adds a reward but may add little interaction.

Social systems are also incentive systems. A gift objective can encourage generosity or spam depending on its rules. Public comparison can inspire or overwhelm a beginner. Design who benefits, who bears the cost, how repeated behavior changes, and how a player declines. [Project Horseshoe social systems report](https://www.projecthorseshoe.com/reports/ph18/ph18r6.htm), [Daniel Cook on social systems practice](https://lostgarden.com/2023/04/07/a-design-practice-for-social-systems/)

For the first release, prefer a simple public artifact or optional shared challenge over trading. Trading adds duplication, ownership, scam-prevention, recoverability, and support obligations. A leaderboard is simpler but needs a fair comparison domain: a personal best or a weekly category can be more approachable than a lifetime score dominated by veterans.

## 12. Economy design is pacing and choice

Draw currency sources, wallets, transformations, transfers, and sinks. Start with one spendable currency unless a second has a distinct job. Define what the first purchase changes and what the player does afterward. Roblox's economy guidance emphasizes resource flows and estimating event impact. [Balance virtual economies](https://create.roblox.com/docs/production/game-design/balance-virtual-economies)

Time-to-afford is more useful than impressive prices. If a player needs 600 cash and earns 100 per minute, a six-minute estimate assumes continuous earning, no navigation, no failures, and no competing purchases. Model those interruptions and then observe real users. Include a suboptimal player and a highly efficient player.

An early economy can fail in opposite ways. Fast progress may exhaust the available experiences. Slow progress may hide the attractive part. The remedy is not automatically changing the multiplier; it may be moving a desirable capability earlier or creating a better intermediate decision.

Prestige can provide a new perspective when the reset changes possibilities. If it only repeats the same route faster, assess whether that repetition suits the audience. Preserve valued creations where possible, explain the transaction, and make the next run's difference visible.

An example on the retrieved official economy page contains a percentage typo in its salmon calculation. The stated distribution is 70%, 20%, 10%; its stated expected value of 14 is consistent with those probabilities. Calculate independently rather than copying example arithmetic blindly.

## 13. RNG needs distribution thinking

For independent rolls with constant probability p, expected attempts to the first success are 1/p. This is an average, not a guarantee. The chance of no success after n attempts is (1-p)^n. With p = 1%, about 37% still have no success after 100 attempts; roughly 299 attempts are needed for a 95% chance of at least one success.

At ten seconds per attempt, those 299 attempts take about 50 minutes. At p = 0.1%, the corresponding 95% point is about 2,995 attempts, over eight hours at the same speed. The calculation assumes identical independent attempts and excludes menus, travel, and interruptions. Pity systems and changing odds require a different calculation.

Design what an unlucky player receives along the way. Duplicates can contribute toward a chosen objective, a deterministic collection route, or another useful purpose. A pity counter should be clearly specified and persistent. A beautiful reward table is incomplete without the drought experience.

Decide when the player learns the reward. Seeing valuable loot before an extraction changes risk selection. Revealing it afterward emphasizes suspense about the result. Neither timing is universally superior; it changes the kind of decision being offered.

Paid chance-based items introduce separate platform requirements and per-player restrictions. Recheck the current official rules before implementing them. A prototype can test anticipation with free earned rewards and disclosed odds. [Paid random items](https://create.roblox.com/docs/production/monetization/paid-random-items)

## 14. Offline progress should set up another worthwhile session

An offline system can preserve continuity and offer an attractive return. It can also produce a claim-and-leave habit. Ask what the returned resources let the player do. A completed research task can open a new configuration; earned cash can fund a visible capability. Neither outcome is valuable if using it is tedious.

Compare active and offline opportunity, not only rates. If eight offline hours replace every meaningful active objective, an apparently generous system may make play feel unnecessary. If offline earnings are trivial, the return report becomes noise. Model several absence lengths and test what returning players actually do.

Keep grants bounded, server-derived, and credited once. Offline simulation need not run thousands of virtual workers. It can calculate a bounded result from saved state. Persistent data and reconnect behavior are part of the return experience, not an engineering detail to add after marketing.

## 15. Monetization starts with an appreciated value

A useful offer serves an intent the player already has. Expression can fit a creator game. Display and storage can fit a collector. Convenience can fit management. Identity can fit competition. Whether anyone buys those things is an empirical question.

Roblox discusses product fit and contextual timing. Offers during a safe pause can be easier to understand than prompts interrupting an urgent action. Do not assume that adding more prompts or products produces healthier revenue. [Monetization foundations](https://create.roblox.com/docs/production/game-design/monetization-foundations), [contextual purchases](https://create.roblox.com/docs/production/game-design/contextual-purchases)

Examine what a convenience purchase removes. Automating repetitive travel may preserve the interesting decisions. Automating the entire satisfying action may remove the reason to play. A product that solves an intentionally manufactured annoyance can damage trust and the free experience.

Track exposure, interest, prompt, successful grant, use, and subsequent behavior. Compare buyers and nonbuyers without treating their preexisting differences as purchase effects. Price tests and economy changes need guardrails. Early engagement tests can run without a shop; EARN remains a design question rather than an ignored law.

## 16. What the current charts can and cannot teach

This edition directly retrieved Roblox's public chart data and game metadata. The accompanying atlas covers 14 genre-trending surfaces exposed in Roblox's sitemap and five general sorts. Education, Social, and Utility & Other appear in the genre taxonomy but did not expose equivalent working genre-trending endpoints in this collection. Music is a subgenre; a guessed separate endpoint did not work. Those gaps are recorded rather than filled with invented rankings.

The full tables preserve rank, CCU, genre, URL, and collection timestamp. Their genre-trending order must not be relabeled “highest CCU in the genre.” Roblox describes those public pages in terms of increasing playtime over a recent window. Top Playing Now is a separate population surface. [Roblox sitemap](https://www.roblox.com/sitemap), [genre definitions](https://create.roblox.com/docs/production/publishing/experience-genres), [Top Playing Now announcement](https://devforum.roblox.com/t/introducing-top-playing-now-on-charts/3529809)

The sample contains distinct attractions: action mastery, roleplay and expression, uncertain collection, reusable survival situations, familiar everyday activities with threats, compact word rules, and open experimentation. That breadth contradicts the claim that only one simulator template works.

Snapshot examples include Steal An Egg around 878K, DONT SPLASH around 55K, Build a Phone Empire around 4.4K, Last Letter around 424, and Word Bomb around 78. These show the scale range in the selected surfaces. They do not establish profit, retention, development simplicity, or a trend from one observation. Exact recorded figures live in the atlas, not in these rounded examples.

Chart research is strongest when it changes a question: why does this promise read immediately; what appears to vary; which asset burden is hidden; what should we test? It is weakest when it turns population into an explanation of causality.

## 17. Discovery is a cohort problem, not a secret switch

The current discovery documentation separates retrieval from ranking and identifies early play, bounce, play days, playtime, co-play, and spending signals across time windows. It describes source-specific treatment of users. For our work, that means paid, friend, search, and Home acquisition should be examined separately. [Roblox Discovery](https://create.roblox.com/docs/discovery)

The FAQ also explains that new games need not wait 28 days to receive recommendations and that changing a genre label does not directly change the behavioral ranking signals. A declining impression count does not by itself prove a penalty. [Discovery FAQ](https://create.roblox.com/docs/discovery-faq)

A June 2026 announcement describes the move toward a 28-day view. Treat this as a dated platform change rather than a promise of exposure for any design using long goals. [Official discovery announcement](https://about.roblox.com/newsroom/2026/06/optimizing-discovery-great-games-reach-millions-players-roblox)

For packaging, communicate a readable action, desire, tension, or identity. Verb–noun titles are one useful form. Short mystery titles and established names are also visible in the sample. No title template has been validated by this study. Test what a stranger expects, then check whether early play fulfills it. Changing punctuation is not a substitute for a clear promise.

## 18. Read metrics as evidence with boundaries

CCU measures simultaneous population. DAU measures daily active people. Session time concerns duration per session. D1, D7, and D30 concern defined return cohorts. A player can return briefly and still count as retained; a long idle session can increase duration without satisfying engagement. Define the question before selecting a metric.

The GameAnalytics 2026 report describes an established, selected population of 500+ titles with at least one million monthly active users. Its published medians are useful context for that sample. They are not a threshold every prototype must meet, nor a random sample of new Roblox releases. [Report and sample description](https://www.gameanalytics.com/reports/2026-roblox-report)

A before-and-after increase can reflect seasonality, traffic mix, another update, or measurement changes. Controlled experiments help when there is enough representative traffic. Current Roblox documentation discusses experimental configuration, duration, and early-harm monitoring. Early small-group observation is usually more useful for finding a blocked button than an underpowered retention experiment. [Roblox Experiments](https://create.roblox.com/docs/production/experiments)

The Adopt Me case study is valuable because it illustrates a team asking operational questions and watching side effects. Its reported results belong to that team and product. Learn the method of checking behavior, trade volume, and technical effects rather than importing the outcome. [Uplift Games case study](https://about.roblox.com/newsroom/2026/08/optimize-testing-live-updates-roblox-analytics-experimentation-platform)

## 19. The small-developer opportunity

The promising production shape is a compact game with one clear repeated action, a few rules that alter situations, meaningful saved progress, and optional interaction. That is a design recommendation, not a market gap established by this research. A short finite game can also be viable if the commercial plan accepts its different return pattern.

Low art cost is only one axis. Score animation, touch controls, replication, physics, persistence, economy, moderation, and update burden separately. A two-dimensional puzzle can require a difficult generator. A boxy vehicle can require excellent handling. A public creator tool can require substantial moderation. Defaults and reusable assets help but do not remove those obligations.

Rules with reusable interactions are often attractive for this budget. A few item types that change a run can offer more useful variation than many stat-only reskins. However, every interaction increases test combinations. Begin with an interaction matrix and explicitly choose which combinations are supported.

The production workbook ranks design spaces and describes small tests. It deliberately does not revive rejected concepts or declare a game ready because its geometry is simple. The next commitment should be to a measured prototype question with a clear timebox.

## 20. The approval standard for our next game

Before production, the concept should answer all of these:

1. What appealing action or fantasy can an unfamiliar person picture?
2. What is satisfying during the first complete loop?
3. What generates later interest in this genre?
4. What does progression let the player experience, express, collect, or master?
5. What remains useful after a session ends?
6. Can one person begin immediately in an empty server?
7. What do friends add around the same action?
8. What current competitors set expectations, and what will differ in play?
9. Can touch controls, weak devices, and the content pipeline support it?
10. What could the player reasonably value as an optional purchase?
11. Which observation would cause us to revise or abandon the concept?
12. What must we build to answer the riskiest question first?

Apply the Success Formula explicitly. **EXPLODE:** promise, small-screen readability, first enjoyable action, and an honest moment worth showing. **LAST:** suitable variation, desirable progress, remembered ownership or mastery, and a sustainable reason to return. **EARN:** appreciated optional value that preserves a complete free loop. Failure of any one is a named unresolved design risk. A paper or chart cannot substitute for observing those outcomes in our own game.


# How to read the chart atlas

The atlas lists the first 25 entries from 19 public sorts: 14 genre-trending sorts and five general sorts. Rank is the order Roblox returned, not a new ranking produced by this report. CCU is recorded separately. Treat the collection as one dated market observation, with the context and gaps described in the methodology.

## What each category asks a designer to understand

| Surface | Main appeal to investigate | What creates repeated interest | Production implication for Daniel |
|---|---|---|---|
| RPG | Becoming capable, discovering possibilities, inhabiting a role | Builds, encounters, abilities, world knowledge | High catalogue, animation, combat, and balancing burden |
| Sports & Racing | Mastery, competition, visible performance | Opponents, execution, tactics, records | Few arenas can suffice; input and network feel are expensive |
| Shooter | Control, skill, competitive identity, cooperation | Opponents, positioning, loadouts, learning | High reliability, anti-cheat, replication, and population demands |
| Action | Immediately legible movement or physical consequence | Timing, abilities, situations, other players | Bound the interaction set; avoid assuming simple rigs mean simple combat |
| Entertainment | Consuming or making something worth seeing | Player-created output, expression, content discovery | Creation tools, moderation, and storage can dominate cost |
| Adventure | Curiosity, a journey, changing context | Discovery, mysteries, exploration, authored events | Finite arcs can work; ongoing world authoring is a separate burden |
| Obby & Platformer | Movement success and a readable challenge | New uses of a verb, routes, mastery, optional races | Good fit if a small module kit produces distinct challenges |
| Party & Casual | A shared situation that quickly makes sense | Reactions, constrained expression, chance, competition | Many entries need other players; explicitly design solo entry |
| Puzzle | Understanding and solving a problem | Fresh configurations, deductions, mastery | Low geometry can hide a difficult puzzle-generation problem |
| Roleplay & Avatar Sim | Identity, expression, relationships, ownership | Player-authored stories, looks, spaces, roles | Content and editor depth are central; broad worlds exceed this scope |
| Shopping | Platform identity and useful discovery | Outfits, presentation, catalog access | Assess utility and purchase UX separately from conventional gameplay |
| Simulation | A satisfying activity or increasing capability | Depends heavily on subgenre | Split incremental, management, physics, vehicle, and sandbox comparisons |
| Strategy | Predicting consequences and making tradeoffs | Interacting rules, plans, opponents, information | Compact rules can fit; AI, clarity, and balance remain substantial |
| Survival | Threat, preparation, recovery, accomplishment | Encounters, resources, routes, teammates, adaptation | A small tested threat system is affordable; a whole survival service is not |

These explanations are design hypotheses informed by advertised mechanics and research, not measured reasons for each game's performance.

## General sorts answer different questions

**Top Playing Now** shows concurrent population and is useful for observing scale. **Top Trending** and genre-trending sorts provide recent momentum-oriented discovery signals rather than a population league table. **Up-and-Coming** supplies emerging comparisons. **Fun with Friends** and **Top Revisited** are useful sampling surfaces for different questions, but their inclusion does not reveal a game's private co-play or retention figures.

When studying an idea, choose samples from more than one surface. A leader shows an established expectation. An emerging game may show a new presentation or mechanic. A smaller comparison can reveal a viable niche or an unsuccessful implementation; the counter alone cannot decide which.

## What this snapshot suggests

There is no single winning naming style or motivation. DONT SPLASH makes a short prohibition legible; a phone-company game names a business fantasy; word games expose familiar rules; avatar games offer identity. A visible pattern in the sample is concise promises tied to a recognizable desire or tension. Whether a new title earns qualified play requires testing.

Some prominent mechanics combine immediate action with a desirable future state: guarded acquisition leads to collection, size changes what can be absorbed, an ability changes a contest, and outfit pieces enable an expressive result. The practical lesson is to connect progress to the experience the player anticipates.

The same sample contains clear cost traps. Creature evolution advertises a large catalogue. Fashion offers extensive appearance content. Physics playgrounds promise many interacting objects. Strategy and sports promise sophisticated behavior despite reusable space. The chart demonstrates demand for those experiences, not permission to ignore their production requirements.

## Unranked coverage gaps

Education, Social, and Utility & Other are recognized genre labels in the retrieved official taxonomy. Dedicated working genre-trending data for those labels was not returned. Music & Rhythm belongs under Action; Music & Audio belongs under Entertainment. The packet does not invent top lists for missing surfaces.

## A practical comparison protocol

For a shortlisted concept, open the listing, inspect the current version, and play the first ten minutes. Record the first action, first outcome, first choice, first useful upgrade, and first optional interaction. Return with progress to inspect what changes. Study a recent creator video as edited observation, then compare it with actual play. Mark anything requiring private analytics as unknown.

Convert the observations into a table of fantasy, action, information timing, risk, layout, progression, artifact, social behavior, and cost. Our difference should change something the player experiences. It need not use a novel control scheme, but a new noun on an otherwise indistinguishable experience is weak evidence of differentiation.


# Recorded chart tables

## Top Trending

Retrieved UTC: 2026-10-29T06:40:18.142476+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=top-trending&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [DONT SPLASH](https://www.roblox.com/games/119958473240233) | 54,519 | Obby & Platformer |
| 2 | [The Hollow](https://www.roblox.com/games/116463962153167) | 32,917 | Entertainment |
| 3 | [DOORS 🍬🍭](https://www.roblox.com/games/6516141723) | 24,135 | Survival |
| 4 | [Scary Shawarma Kiosk: the ANOMALY [horror]](https://www.roblox.com/games/137826330724902) | 14,895 | Survival |
| 5 | [[🤹APRIL FOOL'S🤡] Anime Adventures](https://www.roblox.com/games/8304191830) | 40,658 | Strategy |
| 6 | [[🎃] Bike Universe](https://www.roblox.com/games/98628861455414) | 21,370 | Simulation |
| 7 | [Flee the Facility](https://www.roblox.com/games/893973440) | 9,999 | Survival |
| 8 | [[🎃] Realistic Ragdoll Engine 🩸](https://www.roblox.com/games/81230874545623) | 17,185 | Simulation |
| 9 | [A Long Flight [SANDBOX] ](https://www.roblox.com/games/129631837832236) | 6,131 | Survival |
| 10 | [Backseat Rally](https://www.roblox.com/games/94278659624110) | 15,577 |  |
| 11 | [🔪Survive the Killer!](https://www.roblox.com/games/4580204640) | 13,729 | Survival |
| 12 | [[🎃] The Mimic](https://www.roblox.com/games/6243699076) | 8,173 | Survival |
| 13 | [[🎃] Murder Duels](https://www.roblox.com/games/120851538706364) | 10,266 | Shooter |
| 14 | [roll the world 🌎](https://www.roblox.com/games/97342490021056) | 3,918 | Simulation |
| 15 | [[HOLLOW🎃] Banana Eats ](https://www.roblox.com/games/4448566543) | 6,706 | Survival |
| 16 | [RoWorld [World PvP]](https://www.roblox.com/games/137151641329864) | 10,660 | Strategy |
| 17 | [Greenville RP (🦇HALLOWEEN EVENT + LIMITED CARS!) ](https://www.roblox.com/games/891852901) | 3,663 | Roleplay & Avatar Sim |
| 18 | [🍂🎃 Clean all the Leaves](https://www.roblox.com/games/92637789841354) | 6,430 | Adventure |
| 19 | [[👥 Multiplayer] Ragdoll Playground](https://www.roblox.com/games/106521346673466) | 5,112 | Simulation |
| 20 | [HUSH: They can hear. (BETA)](https://www.roblox.com/games/133927229860262) | 4,081 | Action |
| 21 | [What If Disasters](https://www.roblox.com/games/109440485612336) | 9,419 | Survival |
| 22 | [[BUTCHER x 🎃] Violence District](https://www.roblox.com/games/93978595733734) | 49,715 | Survival |
| 23 | [[🎃]🏀Basketball Legends🏀](https://www.roblox.com/games/14259168147) | 2,412 | Sports & Racing |
| 24 | [Ragdoll Reality 🩸](https://www.roblox.com/games/127932298993998) | 27,235 | Simulation |
| 25 | [Bug Evolution [🕷️]](https://www.roblox.com/games/70650894743738) | 10,145 | Survival |

## Up-and-Coming

Retrieved UTC: 2026-10-29T06:40:18.627775+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=up-and-coming&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[👥 Multiplayer] Ragdoll Playground](https://www.roblox.com/games/106521346673466) | 5,144 | Simulation |
| 2 | [DONT SPLASH](https://www.roblox.com/games/119958473240233) | 54,519 | Obby & Platformer |
| 3 | [Bug Evolution [🕷️]](https://www.roblox.com/games/70650894743738) | 10,145 | Survival |
| 4 | [[UPD🎃] BRASS HELL [INCREMENTAL]](https://www.roblox.com/games/104347694974983) | 3,006 | Simulation |
| 5 | [[🎃] Realistic Ragdoll Engine 🩸](https://www.roblox.com/games/81230874545623) | 17,185 | Simulation |
| 6 | [📸 Say Cheese! [STORY]](https://www.roblox.com/games/100453542816833) | 6,640 | Adventure |
| 7 | [The Hollow](https://www.roblox.com/games/116463962153167) | 32,951 | Entertainment |
| 8 | [FATHOM [SOON]](https://www.roblox.com/games/106632886527873) | 2,879 | Survival |
| 9 | [Criminal Simulator 💰 [ALPHA]](https://www.roblox.com/games/83048653078891) | 6,550 | Simulation |
| 10 | [🧸 My Small Business](https://www.roblox.com/games/136468592163527) | 21,906 | Simulation |
| 11 | [roll the world 🌎](https://www.roblox.com/games/97342490021056) | 3,918 | Simulation |
| 12 | [[🎃] 7 Days as a Pet](https://www.roblox.com/games/120130810954904) | 2,948 | Survival |
| 13 | [Ragdoll Fight [NEW]](https://www.roblox.com/games/126517280272546) | 2,725 | Action |
| 14 | [A Long Flight [SANDBOX] ](https://www.roblox.com/games/129631837832236) | 6,131 | Survival |
| 15 | [Flying Tesla Roadster](https://www.roblox.com/games/117359020342229) | 2,890 | Simulation |
| 16 | [Night Rider 🏍️ [TESTING]](https://www.roblox.com/games/71335623205843) | 6,424 | Simulation |
| 17 | [Game Of Life](https://www.roblox.com/games/85776559327018) | 2,385 | Strategy |
| 18 | [[🩸PVP🩸] Realistic Ragdoll Playground 💥](https://www.roblox.com/games/75673503074101) | 4,870 | Simulation |
| 19 | [REALISTIC HOME DEFENSE](https://www.roblox.com/games/105527962898452) | 1,882 | Shooter |
| 20 | [Ragdoll Wars!](https://www.roblox.com/games/123701727018513) | 2,447 | Action |
| 21 | [[CARD PACKS!] RHL HOCKEY](https://www.roblox.com/games/76996860514330) | 161 | Sports & Racing |
| 22 | [[🌍UPD] +1 Anime Eyes](https://www.roblox.com/games/97617452700163) | 17,353 | Simulation |
| 23 | [[🎃] Grapple Strike](https://www.roblox.com/games/110974555182616) | 832 | Shooter |
| 24 | [[🎃] Bey Rivals](https://www.roblox.com/games/79726149410614) | 3,332 | Action |
| 25 | [[🎃] Drive a Cart Downhill!](https://www.roblox.com/games/88286531172202) | 4,993 | Obby & Platformer |

## Top Playing Now

Retrieved UTC: 2026-10-29T06:40:19.094574+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=top-playing-now&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [Steal An Egg](https://www.roblox.com/games/107778070777162) | 878,166 | Simulation |
| 2 | [Murder Mystery 2](https://www.roblox.com/games/142823291) | 343,221 | Survival |
| 3 | [[💀] Steal a Brainrot](https://www.roblox.com/games/109983668079237) | 237,516 | Simulation |
| 4 | [Brookhaven 🏡RP](https://www.roblox.com/games/4924922222) | 226,708 | Roleplay & Avatar Sim |
| 5 | [[🎃] Adopt Me!](https://www.roblox.com/games/920587237) | 130,177 | Roleplay & Avatar Sim |
| 6 | [99 Nights in the Forest 🔦](https://www.roblox.com/games/79546208627805) | 125,288 | Survival |
| 7 | [Blox Fruits](https://www.roblox.com/games/2753915549) | 108,397 | RPG |
| 8 | [Break and Steal an Egg](https://www.roblox.com/games/114326934417838) | 94,724 | Simulation |
| 9 | [[🎃] RIVALS](https://www.roblox.com/games/17625359962) | 90,441 | Shooter |
| 10 | [[🎃UPD] Fish It! 🐟](https://www.roblox.com/games/121864768012064) | 63,816 | Simulation |
| 11 | [[🎃] Anime Dice](https://www.roblox.com/games/113290951185459) | 63,502 | Simulation |
| 12 | [[HIRED KILLER] Jujutsu Shenanigans](https://www.roblox.com/games/9391468976) | 58,013 | Action |
| 13 | [🎉 [PSX] Pet Simulator 99! 🐾](https://www.roblox.com/games/8737899170) | 57,064 | Simulation |
| 14 | [DONT SPLASH](https://www.roblox.com/games/119958473240233) | 54,519 | Obby & Platformer |
| 15 | [[🎃] Throw Food For Animals](https://www.roblox.com/games/120219252362013) | 52,943 | Simulation |
| 16 | [[BUTCHER x 🎃] Violence District](https://www.roblox.com/games/93978595733734) | 49,715 | Survival |
| 17 | [🎃 Dandy's World [ALPHA]](https://www.roblox.com/games/16116270224) | 48,217 | Survival |
| 18 | [The Strongest Battlegrounds](https://www.roblox.com/games/10449761463) | 42,842 | Action |
| 19 | [Fisch 👻 [HORSEMAN]](https://www.roblox.com/games/16732694052) | 42,093 | Simulation |
| 20 | [[🤹APRIL FOOL'S🤡] Anime Adventures](https://www.roblox.com/games/8304191830) | 40,658 | Strategy |
| 21 | [[🎃HLWN] Evade ](https://www.roblox.com/games/9872472334) | 39,674 | Survival |
| 22 | [[🎃]Climb For Animals Eggs🥚](https://www.roblox.com/games/85738654635245) | 36,047 | Simulation |
| 23 | [Catalog Avatar Creator](https://www.roblox.com/games/7041939546) | 35,361 | Shopping |
| 24 | [[👻] Tap Simulator REBORN](https://www.roblox.com/games/72858262610964) | 35,011 | Simulation |
| 25 | [[🎃 NEW QUEST] Dress To Impress](https://www.roblox.com/games/15101393044) | 34,758 | Roleplay & Avatar Sim |

## Fun with Friends

Retrieved UTC: 2026-10-29T06:40:19.658815+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=fun-with-friends&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [Fart Together [1-4 PLAYER OBBY] 💨](https://www.roblox.com/games/100047964036957) | 4,042 | Obby & Platformer |
| 2 | [3008 [2.75]](https://www.roblox.com/games/2768379856) | 13,606 | Survival |
| 3 | [[🎃] Choose the Stronger Anime!](https://www.roblox.com/games/111801263516291) | 1,873 | Party & Casual |
| 4 | [🎃 Da Hood](https://www.roblox.com/games/2788229376) | 1,573 | Action |
| 5 | [[🎃UPD] Bubble Gum Simulator INFINITY](https://www.roblox.com/games/85896571713843) | 10,051 | Simulation |
| 6 | [[MTC] Multicrew Tank Combat](https://www.roblox.com/games/95721658376580) | 967 | Action |
| 7 | [something evil will happen](https://www.roblox.com/games/16991287194) | 1,335 | Survival |
| 8 | [Unseen Liminality](https://www.roblox.com/games/82797688803922) | 1,725 | Adventure |
| 9 | [[CIVIL WAR] Hide From The Hulk](https://www.roblox.com/games/128913244126628) | 2,028 | Survival |
| 10 | [Murder Mystery 2](https://www.roblox.com/games/142823291) | 343,221 | Survival |
| 11 | [[🎃] Prospecting! 💎](https://www.roblox.com/games/129827112113663) | 3,476 | Simulation |
| 12 | [Football Fusion 3](https://www.roblox.com/games/82866880824588) | 991 | Sports & Racing |
| 13 | [Fling Things and People](https://www.roblox.com/games/6961824067) | 25,316 | Simulation |
| 14 | [[🎃] Criminality](https://www.roblox.com/games/4588604953) | 1,403 | Action |
| 15 | [Brookhaven 🏡RP](https://www.roblox.com/games/4924922222) | 226,708 | Roleplay & Avatar Sim |
| 16 | [🎃 Steal Or Die [NEW MAP!🔥]](https://www.roblox.com/games/119925538689885) | 3,387 | Survival |
| 17 | [Cat Battles 🐾](https://www.roblox.com/games/130906410042392) | 11,005 | Action |
| 18 | [LifeTogether 🏠 RP [FAMILIES]](https://www.roblox.com/games/13967668166) | 11,552 | Roleplay & Avatar Sim |
| 19 | [Finish The Word! [ SUMMER ]](https://www.roblox.com/games/91704854174760) | 3,165 | Puzzle |
| 20 | [Heroes Battlegrounds](https://www.roblox.com/games/13076380114) | 2,488 | Action |
| 21 | [Warrior Cats: Ultimate Edition](https://www.roblox.com/games/3663340706) | 3,269 | Roleplay & Avatar Sim |
| 22 | [[🌌 QOL] Azure Latch](https://www.roblox.com/games/94647229517154) | 3,300 | Sports & Racing |
| 23 | [Regretevator [ ELEVATOR SIMULATOR ]](https://www.roblox.com/games/4972273297) | 1,110 | Party & Casual |
| 24 | [[🎃] Baddies 💅](https://www.roblox.com/games/11158043705) | 3,043 | Action |
| 25 | [HUSH: They can hear. (BETA)](https://www.roblox.com/games/133927229860262) | 4,050 | Action |

## Top Revisited

Retrieved UTC: 2026-10-29T06:40:20.147800+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=top-revisited&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🤹APRIL FOOL'S🤡] Anime Adventures](https://www.roblox.com/games/8304191830) | 40,658 | Strategy |
| 2 | [[🎃HALLOWEEN PT 3] Grand Piece Online](https://www.roblox.com/games/1730877806) | 11,057 | RPG |
| 3 | [[🌙] Anime Expeditions ](https://www.roblox.com/games/84515722934860) | 4,473 | Strategy |
| 4 | [[🌌 QOL] Azure Latch](https://www.roblox.com/games/94647229517154) | 3,298 | Sports & Racing |
| 5 | [[HIRED KILLER] Jujutsu Shenanigans](https://www.roblox.com/games/9391468976) | 58,013 | Action |
| 6 | [(ANNIVERSARY) Outcome Memories v0.2](https://www.roblox.com/games/14608970270) | 2,521 | Survival |
| 7 | [[🎃] Bloodlines](https://www.roblox.com/games/5571328985) | 3,495 | RPG |
| 8 | [[🎃] Merge Shop](https://www.roblox.com/games/120841752776030) | 1,087 | Puzzle |
| 9 | [🎃 Dandy's World [ALPHA]](https://www.roblox.com/games/16116270224) | 48,217 | Survival |
| 10 | [ABA](https://www.roblox.com/games/1458767429) | 8,106 | Action |
| 11 | [🎃👻 Wild Horse Islands](https://www.roblox.com/games/6989310863) | 1,845 | Roleplay & Avatar Sim |
| 12 | [Grave/Digger](https://www.roblox.com/games/18259975825) | 838 | Shooter |
| 13 | [Greenville RP (🦇HALLOWEEN EVENT + LIMITED CARS!) ](https://www.roblox.com/games/891852901) | 3,663 | Roleplay & Avatar Sim |
| 14 | [Sol's RNG [ Radiant Forest🌙]](https://www.roblox.com/games/15532962292) | 31,869 | Simulation |
| 15 | [Idle Mafia Game](https://www.roblox.com/games/73897506680154) | 3,073 | Simulation |
| 16 | [Dungeon Quest Reborn](https://www.roblox.com/games/77649408247578) | 2,569 | RPG |
| 17 | [🎃HALLOWEEN / Tower Defense X: BETA](https://www.roblox.com/games/9503261072) | 4,879 | Strategy |
| 18 | [Blackhawk Rescue Mission 5](https://www.roblox.com/games/2916899287) | 6,961 | Action |
| 19 | [🎃 Creatures of Sonaria 🍬 Survive Kaiju Animals](https://www.roblox.com/games/5233782396) | 11,584 | Roleplay & Avatar Sim |
| 20 | [[UPDATE] Cursed Tank Simulator【HOLD THE LINE】](https://www.roblox.com/games/6608498361) | 520 | Action |
| 21 | [[🎃] Adopt Me!](https://www.roblox.com/games/920587237) | 130,308 | Roleplay & Avatar Sim |
| 22 | [Fisch 👻 [HORSEMAN]](https://www.roblox.com/games/16732694052) | 42,093 | Simulation |
| 23 | [Tower Heroes [UPD] 🎃 ](https://www.roblox.com/games/4646477729) | 1,278 | Strategy |
| 24 | [Bee Swarm Simulator](https://www.roblox.com/games/1537690962) | 29,336 | Simulation |
| 25 | [[BUTCHER x 🎃] Violence District](https://www.roblox.com/games/93978595733734) | 49,715 | Survival |

## Trending in RPG

Retrieved UTC: 2026-10-29T06:40:20.515742+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-rpg&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🎃HALLOWEEN PT 3] Grand Piece Online](https://www.roblox.com/games/1730877806) | 11,080 | RPG |
| 2 | [[🎃] Bloodlines](https://www.roblox.com/games/5571328985) | 3,495 | RPG |
| 3 | [Attack on Titan Revolution](https://www.roblox.com/games/13379208636) | 16,613 | RPG |
| 4 | [🎃 The Forge [Guilds]](https://www.roblox.com/games/76558904092080) | 7,265 | RPG |
| 5 | [An Average Campaign [Alpha v0.5.2]](https://www.roblox.com/games/80734098185936) | 2,449 | RPG |
| 6 | [SLAYER [2X EXP]](https://www.roblox.com/games/134190081223854) | 1,518 | RPG |
| 7 | [[🎃EVENT] Anime Dimensions Simulator](https://www.roblox.com/games/6938803436) | 5,757 | RPG |
| 8 | [[🎃HALLOWEEN] Jujutsu Infinite](https://www.roblox.com/games/10450270085) | 2,038 | RPG |
| 9 | [[🎃 HALLOWEEN ] Jujutsu Zero](https://www.roblox.com/games/128451689942376) | 5,216 | RPG |
| 10 | [[FUSION] Dragon Soul / Anime MMO 🐲](https://www.roblox.com/games/8246874626) | 2,635 | RPG |
| 11 | [[🎃MULTIPLAYER] Start Your Blue Lock Career!](https://www.roblox.com/games/138460405368255) | 1,636 | RPG |
| 12 | [Gladiator Life](https://www.roblox.com/games/136567192786299) | 602 | RPG |
| 13 | [[🌊BEACH] Poly Loot⚔️](https://www.roblox.com/games/124032631078772) | 1,939 | RPG |
| 14 | [[🎃] Adventure Time RPG](https://www.roblox.com/games/118915268278945) | 1,906 | RPG |
| 15 | [Martial Arts World [IMMORTAL REALM]](https://www.roblox.com/games/81839945715364) | 1,049 | RPG |
| 16 | [Blox Fruits](https://www.roblox.com/games/2753915549) | 108,397 | RPG |
| 17 | [Slayers 2](https://www.roblox.com/games/16205713724) | 9,508 | RPG |
| 18 | [Dungeon Quest Reborn](https://www.roblox.com/games/77649408247578) | 2,569 | RPG |
| 19 | [[🎃] Dragon Adventures 🐉](https://www.roblox.com/games/3475397644) | 6,645 | RPG |
| 20 | [🎃 Your Bizarre Adventure 🎃](https://www.roblox.com/games/2809202155) | 6,616 | RPG |
| 21 | [Anime Zero [POTENTIAL 🌟]](https://www.roblox.com/games/114574503491412) | 4,269 | RPG |
| 22 | [Pixel Lineage [🎃Spear Class + Dragon Race]](https://www.roblox.com/games/126256942507957) | 2,420 | RPG |
| 23 | [[SPOOKY🎃] Pixel Blade](https://www.roblox.com/games/18172550962) | 2,441 | RPG |
| 24 | [[🧙‍♀️🔮] A Universal Time 6.3](https://www.roblox.com/games/5130598377) | 1,467 | RPG |
| 25 | [[HALLOWEEN] Dragon Generations](https://www.roblox.com/games/4195834406) | 2,486 | RPG |

## Trending in Sports & Racing

Retrieved UTC: 2026-10-29T06:40:20.882668+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-sports-and-racing&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[EVENT🎃] Racket Rivals ](https://www.roblox.com/games/90906407195271) | 8,972 | Sports & Racing |
| 2 | [[🎃]🏀Basketball Legends🏀](https://www.roblox.com/games/14259168147) | 2,429 | Sports & Racing |
| 3 | [KartX Racing [HALLOWEEN!]](https://www.roblox.com/games/80436333294247) | 1,200 | Sports & Racing |
| 4 | [[CARD PACKS!] RHL HOCKEY](https://www.roblox.com/games/76996860514330) | 161 | Sports & Racing |
| 5 | [Pixel Basketball](https://www.roblox.com/games/140510877927109) | 1,107 | Sports & Racing |
| 6 | [🎃 Street Soccer Pro](https://www.roblox.com/games/119242658671952) | 6,961 | Sports & Racing |
| 7 | [[⚽] Become A Striker](https://www.roblox.com/games/95595934595844) | 1,359 | Sports & Racing |
| 8 | [Precise Basketball (Stress Test 2) ](https://www.roblox.com/games/131859748668706) | 542 | Sports & Racing |
| 9 | [[🧪 CHEMISTRY] Build A Striker ⚽](https://www.roblox.com/games/98256320592611) | 1,570 | Sports & Racing |
| 10 | [NBA: Heroes 🏀 [JOKIĆ🌟]](https://www.roblox.com/games/126424052816775) | 1,610 | Sports & Racing |
| 11 | [Be a Soccer Manager ⚽](https://www.roblox.com/games/83948710348121) | 3,233 | Sports & Racing |
| 12 | [[UPD] Volleyball Legends](https://www.roblox.com/games/73956553001240) | 27,288 | Sports & Racing |
| 13 | [Illegal Soccer](https://www.roblox.com/games/126987974021910) | 22,620 | Sports & Racing |
| 14 | [[🌌 QOL] Azure Latch](https://www.roblox.com/games/94647229517154) | 3,300 | Sports & Racing |
| 15 | [[🎃] Turbo Soccer : Beta 1.0](https://www.roblox.com/games/101880234193261) | 5,204 | Sports & Racing |
| 16 | [[🥷NINJA🍥] Basketball: Zero](https://www.roblox.com/games/130739873848552) | 4,491 | Sports & Racing |
| 17 | [[UPD] 8 Ball Duels](https://www.roblox.com/games/116921506811323) | 3,171 | Sports & Racing |
| 18 | [[🎃CUSTOMIZATION+] Skate Tree](https://www.roblox.com/games/75885533927852) | 2,740 | Sports & Racing |
| 19 | [[QOL] Blue Lock: Rivals](https://www.roblox.com/games/18668065416) | 6,054 | Sports & Racing |
| 20 | [[DUELS] Rally Panic! [2 PLAYER RALLY]](https://www.roblox.com/games/138572313449154) | 1,450 | Sports & Racing |
| 21 | [[🎃EVENT] NFL Universe Football](https://www.roblox.com/games/2338325648) | 3,079 | Sports & Racing |
| 22 | [Catastrophic Horse Racing 🎃](https://www.roblox.com/games/109917531711176) | 314 | Sports & Racing |
| 23 | [[Huge UPD] Build A Hockey Team!](https://www.roblox.com/games/124092665538078) | 84 | Sports & Racing |
| 24 | [[🎃] Soccer: Touch Football](https://www.roblox.com/games/16447934574) | 1,484 | Sports & Racing |
| 25 | [Realistic Street Soccer](https://www.roblox.com/games/14315258385) | 6,026 | Sports & Racing |

## Trending in Shooter

Retrieved UTC: 2026-10-29T06:40:21.246608+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-shooter&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🎃] Murder Duels](https://www.roblox.com/games/120851538706364) | 10,266 | Shooter |
| 2 | [🔥Hypershot](https://www.roblox.com/games/17516596118) | 15,054 | Shooter |
| 3 | [REALISTIC HOME DEFENSE](https://www.roblox.com/games/105527962898452) | 1,882 | Shooter |
| 4 | [TTK Testing 🎃 [NEW AR15]](https://www.roblox.com/games/120189115846709) | 1,663 | Shooter |
| 5 | [Guts & Blackpowder](https://www.roblox.com/games/12334109280) | 4,292 | Shooter |
| 6 | [Vantage](https://www.roblox.com/games/9818210203) | 968 | Shooter |
| 7 | [[🎃] Grapple Strike](https://www.roblox.com/games/110974555182616) | 832 | Shooter |
| 8 | [ENTRENCHED 🥀[🎖️SUBCLASSES🎖️]](https://www.roblox.com/games/3678761576) | 2,232 | Shooter |
| 9 | [Ground War](https://www.roblox.com/games/118367369949006) | 3,188 | Shooter |
| 10 | [[🎃PASS] Deagle Arena](https://www.roblox.com/games/84556640895285) | 9,210 | Shooter |
| 11 | [[🎃] R1 Battle Royale](https://www.roblox.com/games/114690486941238) | 678 | Shooter |
| 12 | [[v1.4] Scoped FPS 🎯](https://www.roblox.com/games/93466613073564) | 1,347 | Shooter |
| 13 | [[1vs1] One Shot](https://www.roblox.com/games/111600158364583) | 577 | Shooter |
| 14 | [The Undead Frontline](https://www.roblox.com/games/123388221240053) | 1,040 | Shooter |
| 15 | [[🎃] RIVALS](https://www.roblox.com/games/17625359962) | 90,441 | Shooter |
| 16 | [[🎃Event] Sniper Arena](https://www.roblox.com/games/122446657157717) | 13,652 | Shooter |
| 17 | [[Infection!] Phantom Forces](https://www.roblox.com/games/292439477) | 1,435 | Shooter |
| 18 | [[ZOMBIES!] BloxStrike](https://www.roblox.com/games/114234929420007) | 11,269 | Shooter |
| 19 | [Tribes 3v3](https://www.roblox.com/games/72169370437173) | 5,007 | Shooter |
| 20 | [Arsenal](https://www.roblox.com/games/286090429) | 1,624 | Shooter |
| 21 | [Cold War [VIETNAM]](https://www.roblox.com/games/13687899540) | 2,228 | Shooter |
| 22 | [[🎃] KNIFE DUELS](https://www.roblox.com/games/112731528776884) | 7,329 | Shooter |
| 23 | [[RANKED] SNIPER DUELS](https://www.roblox.com/games/109397169461300) | 1,944 | Shooter |
| 24 | [Examination](https://www.roblox.com/games/10165583746) | 1,772 | Shooter |
| 25 | [Grave/Digger](https://www.roblox.com/games/18259975825) | 838 | Shooter |

## Trending in Action

Retrieved UTC: 2026-10-29T06:40:21.623512+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-action&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[HIRED KILLER] Jujutsu Shenanigans](https://www.roblox.com/games/9391468976) | 58,013 | Action |
| 2 | [The Strongest Battlegrounds](https://www.roblox.com/games/10449761463) | 42,842 | Action |
| 3 | [HUSH: They can hear. (BETA)](https://www.roblox.com/games/133927229860262) | 4,081 | Action |
| 4 | [Cat Battles 🐾](https://www.roblox.com/games/130906410042392) | 11,164 | Action |
| 5 | [[🎃] +1 Upgrade Per Kill](https://www.roblox.com/games/113273588963037) | 7,829 | Action |
| 6 | [[🎃] Bey Rivals](https://www.roblox.com/games/79726149410614) | 3,322 | Action |
| 7 | [[🎃] UNDERTALE Fight!](https://www.roblox.com/games/90611980824716) | 2,794 | Action |
| 8 | [[UPDATE👻] Slap Battles👏](https://www.roblox.com/games/6403373529) | 3,986 | Action |
| 9 | [Ragdoll Fight [NEW]](https://www.roblox.com/games/126517280272546) | 2,725 | Action |
| 10 | [[AKUMA] untitled boxing game🥊](https://www.roblox.com/games/13621938427) | 8,770 | Action |
| 11 | [War of the Worlds](https://www.roblox.com/games/84987799649901) | 1,763 | Action |
| 12 | [[🎃DUELS] Murderers VS Sheriffs](https://www.roblox.com/games/135856908115931) | 14,570 | Action |
| 13 | [Superhero Arena](https://www.roblox.com/games/78710221869926) | 9,651 | Action |
| 14 | [[FIX] Portal Sandbox](https://www.roblox.com/games/75108253383447) | 1,901 | Action |
| 15 | [[✍️]DRAW SPELLS MAGIC ARENA](https://www.roblox.com/games/113587997633832) | 1,621 | Action |
| 16 | [🍀 Tower Of Luck [1.8]](https://www.roblox.com/games/137183712266194) | 4,384 | Action |
| 17 | [bridger: WESTERN (🎃HALLOWEEN ) ](https://www.roblox.com/games/99449877692519) | 2,137 | Action |
| 18 | [[🎃] Urban Reload](https://www.roblox.com/games/84448037861644) | 4,300 | Action |
| 19 | [Wanted [🎃UPDATE]](https://www.roblox.com/games/14438406081) | 4,720 | Action |
| 20 | [[RANKED] Ragdoll Sword Battles](https://www.roblox.com/games/98357644168592) | 511 | Action |
| 21 | [[🎃PART 2] BedWars](https://www.roblox.com/games/6872265039) | 11,511 | Action |
| 22 | [[Pt. 4 🎃] Huss Valley](https://www.roblox.com/games/107535308163741) | 20,094 | Action |
| 23 | [ABA](https://www.roblox.com/games/1458767429) | 8,168 | Action |
| 24 | [Blackhawk Rescue Mission 5](https://www.roblox.com/games/2916899287) | 6,961 | Action |
| 25 | [Blade Ball](https://www.roblox.com/games/13772394625) | 9,457 | Action |

## Trending in Entertainment

Retrieved UTC: 2026-10-29T06:40:21.995937+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-entertainment&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [The Hollow](https://www.roblox.com/games/116463962153167) | 32,951 | Entertainment |
| 2 | [🎥My Movie](https://www.roblox.com/games/13600218266) | 4,955 | Entertainment |
| 3 | [better discovery](https://www.roblox.com/games/15317947079) | 15 | Entertainment |
| 4 | [[🎃] Visual Pianos 🎹](https://www.roblox.com/games/5593470048) | 132 | Entertainment |
| 5 | [I WANNA RUN AWAY! ](https://www.roblox.com/games/92056615686999) | 349 | Entertainment |
| 6 | [[🎶] Incredible Blox](https://www.roblox.com/games/125790795579287) | 428 | Entertainment |
| 7 | [Digital Piano 🎹](https://www.roblox.com/games/8848607186) | 102 | Entertainment |
| 8 | [Magic Piano](https://www.roblox.com/games/71278628540517) | 274 | Entertainment |
| 9 | [[ANALOG HORROR MEME] Luuynix's Animations](https://www.roblox.com/games/77301670644441) | 224 | Entertainment |
| 10 | [[HIT-BOY SEASON🎵🎧 ] Beat Battle](https://www.roblox.com/games/75605211243454) | 128 | Entertainment |
| 11 | [[1996 📼] Literally SPRUNKI 🎶](https://www.roblox.com/games/129172085363202) | 682 | Entertainment |
| 12 | [Roblox Replay](https://www.roblox.com/games/127283002506746) | 51 | Entertainment |
| 13 | [BeatTok! ](https://www.roblox.com/games/135067374368271) | 31 | Entertainment |
| 14 | [[🎶] ClickBeats](https://www.roblox.com/games/100363325836588) | 48 | Entertainment |
| 15 | [[Ken Carson] The Block](https://www.roblox.com/games/95047916580305) | 25 | Entertainment |
| 16 | [Real cinema movies](https://www.roblox.com/games/70934524238218) | 298 | Entertainment |
| 17 | [Piano Music Sheet Practice](https://www.roblox.com/games/7564300794) | 72 | Entertainment |
| 18 | [Street Beats 💿](https://www.roblox.com/games/125756097576326) | 45 | Entertainment |
| 19 | [🌟 Free Boombox/Radio 🌟](https://www.roblox.com/games/6116002492) | 166 | Entertainment |
| 20 | [Virtual Band 🎸](https://www.roblox.com/games/129922655622659) | 75 | Entertainment |
| 21 | [Clip It 😂🎬👗](https://www.roblox.com/games/11765402359) | 2,363 | Entertainment |
| 22 | [[🎵CUSTOM SERVERS] Sing It! Karaoke Battles [VC🎤]](https://www.roblox.com/games/15550215902) | 1,271 | Entertainment |
| 23 | [Piano Rhythm Tiles](https://www.roblox.com/games/101999883467300) | 1,047 | Entertainment |
| 24 | [👁️Invincible Edit Test](https://www.roblox.com/games/73684979946677) | 617 | Entertainment |
| 25 | [[Looping The Rooms] R6 Animations](https://www.roblox.com/games/74794684871990) | 395 | Entertainment |

## Trending in Adventure

Retrieved UTC: 2026-10-29T06:40:22.354660+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-adventure&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [🍂🎃 Clean all the Leaves](https://www.roblox.com/games/92637789841354) | 6,430 | Adventure |
| 2 | [[👻EVENT] Dead Rails ](https://www.roblox.com/games/116495829188952) | 14,327 | Adventure |
| 3 | [PINKIE PROMISE [HORROR]](https://www.roblox.com/games/75815532269840) | 4,546 | Adventure |
| 4 | [NexRide [DIRTBIKES🚲]](https://www.roblox.com/games/111963209595404) | 1,200 | Adventure |
| 5 | [SCROOMS 🍄[UNDERGARDEN]](https://www.roblox.com/games/97927337336367) | 2,001 | Adventure |
| 6 | [[UPD] Something is Wrong With My Dog...](https://www.roblox.com/games/133409496563091) | 3,403 | Adventure |
| 7 | [Oregon Trail [new!]](https://www.roblox.com/games/124172969655058) | 1,349 | Adventure |
| 8 | [a dusty trip [🎃SHOP]](https://www.roblox.com/games/16389395869) | 8,330 | Adventure |
| 9 | [[🎃] Omni Heroes](https://www.roblox.com/games/132258949588994) | 2,047 | Adventure |
| 10 | [Be a Pirate](https://www.roblox.com/games/78265060714011) | 1,929 | Adventure |
| 11 | [📦💗 PACKED WITH CARE 💗📦 [CHAPTER ONE]](https://www.roblox.com/games/75838368725277) | 344 | Adventure |
| 12 | [Motel Maniac [HORROR]](https://www.roblox.com/games/89544555099898) | 1,361 | Adventure |
| 13 | [A Broken Dream](https://www.roblox.com/games/96775630583143) | 978 | Adventure |
| 14 | [Prove Your Innocence!](https://www.roblox.com/games/72546560435943) | 741 | Adventure |
| 15 | [PARANORMAL [HALLOWEEN]](https://www.roblox.com/games/16426359665) | 176 | Adventure |
| 16 | [DEAD SHORE](https://www.roblox.com/games/134600002153324) | 516 | Adventure |
| 17 | [[🏰] Restore The World](https://www.roblox.com/games/114892422612385) | 454 | Adventure |
| 18 | [[🎃] Route 06](https://www.roblox.com/games/92141204718989) | 815 | Adventure |
| 19 | [PARKOUR Reborn ](https://www.roblox.com/games/11639495622) | 113 | Adventure |
| 20 | [[PETS] Clean The Library 📖 ](https://www.roblox.com/games/109881277752094) | 696 | Adventure |
| 21 | [Dreamality [SKY STATION🚆]](https://www.roblox.com/games/88127769676091) | 559 | Adventure |
| 22 | [🚩Expedition Antarctica](https://www.roblox.com/games/2693023319) | 1,713 | Adventure |
| 23 | [Chiikawa Adventure (Demo)](https://www.roblox.com/games/73057312598421) | 708 | Adventure |
| 24 | [Evomon[S3 TRADE]](https://www.roblox.com/games/134381727982611) | 2,856 | Adventure |
| 25 | [A desrt [SANDBOX]](https://www.roblox.com/games/107467295209358) | 4,564 | Adventure |

## Trending in Obby & Platformer

Retrieved UTC: 2026-10-29T06:40:22.736853+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-obby-and-platformer&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🎃] Drive a Cart Downhill!](https://www.roblox.com/games/88286531172202) | 4,993 | Obby & Platformer |
| 2 | [Fart Together [1-4 PLAYER OBBY] 💨](https://www.roblox.com/games/100047964036957) | 4,042 | Obby & Platformer |
| 3 | [[🎃]Fart With Your Friends! [HALLOWEEN EVENT]](https://www.roblox.com/games/98875597274178) | 1,074 | Obby & Platformer |
| 4 | [Dash World [PLATFORMER]](https://www.roblox.com/games/80607040330429) | 1,193 | Obby & Platformer |
| 5 | [BEAT BOUNCE 🎶 (GEOMETRY DASH)](https://www.roblox.com/games/15598056478) | 1,196 | Obby & Platformer |
| 6 | [[🎃] Speed Run 4](https://www.roblox.com/games/183364845) | 418 | Obby & Platformer |
| 7 | [[NEW WORLDS] Gil's Big Flop [Rage Game]](https://www.roblox.com/games/138177438616789) | 602 | Obby & Platformer |
| 8 | [Bubu & Dudu Obby 🐼🐻  [2 Player Obby]](https://www.roblox.com/games/127211126316775) | 760 | Obby & Platformer |
| 9 | [Bobsled Ride Down a Mountainside](https://www.roblox.com/games/72317248326994) | 1,669 | Obby & Platformer |
| 10 | [[☀️🌴UPDATE] ASMR Tower](https://www.roblox.com/games/111363135577981) | 835 | Obby & Platformer |
| 11 | [Chained Together [2-3-4-5 PLAYER]](https://www.roblox.com/games/18152595062) | 404 | Obby & Platformer |
| 12 | [Chained [2 Player Obby]](https://www.roblox.com/games/18334179599) | 638 | Obby & Platformer |
| 13 | [Fart Together](https://www.roblox.com/games/123931542300224) | 1,147 | Obby & Platformer |
| 14 | [The Eternal Abyss](https://www.roblox.com/games/15873244701) | 161 | Obby & Platformer |
| 15 | [[🎃] Bike of Hell](https://www.roblox.com/games/14943334555) | 321 | Obby & Platformer |
| 16 | [[ENNUI] Be chased by random stuff in an obby](https://www.roblox.com/games/18776823133) | 157 | Obby & Platformer |
| 17 | [surf](https://www.roblox.com/games/5315066937) | 80 | Obby & Platformer |
| 18 | [Tower of Hell](https://www.roblox.com/games/1962086868) | 22,232 | Obby & Platformer |
| 19 | [[🎃] Eternal Towers of Hell](https://www.roblox.com/games/8562822414) | 485 | Obby & Platformer |
| 20 | [[1 & 2 PLAYER] Grapple Cart Obby](https://www.roblox.com/games/117448312570314) | 1,301 | Obby & Platformer |
| 21 | [[HELL] Spiral Difficulty Chart Obby](https://www.roblox.com/games/123847390309161) | 3,818 | Obby & Platformer |
| 22 | [Together [Party Game]](https://www.roblox.com/games/13999660589) | 2,407 | Obby & Platformer |
| 23 | [Fart Obby [1-2 Player] ](https://www.roblox.com/games/119536246491870) | 639 | Obby & Platformer |
| 24 | [Carry the Glass Together! [2 Player Obby]](https://www.roblox.com/games/81734857983173) | 2,473 | Obby & Platformer |
| 25 | [[UPD] Board Of Hell](https://www.roblox.com/games/85624479560888) | 3,814 | Obby & Platformer |

## Trending in Party & Casual

Retrieved UTC: 2026-10-29T06:40:23.103631+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-party-and-casual&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[⚔️] Ink Game](https://www.roblox.com/games/99567941238278) | 8,161 | Party & Casual |
| 2 | [Build An Anime Character](https://www.roblox.com/games/124617195142196) | 2,574 | Party & Casual |
| 3 | [[🎃] Squid Game X](https://www.roblox.com/games/7554888362) | 13,815 | Party & Casual |
| 4 | [Regretevator [ ELEVATOR SIMULATOR ]](https://www.roblox.com/games/4972273297) | 1,113 | Party & Casual |
| 5 | [Make The Logo!](https://www.roblox.com/games/112232726743887) | 1,857 | Party & Casual |
| 6 | [Spelling Race](https://www.roblox.com/games/17664585395) | 908 | Party & Casual |
| 7 | [1v1 Minigame Duel](https://www.roblox.com/games/84823811089106) | 1,262 | Party & Casual |
| 8 | [[1-4 Players] Fart Raft!🌊](https://www.roblox.com/games/106837926116720) | 1,112 | Party & Casual |
| 9 | [[🎃] Truth or LIE 😈](https://www.roblox.com/games/70875514622841) | 606 | Party & Casual |
| 10 | [Wavelength! [BETA]](https://www.roblox.com/games/88932739628526) | 234 | Party & Casual |
| 11 | [Duck Duck (Tag) 🦆](https://www.roblox.com/games/135486323963203) | 1,061 | Party & Casual |
| 12 | [Trivia! Roblox Game Show [Jeopardy]](https://www.roblox.com/games/5946155382) | 278 | Party & Casual |
| 13 | [AI Judge](https://www.roblox.com/games/79454007962937) | 443 | Party & Casual |
| 14 | [[🎃] Wacky Games](https://www.roblox.com/games/73575643952083) | 1,361 | Party & Casual |
| 15 | [[UPD] Blind Shot](https://www.roblox.com/games/118614517739521) | 112 | Party & Casual |
| 16 | [[🎃] Ball VS Ball](https://www.roblox.com/games/96510596525082) | 11,692 | Party & Casual |
| 17 | [🎃 Timebomb Duels [Alpha]](https://www.roblox.com/games/11379739543) | 9,352 | Party & Casual |
| 18 | [[🎃] Choose the Stronger Anime!](https://www.roblox.com/games/111801263516291) | 1,860 | Party & Casual |
| 19 | [[🎃] Epic Minigames](https://www.roblox.com/games/277751860) | 798 | Party & Casual |
| 20 | [[ANIMALS] Rarest Answer Wins! 🧠 ](https://www.roblox.com/games/81548692127925) | 275 | Party & Casual |
| 21 | [Guess the character color](https://www.roblox.com/games/73621314943835) | 1,432 | Party & Casual |
| 22 | [Guess The Real Size!](https://www.roblox.com/games/103168011197605) | 521 | Party & Casual |
| 23 | [Total Roblox Drama](https://www.roblox.com/games/4889315193) | 814 | Party & Casual |
| 24 | [[🎨] Hide In Pixels](https://www.roblox.com/games/97572766830918) | 1,180 | Party & Casual |
| 25 | [[🎃] 50 Player BINGO!](https://www.roblox.com/games/131479356121251) | 1,838 | Party & Casual |

## Trending in Puzzle

Retrieved UTC: 2026-10-29T06:40:23.497280+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-puzzle&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [Last Letter 💬](https://www.roblox.com/games/129866685202296) | 424 | Puzzle |
| 2 | [🤔Hot or Cold: Guess the Word!](https://www.roblox.com/games/100079017940927) | 118 | Puzzle |
| 3 | [Word Bomb](https://www.roblox.com/games/2653064683) | 78 | Puzzle |
| 4 | [Unscrew It! - 3D Screw Puzzle](https://www.roblox.com/games/109844970270991) | 677 | Puzzle |
| 5 | [🍉 Watermelon GO! [2.0] [Fruit Game]](https://www.roblox.com/games/14970015233) | 115 | Puzzle |
| 6 | [IQ Test 🧠](https://www.roblox.com/games/11782774748) | 2,689 | Puzzle |
| 7 | [[🎃] Wordie🧩](https://www.roblox.com/games/17262338236) | 126 | Puzzle |
| 8 | [Doodle Balls! ❤️](https://www.roblox.com/games/135964797750692) | 80 | Puzzle |
| 9 | [easiest game ever!](https://www.roblox.com/games/16057679366) | 258 | Puzzle |
| 10 | [[🎃🦆] Detective Duck](https://www.roblox.com/games/131572543049913) | 327 | Puzzle |
| 11 | [[NEW MAPS] Clean the Anime Figures](https://www.roblox.com/games/126715872727401) | 252 | Puzzle |
| 12 | [STOP! Word Duel](https://www.roblox.com/games/126325864277234) | 1,259 | Puzzle |
| 13 | [Linglox](https://www.roblox.com/games/18596298095) | 47 | Puzzle |
| 14 | [MONOCHROME🎃](https://www.roblox.com/games/134208374070897) | 2,223 | Puzzle |
| 15 | [Finish The Word! [ SUMMER ]](https://www.roblox.com/games/91704854174760) | 3,165 | Puzzle |
| 16 | [bLockerman's Minesweeper](https://www.roblox.com/games/7871169780) | 1,078 | Puzzle |
| 17 | [[🎃] Clean Everything](https://www.roblox.com/games/140576663170542) | 3,655 | Puzzle |
| 18 | [[🎃] Merge Shop](https://www.roblox.com/games/120841752776030) | 1,087 | Puzzle |
| 19 | [[🧠] Catdoku](https://www.roblox.com/games/139705352041000) | 610 | Puzzle |
| 20 | [THE CONE](https://www.roblox.com/games/127836473568791) | 418 | Puzzle |
| 21 | [HUNTRESS 🕷️ [ NIGHTMARE 🎃]](https://www.roblox.com/games/104259439179020) | 520 | Puzzle |
| 22 | [[UPD]🙈🙊🙉 BOMBANANA!](https://www.roblox.com/games/93467044568807) | 544 | Puzzle |
| 23 | [[🍁] WikiRace!](https://www.roblox.com/games/109584643077945) | 177 | Puzzle |
| 24 | [[300] Kill Your Friend!](https://www.roblox.com/games/138717245952148) | 1,374 | Puzzle |
| 25 | [🔑Project: Escape Room [MULTIPLAYER]](https://www.roblox.com/games/17844293708) | 463 | Puzzle |

## Trending in Roleplay & Avatar Sim

Retrieved UTC: 2026-10-29T06:40:23.877643+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-roleplay-and-avatar-sim&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🎃 NEW QUEST] Dress To Impress](https://www.roblox.com/games/15101393044) | 34,758 | Roleplay & Avatar Sim |
| 2 | [[🏚️] Welcome to Bloxburg ](https://www.roblox.com/games/185655149) | 7,973 | Roleplay & Avatar Sim |
| 3 | [Greenville RP (🦇HALLOWEEN EVENT + LIMITED CARS!) ](https://www.roblox.com/games/891852901) | 3,721 | Roleplay & Avatar Sim |
| 4 | [🎃 Creatures of Sonaria 🍬 Survive Kaiju Animals](https://www.roblox.com/games/5233782396) | 11,584 | Roleplay & Avatar Sim |
| 5 | [Warrior Cats: Ultimate Edition](https://www.roblox.com/games/3663340706) | 3,269 | Roleplay & Avatar Sim |
| 6 | [LifeTogether 🏠 RP [FAMILIES]](https://www.roblox.com/games/13967668166) | 11,601 | Roleplay & Avatar Sim |
| 7 | [🎃 Catalog Avatar Runway](https://www.roblox.com/games/97577741629233) | 11,564 | Roleplay & Avatar Sim |
| 8 | [[🍬Trick-or-Treat]🍕Work at a Pizza Place](https://www.roblox.com/games/192800) | 2,749 | Roleplay & Avatar Sim |
| 9 | [[🎃 EVENT] San Diego Roleplay](https://www.roblox.com/games/136020512003847) | 5,381 | Roleplay & Avatar Sim |
| 10 | [[将] Shogun's Reign](https://www.roblox.com/games/106568491289620) | 2,327 | Roleplay & Avatar Sim |
| 11 | [🎃👻 Wild Horse Islands](https://www.roblox.com/games/6989310863) | 1,845 | Roleplay & Avatar Sim |
| 12 | [Makeup All Stars 💄 [🎃 THEMES] ](https://www.roblox.com/games/137225606423272) | 2,689 | Roleplay & Avatar Sim |
| 13 | [Dressmaker's Dream](https://www.roblox.com/games/120680410889596) | 1,793 | Roleplay & Avatar Sim |
| 14 | [[HALLOWEEN] Jurassic Blocky](https://www.roblox.com/games/11653088948) | 1,931 | Roleplay & Avatar Sim |
| 15 | [Apple iPad Original](https://www.roblox.com/games/133281140264583) | 1,036 | Roleplay & Avatar Sim |
| 16 | [[🎃] Adopt Me!](https://www.roblox.com/games/920587237) | 130,177 | Roleplay & Avatar Sim |
| 17 | [Brookhaven 🏡RP](https://www.roblox.com/games/4924922222) | 226,708 | Roleplay & Avatar Sim |
| 18 | [[🍂] Emergency Response: Liberty County](https://www.roblox.com/games/2534724415) | 1,739 | Roleplay & Avatar Sim |
| 19 | [Royale🎃High](https://www.roblox.com/games/735030788) | 3,580 | Roleplay & Avatar Sim |
| 20 | [Berry Avenue 🏠 RP](https://www.roblox.com/games/8481844229) | 10,674 | Roleplay & Avatar Sim |
| 21 | [[🎃] Asylum Life 🔊](https://www.roblox.com/games/132352755769957) | 3,397 | Roleplay & Avatar Sim |
| 22 | [[🎃] Dubai 🏡 RP ](https://www.roblox.com/games/122485613019196) | 6,503 | Roleplay & Avatar Sim |
| 23 | [SCP: Roleplay](https://www.roblox.com/games/5041144419) | 774 | Roleplay & Avatar Sim |
| 24 | [Dreamville 🏡 RP [Pets! 😺]](https://www.roblox.com/games/74395953411817) | 7,687 | Roleplay & Avatar Sim |
| 25 | [[🎃] Maple Hospital 🏡RP](https://www.roblox.com/games/8704997000) | 2,221 | Roleplay & Avatar Sim |

## Trending in Shopping

Retrieved UTC: 2026-10-29T06:40:24.261286+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-shopping&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [Outfit Loader Testing Place](https://www.roblox.com/games/5814304937) | 293 | Shopping |
| 2 | [StyleMe](https://www.roblox.com/games/116502367082500) | 211 | Shopping |
| 3 | [SELL YOUR OUTFIT](https://www.roblox.com/games/124239460312806) | 580 | Shopping |
| 4 | [[CATALOG🛍️] UGC Creator 🎨](https://www.roblox.com/games/112114621008524) | 180 | Shopping |
| 5 | [Catalog Avatar Builder](https://www.roblox.com/games/96707166754980) | 1,116 | Shopping |
| 6 | [FACEPAINTING! UGC CREATOR 🖌️](https://www.roblox.com/games/81505130631572) | 118 | Shopping |
| 7 | [🕺 Catalog Emote Tester](https://www.roblox.com/games/125191381984984) | 214 | Shopping |
| 8 | [[FLEX🤑] Larp Shopping 🎃🛍️](https://www.roblox.com/games/81387538570957) | 13 | Shopping |
| 9 | [🛍️ Avatar Catalog](https://www.roblox.com/games/94292962063277) | 2,472 | Shopping |
| 10 | [Avatar Maker](https://www.roblox.com/games/77187847593796) | 957 | Shopping |
| 11 | [Avatar Simulator](https://www.roblox.com/games/6934310111) | 1,864 | Shopping |
| 12 | [🛍️ Tiramisu Outfit Catalog](https://www.roblox.com/games/73136526659195) | 129 | Shopping |
| 13 | [🛍️ Catalog Avatar Outfits ](https://www.roblox.com/games/86145498709536) | 416 | Shopping |
| 14 | [Catalog Avatar Editor](https://www.roblox.com/games/112130209541489) | 294 | Shopping |
| 15 | [[ ♡ ] Avatar closet promises ](https://www.roblox.com/games/122213771295821) | 13 | Shopping |
| 16 | [Coded Clothing Mall V5 🛍️](https://www.roblox.com/games/7406897155) | 437 | Shopping |
| 17 | [[🎃] Boy Outfit Ideas](https://www.roblox.com/games/104498935626365) | 2 | Shopping |
| 18 | [KOU'S OUTFIT IDEAS](https://www.roblox.com/games/124632007764923) | 8 | Shopping |
| 19 | [[UPDATE] SELL YOUR AVATAR](https://www.roblox.com/games/102612844247090) | 77 | Shopping |
| 20 | [Glitch Avatars 2](https://www.roblox.com/games/119610250544038) | 6 | Shopping |
| 21 | [🎃 Classic Catalog](https://www.roblox.com/games/134007125647531) | 12 | Shopping |
| 22 | [[🍂]🖌️ Top Stylist](https://www.roblox.com/games/113941650792192) | 34 | Shopping |
| 23 | [letters basic outfit ideas](https://www.roblox.com/games/129347788768074) | 2 | Shopping |
| 24 | [🛍️ Shop It [Alpha v1.11]](https://www.roblox.com/games/123276525788536) | 32 | Shopping |
| 25 | [[500+ Outfits] Vanta Fits](https://www.roblox.com/games/90915890544242) | 8 | Shopping |

## Trending in Simulation

Retrieved UTC: 2026-10-29T06:40:24.727501+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-simulation&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🎃] Bike Universe](https://www.roblox.com/games/98628861455414) | 21,370 | Simulation |
| 2 | [Bee Swarm Simulator](https://www.roblox.com/games/1537690962) | 29,336 | Simulation |
| 3 | [[🎃] Kukirin Life [Testing]](https://www.roblox.com/games/122840796290491) | 12,704 | Simulation |
| 4 | [🎉 [PSX] Pet Simulator 99! 🐾](https://www.roblox.com/games/8737899170) | 57,021 | Simulation |
| 5 | [roll the world 🌎](https://www.roblox.com/games/97342490021056) | 3,918 | Simulation |
| 6 | [[👥 Multiplayer] Ragdoll Playground](https://www.roblox.com/games/106521346673466) | 5,112 | Simulation |
| 7 | [[👻] Tap Simulator REBORN](https://www.roblox.com/games/72858262610964) | 35,011 | Simulation |
| 8 | [Ragdoll Reality 🩸](https://www.roblox.com/games/127932298993998) | 27,339 | Simulation |
| 9 | [Criminal Simulator 💰 [ALPHA]](https://www.roblox.com/games/83048653078891) | 6,550 | Simulation |
| 10 | [[🎃] Ride a Dino](https://www.roblox.com/games/93523763376122) | 14,030 | Simulation |
| 11 | [Driving Empire [✨2 NEW LIMITED✨]](https://www.roblox.com/games/3351674303) | 15,479 | Simulation |
| 12 | [+1 Speed Keyboard Escape / Candy & Chocolate](https://www.roblox.com/games/95082159892680) | 18,427 | Simulation |
| 13 | [Flying Tesla Roadster](https://www.roblox.com/games/117359020342229) | 2,890 | Simulation |
| 14 | [ [🎃] Sell Lemons 🍋](https://www.roblox.com/games/79268393072444) | 4,970 | Simulation |
| 15 | [[🎃] Anime Dice](https://www.roblox.com/games/113290951185459) | 63,592 | Simulation |
| 16 | [[🎃] Fake an Egg](https://www.roblox.com/games/97289366402005) | 19,201 | Simulation |
| 17 | [🪓 Carve Wood! [The Hollow]](https://www.roblox.com/games/82712304391069) | 777 | Simulation |
| 18 | [[🎃] +1 Venom Evolution](https://www.roblox.com/games/116448925875915) | 19,534 | Simulation |
| 19 | [[🎃] Grow a Garden 🌶️](https://www.roblox.com/games/126884695634066) | 13,970 | Simulation |
| 20 | [Cook the Chicken (by slapping it)](https://www.roblox.com/games/82146707127797) | 5,674 | Simulation |
| 21 | [[🎃] 📱 Build a Phone Empire](https://www.roblox.com/games/101914705206759) | 4,446 | Simulation |
| 22 | [[🎃] Mini War](https://www.roblox.com/games/131346454575416) | 9,157 | Simulation |
| 23 | [Night Rider 🏍️ [TESTING]](https://www.roblox.com/games/71335623205843) | 6,424 | Simulation |
| 24 | [[🎃V4] Feed A Mosquito](https://www.roblox.com/games/125310131519813) | 20,027 | Simulation |
| 25 | [Feed the Fire 🔥](https://www.roblox.com/games/77993383305312) | 1,472 | Simulation |

## Trending in Strategy

Retrieved UTC: 2026-10-29T06:40:25.112598+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-strategy&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [[🤹APRIL FOOL'S🤡] Anime Adventures](https://www.roblox.com/games/8304191830) | 40,658 | Strategy |
| 2 | [[🌙 NIGHT 3] Tower Defense Simulator](https://www.roblox.com/games/3260590327) | 9,349 | Strategy |
| 3 | [RoWorld [World PvP]](https://www.roblox.com/games/137151641329864) | 10,660 | Strategy |
| 4 | [Game Of Life](https://www.roblox.com/games/85776559327018) | 2,385 | Strategy |
| 5 | [[🎃] Cameraman Tower Defense](https://www.roblox.com/games/132929771812494) | 26,989 | Strategy |
| 6 | [[🌙] Anime Expeditions ](https://www.roblox.com/games/84515722934860) | 4,473 | Strategy |
| 7 | [Anime Galaxies / UPDATE 0](https://www.roblox.com/games/83869074416117) | 5,209 | Strategy |
| 8 | [[🎃] Garden Tower Defense 🌻](https://www.roblox.com/games/108533757090220) | 4,778 | Strategy |
| 9 | [[🎃] Candy Kingdom Defense](https://www.roblox.com/games/111053011787075) | 4,051 | Strategy |
| 10 | [☣️AREA 51 / Retro Tower Defense](https://www.roblox.com/games/98936097545088) | 877 | Strategy |
| 11 | [WorldFront ⚔️](https://www.roblox.com/games/86641898011566) | 937 | Strategy |
| 12 | [[💥 HYPER 💥] Alliance Tower Defense! ⚔️](https://www.roblox.com/games/99703116573266) | 3,623 | Strategy |
| 13 | [🎃HALLOWEEN / Tower Defense X: BETA](https://www.roblox.com/games/9503261072) | 4,877 | Strategy |
| 14 | [Vanguards: 2nd Anniversary](https://www.roblox.com/games/16146832113) | 13,698 | Strategy |
| 15 | [[🎃HALLOWEEN] Monopoly](https://www.roblox.com/games/133585162751824) | 2,840 | Strategy |
| 16 | [Conquer The World WW2 [🎃]](https://www.roblox.com/games/14422394494) | 6,178 | Strategy |
| 17 | [Tower Heroes [UPD] 🎃 ](https://www.roblox.com/games/4646477729) | 1,278 | Strategy |
| 18 | [[OG] All Star Tower Defense](https://www.roblox.com/games/4996049426) | 3,970 | Strategy |
| 19 | [[UPD] 🎃 BUCKSHOT](https://www.roblox.com/games/16154918775) | 2,008 | Strategy |
| 20 | [Rise of Nations](https://www.roblox.com/games/2569453732) | 492 | Strategy |
| 21 | [[🎃] The Game Of Life [🎲]](https://www.roblox.com/games/129015045985660) | 337 | Strategy |
| 22 | [CHESS!](https://www.roblox.com/games/6222531507) | 614 | Strategy |
| 23 | [[🎃HALLOWEEN🎃] Undertale Adventures X](https://www.roblox.com/games/18512318831) | 3,461 | Strategy |
| 24 | [Noobs in Combat V6.0](https://www.roblox.com/games/94675483044457) | 446 | Strategy |
| 25 | [Build and Conquer [V0.1] ](https://www.roblox.com/games/103767961452227) | 937 | Strategy |

## Trending in Survival

Retrieved UTC: 2026-10-29T06:40:25.509921+00:00. [Public data request](https://apis.roblox.com/explore-api/v1/get-sort-content?sortId=trending-in-survival&sessionId=265a7a1b-3720-4511-a5fd-e729321dea3b).

| Rank in this sort | Experience | CCU snapshot | Genre |
|---|---|---|---|
| 1 | [🎃 Dandy's World [ALPHA]](https://www.roblox.com/games/16116270224) | 48,217 | Survival |
| 2 | [DOORS 🍬🍭](https://www.roblox.com/games/6516141723) | 24,135 | Survival |
| 3 | [99 Nights in the Forest 🔦](https://www.roblox.com/games/79546208627805) | 125,288 | Survival |
| 4 | [Scary Shawarma Kiosk: the ANOMALY [horror]](https://www.roblox.com/games/137826330724902) | 14,807 | Survival |
| 5 | [Flee the Facility](https://www.roblox.com/games/893973440) | 10,081 | Survival |
| 6 | [[🎃] Animal Hospital (Anomaly) 🧪](https://www.roblox.com/games/78515283254292) | 27,662 | Survival |
| 7 | [A Long Flight [SANDBOX] ](https://www.roblox.com/games/129631837832236) | 6,131 | Survival |
| 8 | [🔪Survive the Killer!](https://www.roblox.com/games/4580204640) | 13,729 | Survival |
| 9 | [[🎃] The Mimic](https://www.roblox.com/games/6243699076) | 8,173 | Survival |
| 10 | [[HOLLOW🎃] Banana Eats ](https://www.roblox.com/games/4448566543) | 6,637 | Survival |
| 11 | [What If Disasters](https://www.roblox.com/games/109440485612336) | 9,419 | Survival |
| 12 | [[BUTCHER x 🎃] Violence District](https://www.roblox.com/games/93978595733734) | 50,002 | Survival |
| 13 | [Bug Evolution [🕷️]](https://www.roblox.com/games/70650894743738) | 10,145 | Survival |
| 14 | [[🎃] Demonology🕯️](https://www.roblox.com/games/18199615050) | 3,452 | Survival |
| 15 | [HUNTED [THE HOLLOW]](https://www.roblox.com/games/136431686349723) | 1,239 | Survival |
| 16 | [[🎃] Airport Security (Anomaly) ✈️](https://www.roblox.com/games/108334808788078) | 3,297 | Survival |
| 17 | [Save the Krusty Krab 🍔](https://www.roblox.com/games/129332901430212) | 9,135 | Survival |
| 18 | [[🎃] Home Alone: Anomalies](https://www.roblox.com/games/87468080405188) | 2,447 | Survival |
| 19 | [[CIVIL WAR] Hide From The Hulk](https://www.roblox.com/games/128913244126628) | 2,028 | Survival |
| 20 | [PERIPHERAL (BETA)](https://www.roblox.com/games/120912658283903) | 735 | Survival |
| 21 | [Experience Abstraction](https://www.roblox.com/games/131320856116838) | 2,704 | Survival |
| 22 | [ANALOG 📂[HORROR]](https://www.roblox.com/games/105916934349181) | 868 | Survival |
| 23 | [[🎃]AOONI Nightmare](https://www.roblox.com/games/95436277090085) | 1,577 | Survival |
| 24 | [Murder Mystery 2](https://www.roblox.com/games/142823291) | 343,221 | Survival |
| 25 | [Forsaken](https://www.roblox.com/games/18687417158) | 21,799 | Survival |



# Case studies and transferable design questions

These are analyses of current creator descriptions and public chart metadata, with clearly labeled design interpretations. They are not hands-on reviews. The chart atlas supplies the exact timestamps, ranks, and counts. Read a game's description as a developer's advertised promise; verify its feel and complete progression in play before adapting a principle.

## Acquisition, risk, and collection

### Steal An Egg

[Listing](https://www.roblox.com/games/107778070777162). Advertises obtaining guarded eggs, hatching pets, income, movement and base upgrades, and more unusual variants. The useful relationship is between an immediately legible target and the later identity of what is obtained. Our hypothesis is that traversal tension and future discoveries reinforce each other. A faithful production comparison must include the creature catalogue, guardian behavior, replication, progression, and update pipeline. A simple theft script would capture only a fraction of this promise.

### Break and Steal an Egg

[Listing](https://www.roblox.com/games/114326934417838). Adds breaking before obtaining and escaping with animals, then reinvesting in movement and tools. Its explicit inspiration credit provides evidence of competition around the same broad structure. It does not prove the added action caused demand. Compare how reward information, time exposed to danger, and player control change. A change in the sequence of actions can matter more than changing the collectible's appearance.

### Bug Evolution

[Listing](https://www.roblox.com/games/70650894743738). Advertises growing through many insect forms and group hunting. Progress is represented by a different embodied identity, not only a number. The production warning is in the promise of many creatures and further additions. The reusable lesson is to make a transformation legible. The unsuitable shortcut is to call a creature-evolution catalogue cheap because the first spider is small.

### roll the world

[Listing](https://www.roblox.com/games/97342490021056). Advertises absorbing smaller objects and eventually larger environmental objects. Size changes which objects can be interacted with, so a numerical threshold changes the experienced world. This is a strong example of capability-linked progression. It still requires careful size logic, object ownership, world reset, mobile camera, streaming, and effects. Its listed systems also include prestige and variants; this analysis does not establish which component retains players.

## Familiar activities with a second emotional layer

### Scary Shawarma Kiosk

[Listing](https://www.roblox.com/games/137826330724902). Advertises serving food during a night shift governed by unusual survival rules. Familiar routine gives anomalies a baseline to violate. The design hypothesis is that recognition and uncertainty create tension together. For a small developer, a reused station can limit geometry, but readable anomalies, writing, audio, encounter logic, and replay variation still require authoring. This is a genre specimen, not approval to reproduce another kiosk-horror game.

### Clean all the Leaves

[Listing](https://www.roblox.com/games/92637789841354). Its description combines an everyday cleanup promise with suggestive language. That is evidence of mystery in the packaging, not confirmation of a particular ending or trigger. It is worth playing to test how long ordinary action remains satisfying and when curiosity changes its meaning. A finite, well-paced experience may be the intended product. An endless progression system should not be attached automatically.

### BRASS HELL

[Listing](https://www.roblox.com/games/104347694974983). Advertises manufacturing actions, deliveries, upgrades, shared work, and environmental documents. Its context gives the repeated task a mood and unanswered question. The useful question is whether operating a station feels good and whether discoveries change motivation. The production footprint may be compact, but hand interactions and atmosphere are still real work. This remains a comparison source; generic factories were rejected in the referenced chats.

### DONT SPLASH

[Listing](https://www.roblox.com/games/119958473240233). The sparse description supplies an immediate prohibition and threatening setting. That can establish a question before explaining a system. Its chart position is evidence of visible distribution during collection, not a complete explanation of what players do. The important next observation is the relationship between input, noise or failure, and threat. This source is a useful reminder that concise mystery can package a game alongside explicit action titles.

## Compact rules and many decisions

### Last Letter

[Listing](https://www.roblox.com/games/129866685202296). Advertises word play, elimination, and styles with abilities. Reusing words under changing constraints can create many decision sequences with little 3D art. Its production costs move into language coverage, validation, fair timing, text entry, cheating rules, and opponent availability. A solo requirement would need a satisfying practice or bot mode. Its smaller observed population should discourage equating low art needs with automatic mass appeal.

### Word Bomb

[Listing](https://www.roblox.com/games/2653064683). Advertises submitting words containing letter patterns under accelerating pressure. Knowledge and time create changing problems without a new map each round. Its description permits assistance, while Last Letter states a different rule. The contrast shows that the social meaning of the same behavior depends on a game's contract with players. Do not impose a generic “anti-cheat” assumption without understanding the intended play.

### Spelling Race

[Listing](https://www.roblox.com/games/17664585395). Advertises turning quick answers into physical progress. A familiar cognitive skill produces an observable race state. The investigation is whether progression in knowledge and speed supports repeat play, and whether touch typing and localization create barriers. A few models can suffice visually; dictionaries, pronunciation, alternate accepted spellings, and competition rules are the hidden content burden.

### Make The Logo

[Listing](https://www.roblox.com/games/112232726743887). Advertises reconstructing a remembered image with pieces against another player. Memory, arrangement, and time are distinct from passive icon collection. The small screen and scoring system deserve close testing. The game illustrates a compact rule set, but its actual content includes recognizable brands, and its listed two-player format fails our empty-server requirement unless adapted. Extract a memory-and-arrangement pattern using original content.

### Unscrew It

[Listing](https://www.roblox.com/games/109844970270991). Advertises rotating objects, removing colored fasteners, and managing limited receiving space. The core tension comes from order and capacity. However, its advertised catalogue of handcrafted models reveals a substantial level-production cost. A small team could test the abstract rules on simple geometry before choosing whether procedural generation can produce enjoyable solvable boards. Generating a legal board does not establish a good puzzle.

### Game Of Life

[Listing](https://www.roblox.com/games/85776559327018). Advertises a finite board-game arc, multiple resources, and bots for solo play. The reusable lesson is complete low-population play plus varied paths within a bounded session. A run can have closure and still invite another attempt. The specific board-game name and authored content are not the reusable pattern. Examine rule comprehension, bot decisions, session duration, and meaningful path differences.

### RoWorld

[Listing](https://www.roblox.com/games/137151641329864). Advertises territorial decisions, infrastructure, alliances, and conquest. Its low apparent geometry cost hides a complicated simulation and a large competitive environment. It demonstrates how simple shapes can support rich decisions. It is also a warning against recommending strategy production based on screenshots alone. Network synchronization, interface clarity, AI, balance, and match lifecycle can dominate effort.

## Expression and player-created artifacts

### My Movie

[Listing](https://www.roblox.com/games/13600218266). Advertises creating and watching player-made movies. An artifact can supply both personal investment and content for other players. The creation interface, storage, moderation, reporting, and discovery of good creations become core product systems. This is a strong ownership reference and a weak “easy game” candidate. A bounded creator using predefined safe pieces is a smaller test than a general public media platform.

### Dress To Impress

[Listing](https://www.roblox.com/games/15101393044). Advertises assembling outfits, presenting them, and voting. Themes and other people's interpretations can generate situations from a reusable collection. Distinct looks are the product, so the wardrobe is not incidental art. A small developer should study the relationship between constraint, expression, and audience reaction while accounting for extensive content, rigging, fit, and social operations.

### Welcome to Bloxburg

[Listing](https://www.roblox.com/games/185655149). Advertises building, decoration, roleplay, jobs, skills, and vehicles. The appeal spans creation and living with a creation. A miniature house builder would inherit difficult placement and touch-control problems even with few props. Borrow the importance of visible personal investment, not the full feature inventory. The current listing's mature breadth is not evidence that a new solo developer should begin with a town.

### Shopping and avatar tools

The Shopping chart includes avatar loaders, outfit-related experiences, and UGC creation tools. Their value may come from platform identity and utility rather than a conventional gameplay loop. They need accurate catalog behavior, compatible avatars, usable previews, and trustworthy purchase flows. “No combat and little terrain” does not make these products trivial. Their user behavior and economics should be evaluated separately from a survival or incremental game.

## Skill and social situations

### RIVALS

[Listing](https://www.roblox.com/games/17625359962). Advertises short competitive duels, weapon unlocks, contracts, and visible performance. Opponents and mastery supply variation. The production obligation includes responsive input, authoritative combat, replication, device differences, matchmaking, and anti-cheat. The useful lesson for a smaller game is how an understandable contest can generate rematches. Copying a loadout menu does not capture that value.

### Cat Battles

[Listing](https://www.roblox.com/games/130906410042392). Advertises pushing and throwing within a bounded arena, abilities, cosmetics, and several team formats. The immediate physical consequence is easy to picture, while opponents change situations. Yet physics, grabs, collisions, network ownership, edge cases, and fair controls create a significant implementation burden. Its existence does not revive the rejected Stunt Lab idea; it provides evidence for studying clarity and bodily comedy.

### Racket Rivals

[Listing](https://www.roblox.com/games/90906407195271). Advertises a team racket sport with movement and abilities. Reused space can host many different exchanges, but responsive ball behavior and team decisions carry the experience. Small arena size does not reduce the need for reliable synchronization, fairness, input, and onboarding. A one-player prototype could test striking feel, yet the advertised team fantasy requires additional evidence and population planning.

### Obby and platformer chart

Current entries include courses with an immediately understandable movement twist and cooperative naming. A small set of obstacles can support mastery if the movement and consequences remain readable. However, a long linear level list becomes a content treadmill. For our budget, test whether one movement verb creates several qualitatively different problems and whether an optional race works without blocking solo play.

## Survival and run structure

### Dandy's World

[Listing](https://www.roblox.com/games/16116270224). Advertises repeated descent, cooperative tasks, character abilities, and loadout customization. The interpretation to test is that character choice and encounters alter risk within a recognizable structure. This requires more than placing one pursuer in a room. AI readability, team states, map modules, distinct characters, and ongoing content all contribute to cost. It is a reference for layered run decisions, not a cheap scope benchmark.

### 99 Nights in the Forest

[Listing](https://www.roblox.com/games/79546208627805). The description offers a camp and a threat with very little explanation. Its creator interview discusses the development and launch history. Those are first-person reports, not audited production accounting. The useful research question is which decisions and encounters make successive nights different. Survival requires an interlocking system of resources, threats, states, progression, and recovery. [Official creator interview landing page](https://about.roblox.com/podcast)

### DOORS and finite repeated runs

[Listing](https://www.roblox.com/games/6516141723). Its presence on current general and survival surfaces makes it useful for studying repeated runs with a destination. A finite arc can coexist with learning, uncertain encounters, and replay goals. This collection did not play through the current version, so it does not assert exact room frequencies or timings. Measure the tension and recovery pattern in footage and actual play before drawing detailed conclusions.

## Product design and business management

### Build a Phone Empire

[Listing](https://www.roblox.com/games/101914705206759). Advertises product customization, components, launches, feedback, employees, research, offices, and rivalry. It provides a concrete competitor to any “design a product and grow a company” pitch. Its asset and interface breadth also show why a menu-driven game can require considerable production. The next observation should ask whether players remember individual products and how later decisions change, rather than assuming counters explain engagement.

### Make a Viral App, revisited as a rejected research candidate

The earlier GDD proposed product choices and cross-promotion. The referenced Roulette chat later listed the idea among rejected directions. Do not continue it without fresh user direction. Its enduring research lesson is to test whether simulated outcomes make choices and ownership meaningful. A cross-promotion percentage can be a real strategic choice if slots, costs, audiences, or opportunity costs make alternatives matter. It need not become an action game to qualify as enjoyable.

## Cross-platform designer comparisons

### Balatro

The reviewed development reporting describes iteration from an earlier prototype and deliberate signposting. The transferable pattern is a familiar grammar combined with interactions that change evaluation and plans. Cards do not make production free; clear rules, balance, feedback, and explanation still require work. Its success does not establish that every random modifier creates depth. [Prototype history](https://www.gamedeveloper.com/business/balatro-dev-gives-look-at-first-prototype-joker-poker), [signposting discussion](https://www.gamedeveloper.com/design/balatro-creator-unveils-a-few-slick-signposting-strategies)

### Spelunky

The reviewed interviews discuss development and procedural design. Study predictable components interacting in varied situations. For a small Roblox slice, this suggests testing a handful of readable interactions rather than generating a massive world. The game also demonstrates how hard it is to recreate depth by copying only an ingredient list. [Creator interview](https://www.gamedeveloper.com/business/road-to-the-igf-derek-yu-s-i-spelunky-i-)

### Into the Breach

The accessible design-postmortem slides provide a developer source distinct from a player's speculation. They are sparse slides, not a full transcript of the talk. Their value here is a case for investigating iteration and compact decision spaces. A small board can contain substantial strategic depth, but also require years of design and balancing work. Small screen footprint is not a production estimate. [Design postmortem slides](https://media.gdcvault.com/gdc2019/presentations/Into%20the%20Breach%20Postmortem%20Final.pdf)

### Vampire Survivors

The creator's current company page states that a solo start became a much larger team. That is a useful distinction between the scope of an original experiment and the workload of its current service. This edition does not attribute specific retention effects to weapons or combinations without play or telemetry. Use the game as a prompt to investigate simple input and varied builds; inspect the actual content and operating burden. [poncle](https://poncle.games/)

## Failure evidence and contradictory advice

A mining-game discussion identified loading friction before a tutorial. Another tower-defense discussion included complaints about unclear goals and insufficient strategic choice. An empty-server discussion reported a player finishing a tutorial and finding too little to do. These describe different failure mechanisms. Adding daily rewards would not directly answer all three. [Loading example](https://devforum.roblox.com/t/stuck-on-low-retention-players-leave-before-playing-the-tutorial/4557364), [clarity and depth example](https://devforum.roblox.com/t/game-retention-issues/4442913), [empty-server example](https://devforum.roblox.com/t/need-help-improving-d1-retention-and-session-time/2941502)

The forum corpus also includes confident universal advice and very small samples. Preserve them as claims and diagnostic leads. A disagreement can reveal audience differences, a confusing metric, or unsupported assumptions. It is not resolved by counting likes on replies.


# Choosing games Daniel can actually produce

My recommendation is to test a compact game whose rules reuse a small amount of content. The next test should deliver an appealing action and a second worthwhile attempt, with enough progression to represent its genre. It should also reveal the expensive part early. The recommendation concerns a production strategy; no unbuilt concept here is validated demand.

The referenced chats reject several previously proposed themes. They do not authorize rebuilding those ideas. The examples below are test formats, not final names, approved projects, or claims of an undiscovered market.

## 1. Separate kinds of simplicity

| Dimension | Lower burden | Higher burden |
|---|---|---|
| Inputs | One or two tap actions | Precise dragging, typing, simultaneous buttons |
| Visual content | A few readable reusable objects | Many distinct creatures, fitted clothes, vehicles |
| Animation | Standard avatar and limited tool feedback | Custom combat sets, transformations, cinematics |
| State | Short clear action lifecycle | Many simultaneous abilities and interactions |
| Networking | Mostly independent player activity | Shared physics, grabs, vehicles, real-time combat |
| AI | Predictable finite states | Navigation, group tactics, believable sports opponents |
| Persistence | Bounded progress and inventory | Trading, user creations, cross-server transactions |
| Economy | One source, a few meaningful purchases | Many currencies, resets, inflation, player markets |
| Content | Reusable rules and authored modules | Weekly bespoke maps, monsters, puzzles, cosmetics |
| Operations | Small supported scope | Public content moderation, frequent events, live competitive service |

Score each dimension independently from 0–3. This is a work-estimation conversation aid, not a probability model. A single high-risk dependency can invalidate a reassuring average. If the enjoyable action depends on excellent vehicle handling, the vehicle row is decisive even if the map is one square room.

Ask what happens when the first version is exhausted. If the answer is “model 50 more rewards every week,” the content pipeline is part of the original concept. A successful prototype does not make that requirement disappear.

## 2. Design-space comparison

These are judgment calls based on the reviewed evidence and the stated budget. Low, medium, and high describe relative risk for this developer context.

| Design space | Art burden | Hidden burden | Variation source | Solo entry | Suitability |
|---|---|---|---|---|---|
| Bounded incremental with real unlocks | Low | Economy and readable UI | Capabilities and interacting upgrades | Straightforward | Worth testing with a compelling fantasy |
| Compact decision-based runs | Low | Rules, balance, explanations | Tradeoffs and seeded situations | Straightforward | Strong production candidate |
| Small scripted expedition | Low–medium | Fair hazards, replay states | Routes, risk, equipment | Straightforward | Worth a tightly bounded test |
| One-station routine with changing rules | Low–medium | Encounters, writing, sound | Recognition and surprises | Usually straightforward | Crowded lane; differentiation required |
| Procedural spatial puzzle | Low–medium | Solvability and puzzle quality | Order and arrangement | Straightforward | Test generation before content promises |
| Bounded creative toy | Low–medium | Editor usability, saving, sharing | Player expression | Straightforward | Promising if tools feel good on touch |
| Word or knowledge game | Very low | Language data, typing, bots | Knowledge and opponents | Requires a solo mode | Niche audience and console limits |
| Free building/automation sandbox | Low–medium | Touch editing and graph simulation | Combinations and optimization | Straightforward | Higher engineering than appearance suggests |
| Shared ragdoll/vehicle game | Low–high | Networked physics and controls | Emergent interactions | Depends on rules | High technical risk for this budget |
| Creature collector/RPG | High over time | AI, balance, catalogue and animation | Rewards and builds | Often feasible | Ongoing asset burden is the objection |
| Competitive sports or shooter | Medium–high | Feel, matchmaking, anti-cheat | Opponents and mastery | Credible bots may be expensive | Poor first commitment here |
| Broad social/roleplay world | High breadth | Population, tools, moderation | Other players and expression | Often weak at zero population | Poor fit without a narrow solo activity |

The charts support studying several of these spaces. They do not show which is an open opportunity. A game can occupy a small map and still be far outside a small developer's budget.

## 3. Three test formats, each answering a different question

### Test A: A short treasure expedition with a banking decision

Player promise: take something valuable home, decide how far to risk the current haul, and use success to attempt a different route. This is a recognizable fantasy, but it belongs to a competitive acquisition/extraction family. It is not a claim of novelty.

Build one chamber with three connected paths using simple geometry, six recognizable loot categories represented with original icons or primitive props, and two readable hazard rules. Give the player a quick first pickup, a visible exit, and one optional deeper opportunity. Use scripted hazard movement rather than a general monster AI. Carrying is a clear visual/state change, not a stack of loose physics objects.

The interesting choice should concern exposure, capacity, information, or tool use. Keep any randomness understandable. A safe bank yields modest permanent progress; failure loses only this small run's unbanked haul. One earned upgrade changes access or the method of avoiding a hazard. If the best policy is always “take every item” or always “bank immediately,” revise the rules before adding a new area.

Variation comes from a handful of authored combinations of loot, hazard, and tool. Test their actual decisions rather than counting permutations. For example, a valuable bulky item near a shortcut should change a route or banking choice; simply recoloring it does not.

Production cap: one map, two hazards, one tool, one useful upgrade, one saved display. Friends can compare haul records or attempt a shared seed later. No trading, raids, complex combat, creature catalogue, or physical carrying stack belongs in the first test.

Competitor boundary: the reviewed sample includes guarded-egg acquisition; searches also found [Deadly Company](https://www.roblox.com/games/17173911032/Deadly-Company), whose advertised loop explicitly involves uncertain scavenging and extraction. Before approving this theme, a direct teardown must establish why our route choices and presentation merit a new game. We should not reproduce the egg lane with a different object.

Success Formula: **EXPLODE** has a legible valuable target and escape moment; click appeal remains untested. **LAST** depends on route and equipment decisions plus a desirable saved artifact; six repeated rooms are insufficient evidence. **EARN** could fit display, identity, or convenience that preserves choices; willingness to pay is untested. Empty-server play is a design requirement the scripted run can meet.

### Test B: A tiny run built from interacting choices

Player promise: build an unusual combination and see it work. The final theme must make that promise attractive; “a modifier system” is not a consumer fantasy. Use a simple familiar activity that the target audience can identify from a single scene.

Build one visible play area, one automatically resolved or lightly controlled action, three short encounters, and eight original modifiers with explicit interactions. Each selection should change a plan: position, order, timing, target, resource conversion, or risk. A modifier that only increases output can still help pacing, but a collection containing only such modifiers will test accumulation rather than varied builds.

The prototype needs clear before-and-after feedback. Let players predict a broad outcome, see the result, and choose a revision. Avoid complex hidden scoring and long reports. Give each run closure and preserve a simple record or unlock. A player should be able to explain one interesting combination without reading a manual.

Production cap: one scene, a small reusable icon set, eight modifiers, three encounters, one complete run. Do not promise an enormous branching tree before finding whether the first interactions are understandable and interesting. The interaction matrix is a testing obligation: eight items do not mean only eight cases.

Competitor boundary: [Dice Roll Incremental](https://www.roblox.com/games/90134802698284/Dice-Roll-Incremental), [Draw A Card](https://www.roblox.com/games/73305826668605/Draw-A-Card), and [Card Flipping Incremental](https://www.roblox.com/games/73758026937651/Card-Flipping-Incremental) advertise existing combinations of cards, upgrades, resets, and accumulation. Their existence rules out treating “cards plus upgrades” as differentiation. The opportunity must be a compelling theme and a different set of experienced decisions.

Success Formula: **EXPLODE** is currently unresolved until the theme and visual action work. **LAST** can be tested cheaply through voluntarily trying a different combination. **EARN** might fit identity and saved presentation; paid power that chooses the best combination undermines the experiment. The format can be complete with one player and does not need live opponents.

### Test C: One familiar activity with situational rules

Player promise: perform an understandable activity while noticing situations that require a different response. Build one station, one action chain, and six meaningful variations. A variation must change a response or create a question; a cosmetic visitor with the same response is lower-value content.

This format is compact in geometry, but the research found dense adjacent competition around night work and anomalies. Examples include [Order List](https://www.roblox.com/games/136939673373306/Order-List), [Hot Dog Cart](https://www.roblox.com/games/91840134555366/Hot-Dog-Cart), and [Indian Village Shop](https://www.roblox.com/games/90229512149046/Indian-Village-Shop). Therefore my recommendation is to study its baseline-versus-variation relationship, not start another food-kiosk reskin.

A viable original test would need a distinct activity, emotional premise, and response system. Give it a finite short arc first. If players enjoy discovering all six situations but have no reason to replay, it may be a finite-game candidate. Sustained population then requires a separate acquisition or expansion plan. Do not pretend that a rebirth button solves this.

Success Formula: **EXPLODE** depends on a distinct promise in a crowded lane. **LAST** requires enough situational variation or acceptance of a finite format. **EARN** may fit cosmetics or optional expansions only after the free arc has value. Solo entry is feasible; encounters and presentation are the main content costs.

## 4. Which test I would prioritize

Prioritize a choice-driven run, using either A's physical treasure situation or B's compact rule interactions, after a quick target-player fantasy test. A communicates stakes more naturally; B needs less environment and character work. Neither deserves a production greenlight from this report alone. C has a clear scope advantage but the most immediately visible imitation risk in the targeted searches.

I would avoid committing to another large company simulator, a multi-creature catalogue, competitive vehicle game, or general building sandbox at this stage. Those are scope judgments based on the stated resources and past rejections, not claims that their genres are bad.

The practical decision is between a clearer embodied promise with modest world work, and a cheaper interface/rules prototype with more packaging risk. Show each promise to a few people who play adjacent games, then build one. Do not build three full games.

## 5. Production gates

| Gate | Required result | If it fails |
|---|---|---|
| Fantasy | Target players can picture the appeal and describe the action | Change the promise before engineering |
| Input | The defining action is comfortable on touch and computer | Fix input or reject the dependency |
| First loop | Player reaches action, outcome, useful progress, and a next attempt | Remove blockers and unclear teaching |
| Variation | Later attempts produce noticed choices or discoveries | Change rules before adding quantity |
| Investment | Player remembers and wants to use or improve something | Rework usefulness, identity, or goals |
| Production | One additional unit of content is affordable to create and test | Reduce catalogue expectations or change format |
| Return | A later session contains a desired active goal | Rework continuity, not just a claim screen |
| Commerce | An optional offer has clear value without breaking play | Revise the offer; do not sell the missing fun |

A gate can be evaluated qualitatively early. Do not invent a universal retention percentage for a ten-person prototype. Record denominators and exact behavior. Later, use settled cohorts and platform benchmarks appropriate to the audience.

## 6. A first development sprint that produces evidence

The duration is a planning assumption, not a promise: reserve several focused working sessions for the action and one loop, then test. If the central technical unknown cannot be demonstrated within that budget, record what it actually requires and reassess.

First implement a clean input-action-outcome cycle. Then add one reason to alter the second attempt. Add the smallest useful progression only if the genre needs it. Run a clean-profile test on touch and computer, with one player. Watch unfamiliar people before adding content.

Keep a work log of assets, scripting, UI, defects, and verification time. The log is a better estimate for the next slice than an imagined “two-week MVP.” Include a cheap rollback and maintain existing player data when the prototype becomes persistent.

After the first test, choose one of three actions: fix a visible comprehension or technical blocker; change the action/situation because understood play is uninteresting; or expand the smallest successful rule interaction. Do not respond to every failure by adding employees, pets, worlds, or a shop.


# Playtest and economy workbook

These worksheets turn the research into decisions. Numeric examples are hypothetical. No testers were recruited or observed as part of this desk-research edition.

## Concept card

Complete this before implementation:

| Field | Entry |
|---|---|
| Intended player and existing interest | |
| One-sentence promise | |
| First visible opportunity | |
| Repeated hand action | |
| First useful outcome | |
| What changes on attempt two | |
| What survives a session | |
| What becomes desirable later | |
| Why friends make this better | |
| What works in an empty server | |
| Three direct and two adjacent competitors | |
| Our difference in an experienced decision | |
| Main art dependency | |
| Main technical dependency | |
| Ongoing content requirement | |
| Optional purchase that fits the fantasy | |
| Riskiest hypothesis | |
| Smallest test and stopping condition | |

## Twelve-session variation test

List what becomes newly possible, and also what familiar enjoyable action remains. Repetition is allowed. A promise of meaningful variety requires more than renaming the resource.

| Session | Player's goal | Situation or decision that changes | Capability/reward pursued | What persists | New content required |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |
| 6 | | | | | |
| 7 | | | | | |
| 8 | | | | | |
| 9 | | | | | |
| 10 | | | | | |
| 11 | | | | | |
| 12 | | | | | |

Count how many rows require a new custom model, animation set, level, or writing sequence. Then identify which rows reuse rules while changing decisions. The result is a production map, not proof of retention.

## Ten-attempt observation diary

Record attempts rather than asking only whether the tester liked the game.

| Attempt | Goal understood? | Action completed? | Delay/friction | Decision made | Result understood? | Reason for another attempt | Coaching required? |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |
| 4 | | | | | | | |
| 5 | | | | | | | |
| 6 | | | | | | | |
| 7 | | | | | | | |
| 8 | | | | | | | |
| 9 | | | | | | | |
| 10 | | | | | | | |

Invite the tester to play as if the developer were absent. Ask what they expected, what happened, and what they would try next. Avoid explaining an unnoticed objective until its absence has been recorded. Do not treat a participant politely agreeing with the developer as a behavioral result.

After a break, ask what they remember owning, creating, discovering, or improving. Let them choose their next action. A player saying “I would come back” is weaker evidence than actually returning and pursuing a goal, though both are useful.

## Four failure diagnoses

| Observation | Working hypothesis | Smallest useful next check |
|---|---|---|
| Never reaches the action | Loading, input, expectation, or navigation problem | Reproduce the exact exit on that device |
| Understands but stops | Weak action or unwanted fantasy | Change the defining interaction or test target audience |
| Enjoys early attempts then stops | Novelty exhausted or future value unclear | Introduce one meaningful change and observe response |
| Wants to continue but cannot | Technical, economy, or availability blocker | Repair the blocker and retest the same flow |

These are hypotheses, not automatic diagnoses from one metric. Retention does not tell you which row applies. [Roblox funnel events](https://create.roblox.com/docs/production/analytics/funnel-events)

## First-session event plan

Use server-confirmed outcomes where appropriate. Record loading and UI readiness through a validated reporting flow rather than assuming a server join means the player can act.

| Event | Question it answers |
|---|---|
| Joined | Did acquisition produce a session? |
| ControlsReady | Could the player begin? |
| OpportunityReached | Did navigation expose the defining action? |
| FirstAttempt | Did the player try it? |
| FirstOutcome | Did the attempt resolve? |
| FirstUsefulReward | Did progress reach the player's state? |
| FirstChoice | Did the player use a decision system? |
| SecondAttempt | Did the loop repeat? |
| ChangedStrategy | Did the player use the intended variation? |
| FirstUpgradeUsed | Did buying an upgrade change actual play? |
| ReturnAction | What did a returning player do after claims? |

Choose stable event names and planned fields. Log the build/config version, progression stage, device category, and cohort/source where supported. Keep event volume proportional to the question. Logging every frame adds cost without explaining behavior. [Event types](https://create.roblox.com/docs/production/analytics/event-types), [custom events](https://create.roblox.com/docs/production/analytics/custom-events)

## Economy worksheet

| Source or sink | Unit | Rate/cost | Limit | Intended player action | Edge case |
|---|---|---|---|---|---|
| Main action reward | | | | | |
| Milestone grant | | | | | |
| Offline grant | | | | | |
| First upgrade | | | | | |
| Optional route/equipment | | | | | |
| Repeatable sink | | | | | |
| Late goal | | | | | |

Model at least four paths: a slow or confused player, a typical player, an optimizer, and an unlucky player. Include travel, menus, failed attempts, and competing purchases. The first useful upgrade should survive a reasonable suboptimal decision.

Hypothetical example: a loop awards 30 cash, takes 20 seconds of action and 10 seconds of travel, and succeeds 80% of the time. Its expected gross rate is 48 cash/minute if failure yields zero. An upgrade costing 240 is about five minutes at that expected rate, before other overhead. The expectation does not describe each individual path. If failure also loses accumulated cash, model the full state rather than multiplying a success rate.

Observe balance growth and purchase distribution in real tests. A player holding cash may be saving for something desirable or may have nothing worth buying. Ask which is happening before adding a sink. [Economy event guidance](https://create.roblox.com/docs/production/analytics/economy-events)

## RNG worksheet

For each table, record probability, useful duplicate value, attempt time, expected attempts, drought percentiles, targetability, and pity behavior. Verify probabilities sum to one in the actual roll implementation. Distinguish displayed rarity, conditional rarity, and event-specific odds.

At a constant independent 1% success probability:

| Attempts | Chance of at least one success, rounded |
|---|---|
| 10 | 9.6% |
| 50 | 39.5% |
| 69 | 50.0% |
| 100 | 63.4% |
| 299 | 95.0% |

An expected 100 attempts does not mean the reward arrives by attempt 100. For a paid system, current policy checks and per-player restrictions are additional requirements. These calculations describe the free reward experience too.

## Interaction matrix

List every item/ability against every supported hazard or condition. Mark: no interaction, clear benefit, useful tradeoff, dominant exploit, confusing result, or unsupported case. Begin with six or eight meaningful components; do not promise 100 before estimating the test surface.

A hypothetical 8-item system has 28 unordered distinct pairs. Three-item combinations add 56 sets, before considering order, levels, timing, or multiple targets. Combinations generate both gameplay and QA work.

## A test card for one change

| Field | Entry |
|---|---|
| Observed problem and evidence | |
| Proposed cause | |
| Alternative explanation | |
| Exact change | |
| Eligible audience | |
| Primary outcome | |
| Guardrails | |
| Assignment method or observation plan | |
| Duration/sample rationale | |
| What would count as inconclusive | |
| Keep/revise/revert condition | |

For a small prototype, use recordings and exact counts. For an appropriately sized live test, use randomized assignment and the current experiment workflow. Do not stop a test because one lucky hour looks favorable. [Roblox Experiments](https://create.roblox.com/docs/production/experiments)

## Early prototype decisions

For an initial batch of roughly ten target players, a practical qualitative warning is repeated failure across several people, not a magic percentage. Write the criterion beforehand: for example, if most participants who understand the action decline a second attempt and cannot identify a desired alternative, revise the action/variation. If most fail to reach the action, repair the opening before judging replayability.

These sample sizes diagnose obvious usability and interest problems. They do not establish D1, payer conversion, or a commercial success probability. Preserve the distinction when reporting results.

## Empty-server and returning-player test

Start alone with a new profile. Confirm movement, first action, useful reward, next goal, failure recovery, and a complete loop. Then test with existing progress. Disconnect at a transaction boundary, rejoin, and verify that saved progress and grants are correct. After a realistic absence, observe whether the return flow leads into play.

Only after that, add another player and examine whether the social feature improves the same activity. Test decline/ignore behavior as well as enthusiastic participation. A social mechanic that works only when everyone cooperates may behave very differently in public.

## Weekly decision review

Review the earliest weak stage in the chain: expectation, acquisition, loading, action, repetition, return, commerce, technical reliability. Record one main decision for the week and the evidence behind it. Avoid a long backlog of unrelated systems masquerading as iteration. [Analytics overview](https://create.roblox.com/docs/production/analytics/analytics-dashboard)


# Research method and evidence limits

## What was done

Both requested ChatGPT conversations were read through the available chat retrieval. The new research then used web searches, direct primary-source retrieval, Roblox's public chart and games APIs, the official Creator Hub source repository, original research papers or abstracts, public practitioner essays, and Developer Forum discussions. A collection script recorded retrieval metadata and text hashes. No account cookies or credentials were used.

The 500-resource requirement is met by distinct publicly identified resources in the register. Counts are broken out by instructional/documentary resources and game listings. A listing is not a research paper. Search-result pages, alternate mirrors, failed pages, and untranscribed videos do not become additional substantive text sources merely to raise the count.

The exact audited counts are generated in `00-START-HERE.md` and `audit.json`; they take precedence over provisional progress messages. The registry contains failed and limited-access leads for transparency, with `counts_as_checked_resource=false` where appropriate. They can still be useful later without being counted as completed reading.

## Depth is recorded, not implied by a large number

| Label | Meaning |
|---|---|
| Synthesis source | A source or relevant portion explicitly used in the written analysis |
| Text screened | Substantive text was retrieved and screened for topic, availability, and source type; not a claim of line-by-line study |
| Listing reviewed | Creator description and API metadata checked; not a gameplay test |
| Chart snapshot | Rank and public counters retrieved at a recorded time |
| Video lead | Title, public description, or old secondary summary; full viewing not claimed |
| Limited/unavailable | Missing, blocked, empty, maintenance page, or too little substantive text |

Automated breadth and concentrated synthesis are different activities. The collector makes the breadth auditable; the chapters make explicit interpretations and practical tests. A count is not an indication of equal evidentiary weight.

## Source classes

Official current documentation is the best source for documented platform behavior. It is still general guidance and may contain errors or change. Original empirical research supports conclusions in its studied populations and designs. Practitioner reports provide useful design reasoning and experience, but can suffer from selection, hindsight, and commercial incentives. Community threads reveal problems and possible explanations; their outcomes are seldom independently measured.

Game descriptions are marketing claims. A public counter is an observation. Our explanations of why mechanics might appeal are hypotheses. A low-poly screenshot supplies almost no direct evidence of development cost. These distinctions remain in force even when a game is very popular.

## Chart sampling

The sample uses the first 25 entries from each of 14 genre-trending sorts exposed by Roblox's public sitemap, plus five general sorts: Top Trending, Up-and-Coming, Top Playing Now, Fun with Friends, and Top Revisited. Full retrieved responses are retained in the working snapshot; the published atlas presents 25 entries per surface. Universe IDs deduplicate games appearing in several sorts. Each game's creator description was fetched in batched public Games API requests.

The session was unauthenticated. The public sort response defaulted to Computer and inferred location context, while Top Playing Now explicitly described all devices and locations. No country or device override was sent in these requests. Do not relabel the entire sample worldwide, Canadian-mobile, or representative of all users. The data retains the actual request URLs and response subtitles.

The current genre taxonomy also includes Education, Social, and Utility & Other. No equivalent working dedicated trending surface for those categories was exposed in this collection. A Music endpoint also failed; Music is represented through relevant parent categories in the documented taxonomy. No independent ranking for these gaps is claimed.

Trending rank does not equal CCU rank. One snapshot cannot establish sustained growth, D1, profit, acquisition spend, or causal effects. Historical counts mentioned in the chats were not combined into a fabricated time series. Public counters can also be affected by update timing and platform events.

## Duplicate handling

The publisher normalizes ordinary URL variants, documentation index routes, forum post paths, and identifiable mirrors. A Creator Hub document and its GitHub source count once. Identified alternate versions of the same paper or transcript are grouped. Repeated appearances of the same game count once, using universe ID when available and place ID for supplemental listings.

A revised essay and an older version are not automatically independent evidence. The register groups obvious cases. Distinct chapters of a tutorial remain distinct resources, but they are labeled instructional implementation material rather than independent psychological evidence. Do not infer “500 studies agree” from this collection.

## Video coverage

The October 15 vault contains a 21-video Tizzy transcript synthesis. That secondary synthesis was reviewed, with its original date and creator-claim caveats retained. Current attempts to retrieve those third-party caption pages returned placeholder text. A public YouTube page exposed caption metadata, but its caption response was empty. No authentication or access-control bypass was attempted.

A later direct browser transcript export succeeded for three videos: Tizzy's game-design and game-metrics talks, and Roblox's core-loop explainer. Their complete exported transcripts were read and analyzed with timestamps in chapter 7. Tizzy's two exports are auto-generated captions, so names and exact wording can contain errors. These are newly reviewed transcripts, with no claim to full audiovisual viewing. Direct exports for the monetization, longevity, and onboarding videos returned no transcript. Those remain viewing leads.

Official companion documentation, accessible creator articles, and available presentation slides also supply text evidence. The viewing guide identifies further videos and a concrete analysis task for each. Video titles about guaranteed success, earnings, or a historical algorithm are not treated as proof. Raw transcripts remain working evidence and are excluded from the shared packet.

## What remains outside this edition

No newly conducted playthroughs across all reference games, timed player observations, recruited interviews, controlled game experiments, private analytics, revenue audits, or spending tests. These are the next evidence layer for a selected concept. This limitation prevents turning a desk-research judgment into a readiness claim; it does not prevent making a practical prototype recommendation.

The original Round 1–3 files referenced by the ChatGPT research conversation were not locally available, so their exact citations and cumulative source counts were not imported. The accessible chat narrative was reviewed. The prior Word GDD was available in the earlier review, but it is not used as an authoritative source for current policy or market claims.

## Reliability checks before publication

The packet is checked for unique canonical resource identities, count exclusions, explicit video labels, links to real local files, source URLs, missing sections, chart coverage, and the probability examples. Raw third-party bodies, install dependencies, and caches are excluded from the distributable ZIP. The text is original synthesis with linked attribution rather than a compilation of copied articles.

## Continuing the research usefully

Choose one decision and three to five comparison games: a leader, an emerging entrant, a smaller or unsuccessful example, and a structurally adjacent game. Play their first session, revisit a mature profile, inspect the purchase flow, and test alone where possible. Record exactly what changed after an hour and what remains desirable after ten hours. Watch recent unedited footage alongside edited creator videos.

Then test the smallest version of the uncertain mechanism in our own project. Further browsing should answer a decision that the existing library cannot answer. Research volume is valuable when it improves a build or kills a bad commitment, not when it postpones observation indefinitely.


# Video research and a practical learning path

Three complete transcripts were newly reviewed below. Other video entries are further viewing unless explicitly labeled otherwise. This edition also reviewed the existing dated Tizzy synthesis, accessible companion prose, and selected presentation slides. Transcript review does not establish what a visual demonstration actually shows.

## Newly reviewed complete transcripts

### Tizzy: Roblox Game Design Explained Like You're 5 Yrs Old

Inspection: complete auto-generated transcript, 0:00–17:29; full audiovisual viewing was not performed. [Video](https://www.youtube.com/watch?v=CRCcsYEB_6A).

At 1:17–3:57 he separates fantasy, defining mechanic, repeated acquisition, and when the outcome becomes visible. At 4:27–5:19 and 8:15–8:58 he compares time pressure, pursuit, and alternating danger/safety. At 14:17–16:52 he recommends comparing a genre's building blocks and changing meaningful parts.

Useful application: record the verb, layout, source of uncertainty, pressure, safe moment, reward reveal, and next goal separately. Changing the reward reveal from before acquisition to after banking can change information and anticipation even with similar assets. Alternating exposure and shelter offers another low-content way to change decisions.

Caution: the percentage-change recipe and associated income/CCU promises are unsupported by a controlled comparison. His audience predictions and historical innovation claims also need independent evidence. Our test should change an experienced decision, then observe comprehension and voluntary repeats. It should not count altered features and infer revenue. Transcript names occasionally contain recognition errors.

### Tizzy: How to Improve Your Roblox Game Stats FAST

Inspection: complete auto-generated transcript, 0:00–16:45. [Video](https://www.youtube.com/watch?v=HFcegpPPvpI).

At 1:34–4:36 he maps metrics to possible design interventions. At 5:43–7:24 he frames updates as hypotheses. At 7:45–9:57 he combines player observations, numeric measures, and competitor research. At 10:05–13:39 he describes a collection-interface change and first-session drop-off. At 13:42–15:57 he recommends shipping, inspecting results, and revising.

Useful application: write a symptom, several possible causes, the observations distinguishing them, one change, and a guardrail. Watch unfamiliar players as well as reading a dashboard. Compare touch interaction burden before adding another progression layer.

Caution: low playtime does not uniquely diagnose an unsatisfying loop, and low D1 does not uniquely diagnose onboarding. A developer's timed playthrough is weaker than observing unfamiliar players. Agreement between feedback, a competitor feature, and a drop-off is useful triangulation, but does not prove the feature caused churn. Before/after results still need settled cohorts and acquisition context. Earnings claims remain unaudited.

### Roblox: What's a core loop on Roblox?

Inspection: complete exported transcript, 0:00–1:32; captions labeled authored or unspecified. [Video](https://www.youtube.com/watch?v=gkFKF9A-snY).

At 0:08–0:47 the explainer distinguishes immediate activity, repeated objectives, and the progression engine. At 0:59–1:26 it compares Jailbreak's police/criminal roles, with different objectives and a shared weapon/vehicle progression structure.

Useful application: draw the player's immediate action, the completed objective, the persistent gain, and what that gain changes on the next cycle. Then test the action-to-outcome cycle separately from the long-term economy. Both must support the intended promise.

Caution: this is an official teaching model, not an empirical guarantee of retention. It describes an objective/progression structure particularly well; social, creative, and finite experiences may organize repeat play differently. A diagram alone cannot show whether movement, risk, rewards, or choices are enjoyable.

## High-value viewing queue

| Resource | Question to study | Concrete output |
|---|---|---|
| [Roblox Core Loops](https://www.youtube.com/watch?v=gkFKF9A-snY) | How do action, repeated play, and progression connect? | One diagram for the intended game |
| [Roblox Onboarding Techniques](https://www.youtube.com/watch?v=dXqZC4x2Vn8) | What is taught at the moment of need? | A visual opening with one action |
| [Roblox Retention Metrics](https://www.youtube.com/watch?v=LpAU6TheAZ4) | Which return cohort is being measured? | A metric definition and expected use |
| [Roblox Content Updates](https://www.youtube.com/watch?v=kQIyqMdh7Os) | What new behavior does an update create? | A four-update plan using existing systems |
| [Build Games That Bring Players Together](https://www.youtube.com/watch?v=LIKiUlkTqZc) | What makes another person useful or interesting? | A social feature that preserves solo entry |
| [GMTK Feedback Loops](https://www.youtube.com/watch?v=H4kbJObhcHw) | What causes a lead to grow or shrink? | One reinforcing and one balancing loop |
| [GMTK Engagement](https://www.youtube.com/watch?v=hbzGO_Qonu0) | What creates anticipation and a new goal? | An example with no random reward |
| [Mario's four-step level structure](https://www.youtube.com/watch?v=dBmIkEvEBtA) | How does the same rule evolve? | Introduce, develop, combine, and test a mechanic |
| [Juice It or Lose It](https://www.gdcvault.com/play/1016487/juice-it-or-lose) | Which feedback changes comprehension or feel? | A restrained comparison of two interactions |
| [Sakurai: Risk and Reward](https://www.youtube.com/watch?v=FXqEykD5Ub4) | What is risked, and what can the player control? | Two viable options with different stakes |
| [Twenty Years, Twenty Lessons](https://www.youtube.com/watch?v=QHHg99hwQGY) | Which advice has exceptions? | One principle, one exception, one test |
| [Games for someone who does not play games](https://www.youtube.com/watch?v=ax7f3JZJHSw) | Which conventions are being assumed? | A novice test with no coaching |
| [Why Celeste feels good](https://www.youtube.com/watch?v=yorTG9at90g) | What helps execution feel intentional? | A list of feel hypotheses to verify in source/play |
| [Into the Breach postmortem](https://gdcvault.com/play/1025772/-Into-the-Breach-Design) | How did a small decision space change during production? | A record of discarded assumptions |

The Core Loops row has complete transcript review above; the remaining rows are learning routes with availability recorded separately. Accessible companion prose and the design-postmortem slides also provide text evidence.

## Tizzy coverage and use

The existing local library contains an October 15 atlas of 21 videos with reported transcript-derived summaries. Its repeated themes are promise clarity, early teaching, social situations, differentiated choices, observation, economy side effects, and iteration. This is a reviewed secondary source from a prior research edition. Third-party transcript pages were unavailable as substantive text; direct exports later supplied the two complete Tizzy transcripts analyzed above.

Start with [Game Design Explained](https://www.youtube.com/watch?v=CRCcsYEB_6A), [Improve Game Stats](https://www.youtube.com/watch?v=HFcegpPPvpI), [Keeping a Game Alive](https://www.youtube.com/watch?v=TVdqb9O0RMw), and [Monetization Explained](https://www.youtube.com/watch?v=zoz3PSMqets). Check claims about policy and algorithms against current official documentation. Treat revenue and guaranteed-hit language as promotional claims.

## The analysis sheet for any video

Record creator, date, game version, exact claim, timestamp, evidence offered, population or project context, alternative explanation, practical application, cost, and falsification test. Mark whether you watched the full video, reviewed a transcript, saw a clip, or read only a description.

A creator saying “we added X and grew” leaves unanswered what else changed, how traffic was acquired, whether the data matured, and how unsuccessful attempts compared. That statement can inspire a test without establishing a transferable causal result.

## Six-week learning sequence

| Week | Study | Make or observe |
|---|---|---|
| 1 | Promise, motivation, core loops, genre differences | Five one-page comparison cards and two fantasy tests |
| 2 | Input, feel, contextual teaching | One playable action and uncoached novice observations |
| 3 | Variation, interacting rules, progression | A twelve-session map and one changed second attempt |
| 4 | Economy, RNG distributions, return behavior | A pacing model including slow and unlucky players |
| 5 | Social play, identity, purchase value | Empty-server test and one optional shared activity |
| 6 | Acquisition cohorts, experiments, operating burden | A small testing plan with a keep/revise/stop decision |

This sequence can overlap production. It is a practice plan, not a requirement to consume six weeks of material before building. Every study session should produce an observable question or a useful artifact.


# Practical design patterns to prototype

These are design hypotheses synthesized for a small Roblox project. They explain a mechanism, a useful context, a failure mode, and a cheap experiment. None is a guaranteed success rule. Combine a few that serve the intended fantasy; do not turn the list into a mandatory feature backlog.

## 1. Show value before asking for effort

Let a player see a desirable object, capability, or result before assigning a task. The task then has a reason. In an acquisition game, a visible target can motivate movement. In a creator game, a reachable example can motivate experimentation. The failure is showing an impossible veteran achievement with no understandable next step. Test whether a novice notices the opportunity and initiates the relevant action without an instruction popup.

## 2. Make the first attempt representative

An early safe attempt should include the defining action and outcome. Giving cash without performing the action teaches rewards but not play. An overly simplified tutorial can also misrepresent the real game. Test whether the second attempt feels like a natural extension of the first, rather than a different product suddenly replacing it.

## 3. Put the next improvement next to the current bottleneck

An inventory upgrade is understandable when carrying capacity has become a visible choice. A new movement tool is understandable when the player has seen a route it changes. This can reduce explanation. It fails when the bottleneck is deliberately made irritating just to sell relief. Test an earned improvement first and ask what the player expects it to do.

## 4. Let progress reverse a relationship

A previously threatening obstacle can become manageable; an object too large to interact with can become reachable; a route that once required caution can become routine. This creates an experienced sense of growth. It fails if an invisible level gate is the only difference. Reuse one room before and after a capability unlock and observe whether players describe a changed possibility.

## 5. Give two sensible options

A choice becomes interesting when its value depends on goals or circumstances. One route can preserve safety while another offers a different reward. An option can support expression rather than efficiency. It fails when one answer is transparently superior in every situation. Watch repeated choices and ask whether unused options are confusing, unattractive, or simply intended for a different player.

## 6. Spend limited space on a relationship

Limited slots can create opportunity costs among otherwise positive effects. A portfolio link, loadout item, route tool, or modifier must then justify its place. This is useful when a catalogue should remain relevant. It fails when a tiny slot limit creates constant inventory administration. Prototype a few distinct roles and make swapping easy before increasing the catalogue.

## 7. Put reward information at a deliberate point

Revealing a target before risk supports planning. Revealing it after success supports uncertainty about the outcome. Partial information can support investigation. It fails when players cannot understand the stakes or believe the result is arbitrary. Compare two reveal timings while keeping rewards and hazards the same; observe choice and explanation, not only duration.

## 8. Separate earned value from this attempt's risk

A small unbanked haul can create stakes while preserved achievements support attachment. This is useful when failure should invite another attempt. It fails if a single loss erases the player's main reason to care. Test the first failure deliberately and observe whether the player can identify a recovery plan.

## 9. Make common outcomes fast and rare outcomes distinct

Vary celebration proportionately. This supports contrast and repeated use. It fails when a long reveal accompanies every low-value result or when rare effects hide the item itself. Compare repeat-action pace and comprehension with several presentation lengths. Include sound-muted and reduced-motion observations.

## 10. Show why the result changed

A small before-and-after comparison can teach a system. A result report might highlight one feature, route, or action that mattered. This is useful in management and strategy games. It fails when an explanation is fake or omits a dominant hidden rule. Test whether the player can predict the direction of the next change after reading the feedback.

## 11. Turn a familiar rule into a new problem

Teach a rule, let the player practice it, then combine it with a second known rule. This creates variation without replacing the entire action. It fails when the combination introduces an unexplained exception. Prototype four situations using the same components and record whether each requires a different response.

## 12. Use constraints to make expression legible

A theme, size limit, palette, or limited set of pieces can help players begin creating and let others understand the result. This supports bounded creative toys. It fails when the constraint prevents the fantasy or the editor is too awkward. Test whether the player makes something they recognize as theirs and wants to show it.

## 13. Keep a small visible history

A record of a successful creation, discovery, or personal best can preserve a session's meaning. It fails when a history screen becomes an unreadable archive or records only giant totals. Save a few memorable milestones and observe what a returning player chooses to reopen.

## 14. Change a tool's behavior before multiplying its catalogue

Three tools with different uses can create more decisions than thirty cosmetically different tools. That is useful for a limited art budget. It fails when each new tool requires a new subsystem, animation set, or confusing input. List the shared implementation and the exact new interaction before approving a tool.

## 15. Make a new area change an experienced rule

New terrain can alter visibility, routes, tool effectiveness, or hazard timing. It can also introduce desirable rewards. It fails when the change is only price and color while marketing promises a new experience. Make a small contrasting section of the same map and test whether the old strategy still works unchanged.

## 16. Use authored modules before general procedural generation

A handful of known-good arrangements makes it easier to test pacing and fairness. Randomly choosing among them can still vary a session. It fails when every arrangement is functionally identical. Record what decision each module changes and which combinations should be prohibited.

## 17. Let mastery produce a visible difference

Efficiency, precision, or smart planning should be observable. This can support personal goals without adding models. It fails when better results depend mainly on purchased multipliers but are presented as skill. Separate raw equipment power from a comparable performance metric.

## 18. Give a low-stakes experiment early

Cheap reversibility can encourage trying an alternative configuration. This fits product builders, loadouts, and puzzles. It fails when every decision is reversible so freely that no choice matters. Let the player try one meaningful change and observe whether they explore voluntarily.

## 19. Use a clear stopping point

A completed run, banked haul, finished creation, or achieved milestone provides closure. It can also make a future goal understandable. It fails when a game disguises incomplete rewards to prevent exit. Ask what the player expects to do in a later session after the natural endpoint.

## 20. Let offline work prepare a decision

A completed assignment can enable an action on return. This connects continuity with active play. It fails when the return consists only of collecting cash or when absence is punished. Test several absence lengths and record the first active decision after the report.

## 21. Make another player observable before requiring interaction

A nearby creation, record, route, or achievement can spark interest without demanding cooperation. It suits a game that must work alone. It fails when veterans dominate every comparison. Show an achievable adjacent goal and allow players to ignore the social surface.

## 22. Add cooperation around a real task

Two players can coordinate complementary roles, compare solutions, or share a short objective. This is stronger than an unexplained friend multiplier when interaction is the goal. It fails if one person becomes a passive accessory. Test both players' actions, waiting, and sense of contribution.

## 23. Make public competition optional when loss is costly

A protected home can preserve investment while a shared activity adds tension. It fails if entering public play unknowingly exposes hours of progress. Prototype the recoverable stake and communicate it before participation. Watch how a newcomer and a stronger player experience the same rule.

## 24. Use personal bests before global rankings

A previous result supplies a reachable benchmark and a reason to retry. It can be cheap to implement. It fails if improving requires mindless repetition or incomparable paid power. Record a fair measurement domain, and show what action could improve it.

## 25. Expose a possibility without exposing every menu

A preview can make the next unlock desirable while postponing its detailed interface. It fails if the preview creates confusion or implies immediate access. Test what the player thinks is available now versus later. Hide irrelevant navigation, not information necessary to make a current decision.

## 26. Give help in response to hesitation

A timed hint can preserve exploration while preventing dead ends. It fails when hints interrupt players who are already acting or when a timer is treated as a universal optimum. Observe hesitation first, then test a narrow hint at that point. Permit explicit help for players who want it.

## 27. Restore control promptly after an outcome

A short settling moment helps the player understand a result; then return them to a meaningful action. It fails when celebration repeatedly steals the camera or blocks input. Measure action-to-ready time and watch whether players attempt inputs during the block.

## 28. Preserve the intended fantasy through the first purchase

An earned first upgrade should intensify the attraction the player came for. It fails when the game switches from a promising activity to a long shop tutorial. Put the upgrade near the action, make its change readable, and observe whether the player immediately wants to use it.

## 29. Turn duplicates into a chosen target

Conversion toward a desired objective can preserve progress during bad luck. It fits collection systems with bounded supply. It fails if conversion economics make the original reward meaningless or require confusing administration. Model both lucky and unlucky paths before changing the table.

## 30. Bound the systems that generate variety

Set explicit limits on active objects, modifiers, save records, and concurrent effects. This makes a combinatorial design supportable. It fails when limits destroy the fantasy or are invisible. Choose the smallest limits that allow interesting play, then test stress and recovery paths.

## 31. Let a creator show the actual moment

Readable action, a brief surprising outcome, a visible player reaction, and an artifact can support clips. It fails when the advertised moment is absent from ordinary play. Capture the playable build with its actual assets and compare the expected first session to what viewers receive.

## 32. Make a small content addition change an old decision

A new constraint, interaction, or optional objective can revive existing components. This is efficient when the original rules are strong. It fails when the addition only creates another currency or a mandatory daily chore. Before producing the asset, write the old decision and the new decision side by side.

## 33. Keep feedback proportional to its informational value

Use an immediate input response, a clear state change, and an appropriate value confirmation. Add effects where they clarify or enrich the event. It fails when every action produces so much visual noise that meaningful outcomes disappear. Test a busy scene on a small display and low settings.

## 34. Compare the expected and actual audience

A surprising bounce can come from attracting people who expected a different game. This is useful when acquisition changes. It fails if the developer blames all players instead of observing the opening. Ask unfamiliar viewers what they predict, then watch their first action in the actual game.

## 35. Make later complexity optional until it earns attention

An advanced detail panel can serve optimizers while a simple headline serves casual players. This supports broad accessibility. It fails when essential tradeoffs are hidden in the advanced panel. Test a novice's comprehension and an experienced player's ability to make informed choices separately.

## 36. Use one counterexample for every favored rule

For any confident design rule, ask where it would fail. Social competition can harm a relaxing creator game. Detailed choices can overwhelm a player seeking a routine. A finite story need not have prestige. Counterexamples improve fit; they do not imply that no useful design knowledge exists.

## Using the patterns in a concept review

Select one pattern for immediate action, one for variation, one for investment, and at most one social addition. Name the observed problem each addresses and the smallest test. Check **EXPLODE**, **LAST**, and **EARN** explicitly. If the feature has no connection to the intended promise, leave it out of the first slice.
