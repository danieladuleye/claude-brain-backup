# Scan: Anime_Evolution_Simulator_1.rbxl (Discord drop, 2026-12-14)

Verdict: **clean, study only.** It's someone else's game ("Anime Mix Studios"), not ours to ship.

How it was scanned: the binary rbxl chunks were decompressed (LZ4/zstd) with `rbxl_scan.py` and the raw bytes grepped. Nothing was opened in Studio.

| check | hits | notes |
|---|---|---|
| `require(<asset id>)` | 0 | no remote module loads |
| `loadstring` / `getfenv` / `setfenv` | 0 | |
| Discord webhooks | 0 | |
| long escaped-byte blobs | 0 | |
| `InsertService:LoadAsset` | 0 | |
| `HttpService` | 49 | JSONEncode/Decode, UrlEncode; RequestAsync lives in an unconfigured Roblox-Firebase module (no firebaseio URL anywhere) |
| `HttpService:GetAsync` | 2 | an unused "PNG loader" sample fetching a dead cdn.discordapp.com attachment, plus a 127.0.0.1 example |
| `string.reverse/char` | 6 | decompiled-style code (`v22`), string handling only |
| Prompt*Purchase | 16 | normal gamepass/product prompts |

Things to strip before reusing any of it: the PNG loader script, the Firebase module, and the hard-coded "@daireb / Developer" name tag cloned onto character heads.

Location: `D:\Assets\05 Guides and Research\Study Only (do not ship)\Places\`.
