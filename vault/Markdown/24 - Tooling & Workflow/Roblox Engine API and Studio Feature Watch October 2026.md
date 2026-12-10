# Roblox Engine API and Studio Feature Watch — October 2026

Snapshot reviewed 2026-10-11. The live Creator Hub Engine API index currently lists **625 classes**. Other aggregate counts differed between the class index and the standalone data-type page during this review, so use the live index rather than carrying those counts forward. The class count and membership change; always re-open the live index and exact class page when implementing. This note deliberately teaches how to inspect the whole API surface rather than freeze a stale copy of hundreds of classes.

## Learn any Instance or engine API without guessing

Start at the official [Engine API reference](https://create.roblox.com/docs/reference/engine) or its [machine-readable index](https://create.roblox.com/docs/reference/engine/llms.txt). It exposes the complete current class tree and the class pages. For every unfamiliar class/service/property/method, inspect:

1. Inheritance: what base class it extends, and inherited behavior.
2. Creatability, service-only rules, and whether it is usable at runtime or only in Studio/plugins.
3. Security/capability requirements, thread-safety and scriptability tags, and whether it is client/server accessible.
4. Defaults, units, coordinate spaces, valid enum values, replication, network ownership, and when values take effect.
5. Events/lifecycle: creation, parenting, streaming, removal, destruction, respawn, and cleanup.
6. Limits, quotas, device support, permissions, data costs, and failure/yield behavior.
7. Deprecation or replacement guidance, release notes, and beta flags. An API being visible in Studio does not mean it is published or available to every client.
8. A minimal disposable-place reproduction and a real target-device test for behavior that affects players.

### Fast search paths

- [All engine classes](https://create.roblox.com/docs/reference/engine/classes) — current discoverable class list.
- [Base `Instance`](https://create.roblox.com/docs/reference/engine/classes/Instance) — lifecycle, hierarchy, attributes/tags, cloning, and inherited contracts.
- [Engine data types](https://create.roblox.com/docs/reference/engine/datatypes) and [Enums](https://create.roblox.com/docs/reference/engine/enums).
- [Engine release notes](https://create.roblox.com/docs/reference/engine/release-notes).
- [Studio Beta Features overview](https://create.roblox.com/docs/studio/setup) — betas can be enabled from File → Beta Features; flag names and publishing availability must be checked in the current Studio build.
- [Creator Hub documentation index for agents](https://create.roblox.com/docs/llms.txt) and [Engine API index for agents](https://create.roblox.com/docs/reference/engine/llms.txt).

### Useful Instance families to explore intentionally

| Need | API families worth knowing |
|---|---|
| UI | `ScreenGui`, `Frame`, `CanvasGroup`, `UIListLayout`, `UIGridLayout`, `UIPageLayout`, `UIStroke`, `UIGradient`, `ViewportFrame`, `Path2D`, `TextLabel`, `AutomaticSize`, `GuiService` |
| 3D and procedural art | `Model`, `MeshPart`, `EditableMesh`, `EditableImage`, `AssetService`, `SurfaceAppearance`, `Attachment`, `Bone`, `WrapLayer`, `WrapTarget`, `WorldModel` |
| Simulation and movement | `Workspace`, `RunService`, `PhysicsService`, `ControllerManager`, `ControllerPartSensor`, `AlignOrientation`, `LinearVelocity`, `VectorForce`, `RaycastParams`, `OverlapParams` |
| State and persistence | `DataStoreService`, `MemoryStoreService`, `MessagingService`, `CollectionService`, `ConfigService`, `ConfigSnapshot`, `Attributes`, `ValueBase` descendants |
| Audio and accessibility | `AudioPlayer`, `AudioEmitter`, `AudioListener`, `AudioAnalyzer`, `AudioSpeechToText`, `AudioTextToSpeech`, `SoundService`, `TextChatService`, localization services |
| Tests and profiling | `TestService`, `LogService`, `Stats`, `MicroProfiler`/supported profiling APIs, `AnalyticsService`, Studio test modes |

This list is a learning map, not a recommendation to use every class. Prefer the simplest current supported API that solves the actual task.

## Beta and recent-feature watch (snapshot, not a permanent promise)

Always check the current Beta Features panel and official announcement before relying on a beta. A Studio beta can have an API page, but still be unavailable in published experiences. Keep beta-only assets out of production places unless their release status and client compatibility are verified.

| Feature found in October 2026 discovery | Why it matters | Status / caution |
|---|---|---|
| [Upgraded UIGradients](https://devforum.roblox.com/t/studio-beta-upgraded-ui-gradients/4846594) | Radial/conical types, repeat/mirror tiling, scale, and `Path2D` support can replace some texture-based flourishes. | Studio Beta; announcement says new capabilities are not publishable to live games during beta. Recheck before designing around it. |
| [EditableMesh quads](https://devforum.roblox.com/t/studio-beta-quad-support-for-editablemesh-apis/4890142) | `EditableMesh:AddFace()` can create triangle or quad faces for plugin/editing workflows. | Studio Beta; quads count as two triangles toward the 20,000 triangle limit and are triangulated when converted to a representation that lacks quads. |
| [Auto-Reimport](https://devforum.roblox.com/t/studio-beta-auto-reimport-automatically-reimport-external-files-on-changes/4859863) | Keeps a source model/SurfaceAppearance/Decal in sync after external file changes. | Studio Beta; enabled per session, not saved with the place, and each reimport can create new asset IDs. Great for iteration only with an asset-ID cleanup/versioning plan. |
| [Collections](https://devforum.roblox.com/t/studio-beta-collections/4809228) | Live queries over instances can reduce hand-managed tag/query boilerplate and lifecycle leaks. | Studio Beta. Understand query cost, streaming behavior, and compatibility; do not assume it replaces `CollectionService` until verified. |
| [Animation Graph System](https://devforum.roblox.com/t/studio-beta-introducing-the-animation-graph-system/4553334) | Visual state/composition and blending for motion may reduce custom animation-state boilerplate. | Studio Beta; prototype in a copy and verify client/runtime limitations and animation asset requirements. |
| [State Machines and Luau Expressions for Animation Graphs](https://devforum.roblox.com/t/studio-beta-introducing-state-machines-and-luau-expressions-for-animation-graphs/4921939) | State transitions and restricted math expressions inside the Animation Graph Editor. | Studio Beta; expression language is intentionally limited and cannot access the DataModel or call arbitrary project code. |
| [`if local` and `if const` Luau bindings](https://devforum.roblox.com/t/beta-if-local-statements-and-expressions/4918297) | Optional declaration and type narrowing inside `if`/`elseif`; can reduce nested optional-value checks. | Studio Beta as of Oct 6. Current beta supports one name/value and does not support multi-return or compound binding conditions; `while local` was still in progress. Don't put this syntax in code that must work in clients without the feature. |
| [New Device Simulator and Network Simulator](https://devforum.roblox.com/t/studio-beta-new-device-simulator-toolbar-and-network-simulator/4861695) | Switch simulated device during playtest and test latency, jitter, and packet loss on the same build. | Studio Beta; a high-value QA tool for UI and client/server reliability. Keep physical hardware tests for final device behavior. |
| [LibMP MicroProfiler API](https://devforum.roblox.com/t/studio-beta-introducing-libmp-the-microprofiler-api/4703136) | Structured profiler capture/query can feed an evidence-based performance investigation and agentic optimization loop. | Studio Beta. Announcement says it is available in Studio; live access was by request at the time and profiling increases memory use. Capture only a useful slice, not huge profiler dumps into an LLM. |
| [Frustum Streaming](https://devforum.roblox.com/t/frustum-streaming-stream-what-your-players-see/4904553) | Stream content visible in a player's camera view, useful for distant scoped targets or fast vehicles without raising radius in every direction. | Announced as available Sep 29. Test camera and streaming edge cases; it does not replace normal streaming and memory budgeting. |
| [Collision Summaries](https://devforum.roblox.com/t/collision-summaries-api-detailed-collision-data-from-the-engine/4918568) | `BasePart:BindToCollisionSummaries` reports contact point, normal, relative velocity, and contact area for impact reactions. | Announced Oct 6. Separate API from `Touched`; do not invoke it inside the touch callback. Verify current member docs and event lifecycle. |
| [Texture generation, mesh segmentation, and image previews](https://devforum.roblox.com/t/introducing-new-texture-generation-tools-segment-any-mesh-and-image-previews/4890084) | Assistant/Studio asset tools can preview variants, texture existing models, and segment imported meshes into meaningful pieces. | Announced as launched in September. Generated output is a starting point: inspect UVs, shape, material consistency, part count, permissions, and visual direction. Forum discussion reported service issues during rollout. |
| [Procedural Models](https://devforum.roblox.com/t/studio-beta-introducing-procedural-models-build-parametrized-3d-models-with-code-or-ai/4592056) | Edit-time parameterized models support repeatable asset variants and image-guided generation through Assistant/Studio MCP. | Beta workflow; review output geometry, scale, collision, hierarchy, and usage rights before runtime use. |
| [Enhanced Freecam](https://devforum.roblox.com/t/full-release-enhanced-freecam-capabilities/4848482) | Better in-place cinematic capture is useful for thumbnail and trailer production. | Full release as of the cited announcement; recheck the current controls. See [[Roblox Thumbnail Studio Capture and Testing Pipeline]]. |
| [Styling Transitions](https://devforum.roblox.com/t/full-release-styling-transitions/4646870) | No-code UI transitions in the Styling system. | Full release announced July 27, 2026; verify styling setup and current docs before use. |

Do not copy an announcement feed into implementation as if it were a stable API contract. During API research, read the latest Creator Roadmap, release notes, announcements, and exact class page. The [weekly recap archive](https://devforum.roblox.com/c/updates/announcements/36) and [Studio Beta announcements](https://devforum.roblox.com/tag/beta) are efficient discovery feeds, not status guarantees. Then reproduce the feature in a disposable copy of the current Studio version.

## Keep the API map fresh

1. On a substantive task, query the official docs for the exact instance/class and relevant sibling classes.
2. For big Studio changes, review [DevForum beta announcements](https://devforum.roblox.com/c/updates/announcements/36) and the [Studio setup page](https://create.roblox.com/docs/studio/setup); record only features with a concrete use for our pipeline.
3. Label the note entry `Released`, `Studio beta`, `Limited/early access`, `Announcement only`, or `Deprecated`. Capture the announcement date and verification date.
4. Separate editor-only authoring gains from runtime API gains and published-game availability.
5. Before a release, revalidate every beta-dependent feature against a normal published client and a clean Studio install/session.
6. Promote a feature into our standard workflow only after a small real-place prototype works and its limitations are known.

Related: [[Roblox API and Documentation Freshness Workflow]], [[Roblox Studio Agent Safety and MCP Workflow]], [[Roblox Development Toolkit Catalog]], [[Roblox Project Source of Truth and Toolchain]].
