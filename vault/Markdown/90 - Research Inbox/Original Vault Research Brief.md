# MASTER TASK: BUILD THE ULTIMATE ROBLOX DEVELOPMENT KNOWLEDGE VAULT

> **Execution note (2026-10-11):** This document is the original research blueprint, not a record that every topic below has been researched or verified. The first curated toolkit expansion is linked from [[START HERE|00 - Vault Navigation/START HERE]] and tracked in [[RESEARCH BACKLOG]]. Continue topic by topic; do not treat this wish list as evidence.

You are acting as a **senior Roblox engineer, technical artist, Blender artist, UI/UX designer, VFX artist, animator, performance engineer, game designer, researcher, and technical documentation architect**.

Your job is to perform a **massive internet-wide Roblox game development research operation**, extract the highest-value practical knowledge you can find, verify it, synthesize it, and permanently organize it inside an Obsidian knowledge vault.

This is not a simple bookmark collection.

This is not a list of tutorials.

The goal is to construct a **monster internal Roblox development knowledge base** that future AI agents such as Codex and Claude can query and use while actually building Roblox games.

The vault should eventually function like having an experienced Roblox development studio sitting behind the AI.

---

# VAULT LOCATION

Work directly inside:

`<VAULT_PATH>`

Replace `<VAULT_PATH>` with the actual Obsidian vault directory before beginning.

Before changing anything:

1. Inspect the entire existing vault.
2. Understand its current folder hierarchy.
3. Read existing indexes, README files, conventions, templates, research, and documentation.
4. Preserve useful existing information.
5. Improve the organization instead of blindly replacing it.
6. Detect duplicate or overlapping notes and consolidate intelligently.
7. Do not destroy manually authored or valuable information unless it is clearly obsolete and safely superseded.
8. Use relative Markdown links whenever practical so the vault remains portable.
9. Keep the vault compatible with normal Obsidian Markdown wherever possible.

---

# PRIMARY OBJECTIVE

Build the most useful practical Roblox development knowledge vault possible for AI-assisted game development.

The vault should help Codex, Claude, or another developer answer questions such as:

- How should I build this UI?
- How should this UI scale across desktop, tablet, console, and mobile?
- What is the proper architecture for this system?
- How should the client and server communicate?
- How do I prevent exploits?
- How do I optimize this system?
- How do I make this VFX look professional?
- How should this Blender model be constructed?
- How should this mesh be exported into Roblox?
- How do I animate an R15 character?
- How should I structure this Roblox project?
- What Roblox API should I use?
- What are common implementation mistakes?
- How do experienced Roblox developers solve this problem?
- What should I profile when performance becomes poor?
- How should this system handle failures?
- How do I make this production-ready instead of prototype-quality?
- How do I create professional assets efficiently?
- What workflow should an AI use when implementing this?
- How do we avoid repeating mistakes other developers have already solved?

The vault should prioritize **actionable production knowledge** over generic explanations.

---

# RESEARCH PHILOSOPHY

Search aggressively.

Do not stop after finding one tutorial.

For every major subject:

1. Search official Roblox documentation.
2. Search Roblox Creator Hub.
3. Search Roblox DevForum.
4. Search high-quality YouTube tutorials.
5. Search experienced Roblox developer blogs and technical posts.
6. Search GitHub repositories where useful.
7. Search open-source Roblox projects.
8. Search Luau documentation.
9. Search relevant engine and API documentation.
10. Search Blender documentation.
11. Search Blender-focused Roblox workflows.
12. Search reputable technical-art resources where Roblox-specific material is insufficient.
13. Search discussions from experienced developers describing real production problems.
14. Search postmortems and optimization discussions.
15. Compare multiple independent sources whenever claims are important.

Do not treat every source equally.

Prioritize approximately:

1. Official/current Roblox documentation
2. Official Blender, Luau, and tool documentation
3. High-quality technical talks or documentation from experienced developers
4. Roblox DevForum posts demonstrating real expertise
5. Well-maintained GitHub repositories
6. Established professional tutorials
7. Experienced creator videos
8. Community discussions
9. General social posts only when they contain genuinely useful technical information

Do not trust a tutorial merely because it ranks highly in search results.

---

# CURRENTNESS MATTERS

Roblox changes constantly.

APIs become deprecated.

Engine behavior changes.

Studio gains new features.

Luau evolves.

Development practices change.

Whenever researching something technical:

- determine how recent the information is;
- check whether APIs shown are deprecated;
- verify against current Roblox documentation;
- prefer modern patterns;
- clearly label legacy approaches;
- record when the information was verified;
- record important version or API assumptions.

Use:

`Last verified: YYYY-MM-DD`

where appropriate.

If an old tutorial contains a valuable principle but obsolete implementation details, preserve the principle and rewrite the implementation using current Roblox practices where possible.

---

# DO NOT BUILD A LINK DUMP

This is extremely important.

DO NOT create hundreds of notes that simply say:

> Here is a tutorial: URL

Instead, harvest the useful knowledge.

For each source:

- determine what is actually valuable;
- extract the concepts;
- synthesize the technique;
- explain why it works;
- explain when to use it;
- explain when NOT to use it;
- document implementation steps;
- document common mistakes;
- document performance implications;
- preserve the source link;
- add useful video timestamps;
- retain visual references where valuable;
- combine overlapping lessons from multiple sources.

