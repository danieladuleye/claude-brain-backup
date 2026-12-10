# GitHub Roblox Resources Catalog
> Compiled 2026-12-04 — open-source libraries, tools, and frameworks for Roblox development

---

## Curated Lists (Start Here)
| Repo | What it covers |
|------|---------------|
| [awesome-roblox/awesome-roblox](https://github.com/awesome-roblox/awesome-roblox) | The main awesome list — covers everything |
| [phoenixcausesoof/awesome-roblox](https://github.com/phoenixcausesoof/awesome-roblox) | Alternative curated list |
| [elevenpassin/awesome-roblox](https://github.com/elevenpassin/awesome-roblox) | Older but has unique entries |
| [JodeRBX/awesome-roblox](https://github.com/JodeRBX/awesome-roblox) | Another fork with additions |

---

## Networking & Replication
| Library | Approach | Repo |
|---------|----------|------|
| **ByteNet** | Buffer serialisation, strict Luau, ~124★ | [ffrostfall/ByteNet](https://github.com/ffrostfall/ByteNet) |
| **ByteNet Max** | ByteNet fork with RemoteFunction support | [Elitriare/ByteNet-Max](https://github.com/Elitriare/ByteNet-Max) |
| **Blink** | IDL compiler → Luau buffer networking | [1Axen/Blink](https://github.com/1Axen/Blink) |
| **Red** | Blazingly fast + simple API | [red-blox/Red](https://github.com/red-blox/Red) |
| **BridgeNet2** | Earlier generation, by ffrostflame | [ffrostflame/BridgeNet2](https://github.com/ffrostflame/BridgeNet2) |
| **BlinkBlox** | Blink-based, server safe for open internet | DevForum only (2026) |

**Pick**: ByteNet or Blink for new projects. ByteNet Max if you need request/response. Red for simplicity.

---

## UI Frameworks
| Library | Style | Repo |
|---------|-------|------|
| **react-luau** | Official React port for Roblox | [littensy/react-luau](https://github.com/littensy/react-luau) |
| **Fusion** | Reactive state-driven UI | [dphfox/Fusion](https://github.com/dphfox/Fusion) |
| **Vide** | Reactive Luau UI, lighter than Fusion | [littensy/vide](https://github.com/littensy/vide) |
| **Iris** | Immediate-mode (Dear ImGui style) | [SirMallard/Iris](https://github.com/SirMallard/Iris) |
| **Nova UI** | Component-based | DevForum |
| **Roact** (deprecated) | Original React-like, superseded by react-luau | [Roblox/roact](https://github.com/Roblox/roact) |

**Pick**: react-luau is the future standard. Iris for debug/dev UIs.

---

## Data & Economy
| Library | Purpose | Repo |
|---------|---------|------|
| **ProfileStore** | Official successor to ProfileService | [MadStudioRoblox/ProfileStore](https://github.com/MadStudioRoblox/ProfileStore) |
| **ProfileService** | Session-locked player data (legacy) | [MadStudioRoblox/ProfileService](https://github.com/MadStudioRoblox/ProfileService) |
| **DataStore2** | Ordered backups, berezaa's classic | [Kampfkarren/DataStore2](https://github.com/Kampfkarren/DataStore2) |
| **Lyra** | Lightweight data management | [Nezuo/Lyra](https://github.com/Nezuo/Lyra) |
| **Lapis** | Document-based DataStore wrapper | [nezuo/lapis](https://github.com/nezuo/lapis) |
| **Diary** | Lightweight, typed data saving | DevForum |
| **VirtualStore** | In-memory DataStore mock for testing | DevForum |

**Pick**: ProfileStore for production games. Lapis if you want document-style.

---

## Animation Systems
| Library | Purpose | Repo |
|---------|---------|------|
| **Motix** | Runtime animation player | DevForum |
| **Fluxa** | Smooth animation blending | DevForum |
| **Crunchyroll** (Roblox) | Runtime anim framework | DevForum |
| **RootMotion** | Root motion extraction | DevForum |
| **R6 IK+FK Blender Rig** | Blender rig for R6 characters | DevForum / GitHub |

---

## AI & NPC Systems
| Library | Architecture | Source |
|---------|-------------|--------|
| **TreeAI** | Behavior tree module + plugin | [DevForum](https://devforum.roblox.com/t/treeai-easily-create-behavior-trees-for-your-npcs/4034006) |
| **BehaviorTrees3 + Visual Editor** | Classic BT library with visual editor | [DevForum](https://devforum.roblox.com/t/behaviortrees3-btrees-visual-editor-v30/836158) |
| **Goal (GOAP)** | Goal-oriented action planning (DEPRECATED) | [DevForum](https://devforum.roblox.com/t/goal-a-goap-goal-oriented-action-planning-system-for-roblox/4155420) |
| **SuperbulletNPC** | Full NPC system: pathfinding + sight + behavior | [Froredion/Comprehensive-NPC-System](https://github.com/Froredion/Comprehensive-NPC-System) |
| **PathfindingModule** | State-driven AI movement | [DevForum](https://devforum.roblox.com/t/pathfindingmodule-state-driven-ai-movement-system/4625133) |
| **Finite State Machines** | Deterministic + non-deterministic FSM | [DevForum](https://devforum.roblox.com/t/deterministic-and-non-deterministic-finite-machines/3968847) |

**Pick**: TreeAI or BehaviorTrees3 for behavior trees. SuperbulletNPC for a full drop-in NPC system.

---

## Terrain & Procedural Generation
| Project | Features | Source |
|---------|----------|--------|
| **Runtime Parallel Terrain** | Chunk-based, parallel Luau, caves, vegetation | [DevForum](https://devforum.roblox.com/t/open-source-runtime-parallel-terrain-generation-with-caves-springs-and-vegetation/4732451) |
| **Procedural Terrain Generator** | Non-default terrain, MIT license | [DevForum](https://devforum.roblox.com/t/procedral-terrain-generator-open-source/576207) |
| **Rochipelago** | Non-voxel blocky islands | From awesome-roblox |
| **Infinite Terrain Plugin** | Studio plugin for infinite terrain | [DevForum](https://devforum.roblox.com/t/1405906) |
| **Odyssey Terrain Editor** | Procedural triangle terrain plugin | [DevForum](https://devforum.roblox.com/t/updated-v3-odyssey-terrain-editor-procedural-triangle-terrain-plugin/4646900) |
| **Minetest chunk server** | Webserver for chunk gen | [EricApostal/minetest-rblx-chunkgen](https://github.com/EricApostal/minetest-rblx-chunkgen) |

---

## Project Templates & Starters
| Repo | What you get |
|------|-------------|
| [grilme99/roblox-project-template](https://github.com/grilme99/roblox-project-template) | Rojo + Wally + Selene + Stylua, CI/CD |
| [iceeburr/roblox-template](https://github.com/iceeburr/roblox-template) | Minimal Rojo starter |
| [crabzzai/basegame](https://github.com/crabzzai/basegame) | Full base game with systems |
| jecs-template | ECS-based game template |

---

## Studio Plugins (Open Source)
| Plugin | Purpose | Source |
|--------|---------|--------|
| **F3X Building Tools** | Classic building toolkit | [F3XTeam/ROBLOX-Building-Tools](https://github.com/F3XTeam/ROBLOX-Building-Tools) |
| **Rojo** | Filesystem ↔ Studio sync (industry standard) | [rojo-rbx/rojo](https://github.com/rojo-rbx/rojo) |
| **Azul** | Studio-first two-way sync | [DevForum](https://devforum.roblox.com/t/azul-easy-powerful-studio-first-two-way-sync/4159808) |
| **CodePlug** | VS Code ↔ Studio sync | [DevForum](https://devforum.roblox.com/t/codeplug-beta-roblox-vs-code-sync-plugin-custom-server-app/3984867) |
| **Roxlit** | AI tools (Claude/Cursor) → Studio via MCP | [roxlit/installer](https://github.com/roxlit/installer) |
| **Maui** | Pack modules as executable Luau scripts | [DevForum](https://devforum.roblox.com/t/maui-packing-modules-as-executable-luau-scripts/2134642) |

---

## Blender → Roblox Pipeline
| Tool | Purpose | Source |
|------|---------|--------|
| **Official Roblox Blender Plugin** | Direct Blender → Studio transfer | [Roblox docs](https://create.roblox.com/docs/en-us/art/modeling/roblox-blender-plugin) |
| **NExport** | Alternative glTF/OBJ export from Studio | [DevForum](https://devforum.roblox.com/t/nexport-an-alternative-to-robloxs-gltfobj-export/4603684) |
| **EasyMesh Batch Exporter** | Batch export meshes (FBX/OBJ/glTF) | [Blender Extensions](https://extensions.blender.org/add-ons/easymesh-batch-exporter/) |
| **Embark blender-tools** | Game dev import/export standardisation | [embarkstudios/blender-tools](https://github.com/embarkstudios/blender-tools) |

**Export settings**: FBX Units Scale, Blender meters = Roblox studs at 0.01 scale.

---

## AI Integration & MCP Bridges
| Tool | What it does | Source |
|------|-------------|--------|
| **Official Roblox MCP** | Generate mesh/avatar/animation/material/scene | Built into Studio |
| **robloxstudio MCP** | Runtime eval, profiling, full Studio control | Your installed plugin |
| **weppy-roblox-mcp** | Alternative Roblox MCP | [hope1026/weppy-roblox-mcp](https://github.com/hope1026/weppy-roblox-mcp) |
| **RobloxAIBuilder** | AI coding copilot plugin for Studio | [DevForum](https://devforum.roblox.com/t/robloxaibuilder-plugin-ai-assistant-coding-copilot-building/4528734) |
| **Roblox Cube 3D** | Free AI mesh gen inside Studio | Creator Hub |

---

## Tags
#roblox #github #open-source #resources #networking #ui #data #animation #ai #terrain #blender #studio-plugins
