const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const REFS_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\brain\\bd045711-cdcd-4f94-99e0-0d0cef27883b\\scratch\\vector_hunt\\roblox_ui\\refs";
fs.mkdirSync(OUT_DIR, { recursive: true });

function rpc(tool, params, timeoutMs = 120000) {
  return new Promise((resolve, reject) => {
    const body = JSON.stringify({ tool, params, timeoutMs });
    const req = http.request(
      {
        hostname: "127.0.0.1",
        port: 3056,
        path: "/rpc",
        method: "POST",
        headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) },
        timeout: timeoutMs + 5000,
      },
      (res) => {
        let chunks = "";
        res.on("data", (d) => (chunks += d));
        res.on("end", () => {
          try {
            const parsed = JSON.parse(chunks);
            if (!parsed.ok) return reject(new Error(`${tool} failed: ${parsed.error || chunks}`));
            resolve(parsed.result);
          } catch (e) {
            reject(new Error(`${tool} bad JSON: ${e.message} :: ${chunks.slice(0, 200)}`));
          }
        });
      }
    );
    req.on("error", reject);
    req.on("timeout", () => { req.destroy(); reject(new Error(`${tool} timed out`)); });
    req.write(body);
    req.end();
  });
}

async function importRefImage(parentId, filePath, name, x, y, w, h) {
  const b64 = fs.readFileSync(filePath).toString("base64");
  return rpc("import_asset", { parentId, kind: "image", base64: b64, name, x, y, width: w, height: h, scaleMode: "FIT" });
}

async function saveExport(nodeId, outFile, scale = 2) {
  const res = await rpc("export_image", { nodeId, format: "PNG", scale });
  if (!res.base64) throw new Error(`Export failed for ${nodeId}`);
  const buf = Buffer.from(res.base64, "base64");
  const full = path.join(OUT_DIR, outFile);
  fs.writeFileSync(full, buf);
  console.log(`Exported ${outFile} (${Math.round(buf.length / 1024)} KB, ${res.width}x${res.height}@${scale}x)`);
  return full;
}