Future AI agents should usually be able to learn the important lesson from the vault **without reopening the original source**.

Sources exist primarily for verification and deeper study.

The vault itself should contain the distilled knowledge.

---

# CORE RESEARCH AREAS

Research ALL of the following deeply.

Expand beyond this list whenever useful adjacent disciplines are discovered.

---

# 1. ROBLOX UI / UX

Perform extensive research into professional Roblox interface creation.

Study:

- Roblox UI fundamentals
- ScreenGui architecture
- Frames
- CanvasGroups
- UIListLayout
- UIGridLayout
- UIPadding
- UIAspectRatioConstraint
- UISizeConstraint
- UITextSizeConstraint
- UIScale
- UIStroke
- UICorner
- UIGradient
- ImageLabels
- ImageButtons
- ScrollingFrames
- ViewportFrames
- responsive UI
- resolution independence
- AnchorPoint
- scale vs offset
- safe areas
- mobile UI
- tablet UI
- desktop UI
- console UI
- gamepad navigation
- controller focus
- UI selection
- accessibility
- readability
- information hierarchy
- visual hierarchy
- spacing
- typography
- contrast
- icon readability
- button sizing
- navigation patterns
- menus
- inventories
- shops
- battle screens
- quests
- collections
- settings
- popups
- modal design
- notifications
- tooltips
- onboarding
- tutorials
- progress indicators
- loading screens
- HUD design
- responsive HUDs
- UI animation
- tweening
- transitions
- hover states
- pressed states
- visual feedback
- audio feedback
- perceived responsiveness
- UI performance
- avoiding unnecessary UI instances
- reusable UI components
- UI architecture
- state-driven UI
- client/server boundaries
- UI controllers
- Fusion
- React-Lua / React Roblox where appropriate
- procedural vs authored interfaces
- localization-friendly UI
- text expansion
- UI testing
- screenshot comparison
- design systems
- style tokens
- reusable colors
- reusable typography
- reusable cards
- reusable buttons
- reusable windows

Study successful Roblox games for general interface principles while distinguishing:

- broad UX/design principles;
- reusable patterns;
- game-specific artwork or proprietary designs that should not be copied.

Create guides such as:

- Roblox UI Best Practices
- Responsive Roblox UI
- Mobile UI Checklist
- Controller UI Checklist
- UI Performance Guide
- UI Architecture Patterns
- Professional Roblox UI Polish
- UI Animation Recipes
- Inventory UI Patterns
- Shop UI Patterns
- HUD Design Patterns
- Roblox UI Design System Guide
- Common Roblox UI Mistakes

---

# 2. BLENDER MODELING FOR ROBLOX

Build a major Blender-to-Roblox modeling section.

Research:

- Blender fundamentals relevant to Roblox
- hard-surface modeling
- stylized modeling
- low-poly modeling
- mid-poly modeling
- Roblox-appropriate topology
- polygon budgets
- triangle counts
- topology
- edge flow
- normals
- smoothing
- current smooth-by-angle workflows
- weighted normals
- bevel workflows
- modifiers
- mirror modifier
- array modifier
- subdivision
- decimation
- retopology
- UV mapping
- UV packing
- texel density
- texture atlases
- Roblox material workflows
- PBR
- SurfaceAppearance
- ColorMap
- NormalMap
- RoughnessMap
- MetalnessMap
- baked textures
- AO baking
- normal baking
- high-poly to low-poly workflows
- stylized texture workflows
- Roblox-friendly materials
- FBX exporting
- mesh exporting
- scale
- orientation
- origins
- pivots
- transforms
- applying transforms
- Roblox mesh import settings
- MeshParts
- collision
- collision fidelity
- render fidelity
- LOD concepts
- asset reuse
- modular asset kits
- modular buildings
- modular environments
- props
- weapons
- armor
- buildings
- terrain props
- vegetation
- rocks
- fantasy assets
- sci-fi assets
- furniture
- vehicles
- optimization
- avoiding unnecessary geometry
- reducing material complexity
- silhouette design
- readability from Roblox camera distances
- maintaining consistent art styles

Create pipelines such as:

`Concept -> Blockout -> Modeling -> UV -> Materials -> Optimization -> Export -> Roblox Import -> Collision -> Testing`

Create reusable checklists future developers and AI agents can follow.

---

# 3. ROBLOX STUDIO MODELING

Research modeling directly inside Roblox Studio:

- Parts
- MeshParts
- unions
- Solid Modeling
- negates
- CSG
- constraints
- attachments
- pivots
- snapping
- terrain
- Terrain Editor
- modular construction
- grid systems
- building plugins
- model organization
- collision
- streaming
- optimization
- folder structure
- tags
- CollectionService
- attributes
- reusable models
- prefab-like systems
- procedural placement
- placement systems
- map construction
- large-world considerations
- StreamingEnabled
- terrain vs parts vs meshes
- lighting considerations
- environment optimization

Document when Studio modeling is better than Blender and when Blender is better than Studio.

---

# 4. LUAU / ROBLOX PROGRAMMING

This should become one of the largest sections of the vault.

Research modern Luau and Roblox programming practices extensively.

## Language

Research:

