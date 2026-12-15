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

async function saveExport(nodeId, outFile, scale = 1) {
  const res = await rpc("export_image", { nodeId, format: "PNG", scale });
  if (!res.base64) throw new Error(`Export failed for ${nodeId}`);
  const buf = Buffer.from(res.base64, "base64");
  const full = path.join(OUT_DIR, outFile);
  fs.writeFileSync(full, buf);
  console.log(`Exported ${outFile} (${Math.round(buf.length / 1024)} KB, ${res.width}x${res.height}@${scale}x)`);
  return full;
}

// Helper: Figma-safe outlined text (stroke layer behind, fill layer on top; never paint-order)
function outlinedText(x, y, text, size, fill = "#FFFFFF", strokeW = 5, anchor = "middle", extra = "") {
  return `<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="${size}" fill="#000000" stroke="#000000" stroke-width="${strokeW}" stroke-linejoin="round" ${extra}>${text}</text>` +
         `<text x="${x}" y="${y}" text-anchor="${anchor}" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="${size}" fill="${fill}" ${extra}>${text}</text>`;
}

function studGridSvg(x0, y0, w, h, step = 22, op = 0.14) {
  let s = "";
  for (let y = y0 + 4; y < y0 + h - 8; y += step) {
    for (let x = x0 + 4; x < x0 + w - 8; x += step) {
      s += `<rect x="${x}" y="${y}" width="${step - 6}" height="${step - 6}" rx="2" fill="none" stroke="#FFFFFF" stroke-opacity="${op}" stroke-width="1.5"/>`;
      s += `<rect x="${x + 1.5}" y="${y + 1.5}" width="${step - 9}" height="${step - 9}" rx="1.5" fill="none" stroke="#000000" stroke-opacity="${op * 0.8}" stroke-width="1"/>`;
    }
  }
  return s;
}

// ============================================================================
// 1. PRIZE SPIN WHEEL V2 (kKkzobDbnjE + Ruc4dNt-QpU)
// ============================================================================
function wedgePrizeIcon(kind) {
  switch (kind) {
    case "coin":
      return `<circle cx="0" cy="0" r="8" fill="#FFD426" stroke="#111" stroke-width="1.3"/><circle cx="0" cy="0" r="5" fill="#F59E0B"/>`;
    case "gem":
      return `<polygon points="0,-8 8,0 0,8 -8,0" fill="#38BDF8" stroke="#0C4A6E" stroke-width="1.3"/><polygon points="0,-5 4,0 0,5 -4,0" fill="#BAE6FD"/>`;
    case "clover":
      return `<circle cx="-3" cy="-3" r="4" fill="#22C55E" stroke="#14532D" stroke-width="1"/><circle cx="3" cy="-3" r="4" fill="#22C55E" stroke="#14532D" stroke-width="1"/><circle cx="-3" cy="3" r="4" fill="#22C55E" stroke="#14532D" stroke-width="1"/><circle cx="3" cy="3" r="4" fill="#22C55E" stroke="#14532D" stroke-width="1"/>`;
    case "crown":
      return `<polygon points="-8,5 -9,-4 -4,0 0,-6 4,0 9,-4 8,5" fill="#FACC15" stroke="#111" stroke-width="1.2" stroke-linejoin="round"/>`;
    case "egg":
      return `<ellipse cx="0" cy="0" rx="6" ry="8" fill="#FCE7F3" stroke="#831843" stroke-width="1.3"/><circle cx="-2" cy="-2" r="2" fill="#EC4899"/>`;
    case "chest":
      return `<rect x="-7" y="-5" width="14" height="10" rx="2" fill="#D97706" stroke="#111" stroke-width="1.2"/><rect x="-7" y="-1" width="14" height="3" fill="#FACC15"/>`;
    case "sword":
      return `<polygon points="0,-9 3,-2 1,6 -1,6 -3,-2" fill="#E2E8F0" stroke="#1E293B" stroke-width="1.1"/><rect x="-5" y="3" width="10" height="2.5" fill="#F59E0B"/>`;
    case "lose":
      return `<path d="M-5,-5 L5,5 M5,-5 L-5,5" stroke="#FF3B3B" stroke-width="2.8" stroke-linecap="round"/>`;
    default:
      return `<polygon points="0,-8 2.5,-2.5 8,-2 3.5,2 5,8 0,4.5 -5,8 -3.5,2 -8,-2 -2.5,-2.5" fill="#FDE047" stroke="#111" stroke-width="1"/>`;
  }
}