// ============================================================================
// 1. 3D ISOMETRIC QUEST TOME (R32QxeoBNKU)
// ============================================================================
function buildQuestTomeSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="tomeSpine" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#3898FF"/>
      <stop offset="55%" stop-color="#1E60E6"/>
      <stop offset="100%" stop-color="#10369E"/>
    </linearGradient>
    <linearGradient id="tomeCover" x1="0.2" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#4EB5FF"/>
      <stop offset="55%" stop-color="#1E7DF5"/>
      <stop offset="100%" stop-color="#1152C4"/>
    </linearGradient>
    <linearGradient id="tomeGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFF066"/>
      <stop offset="45%" stop-color="#FFC226"/>
      <stop offset="100%" stop-color="#C7740E"/>
    </linearGradient>
    <linearGradient id="tomeGoldSide" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#D98214"/>
      <stop offset="100%" stop-color="#8A4B06"/>
    </linearGradient>
    <linearGradient id="tomePages" x1="0" y1="0" x2="1" y2="0.5">
      <stop offset="0%" stop-color="#C9D3DC"/>
      <stop offset="65%" stop-color="#AAB6C2"/>
      <stop offset="100%" stop-color="#8996A3"/>
    </linearGradient>
    <linearGradient id="tomeRibbon" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F43F5E"/>
      <stop offset="100%" stop-color="#9F1239"/>
    </linearGradient>
  </defs>

  <!-- Back Cover & Bottom Edge -->
  <path d="M56,178 L156,348 C162,358 174,362 186,356 L364,284 C376,278 380,264 372,252 L254,104 Z" fill="#12389E" stroke="#0C1E52" stroke-width="4" stroke-linejoin="round"/>
  <path d="M168,332 L364,254 L368,274 C368,280 364,286 356,290 L182,360 C172,364 162,358 158,348 Z" fill="#6E5A38" stroke="#241D12" stroke-width="3.5" stroke-linejoin="round"/>

  <!-- Pages Block -->
  <path d="M148,290 L342,212 C348,232 348,252 342,272 L166,344 C150,334 142,312 148,290 Z" fill="url(#tomePages)" stroke="#334155" stroke-width="3" stroke-linejoin="round"/>
  <path d="M160,308 L344,234 M162,322 L344,248 M166,334 L342,262" stroke="#64748B" stroke-width="2" stroke-opacity="0.65" stroke-linecap="round"/>

  <!-- Crimson Bookmark Ribbon -->
  <path d="M196,304 L222,294 L236,348 L216,338 L208,358 Z" fill="url(#tomeRibbon)" stroke="#4C0519" stroke-width="2.5" stroke-linejoin="round"/>

  <!-- Curved Cylindrical Spine -->
  <path d="M56,130 C32,146 32,174 44,196 L142,348 C154,364 176,364 182,352 L166,334 C150,318 148,292 162,278 L72,126 Z" fill="url(#tomeSpine)" stroke="#0C1E52" stroke-width="4" stroke-linejoin="round"/>
  <!-- Spine Rivets -->
  <circle cx="62" cy="176" r="7" fill="#94A3B8" stroke="#1E293B" stroke-width="2"/>
  <circle cx="80" cy="204" r="7" fill="#94A3B8" stroke="#1E293B" stroke-width="2"/>
  <circle cx="130" cy="284" r="7" fill="#94A3B8" stroke="#1E293B" stroke-width="2"/>
  <circle cx="148" cy="312" r="7" fill="#94A3B8" stroke="#1E293B" stroke-width="2"/>

  <!-- Front Cover Gold Lip (3D thickness) -->
  <path d="M164,284 L366,204 C378,198 380,214 368,220 L172,298 C162,302 156,290 164,284 Z" fill="url(#tomeGoldSide)" stroke="#4A2804" stroke-width="3" stroke-linejoin="round"/>

  <!-- Front Cover Gold Outer Frame -->
  <path d="M72,126 L236,60 C248,55 262,60 270,70 L368,194 C376,204 372,218 360,224 L182,294 C170,299 156,294 148,284 L62,144 C56,136 62,130 72,126 Z" fill="url(#tomeGold)" stroke="#593204" stroke-width="4" stroke-linejoin="round"/>

  <!-- Front Cover Royal Blue Inner Panel with ornate notched corners -->
  <path d="M98,136 C112,130 116,120 112,114 L214,74 C222,82 238,80 248,74 L268,94 C262,102 266,112 276,116 L336,188 C328,194 330,204 338,210 L318,222 C308,218 296,222 292,232 L198,270 C190,262 178,262 170,268 L92,150 C96,144 96,138 98,136 Z" fill="url(#tomeCover)" stroke="#10369E" stroke-width="3" stroke-linejoin="round"/>

  <!-- 3D Extruded Gold Exclamation (!) -->
  <!-- Shadow/Extrusion -->
  <polygon points="154,132 198,114 240,186 210,198" fill="#9A5408" stroke="#4A2804" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="216" y="200" width="32" height="24" rx="5" transform="rotate(-22 232 212)" fill="#9A5408" stroke="#4A2804" stroke-width="2.5"/>
  <!-- Top Face -->
  <polygon points="152,124 196,106 236,178 206,190" fill="url(#tomeGold)" stroke="#593204" stroke-width="3" stroke-linejoin="round"/>
  <rect x="214" y="192" width="32" height="24" rx="5" transform="rotate(-22 230 204)" fill="url(#tomeGold)" stroke="#593204" stroke-width="3"/>