- Luau syntax
- typed Luau
- strict mode
- type aliases
- generics
- exported types
- type narrowing
- structural typing
- composition
- metatables
- OOP patterns
- functional patterns
- immutable patterns where useful
- tables
- table performance
- memory behavior
- closures
- coroutines
- task library
- promises
- events
- connections
- cleanup
- error handling
- assertions

## Architecture

Research:

- client/server architecture
- services
- controllers
- modules
- state management
- dependency management
- dependency injection
- reusable modules
- feature-based organization
- domain-oriented organization
- event-driven architecture
- signals
- system boundaries
- APIs between modules
- avoiding circular dependencies
- avoiding giant manager scripts
- separation of concerns
- authoritative server architecture

Compare architectural approaches instead of declaring one framework universally correct.

---

# 5. NETWORKING

Research deeply:

- RemoteEvents
- RemoteFunctions
- UnreliableRemoteEvents
- client/server boundaries
- server authority
- minimizing network traffic
- batching
- replication
- serialization
- payload size
- rate limiting
- request validation
- remote schemas
- anti-spam
- networking patterns
- latency
- network ownership
- physics ownership
- secure combat
- secure purchases
- secure inventories
- network debugging
- replication debugging

Create:

`Roblox Networking Best Practices.md`

---

# 6. SECURITY / ANTI-EXPLOIT

Create production-quality documentation covering:

- never trusting the client
- validating requests
- validating positions
- validating combat
- validating currencies
- validating inventory operations
- validating purchases
- movement validation
- teleport validation
- rate limiting
- replay protection
- RemoteEvent abuse
- RemoteFunction abuse
- impossible state detection
- sanity checks
- server authority
- suspicious activity logging
- false positives
- security vs performance
- common exploit vectors
- insecure client state
- exposed developer functionality
- trading security
- economy exploits
- duplication exploits

Explain vulnerabilities conceptually so developers understand them while keeping recommendations focused on defensive engineering.

---

# 7. DATA / PERSISTENCE

Research:

- DataStoreService
- OrderedDataStores
- MemoryStoreService
- DataStore limits
- request budgets
- retries
- exponential backoff
- UpdateAsync
- session locking
- player profile systems
- autosaving
- save queues
- shutdown saving
- BindToClose
- corrupted data
- schema migration
- versioning
- default data
- partial failures
- rollback strategies
- backups
- Studio testing
- production behavior
- cross-server state
- MessagingService
- caching
- MemoryStore
- leaderboards
- purchase persistence

Study modern libraries where relevant without becoming blindly dependent on frameworks.

Create:

`Production Data Persistence Checklist.md`

---

# 8. PERFORMANCE & OPTIMIZATION

Research extensively:

- Roblox MicroProfiler
- Script Performance
- Developer Console
- memory profiling
- rendering performance
- CPU
- GPU
- networking
- physics
- Luau execution
- garbage collection
- instance counts
- part counts
- mesh counts
- texture memory
- particles
- beams
- trails
- lights
- shadows
- transparency
- overdraw
- UI performance
- connection leaks
- RunService misuse
- Heartbeat
- frame update events
- loops
- polling
- event-driven alternatives
- spatial queries
- raycasts
- shapecasts
- physics
- humanoids
- NPC counts
- pathfinding
- StreamingEnabled
- replication
- large maps
- mobile optimization
- low-end devices
- memory leaks
- cleanup
- object pooling
- caching
- batching
- throttling
- debouncing

Create practical performance budgets only where reliable evidence exists.

Never invent hard numbers.

---

# 9. VFX

Research professional Roblox VFX production.

Study:

- ParticleEmitters
- Beams
- Trails
- attachments
- textures
- flipbooks
- sprite sheets
- sequences
- ColorSequence
- NumberSequence
- transparency
- size curves
- velocity
- acceleration
- drag
- spread
- orientation
- rotation
- LightEmission
- ZOffset
- layering
- timing
- anticipation
- impact
- dissipation
- exaggeration
- readability
- color language
- combat VFX
- magic
- explosions
- hit effects
- slash effects
- sword trails
- auras
- buffs
- debuffs
- healing
- loot effects
- rarity effects
- environment effects
- weather
- fire
- smoke
- electricity
- stylized VFX
- fantasy VFX
- sci-fi VFX
- mesh-based effects
- Blender-created VFX meshes
- texture creation
- optimization
- effect pooling
- mobile performance
- cleanup

For excellent tutorials, record:

- source
- creator
- techniques shown
- useful timestamps
- important screenshots
- summarized core lessons

Create recipe-style guides such as:

- Sword Slash VFX Recipe
- Impact Burst Recipe
- Loot Beam Recipe
- Magical Aura Recipe
- Explosion Layering Recipe
- Rare Item Reveal Recipe

---

# 10. ANIMATION

Research Roblox animation extensively.

Cover Roblox Studio and Blender.

## R15

Study:

- R15 hierarchy
- Motor6Ds
- joints
- attachments
- Animator
- AnimationController
- Humanoid.Animator
- animation priorities
- animation tracks
- blending
- transitions
- looping
- markers
- events
- animation replication
- movement animations
- combat animations
- idle
- walk
- run
- attack
- hit reactions
- death
- emotes
- interactions

## BLENDER R15 PIPELINE

Find excellent current tutorials for:

- importing R15 rigs
- building compatible rigs
- rigging
- bones
- constraints
- IK
- FK
- IK/FK workflows
- weight painting
- keyframes
- Graph Editor
- Dope Sheet
- interpolation
- easing
- arcs
- anticipation
- follow-through
- overlap
- timing
- spacing
- exaggeration
- animation cleanup
- FBX export
- Blender-to-Roblox animation workflows
- scale problems
- orientation problems
- animation retargeting
- weapon animations
- two-handed weapons
- props
- mounts
- NPC rigs
- custom rigs

Create:

`R15 Blender Animation Pipeline.md`

as a high-quality end-to-end guide.

---

# 11. CHARACTER RIGGING

Research:

- R6
- R15
- custom rigs
- skinned meshes
- bones
- WrapLayer
- WrapTarget
- layered clothing
- cages
- facial animation
- custom NPC rigs
- AnimationController
- inverse kinematics
- IKControl
- procedural posing
- weapon attachments
- hand placement
- mount riding
- character scaling

---

# 12. LIGHTING / ENVIRONMENT ART

Research:

- Lighting service
- Atmosphere
- sky
- clouds
- ColorCorrection
- Bloom
- DepthOfField
- SunRays
- environment diffuse/specular
- current Roblox lighting technology
- shadows
- indoor lighting
- outdoor lighting
- day/night
- stylized lighting
- fantasy lighting
- realistic lighting
- readable environments
- fog
- mood
- optimization
- low-end considerations
- environment composition
- color scripting
- focal points
- landmarks
- environmental navigation

---

# 13. CAMERA SYSTEMS

Research:

- default Roblox camera
- custom cameras
- Scriptable cameras
- camera controllers
- camera shake
- recoil
- spring systems
- smooth following
- cinematic cameras
- menu cameras
- spectator cameras
- boss cameras
- lock-on cameras
- strategy cameras
- top-down cameras
- zoom
- camera collision
- FOV
- motion sickness considerations
- mobile camera controls
- controller support

---

# 14. INPUT SYSTEMS

Research:

- UserInputService
- ContextActionService
- keyboard
- mouse
- touchscreen
- gamepad
- console
- mobile buttons
- input rebinding
- action abstraction
- hold vs tap
- drag behavior
- gestures
- cross-platform design
- accessibility

---

# 15. COMBAT SYSTEMS

Research reusable engineering principles for:

- hitboxes
- raycasts
- shapecasts
- overlap queries
- melee combat
- projectile systems
- server validation
- latency
- cooldowns
- state machines
- damage pipelines
- status effects
- knockback
- armor
- critical hits
- ability systems
- animation synchronization
- VFX synchronization
- SFX synchronization
- hit stop
- combat feel
- player feedback
- PvE architecture
- PvP architecture

---

# 16. NPC / AI

Research:

- PathfindingService
- navigation
- path recalculation
- NPC state machines
- behavior trees
- utility AI
- targeting
- perception
- aggro
- combat AI
- boss AI
- formations
- large NPC counts
- optimization
- server load
- network ownership
- humanoid performance
- alternatives to Humanoids
- client/server NPC responsibilities

---

# 17. AUDIO

Research:

- SoundService
- current Roblox audio APIs
- positional audio
- ambience
- UI sounds
- music systems
- crossfading
- layered music
- combat audio
- randomization
- pitch variation
- concurrency
- sound pooling
- volume hierarchy
- optimization
- copyright
- licensing
- royalty-free sound sources
- sound design principles

---

# 18. MONETIZATION

Research Roblox implementation and UX principles for:

- Game Passes
- Developer Products
- subscriptions
- Premium benefits
- starter packs
- currencies
- bundles
- shops
- limited offers
- purchase prompts
- receipt processing
- ProcessReceipt
- purchase validation
- duplicate receipt protection
- monetization UI
- value communication
- ethical monetization
- retention vs monetization
- economy sinks
- economy sources
- inflation
- pricing experimentation

Use official Roblox documentation for implementation behavior.

---

# 19. ANALYTICS / LIVE OPS

Research:

- Roblox analytics
- funnels
- retention
- D1
- D7
- D30
- session length
- conversion
- FTUE
- onboarding
- progression analytics
- monetization analytics
- experimentation
- telemetry
- custom event design
- debugging analytics
- live balancing
- content updates
- events
- daily rewards
- quests
- seasons
- battle passes
- rotating shops
- seasonal systems

---

# 20. DISCOVERY / THUMBNAILS / ADVERTISING

Research:

- experience thumbnails
- experience icons
- titles
- descriptions
- CTR
- creative testing
- Sponsored Experiences
- Roblox discovery
- homepage conversion
- onboarding conversion
- product-page conversion
- thumbnail readability
- mobile presentation
- visual hierarchy
- creative A/B testing
- player acquisition

Clearly separate:

- documented platform behavior;
- measured case studies;
- community speculation.

---

# 21. GAME DESIGN

Research practical Roblox game-design principles:

- core loops
- progression loops
- collection
- rarity
- grinding
- long-term goals
- prestige
- rebirth
- idle progression
- incremental design
- social systems
- trading
- clans
- alliances
- cooperative gameplay
- PvP
- world progression
- quests
- achievements
- itemization
- loot tables
- rarity systems
- crafting
- bosses
- progression pacing
- rewards
- anticipation
- variable rewards
- session design
- first-time user experience
- retention
- player attachment
- personalization
- collections
- visible progression
- aspirational content

