---
tags: [roblox, research-inbox, codex-import]
status: unverified
---

# Findings carried over from Codex memory

Imported 2026-11-01 from Codex's local memory, which summarizes sessions from June to October 2026. **Unverified:** each item is what Codex recorded, and none was re-tested during this import. Promote an item to its subject note once it is reproduced or checked against a current primary source.

## Open Cloud and assets

Related: [[Open Cloud Image Asset Upload Safety]]

- If a bridge reports `No auth configured for Model upload` even though a key exists, the cause can be environment inheritance. The recorded fallback is `POST https://apis.roblox.com/assets/v1/assets` with `x-api-key`, `asset:write`, creator context and multipart `Model`/`model/fbx`. Save the returned `operations/{id}` path and poll it until done.
- Badge icons: `POST https://apis.roblox.com/legacy-publish/v1/badges/{badgeId}/icon`, multipart `request.files`, needing `legacy-badge:manage`. `asset-permissions:write` alone returned 403 `Scope not authorized.`
- A key secret may not pick up a newly added scope. If it still fails, regenerate it.
- HTTP 200 on an icon upload is intermediate. Confirm the live `iconImageId` and that the thumbnail state is `Completed`.
- `MeshPart.MeshId` is read-only in plugin execution. Upload through the asset pipeline and keep the runtime contract.

## Blender and rigs

Related: [[Blender to Roblox Export Checklist]]

- For a constrained press or deform motion, skinned meshes with bone transforms were chosen over rebuilding an `EditableMesh` every frame.
- Prefix imported bones by design and stroke. Repeated `Press_###` names merged on the first import.
- Open-edge acrylic backing (`29 open edges`) became watertight with Shapely constrained triangulation and buffering.
- If Blender preview renders hit an OpenImageDenoise out-of-memory error, disable denoising and lower samples for validation previews.
- Procedural borders wobbled on sphere triangulation. Panel-aligned baked albedo held up on soccer balls.

## UI and fonts

Related: [[Responsive Roblox UI]]

- Fira Sans is not an `Enum.Font` member. Use `Font.new("rbxasset://fonts/families/FiraSans.json", currentWeight, currentStyle)` to keep weight and style.

## Commerce and receipts

Related: [[Production Data Persistence Checklist]], [[2026-10-11 - Soccer Card Shop monetization receipt pattern]]

- If a player reaches a paid upgrade tier with cash while the prompt is open, grant the expected level or equal cash compensation atomically, so the receipt doesn't fail forever.
- In-flight duplicate receipt callbacks return `NotProcessedYet`; the persistent `UpdateAsync` check is the idempotency boundary.
- Paid server luck was treated as a capped floor alongside admin luck, not an uncapped stack.
- Creator Hub catalog changes do not publish Studio scripts, and catalog IDs do not prove a purchase works.
- Reconcile every code-defined catalog key against the live catalog, not just populated ID folders.
- If the Creator Hub badge list fails with `Unable to load experiences details`, `https://badges.roblox.com/v1/universes/{universeId}/badges?sortOrder=Asc&limit=100` still answered.

## Cloning systems

- A real 1:1 prompt-system clone needed the full script, every embedded BillboardGui template, and module dependencies (Signal and t in that case). A missing `script.Default`-type error pointed to omitted descendants. Hash parity did not prove interaction.

## Studio tooling

Related: [[Roblox Studio Agent Safety and MCP Workflow]]

- Stale instance IDs cause failures after a disconnect, so re-enumerate sessions. Stop Play before Edit-mode queries.

## Discovery and policy (recheck before use)

- Recorded October 2026: new all-ages-targeted games initially reach age-checked 16+ users and typically need 250 unique highly engaged age-checked 16+ plays within 60 days for broader Kids/Select eligibility. Verify against current official policy.
- Observed 2026-10-20 as a market snapshot, not retention evidence: legible physical verbs in Crazy Diver, Cat Battles, +1 Stone Skipping, Sell Fries!, Chop A Forest, and Eat Everything In A Grocery Store.