function buildSpinWheelSvg() {
  const cx = 215, cy = 212, R = 156, rRim = 180;
  let wedges = "";
  let bulbs = "";
  let items = "";

  const slices = [
    { lbl: "2X COIN", icon: "coin" },
    { lbl: "GEM", icon: "gem" },
    { lbl: "LOSE", icon: "lose" },
    { lbl: "SPEED", icon: "star" },
    { lbl: "1000", icon: "coin" },
    { lbl: "CHEST", icon: "chest" },
    { lbl: "CROWN", icon: "crown" },
    { lbl: "2X LUCK", icon: "clover" },
    { lbl: "PET EGG", icon: "egg" },
    { lbl: "STAR", icon: "star" },
    { lbl: "LOSE", icon: "lose" },
    { lbl: "SWORD", icon: "sword" },
    { lbl: "500", icon: "coin" },
    { lbl: "CLOVER", icon: "clover" },
    { lbl: "TOKEN", icon: "gem" },
    { lbl: "JACKPOT", icon: "crown" },
  ];

  for (let i = 0; i < 16; i++) {
    const a0 = (-90 + i * 22.5) * Math.PI / 180;
    const a1 = (-90 + (i + 1) * 22.5) * Math.PI / 180;
    const am = (a0 + a1) / 2;
    const x0 = (cx + R * Math.cos(a0)).toFixed(2);
    const y0 = (cy + R * Math.sin(a0)).toFixed(2);
    const x1 = (cx + R * Math.cos(a1)).toFixed(2);
    const y1 = (cy + R * Math.sin(a1)).toFixed(2);
    const isGold = i % 2 === 0;
    const fill = isGold ? "url(#wedgeGold)" : "url(#wedgeDark)";

    wedges += `<path d="M${cx},${cy} L${x0},${y0} A${R},${R} 0 0,1 ${x1},${y1} Z" fill="${fill}" stroke="#101216" stroke-width="1.6"/>`;

    const bx = (cx + (rRim - 11) * Math.cos(a0)).toFixed(2);
    const by = (cy + (rRim - 11) * Math.sin(a0)).toFixed(2);
    bulbs += `<circle cx="${bx}" cy="${by}" r="11" fill="url(#bulbGlow)"/>`;
    bulbs += `<circle cx="${bx}" cy="${by}" r="4.8" fill="url(#bulbCore)" stroke="#3D2905" stroke-width="0.9"/>`;

    const deg = (am * 180 / Math.PI) + 90;
    const tx = (cx + 124 * Math.cos(am)).toFixed(2);
    const ty = (cy + 124 * Math.sin(am)).toFixed(2);
    const ix = (cx + 88 * Math.cos(am)).toFixed(2);
    const iy = (cy + 88 * Math.sin(am)).toFixed(2);
    const isLose = slices[i].lbl === "LOSE";
    const txtColor = isLose ? "#FF2A2A" : (isGold ? "#1A1408" : "#F8D26A");

    items += `<g transform="translate(${tx},${ty}) rotate(${deg.toFixed(1)})">
      <text x="0" y="3" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="${isLose ? 10 : 7.5}" fill="${txtColor}">${slices[i].lbl}</text>
    </g>`;
    items += `<g transform="translate(${ix},${iy}) rotate(${deg.toFixed(1)})">${wedgePrizeIcon(slices[i].icon)}</g>`;
  }

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="standGrad" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#1E2026"/><stop offset="100%" stop-color="#0E1014"/>
    </linearGradient>
    <radialGradient id="bezelGrad" cx="0.35" cy="0.25" r="0.75">
      <stop offset="0%" stop-color="#363942"/><stop offset="55%" stop-color="#1A1C22"/><stop offset="100%" stop-color="#0D0E12"/>
    </radialGradient>
    <radialGradient id="wedgeGold" cx="0.5" cy="0.5" r="0.65">
      <stop offset="0%" stop-color="#FFE066"/><stop offset="55%" stop-color="#E8B22E"/><stop offset="100%" stop-color="#B97D12"/>
    </radialGradient>
    <radialGradient id="wedgeDark" cx="0.5" cy="0.5" r="0.65">
      <stop offset="0%" stop-color="#383B44"/><stop offset="65%" stop-color="#24262D"/><stop offset="100%" stop-color="#16181D"/>
    </radialGradient>
    <radialGradient id="bulbGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#FFE875" stop-opacity="0.7"/><stop offset="55%" stop-color="#F59E0B" stop-opacity="0.25"/><stop offset="100%" stop-color="#F59E0B" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bulbCore" cx="0.35" cy="0.35" r="0.65">
      <stop offset="0%" stop-color="#FFFBE0"/><stop offset="50%" stop-color="#FFD43B"/><stop offset="100%" stop-color="#C9820B"/>
    </radialGradient>
    <linearGradient id="pointerGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#FFF099"/><stop offset="50%" stop-color="#EBB42D"/><stop offset="100%" stop-color="#9A650B"/>
    </linearGradient>
    <radialGradient id="hubGrad" cx="0.4" cy="0.35" r="0.65">
      <stop offset="0%" stop-color="#FFF3A8"/><stop offset="55%" stop-color="#E9B22C"/><stop offset="100%" stop-color="#9E680D"/>
    </radialGradient>
  </defs>

  <polygon points="150,342 280,342 308,414 122,414" fill="url(#standGrad)" stroke="#D4A238" stroke-width="2.5" stroke-linejoin="round"/>
  <rect x="116" y="408" width="198" height="10" rx="4" fill="#181A20" stroke="#D4A238" stroke-width="2"/>
  <circle cx="${cx}" cy="${cy}" r="${rRim}" fill="url(#bezelGrad)" stroke="#0A0B0E" stroke-width="3"/>
  <circle cx="${cx}" cy="${cy}" r="${rRim - 3}" fill="none" stroke="#FFFFFF" stroke-opacity="0.14" stroke-width="1.5"/>
  ${wedges}
  <circle cx="${cx}" cy="${cy}" r="${R}" fill="none" stroke="#D4A238" stroke-width="2.2"/>
  ${bulbs}
  ${items}
  <circle cx="${cx}" cy="${cy}" r="42" fill="#0F1116" stroke="#D4A238" stroke-width="2.5"/>
  <circle cx="${cx}" cy="${cy}" r="36" fill="url(#hubGrad)" stroke="#4A3208" stroke-width="1.5"/>
  <text x="${cx}" y="${cy + 6}" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="16" fill="#1E1404" letter-spacing="1">SPIN</text>
  <path d="M215,62 C202,42 198,28 198,21 C198,11 206,4 215,4 C224,4 232,11 232,21 C232,28 228,42 215,62 Z" fill="url(#pointerGrad)" stroke="#14110A" stroke-width="2.5" stroke-linejoin="round"/>
  <circle cx="215" cy="20" r="6" fill="#FFF7C2" stroke="#85580A" stroke-width="1.5"/>
</svg>`;
}

// ============================================================================
// 2. ROBLOX STUD SHOP MODAL V2 (F8w-vTQ71fE)
// ============================================================================
function buildShopModalSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="hdrGreen" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#33FF33"/><stop offset="82%" stop-color="#14E614"/><stop offset="83%" stop-color="#099E09"/><stop offset="100%" stop-color="#099E09"/>
    </linearGradient>
    <linearGradient id="closeRed" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF2929"/><stop offset="80%" stop-color="#D90B0B"/><stop offset="81%" stop-color="#8A0000"/><stop offset="100%" stop-color="#8A0000"/>
    </linearGradient>
    <linearGradient id="cardWins" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FFE633"/><stop offset="100%" stop-color="#F28500"/>
    </linearGradient>
    <linearGradient id="cardCash" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#45FF38"/><stop offset="100%" stop-color="#0AA80A"/>
    </linearGradient>
    <linearGradient id="cardSpeed" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#F01E2C"/><stop offset="100%" stop-color="#8A0A12"/>
    </linearGradient>
    <linearGradient id="priceBtn" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3BFF3B"/><stop offset="78%" stop-color="#19CF19"/><stop offset="79%" stop-color="#0C850C"/><stop offset="100%" stop-color="#0C850C"/>
    </linearGradient>
  </defs>

  <rect x="14" y="44" width="402" height="342" rx="4" fill="#353842" stroke="#000000" stroke-width="5"/>
  <rect x="14" y="44" width="402" height="62" fill="url(#hdrGreen)" stroke="#000000" stroke-width="5"/>
  ${studGridSvg(16, 46, 340, 52, 20, 0.16)}

  <polygon points="34,64 52,60 62,72 48,88 30,78" fill="#E61938" stroke="#000000" stroke-width="2.5" stroke-linejoin="round"/>
  <polygon points="36,66 50,63 54,73 40,76" fill="#FF6B81"/>
  ${outlinedText(76, 86, "Shop", 30, "#FFFFFF", 5.5, "start")}

  <rect x="358" y="44" width="58" height="62" fill="url(#closeRed)" stroke="#000000" stroke-width="5"/>
  <path d="M376,62 L398,84 M398,62 L376,84" stroke="#FFFFFF" stroke-width="7" stroke-linecap="round"/>

  <rect x="28" y="128" width="374" height="232" rx="4" fill="#A64800" stroke="#000000" stroke-width="3.5"/>
  ${studGridSvg(30, 130, 370, 228, 22, 0.12)}

  <!-- Card 1: x2 Wins -->
  <g transform="translate(38,138)">
    <rect x="0" y="0" width="112" height="212" rx="2" fill="url(#cardWins)" stroke="#000000" stroke-width="3.5"/>
    ${studGridSvg(2, 2, 108, 208, 20, 0.18)}
    ${outlinedText(56, 28, "x2 Wins", 20, "#FFFFFF", 4.5, "middle")}
    <path d="M36,68 C22,68 20,90 36,92 M76,68 C90,68 92,90 76,92" fill="none" stroke="#D97706" stroke-width="7" stroke-linecap="round"/>
    <path d="M36,68 C22,68 20,90 36,92 M76,68 C90,68 92,90 76,92" fill="none" stroke="#000000" stroke-width="2.5" stroke-linecap="round"/>
    <path d="M32,60 L80,60 L74,104 C72,114 40,114 38,104 Z" fill="#FFD426" stroke="#000000" stroke-width="3" stroke-linejoin="round"/>
    <path d="M38,68 L48,68 L45,98 L40,98 Z" fill="#FFF7AE" opacity="0.7"/>
    <ellipse cx="56" cy="60" rx="24" ry="7" fill="#9A4E04" stroke="#000000" stroke-width="2.5"/>
    <rect x="50" y="110" width="12" height="18" fill="#F59E0B" stroke="#000000" stroke-width="2.5"/>
    <rect x="38" y="126" width="36" height="10" rx="3" fill="#FFD426" stroke="#000000" stroke-width="2.5"/>
    <rect x="14" y="164" width="84" height="34" rx="4" fill="url(#priceBtn)" stroke="#000000" stroke-width="3"/>
    <circle cx="32" cy="180" r="8" fill="#FFFFFF" stroke="#000000" stroke-width="1.8"/>
    <rect x="29" y="177" width="6" height="6" fill="#19CF19"/>
    ${outlinedText(68, 187, "299", 18, "#FFFFFF", 3.5, "middle")}
  </g>

  <!-- Card 2: x2 Cash -->
  <g transform="translate(159,138)">
    <rect x="0" y="0" width="112" height="212" rx="2" fill="url(#cardCash)" stroke="#000000" stroke-width="3.5"/>
    ${studGridSvg(2, 2, 108, 208, 20, 0.18)}
    ${outlinedText(56, 28, "x2 Cash", 20, "#FFFFFF", 4.5, "middle")}
    <polygon points="24,104 62,78 88,94 50,120" fill="#15803D" stroke="#000000" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon points="24,104 50,120 50,134 24,118" fill="#166534" stroke="#000000" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon points="50,120 88,94 88,108 50,134" fill="#14532D" stroke="#000000" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon points="24,90 62,64 88,80 50,106" fill="#22C55E" stroke="#000000" stroke-width="2.5" stroke-linejoin="round"/>
    <polygon points="44,76 56,68 78,82 66,90" fill="#F59E0B" stroke="#000000" stroke-width="2"/>
    <rect x="14" y="164" width="84" height="34" rx="4" fill="url(#priceBtn)" stroke="#000000" stroke-width="3"/>
    <circle cx="32" cy="180" r="8" fill="#FFFFFF" stroke="#000000" stroke-width="1.8"/>
    <rect x="29" y="177" width="6" height="6" fill="#19CF19"/>
    ${outlinedText(68, 187, "199", 18, "#FFFFFF", 3.5, "middle")}
  </g>

  <!-- Card 3: x2 Speed -->
  <g transform="translate(280,138)">
    <rect x="0" y="0" width="112" height="212" rx="2" fill="url(#cardSpeed)" stroke="#000000" stroke-width="3.5"/>
    ${studGridSvg(2, 2, 108, 208, 20, 0.16)}
    ${outlinedText(56, 28, "x2 Speed", 19, "#FFFFFF", 4.5, "middle")}
    <path d="M32,76 C38,62 52,66 64,78 C74,88 86,92 86,106 C86,118 76,124 56,122 C34,120 26,104 32,76 Z" fill="#E11D48" stroke="#000000" stroke-width="3" stroke-linejoin="round"/>
    <path d="M28,100 C36,92 52,96 66,108 C76,116 84,116 84,122 C84,128 66,130 46,126 C30,122 24,110 28,100 Z" fill="#E0F2FE" stroke="#000000" stroke-width="2.5"/>
    <path d="M48,74 L56,68 M54,80 L62,74" stroke="#FFFFFF" stroke-width="3" stroke-linecap="round"/>
    <rect x="14" y="164" width="84" height="34" rx="4" fill="url(#priceBtn)" stroke="#000000" stroke-width="3"/>
    <circle cx="32" cy="180" r="8" fill="#FFFFFF" stroke="#000000" stroke-width="1.8"/>
    <rect x="29" y="177" width="6" height="6" fill="#19CF19"/>
    ${outlinedText(68, 187, "49", 18, "#FFFFFF", 3.5, "middle")}
  </g>
</svg>`;
}