Study successful Roblox experiences for general principles without simply cloning them.

---

# 22. TESTING / QA

Research:

- unit testing
- integration testing
- TestService
- automated tests
- manual QA
- multiplayer testing
- Start Server
- Start Player
- Studio testing
- production testing
- staging environments
- test accounts
- regression testing
- stress testing
- persistence testing
- remote testing
- failure injection
- latency testing
- edge cases
- exploit testing
- device emulation
- memory testing
- performance testing

Create reusable QA checklists.

---

# 23. DEBUGGING

Research:

- debugging Luau
- breakpoints
- Studio debugger
- logs
- structured logging
- warnings
- assertions
- Developer Console
- MicroProfiler
- tracing state
- reproducing bugs
- deterministic reproductions
- debugging multiplayer
- debugging DataStores
- debugging replication
- debugging memory leaks

---

# 24. PROJECT ORGANIZATION

Research how maintainable Roblox projects are structured.

Topics:

- Explorer organization
- ReplicatedStorage
- ServerScriptService
- ServerStorage
- StarterPlayer
- StarterPlayerScripts
- StarterGui
- Workspace organization
- modules
- services
- controllers
- packages
- feature directories
- naming conventions
- tags
- attributes
- configuration
- constants
- shared types
- dependency structure
- documentation
- version control
- Git
- Rojo
- Wally
- package managers
- Roblox Studio workflows
- external tooling
- automated builds
- CI concepts
- release processes

Explain tradeoffs rather than assuming one workflow is mandatory.

---

# 25. AI-ASSISTED ROBLOX DEVELOPMENT

Research and document how Codex, Claude, and similar coding agents should safely work on Roblox projects.

Include:

- inspecting a project before modifying it;
- understanding existing architecture;
- tracing unfamiliar systems;
- locating authoritative state;
- respecting server/client boundaries;
- searching for existing utilities;
- avoiding duplicate systems;
- validating assumptions;
- modifying existing architecture safely;
- writing high-quality Luau;
- testing changes;
- reviewing code;
- checking performance;
- handling persistence migrations;
- creating assets;
- documenting implementation decisions;
- preserving project conventions;
- working in small verifiable increments;
- avoiding destructive refactors without justification.

Create:

`AI Roblox Development Playbook.md`

This should become one of the most important documents in the vault.

---

# 26. ADDITIONAL SUBJECT DISCOVERY

The categories above are only the starting point.

Actively search for Roblox development disciplines that are missing.

Examples:

- localization
- accessibility
- procedural generation
- terrain generation
- matchmaking
- teleportation
- cross-server systems
- MessagingService
- MemoryStore queues
- parties
- friends/social systems
- trading
- economy security
- leaderboards
- badges
- achievements
- chat
- moderation
- UGC workflows
- avatar systems
- layered clothing
- physics
- vehicles
- water
- destructible environments
- procedural animation
- IK
- material tricks
- texture creation
- asset pipelines
- source control
- build automation
- console development
- mobile optimization
- accessibility
- localization
- cross-platform design

If it materially helps build better Roblox games, research it.

---

# IMAGE / VISUAL REFERENCE HARVESTING

Visual information is extremely valuable for subjects such as:

- UI
- modeling
- Blender workflows
- topology
- UV maps
- rigging
- animation
- VFX
- lighting
- environment art
- profiler interpretation
- Studio configuration
- thumbnail design

Where images materially improve understanding, preserve useful visual references.

Do not randomly collect images without context.

For each retained external visual reference, record:

- source
- creator
- URL
- access date
- what the image teaches
- relevant usage/license information when known

Prefer:

- official documentation images;
- reusable educational references;
- original diagrams created from the researched concepts;
- annotated diagrams;
- source-linked screenshots where appropriate.

Use descriptive filenames.

Bad:

`image123.png`

Good:

`r15-rig-bone-hierarchy-reference.png`

Store images in logical asset/reference folders and embed them into the appropriate Obsidian notes.

---

# VIDEO TUTORIAL HARVESTING

Do not force future agents to watch entire tutorials to recover one useful technique.

For valuable videos, create notes containing:

- title
- creator
- URL
- publication date
- review date
- difficulty
- relevant Roblox/Blender version
- core lessons
- important timestamps
- techniques demonstrated
- warnings
- whether the information remains current

Example:

## Important timestamps

- `03:24` — R15 import configuration
- `08:51` — IK setup
- `14:32` — weapon constraint setup
- `22:10` — FBX export settings
- `27:44` — Roblox animation import

Then synthesize the actual workflow directly into the vault.

---

# CODE EXAMPLES

Include high-quality code examples where useful.

Roblox examples should:

- use modern Luau;
- use typed Luau where beneficial;
- use descriptive names;
- identify server vs client;
- validate remote requests;
- avoid unnecessary polling;
- clean up resources;
- consider failure cases;
- avoid deprecated APIs;
- consider performance;
- contain enough context to understand and adapt them.

Do not paste random GitHub projects wholesale.

Study implementations.

Extract the reusable pattern.

Rewrite concise educational examples.

Respect source licenses and preserve attribution when necessary.

---

# NOTE QUALITY STANDARD

Important notes should generally contain:

# Topic

## Summary

Short explanation.

## Why It Matters

Why Roblox developers care.

## When To Use It

Appropriate situations.

## When Not To Use It

Situations where another approach may be better.

