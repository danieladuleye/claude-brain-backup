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