// ============================================================================
// 3. ROBLOX SIMULATOR HUD & SPECIAL REWARDS V2 (Inl9-Dp3Je8)
// ============================================================================
function hudTileIcon(kind) {
  switch (kind) {
    case "basket":
      return `<polygon points="12,15 34,15 31,27 15,27" fill="#E11D48" stroke="#000" stroke-width="1.5"/><path d="M16,15 L23,9 L30,15" fill="none" stroke="#1E293B" stroke-width="2"/>`;
    case "pack":
      return `<rect x="14" y="11" width="18" height="17" rx="4" fill="#EA580C" stroke="#000" stroke-width="1.5"/><rect x="17" y="18" width="12" height="7" rx="2" fill="#FDBA74" stroke="#000" stroke-width="1"/>`;
    case "tp":
      return `<rect x="15" y="12" width="16" height="16" rx="3" fill="#94A3B8" stroke="#000" stroke-width="1.5"/><circle cx="23" cy="20" r="4.5" fill="#EF4444" stroke="#000" stroke-width="1"/>`;
    case "rebirth":
      return `<circle cx="23" cy="19" r="8" fill="#F43F5E" stroke="#000" stroke-width="1.5"/><path d="M19,19 A4,4 0 1,1 26,22" fill="none" stroke="#FFF" stroke-width="2" stroke-linecap="round"/>`;
    case "up":
      return `<polygon points="23,9 32,19 27,19 27,28 19,28 19,19 14,19" fill="#22C55E" stroke="#000" stroke-width="1.5"/>`;
    default:
      return `<rect x="14" y="14" width="18" height="14" rx="2" fill="#F59E0B" stroke="#000" stroke-width="1.5"/><rect x="21" y="14" width="4" height="14" fill="#EF4444"/>`;
  }
}