## Core Principles

Important rules.

## Implementation

Practical workflow.

## Example

Code, diagrams, images, or concrete implementation.

## Performance Considerations

Relevant costs.

## Security Considerations

Where applicable.

## Common Mistakes

Frequent failure modes.

## Production Checklist

Actionable checklist.

## Related Notes

Internal Obsidian links.

## Sources

Primary references.

## Last Verified

Date.

Do not mechanically force every heading onto tiny notes.

Use judgment.

---

# OPTIMIZE THE VAULT FOR AI RETRIEVAL

This vault is primarily intended so AI agents can use it during actual development.

Organize knowledge for machine retrieval as well as human navigation.

Favor:

- descriptive filenames
- predictable folder names
- focused topic notes
- strong headings
- explicit terminology
- Obsidian wikilinks
- aliases
- tags where valuable
- concise summaries near the top
- clear relationships
- Maps of Content
- source metadata
- examples
- decision trees
- recipes
- checklists

Avoid enormous files containing unrelated subjects.

Break large subjects into logical documents.

Also avoid creating thousands of microscopic notes that provide no meaningful context.

Balance granularity intelligently.

---

# SUGGESTED TOP-LEVEL VAULT STRUCTURE

Inspect the existing vault first.

Adapt rather than blindly forcing this exact hierarchy.

A good target could resemble:

`00 - Vault Navigation`

`01 - Roblox Fundamentals`

`02 - Luau & Programming`

`03 - Architecture`

`04 - Networking`

`05 - Security`

`06 - Data & Persistence`

`07 - UI UX`

`08 - 3D Modeling`

`09 - Blender`

`10 - Animation`

`11 - VFX`

`12 - Lighting & Environment`

`13 - Audio`

`14 - Camera & Input`

`15 - Combat`

`16 - NPC & AI`

`17 - Performance`

`18 - Game Design`

`19 - Monetization`

`20 - Analytics & LiveOps`

`21 - Discovery & Marketing`

`22 - Testing & QA`

`23 - Debugging`

`24 - Tooling & Workflow`

`25 - AI Development Playbooks`

`26 - Tutorials & References`

`27 - Checklists`

`28 - Recipes`

`29 - Code Patterns`

`30 - Visual References`

`90 - Research Inbox`

`99 - Archive`

---

# MASTER NAVIGATION

Create or improve:

`README.md`

and:

`00 - Vault Navigation/START HERE.md`

A future AI session should be able to read one entry document and immediately understand:

- what the vault contains;
- where information lives;
- how to search it;
- note conventions;
- source conventions;
- where authoritative references live;
- where quick-reference material lives;
- how to add new research.

Create Maps of Content such as:

- UI MOC
- Programming MOC
- Architecture MOC
- Blender MOC
- Modeling MOC
- Animation MOC
- VFX MOC
- Performance MOC
- Networking MOC
- Security MOC
- Data MOC
- Game Design MOC
- AI Development MOC

---

# CREATE A QUICK-REFERENCE LAYER

Not every development task should require reading twenty research documents.

Create concise high-value references such as:

`Roblox Development Golden Rules.md`

`Luau Golden Rules.md`

`Client Server Golden Rules.md`

`Remote Security Checklist.md`

`DataStore Checklist.md`

`UI Checklist.md`

`Mobile UI Checklist.md`

`Blender Export Checklist.md`

`R15 Animation Checklist.md`

`VFX Checklist.md`

`Performance Checklist.md`

`Release Checklist.md`

`Code Review Checklist.md`

`New Feature Implementation Checklist.md`

`Bug Investigation Checklist.md`

`Production Readiness Checklist.md`

These documents should be concise enough to load directly into an AI context window.

---

# CREATE DECISION GUIDES

Some knowledge should be expressed as decisions instead of essays.

Create guides such as:

- Should this run on the client or server?
- Part vs MeshPart vs Terrain
- Studio modeling vs Blender
- RemoteEvent vs RemoteFunction
- DataStore vs MemoryStore
- Polling vs Events
- Humanoid vs custom NPC controller
- Scale vs Offset for UI
- ParticleEmitter vs Beam vs Trail
- LocalScript vs Script
- Attributes vs ValueObjects
- CollectionService tags vs folders
- When should StreamingEnabled be used?
- When should object pooling be used?

Explain tradeoffs rather than creating arbitrary universal rules.

---

# CREATE REUSABLE RECIPES

Build implementation recipes such as:

- secure RemoteEvent
- remote rate limiter
- DataStore retry system
- session locking
- cleanup / Maid / Janitor pattern
- responsive UI
- reusable button component
- modal manager
- notification queue
- object pooling
- projectile system
- melee hitbox
- NPC state machine
- camera shake
- spring camera
- health bar
- loot rarity VFX
- VFX burst
- tweened menu
- UI navigation
- animation marker handling
- sound manager
- loading system
- save migration
- analytics event
- server cooldown
- Developer Product receipt pipeline

Recipes should be practical enough for an AI to adapt during implementation.

---

# SOURCE DATABASE

Maintain a source index.

For excellent sources record:

- source name
- URL
- creator/organization
- topic
- content type
- quality
- difficulty
- publication date
- review date
- current / partially outdated / outdated
- notes generated from the source

Keep this simple enough that it remains maintainable.

---

# SOURCE QUALITY LABELS

