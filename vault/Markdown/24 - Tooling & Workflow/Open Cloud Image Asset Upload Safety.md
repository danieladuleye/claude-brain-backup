# Open Cloud Image Asset Upload Safety

Use a dedicated, least-privilege API key for automated image uploads. For the Assets API, grant only the read/write asset operations the uploader actually needs. The key is account-bound: assets created with a backup account's key belong to that creator unless the request explicitly targets a group the account can manage.

## Ownership and access

- A successful upload does not make an asset universally usable.
- Imported assets are restricted by default. Another creator's experience needs explicit permission, or the asset must be distributed with open use.
- Prefer group-owned assets when a dedicated uploader account and the production experience both belong to the same group workflow.
- Do not retry moderated content through another account. Fix or replace the content instead.

## Moderation checks

The Create Asset operation can complete while `moderationState` is still `Reviewing`. Query the authenticated asset metadata endpoint until the asset reports `Approved` and `Active` before wiring it into production.

An unauthenticated Asset Delivery `403` is not enough to call an uploaded image rejected. A verified restricted asset can return `403` to an unauthenticated request while its thumbnail endpoint reports `Completed`. Treat these as separate signals:

- authenticated asset metadata: moderation and lifecycle state;
- asset permissions: which creators or experiences can load it;
- thumbnail state: whether Roblox generated a thumbnail;
- runtime load in the authorized experience: final usability check.

Never store API keys in source, manifests, the vault, or version control.

## Sources

- [Manage API keys](https://create.roblox.com/docs/cloud/auth/api-keys)
- [Assets API usage guide](https://create.roblox.com/docs/cloud/guides/usage-assets)
- [Assets and permissions](https://create.roblox.com/docs/projects/assets)

Last verified: 2026-10-08 (official documentation plus live Open Cloud upload and metadata checks).

Related: [[Roblox Development Golden Rules|01 - Roblox Fundamentals/Roblox Development Golden Rules]]

## Verified universe grant and image resolution (2026-11-04)

A successful Decal upload may return a parent asset ID different from the Image ID required by an ImageLabel. Resolve the uploaded Decal through InsertService:LoadAsset and read its Decal.Texture; preserve both IDs in the asset receipt.

In an authorized same-owner experience, six new images initially returned ContentProvider Failure. Granting Use to the specific Universe with PATCH https://apis.roblox.com/asset-permissions-api/v1/assets/permissions, subjectType Universe, subjectId the universe ID, action Use, and requests containing assetId plus grantToDependencies true succeeded without per-asset errors. All six resolved Image IDs then returned ContentProvider Success. Apply dependency grants to multipart Model uploads too. Do not assume same ownership alone makes newly restricted dependencies runtime-usable.

The API key used could create assets and grant permissions but GET assets/v1/assets returned 403 User not authenticated. That response did not establish rejection or moderation status; do not conflate endpoint scope/authentication failure with asset rejection. Runtime load is separate evidence.

Primary schema: https://github.com/Roblox/creator-docs/blob/main/content/en-us/reference/cloud/asset-permissions-api/v1.json . Evidence: live Open Cloud grant receipts and ContentProvider checks in the target Studio experience; runtime client rendering still needs its own check.