</svg>`;
}

// ============================================================================
// 2. CUTE ROBLOX STAR SPELLBOOK (rc0FT-yUn6U)
// ============================================================================
function buildStarBookSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="cuteCover" x1="0.1" y1="0" x2="0.9" y2="1">
      <stop offset="0%" stop-color="#C06BFF"/>
      <stop offset="55%" stop-color="#9333EA"/>
      <stop offset="100%" stop-color="#581C87"/>
    </linearGradient>
    <linearGradient id="cuteGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFE680"/>
      <stop offset="50%" stop-color="#F5B041"/>
      <stop offset="100%" stop-color="#C46B18"/>
    </linearGradient>
    <linearGradient id="cutePages" x1="0" y1="0" x2="1" y2="0.4">
      <stop offset="0%" stop-color="#FFF0DF"/>
      <stop offset="55%" stop-color="#F5C6D6"/>
      <stop offset="100%" stop-color="#D48FB8"/>
    </linearGradient>
    <linearGradient id="cuteStar" x1="0.2" y1="0" x2="0.8" y2="1">
      <stop offset="0%" stop-color="#FFF266"/>
      <stop offset="60%" stop-color="#FACC15"/>
      <stop offset="100%" stop-color="#E67E22"/>
    </linearGradient>
    <linearGradient id="cuteRib" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#A855F7"/>
      <stop offset="100%" stop-color="#5B21B6"/>
    </linearGradient>
  </defs>

  <!-- Soft Drop Shadow -->
  <ellipse cx="218" cy="340" rx="140" ry="38" fill="#1E1030" opacity="0.35"/>

  <!-- Bottom Cover & Spine Base -->
  <path d="M74,230 L216,326 C234,338 258,338 278,326 L368,266 C378,258 378,244 368,236 L220,148 Z" fill="#6B21A8" stroke="#3B0764" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M76,220 L218,314 C236,326 258,326 278,314 L366,254 L366,266 L278,326 C258,338 236,338 218,326 L76,232 Z" fill="#C46B18" stroke="#5E2D06" stroke-width="2.5"/>

  <!-- Cream-to-Pink Pages Block -->
  <path d="M84,186 L222,272 C240,284 264,284 282,272 L362,216 C366,234 364,248 358,256 L276,312 C258,324 236,324 218,312 L84,224 C78,214 78,198 84,186 Z" fill="url(#cutePages)" stroke="#9D4EDD" stroke-width="2.5" stroke-linejoin="round"/>
  <path d="M98,208 L226,290 C242,300 264,300 280,290 L356,236" fill="none" stroke="#C084FC" stroke-width="2" stroke-opacity="0.5"/>

  <!-- Purple Bookmark Ribbon -->
  <path d="M124,226 C110,236 102,262 104,296 L118,284 L132,304 C132,272 138,246 150,238 Z" fill="url(#cuteRib)" stroke="#3B0764" stroke-width="3" stroke-linejoin="round"/>

  <!-- Rounded Lilac Spine -->
  <path d="M62,154 C46,168 46,204 60,224 L84,238 C74,218 76,184 92,172 L222,92 C232,86 220,70 206,76 Z" fill="#9333EA" stroke="#3B0764" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M68,164 L208,82" stroke="#E9D5FF" stroke-width="4" stroke-linecap="round" opacity="0.5"/>

  <!-- Gold Rim Cover -->
  <path d="M84,166 L218,86 C230,78 248,80 262,88 L358,144 C372,152 374,170 360,180 L254,254 C240,264 218,264 204,254 L84,182 C76,176 78,170 84,166 Z" fill="url(#cuteGold)" stroke="#7C3F0D" stroke-width="2.5" stroke-linejoin="round"/>

  <!-- Purple Inner Cover -->
  <path d="M104,166 L220,96 C230,90 244,92 254,98 L338,146 C348,152 348,164 338,172 L248,236 C238,242 222,242 212,236 L104,174 C98,170 98,168 104,166 Z" fill="url(#cuteCover)" stroke="#6B21A8" stroke-width="2" stroke-linejoin="round"/>

  <!-- Centered 6-Point Star Emblem -->
  <polygon points="224,116 244,134 274,132 260,156 276,180 246,180 226,200 208,180 176,182 192,158 176,134 206,134" fill="url(#cuteStar)" stroke="#B45309" stroke-width="3.5" stroke-linejoin="round"/>
  <polygon points="224,126 239,140 261,138 250,156 262,174 240,174 225,189 211,174 189,175 200,158 189,140 211,140" fill="#FFF799" opacity="0.55"/>
</svg>`;
}