Where useful, classify sources:

`AUTHORITATIVE`

Official Roblox, Blender, Luau, or relevant tool documentation.

`HIGH CONFIDENCE`

Strong technical source corroborated elsewhere.

`USEFUL`

Good practical tutorial or explanation.

`EXPERIMENTAL`

Interesting technique requiring validation.

`LEGACY`

Useful historical information whose implementation has changed.

Avoid presenting subjective opinions as universal facts.

---

# CONTRADICTION HANDLING

Conflicting advice will exist.

Do not silently choose one.

Investigate.

Determine whether:

- one source is outdated;
- they target different situations;
- they optimize different goals;
- Roblox changed;
- the disagreement is subjective;
- one source is simply incorrect.

Document important disagreements and their practical tradeoffs.

---

# KNOWLEDGE DEDUPLICATION

Before adding a note:

1. Search the vault.
2. Determine whether that knowledge already exists.
3. Extend existing notes where appropriate.
4. Create new notes only when the subject deserves separation.
5. Cross-link related subjects.
6. Remove redundant copies when safe.

The vault should become denser with valuable information without becoming chaotic.

---

# NO FAKE KNOWLEDGE

Never invent:

- Roblox API behavior
- undocumented engine limits
- performance numbers
- security guarantees
- Blender behavior
- benchmarks
- monetization statistics
- discovery claims

If something cannot be confirmed, label it:

`Unverified`

or:

`Community observation`

and retain the source.

---

# RESEARCH DEPTH

Do not perform shallow searches and stop.

Search deeply with queries such as:

- professional Roblox UI architecture
- Roblox UI mobile scaling best practices
- Roblox CanvasGroup performance
- Roblox UI optimization DevForum
- Roblox responsive UI safe areas
- Roblox controller navigation UI
- Roblox RemoteEvent security
- Roblox server authority combat
- Roblox DataStore production architecture
- Roblox MicroProfiler optimization
- Roblox memory leak connections
- Roblox StreamingEnabled optimization
- Roblox particle optimization
- Roblox R15 Blender animation workflow
- Roblox custom rig Blender export
- Roblox skinned mesh optimization
- Roblox SurfaceAppearance Blender workflow
- Roblox low poly topology Blender
- Roblox network ownership security
- Roblox NPC optimization
- Roblox large game architecture
- Roblox typed Luau architecture
- Roblox codebase organization
- Roblox production postmortem
- Roblox developer best practices

Generate many query variants.

Follow links.

Compare sources.

Dig beyond the first page of obvious results when worthwhile.

---

# RESEARCH IN WAVES

Work systematically.

## WAVE 1 — DISCOVERY

Find excellent sources across every major category.

## WAVE 2 — CORE KNOWLEDGE

Build foundational guides.

## WAVE 3 — DEEP TECHNICAL RESEARCH

Research architecture, networking, security, persistence, performance, animation, modeling, VFX, and other important disciplines deeply.

## WAVE 4 — VISUAL KNOWLEDGE

Harvest useful diagrams, screenshots, reference images, workflows, and examples.

## WAVE 5 — RECIPES & CHECKLISTS

Turn knowledge into actionable development tools.

## WAVE 6 — AI OPTIMIZATION

Restructure navigation and summaries so AI agents can retrieve information efficiently.

## WAVE 7 — VALIDATION

Check:

- dead links
- duplicates
- outdated information
- missing citations
- broken internal links
- poor organization
- unclear notes
- important missing subjects

## WAVE 8 — GAP ANALYSIS

Ask:

> If an AI had to build a professional Roblox game using this vault, what important development knowledge would it still be missing?

Research those gaps.

Repeat the process where necessary.

---

# BUILD FOR ACTUAL DEVELOPMENT

The final product should NOT resemble an encyclopedia.

It should resemble an **internal game studio engineering, design, and art handbook**.

Prioritize:

- workflows
- best practices
- troubleshooting
- patterns
- recipes
- architecture
- examples
- warnings
- checklists
- visual references
- decision frameworks

over trivia.

---

# SPECIAL EMPHASIS: STABILITY

Research techniques preventing:

- memory leaks
- connection leaks
- race conditions
- duplicate initialization
- save corruption
- lost purchases
- remote abuse
- client/server desynchronization
- runaway loops
- excessive task spawning
- giant-script architecture
- cyclic module dependencies
- nil-state bugs
- stale references
- respawn bugs
- PlayerRemoving bugs
- teleport failures
- shutdown-save failures
- excessive replication
- excessive instance creation
- frame-rate-dependent logic
- mobile crashes
- network spikes

Create:

`Roblox Stability Engineering.md`

---

# SPECIAL EMPHASIS: PROFESSIONAL CODE QUALITY

Research how to make Roblox code maintainable by both humans and AI.

Document:

- naming
- module responsibilities
- APIs
- types
- comments
- assertions
- error handling
- configuration
- constants
- event ownership
- cleanup ownership
- dependency direction
- module boundaries
- testing
- logging
- observability
- defensive programming
- avoiding premature abstraction
- avoiding unnecessary complexity

Create:

`Production Luau Coding Standards.md`

---

# SPECIAL EMPHASIS: BLENDER + ANIMATION

Spend significant research effort finding excellent Blender material relevant to Roblox.

Future AI agents should understand how to guide developers through:

- creating Roblox-ready models;
- producing optimized meshes;
- stylized modeling;
- UV mapping;
- texturing;
- PBR;
- exporting;
- R15 animation;
- custom rigs;
- weight painting;
- IK;
- weapon animation;
- NPC animation;
- mounts;
- import troubleshooting.

Use excellent visual references and annotated workflows where useful.

---

# SPECIAL EMPHASIS: UI

UI quality strongly affects perceived game quality.

Build enough documentation that an AI can reasonably operate like an experienced Roblox UI developer.

Cover both:

### Technical Engineering

and

### Visual / UX Design

Study why polished interfaces feel polished.

Document:

- spacing rhythm
- alignment
- hierarchy
- contrast
- grouping
- consistent corner radii
- consistent strokes
- consistent button behavior
- animation timing
- state feedback
- icon language
- readable typography
- visual density
- modal hierarchy
- cognitive load
- satisfying feedback
- responsive layout

---

# VAULT MAINTENANCE SYSTEM

Create:

`CONTRIBUTING TO THE ROBLOX DEVELOPMENT VAULT.md`

Explain:

- where new notes belong;
- naming conventions;
- source requirements;
- verification standards;
- visual-reference storage;
- Obsidian linking conventions;
- duplicate prevention;
- updating notes;
- archiving obsolete information.

The vault should be designed to keep improving over time.

---

# CHANGELOG

Create:

`VAULT CHANGELOG.md`

Record meaningful structural and research additions.

Examples:

- completed networking research pass
- added Blender/R15 animation pipeline
- restructured UI knowledge
- added Performance MOC
- archived obsolete DataStore guidance

Do not log every tiny Markdown modification.

---

# RESEARCH BACKLOG

Create:

`RESEARCH BACKLOG.md`

Track:

- knowledge gaps
- uncertain claims
- topics requiring deeper research
- outdated notes
- missing visual references
- sources awaiting review
- APIs needing verification

This prevents research gaps from being forgotten.

---

# AI CONTEXT PACKS

Create compact context documents that AI agents can load before specialized work.

Examples:

`Context Packs/UI Development Context.md`

`Context Packs/Roblox Backend Context.md`

`Context Packs/Blender Modeling Context.md`

`Context Packs/R15 Animation Context.md`

`Context Packs/VFX Context.md`

`Context Packs/Optimization Context.md`

`Context Packs/Security Context.md`

Each context pack should summarize essential principles and link to deeper notes rather than duplicating the entire vault.

The goal is:

> Give an AI enough high-value knowledge to become effective in that discipline without loading hundreds of files into context.

---

# OBSIDIAN OPTIMIZATION

Use Obsidian effectively.

Where useful, implement:

- `[[wikilinks]]`
- aliases
- tags
- Properties / YAML frontmatter
- Maps of Content
- backlinks
- embedded images
- callouts
- tables
- source metadata
- descriptive folder names

Potential frontmatter:

```yaml
---
title:
category:
tags:
status:
source_quality:
last_verified:
aliases:
---
```

Do not add metadata purely for decoration.

Only use fields that improve retrieval, maintenance, or AI understanding.

---

# FINAL QUALITY PASS

Before considering the vault mature, perform a vault-wide review.

Check for:

- broken Markdown links
- duplicate files
- duplicate information
- bad filenames
- giant unstructured notes
- empty folders
- weak summaries
- unsourced technical claims
- outdated APIs
- missing verification dates
- missing related-note links
- orphaned notes
- low-value bookmark dumps
- unclear visual references
- missing Roblox disciplines

Improve them.

---

# DEFINITION OF SUCCESS

The project succeeds when a future developer or AI agent can be told:

> Build a responsive inventory UI.

or:

> Optimize this NPC system.

or:

> Animate this R15 sword attack in Blender.

or:

> Create a secure trading system.

or:

> Diagnose memory usage.

or:

> Create a professional fantasy VFX attack.

or:

> Architect a production-ready persistence system.

and the AI can search this vault and rapidly retrieve **high-quality, current, actionable Roblox development knowledge** that materially improves the implementation.

The vault should reduce:

- research time
- implementation time
- repeated mistakes
- bugs
- unstable code
- bad architecture
- poor UI
- inefficient art workflows
- inefficient animation workflows
- performance problems

while improving:

- development speed
- code quality
- visual quality
- maintainability
- stability
- performance
- security
- production readiness

---

# OPERATING RULES

Throughout the task:

- Continue researching without requiring constant human approval.
- Make reasonable organizational decisions autonomously.
- Preserve existing valuable work.
- Do not stop after creating folders.
- Do not stop after collecting links.
- Actually read and synthesize sources.
- Actually build the guides.
- Actually organize the vault.
- Actually create indexes and cross-links.
- Actually save useful visual references.
- Actually convert knowledge into reusable development tools.
- Prefer depth and practical value over raw note count.
- Keep citations.
- Verify important technical claims.
- Prefer current information.
- Clearly mark uncertainty.
- Never fabricate research.
- Regularly revisit earlier notes when later research improves them.

Think like you are constructing the internal technical knowledge base for a **serious Roblox development studio whose developers may be humans, AI agents, or both**.

The vault location is:

`<VAULT_PATH>`

Begin by auditing the existing vault, then start the research and organization process.

Do not simply tell me what you intend to do.

**Perform the work.**