function buildSimHudSvg() {
  const leftTiles = [
    { x: 14, y: 120, c1: "#FFE047", c2: "#F59E0B", lbl: "Store", icon: "basket" },
    { x: 66, y: 120, c1: "#FF9F43", c2: "#D9480F", lbl: "Backpack", icon: "pack" },
    { x: 14, y: 174, c1: "#A855F7", c2: "#6D28D9", lbl: "Teleport", icon: "tp" },
    { x: 66, y: 174, c1: "#EC4899", c2: "#BE185D", lbl: "Rebirth", icon: "rebirth" },
    { x: 14, y: 228, c1: "#A3E635", c2: "#16A34A", lbl: "Upgrades", icon: "up" },
    { x: 66, y: 228, c1: "#38BDF8", c2: "#1D4ED8", lbl: "Rewards", icon: "gift", badge: true },
  ];

  let tilesSvg = "";
  for (const t of leftTiles) {
    tilesSvg += `<g transform="translate(${t.x},${t.y})">
      <rect x="0" y="0" width="46" height="46" rx="5" fill="${t.c1}" stroke="#FFFFFF" stroke-width="2"/>
      <rect x="2" y="2" width="42" height="42" rx="3" fill="${t.c2}" opacity="0.45"/>
      ${hudTileIcon(t.icon)}
      ${outlinedText(23, 43, t.lbl, 9.5, "#FFFFFF", 2.5, "middle")}
      ${t.badge ? `<circle cx="43" cy="4" r="7" fill="#FF1E1E" stroke="#000" stroke-width="1.5"/><text x="43" y="7" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="9" fill="#FFF">!</text>` : ""}
    </g>`;
  }

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="hudBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#191B22"/><stop offset="100%" stop-color="#111318"/>
    </linearGradient>
    <linearGradient id="lvlBar" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0EA5E9"/><stop offset="100%" stop-color="#38BDF8"/>
    </linearGradient>
    <linearGradient id="specHdr" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0284C7"/><stop offset="50%" stop-color="#38BDF8"/><stop offset="100%" stop-color="#0369A1"/>
    </linearGradient>
    <linearGradient id="freePassGlow" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F472B6"/><stop offset="50%" stop-color="#38BDF8"/><stop offset="100%" stop-color="#FACC15"/>
    </linearGradient>
  </defs>

  <rect x="4" y="28" width="422" height="374" rx="12" fill="url(#hudBg)" stroke="#2A2E3B" stroke-width="2"/>

  <!-- Top Level 100 Bar -->
  <rect x="118" y="42" width="194" height="22" rx="3" fill="url(#lvlBar)" stroke="#FFFFFF" stroke-width="1.8"/>
  ${outlinedText(126, 57, "Level 100", 12, "#FFFFFF", 2.5, "start")}
  ${outlinedText(304, 57, "MAX", 11, "#FFFFFF", 2.5, "end")}

  <!-- +100K Boost Pills -->
  <g transform="translate(118,69)">
    <rect x="0" y="0" width="58" height="18" rx="3" fill="#4ADE80" stroke="#000" stroke-width="1.5"/>
    ${outlinedText(29, 13, "+100K", 9, "#FFFFFF", 2, "middle")}
    <rect x="64" y="0" width="58" height="18" rx="3" fill="#4ADE80" stroke="#000" stroke-width="1.5"/>
    ${outlinedText(93, 13, "+100K", 9, "#FFFFFF", 2, "middle")}
    <rect x="128" y="0" width="58" height="18" rx="3" fill="#4ADE80" stroke="#000" stroke-width="1.5"/>
    ${outlinedText(157, 13, "+100K", 9, "#FFFFFF", 2, "middle")}
  </g>

  ${tilesSvg}

  <g transform="translate(16,288)">
    <circle cx="8" cy="8" r="6" fill="#F43F5E" stroke="#000" stroke-width="1.2"/>
    <text x="20" y="12" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="11" fill="#FB7185">15</text>
    <circle cx="8" cy="26" r="6" fill="#FACC15" stroke="#000" stroke-width="1.2"/>
    <text x="20" y="30" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="11" fill="#FACC15">25.5k</text>
    <polygon points="8,38 13,44 9,44 12,50 4,43 8,43" fill="#38BDF8"/>
    <text x="20" y="48" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="11" fill="#38BDF8">5,700,000</text>
    <text x="2" y="65" font-family="Inter, Arial, sans-serif" font-weight="800" font-size="9.5" fill="#FDE047">Friends: +10%</text>
  </g>

  <!-- Center Special Rewards Modal -->
  <g transform="translate(128,116)">
    <rect x="0" y="0" width="234" height="196" rx="4" fill="#14161D" stroke="#FFFFFF" stroke-width="2"/>
    <rect x="0" y="0" width="234" height="32" rx="3" fill="url(#specHdr)" stroke="#FFFFFF" stroke-width="1.8"/>
    ${outlinedText(112, 21, "Special Rewards", 15, "#FFFFFF", 3, "middle")}
    <rect x="206" y="4" width="24" height="24" rx="3" fill="#E11D48" stroke="#000" stroke-width="1.5"/>
    <path d="M213,11 L223,21 M223,11 L213,21" stroke="#FFF" stroke-width="2.8" stroke-linecap="round"/>

    <rect x="10" y="42" width="96" height="144" rx="3" fill="#0B0D12" stroke="#D4D4D8" stroke-width="1.2"/>
    <text x="58" y="58" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="11.5" fill="#F472B6">FREE PASS!</text>
    <rect x="24" y="64" width="68" height="68" rx="6" fill="url(#freePassGlow)" stroke="#FFF" stroke-width="1.5"/>
    <rect x="40" y="80" width="36" height="38" rx="5" fill="#94A3B8" stroke="#000" stroke-width="2"/>
    <circle cx="58" cy="99" r="9" fill="#EF4444" stroke="#000" stroke-width="1.5"/>
    <text x="58" y="148" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="11" fill="#FFFFFF">Teleporter</text>
    <text x="58" y="164" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="10" fill="#FACC15">Super OP!</text>
    <text x="58" y="177" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="700" font-size="8" fill="#CBD5E1">Teleport anywhere</text>

    <text x="168" y="58" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="11.5" fill="#FFFFFF">Requirements:</text>
    <rect x="114" y="66" width="110" height="24" rx="3" fill="#4ADE80" stroke="#FFF" stroke-width="1.2"/>
    ${outlinedText(169, 82, "1. Like the game!", 9.5, "#FFFFFF", 2, "middle")}
    <rect x="114" y="96" width="110" height="24" rx="3" fill="#1E293B" stroke="#FFF" stroke-width="1.2"/>
    <text x="169" y="112" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="9" fill="#F472B6">2. Join the Group!</text>
    <rect x="114" y="126" width="110" height="24" rx="3" fill="#4ADE80" stroke="#FFF" stroke-width="1.2"/>
    ${outlinedText(169, 142, "3. Play for 25min!", 9, "#FFFFFF", 2, "middle")}
    <rect x="124" y="158" width="90" height="26" rx="4" fill="#84CC16" stroke="#FFFFFF" stroke-width="1.8"/>
    ${outlinedText(169, 175, "CLAIM", 12, "#FFFFFF", 2.5, "middle")}
  </g>

  <g transform="translate(372,116)">
    <rect x="0" y="0" width="46" height="46" rx="8" fill="#E11D48" stroke="#FACC15" stroke-width="2"/>
    <text x="23" y="56" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="800" font-size="7.5" fill="#FFF">Starter Pack</text>
    <rect x="0" y="72" width="46" height="24" rx="4" fill="#F59E0B" stroke="#FFF" stroke-width="1.5"/>
    <text x="23" y="88" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="10" fill="#FFF">100</text>
    <rect x="0" y="106" width="46" height="22" rx="4" fill="#EAB308" stroke="#FFF" stroke-width="1.5"/>
    <text x="23" y="121" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="8.5" fill="#FFF">X2 Wins</text>
    <rect x="0" y="136" width="46" height="22" rx="4" fill="#0EA5E9" stroke="#FFF" stroke-width="1.5"/>
    <text x="23" y="151" text-anchor="middle" font-family="Inter, Arial, sans-serif" font-weight="900" font-size="8" fill="#FFF">X2 Speed</text>
  </g>

  <g transform="translate(118,356)">
    ${Array.from({ length: 10 }, (_, i) => `<rect x="${i * 22}" y="0" width="19" height="19" rx="2" fill="#181B24" stroke="#475569" stroke-width="1"/><text x="${i * 22 + 3}" y="8" font-family="Inter, Arial, sans-serif" font-size="6.5" fill="#94A3B8">${(i + 1) % 10}</text>`).join("")}
  </g>
</svg>`;
}

// ============================================================================
// 4. ROBLOX STUD & SUNBURST UI BUTTONS V2 (dev-supply-free-buttons)
// ============================================================================
function buildFreeButtonsSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="buyBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3BFF2E"/><stop offset="75%" stop-color="#B8FFB3"/><stop offset="88%" stop-color="#FFFFFF"/><stop offset="89%" stop-color="#045900"/><stop offset="100%" stop-color="#045900"/>
    </linearGradient>
    <linearGradient id="shopBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF2424"/><stop offset="70%" stop-color="#FFA6A6"/><stop offset="86%" stop-color="#FFFFFF"/><stop offset="87%" stop-color="#7A0000"/><stop offset="100%" stop-color="#7A0000"/>
    </linearGradient>
    <linearGradient id="vipBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#FF5E00"/><stop offset="55%" stop-color="#FFB800"/><stop offset="92%" stop-color="#FFE46B"/><stop offset="93%" stop-color="#8A5E00"/><stop offset="100%" stop-color="#8A5E00"/>
    </linearGradient>
    <linearGradient id="rollBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#00D9FF"/><stop offset="55%" stop-color="#9BE2FF"/><stop offset="86%" stop-color="#FFFFFF"/><stop offset="87%" stop-color="#003E6B"/><stop offset="100%" stop-color="#003E6B"/>
    </linearGradient>
    <radialGradient id="rollGlow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="60%" stop-color="#00D9FF" stop-opacity="0.35"/><stop offset="100%" stop-color="#00D9FF" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="clipBuy"><rect x="16" y="70" width="186" height="80" rx="2"/></clipPath>
    <clipPath id="clipShop"><rect x="224" y="76" width="186" height="68" rx="14"/></clipPath>
    <clipPath id="clipVip"><rect x="44" y="210" width="130" height="148" rx="14"/></clipPath>
    <clipPath id="clipRoll"><rect x="224" y="254" width="186" height="68" rx="14"/></clipPath>
  </defs>

  <!-- 1. BUY Button -->
  <g>
    <rect x="16" y="70" width="186" height="80" rx="2" fill="url(#buyBg)" stroke="#000000" stroke-width="5"/>
    <g clip-path="url(#clipBuy)">
      <polygon points="109,110 60,65 82,65" fill="#17D90B" opacity="0.55"/>
      <polygon points="109,110 112,65 136,65" fill="#17D90B" opacity="0.55"/>
      <polygon points="109,110 165,65 190,65" fill="#17D90B" opacity="0.55"/>
      <polygon points="109,110 40,150 70,150" fill="#17D90B" opacity="0.45"/>
      <polygon points="109,110 140,150 172,150" fill="#17D90B" opacity="0.45"/>
      <polygon points="24,70 62,70 86,150 48,150" fill="#FFFFFF" opacity="0.48"/>
      <polygon points="134,70 156,70 180,150 158,150" fill="#FFFFFF" opacity="0.42"/>
      ${studGridSvg(20, 72, 178, 66, 22, 0.22)}
    </g>
    <rect x="16" y="70" width="186" height="80" rx="2" fill="none" stroke="#000000" stroke-width="5"/>
    ${outlinedText(109, 124, "BUY", 40, "#FFFFFF", 7, "middle", 'letter-spacing="2"')}
  </g>

  <!-- 2. SHOP Button -->
  <g>
    <rect x="224" y="76" width="186" height="68" rx="14" fill="url(#shopBg)" stroke="#000000" stroke-width="5"/>
    <g clip-path="url(#clipShop)">
      <polygon points="317,76 355,88 345,134 289,134 279,88" fill="#BE185D" opacity="0.55"/>
      <polygon points="246,76 276,76 296,144 266,144" fill="#FFFFFF" opacity="0.32"/>
      <polygon points="354,76 376,76 396,144 374,144" fill="#FFFFFF" opacity="0.28"/>
      ${studGridSvg(228, 78, 178, 54, 20, 0.22)}
    </g>
    <rect x="224" y="76" width="186" height="68" rx="14" fill="none" stroke="#000000" stroke-width="5"/>
    ${outlinedText(317, 121, "SHOP", 34, "#FFFFFF", 6.5, "middle", 'letter-spacing="1.5"')}
  </g>

  <!-- 3. VIP Button -->
  <g>
    <rect x="44" y="210" width="130" height="148" rx="14" fill="url(#vipBg)" stroke="#000000" stroke-width="5"/>
    <g clip-path="url(#clipVip)">
      <polygon points="109,280 44,210 74,210" fill="#FFFFFF" opacity="0.22"/>
      <polygon points="109,280 100,210 124,210" fill="#FFFFFF" opacity="0.22"/>
      <polygon points="109,280 150,210 174,210" fill="#FFFFFF" opacity="0.22"/>
      <polygon points="109,280 44,358 80,358" fill="#FFFFFF" opacity="0.22"/>
      <polygon points="109,280 136,358 174,358" fill="#FFFFFF" opacity="0.22"/>
    </g>
    <rect x="44" y="210" width="130" height="148" rx="14" fill="none" stroke="#000000" stroke-width="5"/>
    <polygon points="74,274 64,238 90,252 109,224 128,252 154,238 144,274" fill="#FFD426" stroke="#0F172A" stroke-width="4" stroke-linejoin="round"/>
    <polygon points="109,246 119,260 109,274 99,260" fill="#E11D48" stroke="#F97316" stroke-width="2"/>
    ${outlinedText(109, 338, "VIP", 42, "#FF9800", 7, "middle", 'letter-spacing="2"')}
  </g>

  <!-- 4. ROLL Button -->
  <g>
    <ellipse cx="317" cy="288" rx="108" ry="52" fill="url(#rollGlow)"/>
    <rect x="224" y="254" width="186" height="68" rx="14" fill="url(#rollBg)" stroke="#000000" stroke-width="5"/>
    <g clip-path="url(#clipRoll)">
      <polygon points="244,254 274,254 294,322 264,322" fill="#FFFFFF" opacity="0.45"/>
      <polygon points="348,254 374,254 394,322 368,322" fill="#FFFFFF" opacity="0.42"/>
      ${studGridSvg(228, 256, 178, 54, 20, 0.22)}
    </g>
    <rect x="224" y="254" width="186" height="68" rx="14" fill="none" stroke="#000000" stroke-width="5"/>
    ${outlinedText(317, 299, "ROLL", 34, "#FFFFFF", 6.5, "middle", 'letter-spacing="1.5"')}
  </g>
</svg>`;
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const old = (page.children || []).filter((c) => c.name.startsWith("9. Roblox Spin Wheel")).map((c) => c.id);
  if (old.length) await rpc("delete_nodes", { nodeIds: old });

  const sec = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "FRAME",
      name: "9. Roblox Spin Wheel & Game UI Tutorials (1:1 Figma Vectors)",
      x: 0,
      y: 8420,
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
      { type: "TEXT", name: "Header_Title", x: 20, y: 13, characters: "9. ROBLOX SPIN WHEEL & GAME UI TUTORIALS — 1:1 EDITABLE FIGMA VECTORS (REF TOP / VECTOR BOTTOM)", fontSize: 20, fontName: { family: "Inter", style: "Bold" }, fills: ["#F8FAFC"] },
    ],
  });

  const items = [
    { name: "1_Prize_Spin_Wheel", ref: "ref_spin_wheel.png", svg: buildSpinWheelSvg(), x: 40 },
    { name: "2_Roblox_Stud_Shop_Modal", ref: "ref_shop_modal.png", svg: buildShopModalSvg(), x: 518 },
    { name: "3_Roblox_Sim_HUD_Rewards", ref: "ref_sim_hud.png", svg: buildSimHudSvg(), x: 996 },
    { name: "4_Roblox_Stud_Sunburst_Buttons", ref: "ref_free_buttons.png", svg: buildFreeButtonsSvg(), x: 1474 },
  ];

  for (const it of items) {
    await importRefImage(secId, path.join(REFS_DIR, it.ref), `${it.name}_Ref`, it.x, 72, 430, 430);
    await rpc("import_svg", {
      parentId: secId,
      name: `${it.name}_Vector`,
      x: it.x,
      y: 530,
      width: 430,
      height: 430,
      svg: it.svg,
    });
    console.log(`Placed ${it.name} V2`);
  }

  await saveExport(secId, "set9_roblox_ui_v2.png", 1);
  console.log("DONE_SET9_V2", secId);
}

main().catch((e) => { console.error(e); process.exit(1); });