// ============================================================================
// 3. MAGIC POISON POTION BOTTLE (bOdJA1mVuCE)
// ============================================================================
function buildPotionSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="glassBody" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#64748B" stop-opacity="0.75"/>
      <stop offset="50%" stop-color="#94A3B8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#334155" stop-opacity="0.8"/>
    </linearGradient>
    <radialGradient id="toxicGreen" cx="0.45" cy="0.65" r="0.6">
      <stop offset="0%" stop-color="#A3FF33"/>
      <stop offset="55%" stop-color="#52C41A"/>
      <stop offset="100%" stop-color="#236B08"/>
    </radialGradient>
    <linearGradient id="corkGrad" x1="0" y1="0" x2="1" y2="0.4">
      <stop offset="0%" stop-color="#B89028"/>
      <stop offset="55%" stop-color="#8C6814"/>
      <stop offset="100%" stop-color="#543D08"/>
    </linearGradient>
    <linearGradient id="tagGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#BDBB6E"/>
      <stop offset="100%" stop-color="#8A8845"/>
    </linearGradient>
  </defs>

  <!-- Flask Outer Silhouette -->
  <path d="M180,122 L250,122 L252,152 C296,158 326,178 334,218 L348,366 C348,390 288,404 215,404 C142,404 92,390 92,366 L102,218 C108,178 138,158 180,152 Z" fill="url(#glassBody)" stroke="#1E293B" stroke-width="4.5" stroke-linejoin="round"/>

  <!-- Glowing Toxic Green Liquid -->
  <path d="M108,242 C142,232 288,232 328,242 L340,362 C338,382 282,396 215,396 C148,396 100,382 100,362 Z" fill="url(#toxicGreen)" stroke="#1A4D06" stroke-width="2.5"/>
  <ellipse cx="218" cy="242" rx="110" ry="16" fill="#8CFF38" opacity="0.72"/>

  <!-- Potion Bubbles -->
  <circle cx="176" cy="272" r="10" fill="#D9FF99" opacity="0.65"/>
  <circle cx="256" cy="264" r="7" fill="#D9FF99" opacity="0.65"/>
  <circle cx="240" cy="296" r="12" fill="#B8FF5C" opacity="0.5"/>
  <circle cx="204" cy="244" r="5" fill="#ECFFCC" opacity="0.8"/>

  <!-- Glass Center Facet & Specular Streaks -->
  <path d="M214,174 L224,394" stroke="#FFFFFF" stroke-width="4" stroke-opacity="0.65" stroke-linecap="round"/>
  <path d="M186,168 L224,182 L292,166" fill="none" stroke="#FFFFFF" stroke-width="3.5" stroke-opacity="0.7" stroke-linecap="round"/>
  <path d="M312,188 L334,352" stroke="#FFFFFF" stroke-width="3.5" stroke-opacity="0.55" stroke-linecap="round"/>

  <!-- Flared Glass Rim -->
  <ellipse cx="215" cy="112" rx="60" ry="18" fill="#64748B" stroke="#1E293B" stroke-width="4"/>
  <ellipse cx="215" cy="108" rx="48" ry="12" fill="#94A3B8"/>

  <!-- Tapered Cork -->
  <path d="M184,42 L264,54 L250,112 C230,118 200,118 180,110 Z" fill="url(#corkGrad)" stroke="#3D2A05" stroke-width="3.5" stroke-linejoin="round"/>
  <ellipse cx="224" cy="48" rx="40" ry="11" fill="#A67E1E" stroke="#3D2A05" stroke-width="3"/>

  <!-- Twine Cord around Neck -->
  <path d="M168,144 C188,164 244,164 266,144" fill="none" stroke="#6B6224" stroke-width="6" stroke-linecap="round"/>

  <!-- Skull Parchment Tag -->
  <g transform="translate(116,164) rotate(12)">
    <polygon points="16,0 58,0 74,18 66,118 0,118 4,18" fill="url(#tagGrad)" stroke="#4A4822" stroke-width="3" stroke-linejoin="round"/>
    <!-- Skull -->
    <circle cx="36" cy="56" r="14" fill="#4A4822"/>
    <rect x="28" y="64" width="16" height="8" rx="2" fill="#4A4822"/>
    <circle cx="31" cy="55" r="3.2" fill="#BDBB6E"/>
    <circle cx="41" cy="55" r="3.2" fill="#BDBB6E"/>
    <!-- Crossbones -->
    <path d="M18,80 L54,98 M54,80 L18,98" stroke="#4A4822" stroke-width="6" stroke-linecap="round"/>
  </g>
