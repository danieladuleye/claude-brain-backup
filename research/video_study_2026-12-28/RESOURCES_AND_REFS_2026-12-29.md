# Curated Roblox & Game Dev Resources, Libraries, Assets & References (2026-12-29)

All resources below are verified open-source GitHub repositories, official documentation, or CC0 / commercial-free asset libraries (no random executables or unvetted installers).

---

## 1. Open-Source Roblox Luau Libraries & Frameworks

| Category | Library | Repo / Source | Why It Matters |
|---|---|---|---|
| **Data Persistence** | **ProfileStore** | `MadStudio / LMSTACK` (GitHub) | Modern successor to ProfileService; session-locking, auto-save, prevents teleport/server-hop data loss |
| **Networking (Buffers)** | **Blink** | `1Axen/blink` (GitHub) | IDL-compiled, type-safe `buffer`-backed Luau networking; massive bandwidth/latency win over raw RemoteEvents |
| **Networking (Buffers)** | **ByteNet** | `ffrostfall/ByteNet` (GitHub) | High-performance `buffer` networking library for Luau |
| **ECS** | **Jecs** | `Deciffy/jecs` (GitHub) | Lightweight, data-oriented Entity Component System for Luau |
| **Reactive State** | **Charm** | `littensudy/charm` (GitHub) | Atomic state management (Jotai-style) for Luau |
| **Reactive UI** | **Vide** | `centau/vide` (GitHub) | Fine-grained reactive UI library; pairs cleanly with Charm |
| **Declarative UI** | **Fusion** | `FusionLabsDev/Fusion` (GitHub) | Popular declarative reactive UI + spring/tween framework |
| **UI Springs** | **Spr** | `LPGhatguy/spr` (GitHub) | Target-driven damped spring animation for UI & CFrames |
| **Topbar UI** | **TopbarPlus** | `1ForeverHD/TopbarPlus` (GitHub) | Standard CoreGUI-compatible topbar icons & dropdowns |
| **Spatial Zones** | **ZonePlus** | `Forblox/ZonePlus` (GitHub) | Reliable player/part enter-exit zone tracking |
| **Melee Hitboxes** | **RaycastHitboxV4** | `Swordphin/raycastHitboxRbxl` (GitHub) | Attachment-based raycast melee hit detection |
| **Cleanup / GC** | **Trove** / **Janitor** | `Sleitnick/RbxUtil` / `howmanylimits/Janitor` | Deterministic connection/instance cleanup to prevent memory leaks |
| **Admin / Debug CLI** | **Cmdr** | `CmdrSuite/Cmdr` (GitHub) | Extensible in-game developer & admin command console |

*(Note: For projects using `roblox-game-setup` templates, `leifstout/networker` and `leifstout/dataservicetyped` are already standardized—check project `wally.toml` / `pesde.toml` before adding new dependencies.)*

---

## 2. AI Coding, Rojo & Studio MCP Toolkits (Reference & Patterns)

- **`rodrigo-guerraa/roblox-hub`** (GitHub) — Rojo + Wally + Selene + StyLua + `luau-lsp` + Lune + TestEZ + starter `CLAUDE.md` template.
- **`PROROBLOX43/roblox-devkit-ai`** (GitHub) — Multi-agent Claude Code toolkit with Luau safety hooks and Studio/Blender MCP integration.
- **`ColinEdw/RobloxStudioMCP`** & **`ZubeidHendricks/roblox-studio-mcp-claude-code`** (GitHub) — Open-source Studio MCP servers + plugins for 3D manipulation, GUI editing, and `view_scene` verification.
- **Safety Rule:** Always inspect third-party skill/MCP repos (and scan with SkillSpector) before installing or executing.

---

## 3. Free CC0 / Commercial-Safe 3D, PBR, HDRI, Icon & Audio Assets

### 3D Models, PBR Materials & HDRIs
- **Poly Haven** (`polyhaven.com`) — 100% **CC0** HDRIs (up to 16K), photoscanned seamless PBR textures, and 3D models.
- **ambientCG** (`ambientcg.com`) — 2,000+ **CC0** PBR materials & HDRIs (Color, Normal, Roughness, Displacement).
- **Kenney.nl** (`kenney.nl`) — **CC0** modular low-poly 3D kits, 2D sprites, UI packs, and punchy SFX.
- **Quaternius** (`quaternius.com`) — **CC0** stylized rigged 3D characters, animals, and monsters.
- **3D Valley** (`3dvalley.com`) — Cross-library search across CC0 3D sources with uniform GLB download.

### 2D Icons, Palettes, Motion & Animation
- **Game-Icons.net** — Thousands of monochrome SVG game icons (filter for **CC0** or credit CC BY 3.0).
- **Lospec** (`lospec.com`) — Curated stylized & pixel color palettes.
- **Easings.net** (`easings.net`) — MIT-licensed easing curve math & visual reference.
- **Mixamo** (`mixamo.com`) — Free-for-commercial-use humanoid auto-rigging & mocap library (FBX → Blender → Roblox).
- **OpenGameArt.org** & **Itch.io (CC0/Free tag)** — Community 2D/3D/VFX flipbook sprite sheets & audio (filter license to CC0).

### Game Audio & SFX
- **Sonniss GDC Audio Archives** (`sonniss.com`) — Hundreds of GB of commercial-free, no-attribution studio SFX packs (foley, weapons, ambience, UI).
- **Freesound.org** — Filter search strictly by **CC0** license for field recordings & raw SFX layers.
- **Roblox Creator Store Audio** (`Pro Sound Effects` + DevForum Community Sound Kits) — Free studio-grade recordings usable directly in Roblox.

### Roblox VFX & Lighting Plugins (DevForum Community Resources)
- **Open-Source Mesh Flipbook Pack** (*pewpewagent*, DevForum) — Mesh flipbooks, dissolve textures, shockwaves + `.rbxl` samples.
- **Flipdeck / CIX Library** — Studio VFX organizer plugins for particles, slashes, fire, and smoke.
- **Lighting Preset Manager / Zenlight** — Save/load Lighting + Atmosphere + Bloom + ColorCorrection JSON presets.

---

## 4. Game Design, Architecture & Marketing Bibles

- **Game Programming Patterns** (`gameprogrammingpatterns.com`, Robert Nystrom) — Free online book on decoupling, state, object pools, observers, and component architecture.
- **GDC Vault Free Content** (`gdcvault.com`) — Free GDC talks on core loops, F2P monetization, game feel, lighting, and audio.
- **HowToMarketAGame** (`howtomarketagame.com`, Chris Zukowski) — Hook clarity, capsule/thumbnail conversion, "Scientist of Games" genre research, pre-launch audience building.
- **GameAnalytics Roblox Benchmarks** — P50/P90/P99 D1 (`10.3%`/`15.9%`/`22.2%`), D7 (`1.6%` P50 / `9.1%` P99), Session Length (`9.8m` P50 / `21.1m` P99), ARPPU (`$0.70` P50 / `$2.33` P90 / `$55.31` P99).
- **Awesome-Gamedev** (`Calinou/awesome-gamedev`, `FronkonGames/Awesome-Gamedev`) — Curated directories of open-source game dev tools.
