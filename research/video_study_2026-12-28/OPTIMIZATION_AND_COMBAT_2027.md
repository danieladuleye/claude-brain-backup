# Optimization, MicroProfiler, Streaming & Combat Netcode (2026–2027)

## 1. Modern MicroProfiler & Memory Triage
- **X-Ray Mode (`X`):** Highlights allocation-heavy scopes in shades of gray—immediately exposes per-frame table/instance churn and `Replicator GC` spikes.
- **Summary & Diff FlameGraphs:** Compare pre/post-edit dumps to catch cumulative micro-stutters (`heartbeatInternal`, physics steps, `UpdateUILayouts`).
- **Top Memory Leak Source:** Dangling `RBXScriptConnection`s keep entire closures and Instances alive. Always own connections and disconnect on destroy/close.

---

## 2. `StreamingEnabled` & Draw Call Discipline
- **`ModelStreamingMode`:**
  - Use **`Atomic`** on buildings, vehicles, and interactive props so they never pop in half-assembled.
  - Use **`Nonatomic`** for scattered foliage/rocks.
  - Use **`Persistent`** / **`PersistentPerPlayer`** only for core map anchors/spawn infrastructure.
- **Draw Calls (`Ctrl+Shift+F2`):** Target `< 500–1000` `Scene Draw Count` on mobile/mid-tier targets. Merge static decorative parts into consolidated `MeshPart`s, set `Model.LevelOfDetail = Enum.ModelLevelOfDetail.SLIM` on distant props, anchor all static geometry, and swap decorative `CollisionFidelity` from `Default`/`Precise` to `Box` or `Hull`.

---

## 3. Melee Combat (`ShapecastHitbox` + Lag Compensation)
1. **Client-Initiated, Server-Validated:** Run `workspace:Spherecast` / `Blockcast` on the client during active swing marker windows (`"HitStart"`..`"HitEnd"`) for zero input lag, then send target + timestamp to the server (`templates/luau/HitboxShapecast.luau`).
2. **Ping-Capped Reach Check:** Validate `distance <= baseReach + clamp(ping, 0, 0.35) * 28` on the server so legitimate high-ping players hit moving targets while exploiters cannot spoof 5000ms ping for infinite reach.
3. **Origin Offset Gotcha:** `Spherecast` and `Blockcast` ignore parts they start *inside*—always offset the cast origin slightly outside the character capsule / blade base.