</svg>`;
}

// ============================================================================
// 4. CARTOON TREASURE CHEST (_FaRlVNaT74)
// ============================================================================
function buildChestSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="chestWood" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#B86B22"/><stop offset="100%" stop-color="#6E350B"/>
    </linearGradient>
    <linearGradient id="chestGold" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFF740"/><stop offset="50%" stop-color="#FFE11A"/><stop offset="100%" stop-color="#D97706"/>
    </linearGradient>
    <linearGradient id="chestSilver" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F0F9FF"/><stop offset="65%" stop-color="#CBD5E1"/><stop offset="100%" stop-color="#94A3B8"/>
    </linearGradient>
  </defs>

  <!-- Cast Shadow -->
  <ellipse cx="215" cy="336" rx="146" ry="44" fill="#0F172A" opacity="0.28"/>

  <!-- Wooden Body + 4 Corner Feet -->
  <path d="M74,218 L216,282 L352,226 L342,312 L318,322 L314,300 L248,328 L244,356 L216,368 L188,354 L184,324 L112,292 L106,314 L82,304 Z" fill="#D97706" stroke="#2B1608" stroke-width="4.5" stroke-linejoin="round"/>

  <!-- Recessed Wood Plank Panels -->
  <polygon points="108,236 206,280 202,324 108,282" fill="url(#chestWood)" stroke="#2B1608" stroke-width="3"/>
  <polygon points="236,280 330,238 326,284 234,324" fill="url(#chestWood)" stroke="#2B1608" stroke-width="3"/>
  <path d="M110,256 L204,298 M110,270 L202,312 M236,296 L328,256 M236,310 L326,272" stroke="#451A03" stroke-width="2" opacity="0.65"/>

  <!-- Arched Barrel Lid (Wood) -->
  <path d="M70,192 C70,96 150,58 200,82 L334,142 C360,156 364,204 348,228 L218,284 Z" fill="url(#chestWood)" stroke="#2B1608" stroke-width="4.5" stroke-linejoin="round"/>
  <path d="M104,132 L252,198 M124,104 L276,172" stroke="#451A03" stroke-width="2.5" opacity="0.55"/>

  <!-- Gold Trim Arches -->
  <path d="M62,202 C62,100 138,54 192,80 L192,104 C144,86 90,126 90,196 L218,254 L218,284 L62,214 Z" fill="url(#chestGold)" stroke="#2B1608" stroke-width="4" stroke-linejoin="round"/>
  <path d="M218,254 L344,200 C344,138 294,102 252,124 L252,102 C304,80 368,120 368,214 L218,284 Z" fill="url(#chestGold)" stroke="#2B1608" stroke-width="4" stroke-linejoin="round"/>

  <!-- Center Silver Strap & Padlock -->
  <path d="M130,214 C132,146 176,104 218,98 L250,112 C210,120 168,162 166,230 Z" fill="url(#chestSilver)" stroke="#2B1608" stroke-width="3.5" stroke-linejoin="round"/>
  <path d="M126,204 C138,194 156,204 158,224 L152,262 C142,272 118,266 112,250 Z" fill="url(#chestSilver)" stroke="#2B1608" stroke-width="4" stroke-linejoin="round"/>
  <!-- Keyhole -->
  <circle cx="134" cy="232" r="5.5" fill="#0F172A"/>
  <polygon points="131,234 137,234 140,250 128,250" fill="#0F172A"/>

  <!-- Side Ring Handle -->
  <circle cx="304" cy="176" r="16" fill="#334155" stroke="#0F172A" stroke-width="3"/>
  <path d="M304,176 C284,194 284,228 304,234 C328,240 342,208 318,176" fill="none" stroke="#F59E0B" stroke-width="8" stroke-linecap="round"/>
  <path d="M304,176 C284,194 284,228 304,234 C328,240 342,208 318,176" fill="none" stroke="#2B1608" stroke-width="2.5" stroke-linecap="round"/>
</svg>`;
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const old = (page.children || []).filter((c) => c.name.startsWith("10. Roblox Game Icons")).map((c) => c.id);
  if (old.length) await rpc("delete_nodes", { nodeIds: old });

  const sec = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "FRAME",
      name: "10. Roblox Game Icons — Tutorial Replications (1:1 Figma Vectors)",
      x: 0,
      y: 9580,
      width: 1944,
      height: 1000,
      fills: [],
      clipsContent: false,
    }],
  });
  const secId = sec.nodes[0].id;

  await rpc("create_nodes", {
    parentId: secId,
    nodes: [
      { type: "RECTANGLE", name: "Header_BG", x: 0, y: 0, width: 1944, height: 52, cornerRadius: 10, fills: ["#141724"] },
      { type: "TEXT", name: "Header_Title", x: 20, y: 13, characters: "10. ROBLOX GAME ICONS — TUTORIAL REPLICATIONS (1:1 EDITABLE FIGMA VECTORS: REF TOP / VECTOR BOTTOM)", fontSize: 20, fontName: { family: "Inter", style: "Bold" }, fills: ["#F8FAFC"] },
    ],
  });

  const items = [
    { name: "1_3D_Quest_Tome_R32QxeoBNKU", ref: "ref_R32QxeoBNKU.png", svg: buildQuestTomeSvg(), x: 40 },
    { name: "2_Cute_Roblox_Star_Book_rc0FT-yUn6U", ref: "ref_rc0FT-yUn6U.png", svg: buildStarBookSvg(), x: 518 },
    { name: "3_Magic_Poison_Potion_bOdJA1mVuCE", ref: "ref_bOdJA1mVuCE.png", svg: buildPotionSvg(), x: 996 },
    { name: "4_Cartoon_Treasure_Chest__FaRlVNaT74", ref: "ref__FaRlVNaT74.png", svg: buildChestSvg(), x: 1474 },
  ];

  for (const it of items) {
    await importRefImage(secId, path.join(REFS_DIR, it.ref), `${it.name}_Ref`, it.x, 72, 430, 430);
    const vRes = await rpc("import_svg", {
      parentId: secId,
      name: `${it.name}_Vector`,
      x: it.x,
      y: 530,
      width: 430,
      height: 430,
      svg: it.svg,
    });
    const vId = vRes.nodeId || (vRes.nodes && vRes.nodes[0] && vRes.nodes[0].id);
    if (vId) await saveExport(vId, `set10_vec_${it.name}_v1.png`, 2);
    console.log(`Placed ${it.name}`);
  }

  await saveExport(secId, "set10_roblox_icons_v2.png", 1);
  console.log("DONE_SET10_V2", secId);
}

main().catch((e) => { console.error(e); process.exit(1); });
