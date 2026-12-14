const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const OUT = "#040435";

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
            reject(new Error(`${tool} bad JSON: ${e.message}`));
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

function svgWrap(body, defs = "") {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><defs>${defs}</defs>${body}</svg>`;
}

// 13. CASH STACK (3/4 Green Roblox Dollar Stack + Gold Money Band)
function svgCashStack() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="34,116 146,56 226,104 226,154 114,214 34,166"/>
    </g>
    <!-- Stacked Bill Side Walls (Bottom-Left & Bottom-Right 3/4) -->
    <polygon points="34,116 114,164 114,214 34,166" fill="#1F8A3A"/>
    <polygon points="114,164 226,104 226,154 114,214" fill="#156B2C"/>
    <!-- Bill Layer Lines on Side -->
    <line x1="38" y1="134" x2="112" y2="178" stroke="#62E06B" stroke-width="5" opacity="0.65"/>
    <line x1="38" y1="150" x2="112" y2="194" stroke="#62E06B" stroke-width="5" opacity="0.65"/>
    <line x1="116" y1="178" x2="222" y2="122" stroke="#36BA52" stroke-width="5" opacity="0.65"/>
    <line x1="116" y1="194" x2="222" y2="138" stroke="#36BA52" stroke-width="5" opacity="0.65"/>
    <!-- Top Crisp Dollar Bill Face -->
    <polygon points="34,116 146,56 226,104 114,164" fill="url(#cashTop)"/>
    <!-- Inner Lighter Border Frame on Top Bill -->
    <polygon points="56,115 144,68 204,104 116,151" fill="none" stroke="#B6FF99" stroke-width="6" opacity="0.78"/>
    <!-- Golden Paper Currency Band wrapping over stack -->
    <polygon points="88,87 124,68 204,116 168,135" fill="url(#cashBand)"/>
    <polygon points="168,135 204,116 204,166 168,185" fill="#E37C0B"/>
    <!-- Bright Glossy Circle Seal in Center -->
    <ellipse cx="144" cy="103" rx="18" ry="12" transform="rotate(-24 144 103)" fill="#FFF7A8" opacity="0.88"/>
  `, `
    <linearGradient id="cashTop" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#85F542"/><stop offset="55%" stop-color="#3CD13A"/><stop offset="100%" stop-color="#22A836"/>
    </linearGradient>
    <linearGradient id="cashBand" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FFF066"/><stop offset="100%" stop-color="#FFA814"/>
    </linearGradient>
  `);
}

// 14. UPGRADE HAMMER (Chunky 3/4 Steel & Wood Builder Hammer)
function svgHammer() {
  return svgWrap(`
    <g transform="rotate(-42 128 128)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
        <rect x="110" y="96" width="36" height="128" rx="12"/>
        <path d="M 62 46 L 194 46 C 204 46 210 56 208 68 L 200 100 C 198 106 190 110 182 110 L 74 110 C 66 110 58 106 56 100 L 48 68 C 46 56 52 46 62 46 Z"/>
      </g>
      <!-- Wooden Handle -->
      <rect x="110" y="98" width="36" height="126" rx="12" fill="url(#hamWood)"/>
      <rect x="115" y="108" width="9" height="104" rx="4.5" fill="#F7BA6A" opacity="0.72"/>
      <!-- Steel Hammer Head -->
      <path d="M 62 46 L 194 46 C 204 46 210 56 208 68 L 200 100 C 198 106 190 110 182 110 L 74 110 C 66 110 58 106 56 100 L 48 68 C 46 56 52 46 62 46 Z" fill="url(#hamSteel)"/>
      <!-- Bottom Bevel Shadow on Steel Head -->
      <path d="M 56 88 L 200 88 L 196 102 C 194 107 188 110 182 110 L 74 110 C 68 110 62 107 60 102 Z" fill="#5D7499"/>
      <!-- Crisp Bright Top Specular Strip -->
      <rect x="64" y="54" width="128" height="13" rx="6" fill="#FFFFFF" opacity="0.90"/>
      <!-- Collar Accent -->
      <rect x="104" y="104" width="48" height="16" rx="5" fill="#FFBD1C"/>
    </g>
  `, `
    <linearGradient id="hamWood" x1="0.0" y1="0.5" x2="1.0" y2="0.5">
      <stop offset="0%" stop-color="#DE8A3A"/><stop offset="55%" stop-color="#BA631E"/><stop offset="100%" stop-color="#8C420E"/>
    </linearGradient>
    <linearGradient id="hamSteel" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#EDF5FF"/><stop offset="55%" stop-color="#B0C7E6"/><stop offset="100%" stop-color="#7691BA"/>
    </linearGradient>
  `);
}

// 15. RNG DICE (3/4 Isometric Glossy White & Crimson Luck Die)
function svgRngDice() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="128,32 214,78 214,178 128,224 42,178 42,78"/>
    </g>
    <!-- Top Bright Pearl Face -->
    <polygon points="128,32 214,78 128,124 42,78" fill="#FFFFFF"/>
    <!-- Left Soft Sky-Tinted Face -->
    <polygon points="42,78 128,124 128,224 42,178" fill="#D4E4FA"/>
    <!-- Right Shaded Steel-Blue Face -->
    <polygon points="214,78 128,124 128,224 214,178" fill="#9BB7E3"/>
    <!-- Crisp Top Edge Glint -->
    <polyline points="50,78 128,120 206,78" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.9"/>
    <!-- Top Face Pip (1 — Crimson Ruby!) -->
    <ellipse cx="128" cy="78" rx="18" ry="11" fill="#F22454"/>
    <ellipse cx="124" cy="75" rx="6" ry="3.5" fill="#FF99B0" opacity="0.85"/>
    <!-- Left Face Pips (2 — Deep Navy) -->
    <ellipse cx="68" cy="122" rx="10" ry="13" transform="rotate(-18 68 122)" fill="#243563"/>
    <ellipse cx="102" cy="176" rx="10" ry="13" transform="rotate(-18 102 176)" fill="#243563"/>
    <!-- Right Face Pips (3 — Deep Navy) -->
    <ellipse cx="152" cy="178" rx="9" ry="12" transform="rotate(18 152 178)" fill="#1A284F"/>
    <ellipse cx="171" cy="150" rx="9" ry="12" transform="rotate(18 171 150)" fill="#1A284F"/>
    <ellipse cx="190" cy="122" rx="9" ry="12" transform="rotate(18 190 122)" fill="#1A284F"/>
  `);
}

// 16. ADVENTURE BACKPACK (Plump Stylized Roblox Inventory Pack)
function svgBackpack() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 100 58 C 100 32 156 32 156 58 L 156 76 L 100 76 Z"/>
      <rect x="44" y="122" width="32" height="72" rx="12"/>
      <rect x="180" y="122" width="32" height="72" rx="12"/>
      <path d="M 64 96 C 64 62 90 52 128 52 C 166 52 192 62 192 96 L 196 196 C 196 212 184 220 168 220 L 88 220 C 72 220 60 212 60 196 Z"/>
    </g>
    <!-- Top Carry Loop -->
    <path d="M 102 58 C 102 36 154 36 154 58 L 154 74 L 140 74 L 140 58 C 140 50 116 50 116 58 L 116 74 L 102 74 Z" fill="#F29F18"/>
    <!-- Side Pouches -->
    <rect x="44" y="124" width="32" height="70" rx="12" fill="#B84B16"/>
    <rect x="180" y="124" width="32" height="70" rx="12" fill="#993A0F"/>
    <!-- Main Leather Pack Body -->
    <path d="M 64 96 C 64 62 90 52 128 52 C 166 52 192 62 192 96 L 196 196 C 196 212 184 220 168 220 L 88 220 C 72 220 60 212 60 196 Z" fill="url(#packBody)"/>
    <!-- Front Lower Zippered Pocket -->
    <rect x="82" y="146" width="92" height="58" rx="16" fill="#C9591A"/>
    <rect x="82" y="146" width="92" height="16" rx="8" fill="#E87A2A"/>
    <!-- Upper Flap Cover + Drop Shadow -->
    <path d="M 64 114 C 84 138 172 138 192 114 L 194 128 C 172 152 84 152 62 128 Z" fill="#8C330B" opacity="0.55"/>
    <path d="M 64 96 C 64 62 90 52 128 52 C 166 52 192 62 192 96 L 192 114 C 172 136 84 136 64 114 Z" fill="url(#packFlap)"/>
    <!-- Top Gloss Highlight -->
    <path d="M 84 68 C 102 58 154 58 172 68 C 154 66 102 66 84 68 Z" fill="#FFDF9E" opacity="0.82"/>
    <!-- Center Golden Buckle Clasp -->
    <rect x="112" y="108" width="32" height="36" rx="8" fill="#FFD426"/>
    <rect x="120" y="116" width="16" height="18" rx="4" fill="#8A350C"/>
    <rect x="124" y="116" width="8" height="12" rx="3" fill="#FFF399"/>
  `, `
    <linearGradient id="packBody" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#F0832E"/><stop offset="60%" stop-color="#D45F1A"/><stop offset="100%" stop-color="#A6400F"/>
    </linearGradient>
    <linearGradient id="packFlap" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#FFA542"/><stop offset="100%" stop-color="#E36E1E"/>
    </linearGradient>
  `);
}

// 17. BATTLE AXE (Stylized Twin-Bevel Fantasy Roblox Axe)
function svgBattleAxe() {
  return svgWrap(`
    <g transform="rotate(-40 128 128)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
        <rect x="114" y="34" width="28" height="190" rx="10"/>
        <path d="M 118 52 C 74 44 46 66 44 102 C 42 134 72 152 118 140 Z"/>
        <path d="M 138 66 L 178 78 L 166 116 L 138 118 Z"/>
      </g>
      <!-- Handle -->
      <rect x="114" y="34" width="28" height="190" rx="10" fill="url(#axeWood)"/>
      <rect x="119" y="42" width="7" height="170" rx="3.5" fill="#F7BE72" opacity="0.72"/>
      <!-- Back Spike -->
      <path d="M 138 66 L 178 78 L 166 116 L 138 118 Z" fill="#8EAAD1"/>
      <!-- Curved Axe Blade -->
      <path d="M 118 52 C 74 44 46 66 44 102 C 42 134 72 152 118 140 Z" fill="url(#axeSteel)"/>
      <!-- Razor Bright Cutting Edge Crescent -->
      <path d="M 68 54 C 50 66 44 84 44 102 C 44 122 54 136 72 142 C 62 128 58 114 60 98 C 62 80 68 66 78 56 Z" fill="#FFFFFF" opacity="0.90"/>
      <!-- Gold Collar Band -->
      <rect x="108" y="84" width="40" height="24" rx="6" fill="#FFC91C"/>
      <rect x="112" y="186" width="32" height="18" rx="5" fill="#FFC91C"/>
    </g>
  `, `
    <linearGradient id="axeWood" x1="0.0" y1="0.5" x2="1.0" y2="0.5">
      <stop offset="0%" stop-color="#E08F3E"/><stop offset="100%" stop-color="#964812"/>
    </linearGradient>
    <linearGradient id="axeSteel" x1="0.0" y1="0.1" x2="1.0" y2="0.9">
      <stop offset="0%" stop-color="#D9ECFF"/><stop offset="55%" stop-color="#87A9D6"/><stop offset="100%" stop-color="#5372A3"/>
    </linearGradient>
  `);
}

// 18. SHOPPING CART (Vibrant Cyan-Gold Store Cart Icon)
function svgShopCart() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <polyline points="32,62 64,62 86,162 198,162 218,86 70,86"/>
      <circle cx="102" cy="198" r="20"/>
      <circle cx="182" cy="198" r="20"/>
    </g>
    <!-- Basket Body -->
    <polygon points="70,86 218,86 198,162 86,162" fill="url(#cartGrad)"/>
    <!-- Basket Inner Rib Bars -->
    <line x1="112" y1="96" x2="118" y2="152" stroke="#1860C7" stroke-width="9" stroke-linecap="round"/>
    <line x1="146" y1="96" x2="146" y2="152" stroke="#1860C7" stroke-width="9" stroke-linecap="round"/>
    <line x1="180" y1="96" x2="174" y2="152" stroke="#1860C7" stroke-width="9" stroke-linecap="round"/>
    <!-- Bright Rim & Handle -->
    <polyline points="32,62 64,62 86,162 198,162" fill="none" stroke="#FFFFFF" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/>
    <line x1="68" y1="88" x2="214" y2="88" stroke="#9EEBFF" stroke-width="10" stroke-linecap="round"/>
    <!-- Golden Wheels -->
    <circle cx="102" cy="198" r="19" fill="#FFBD1C"/>
    <circle cx="102" cy="198" r="8" fill="#FFF7A8"/>
    <circle cx="182" cy="198" r="19" fill="#FFBD1C"/>
    <circle cx="182" cy="198" r="8" fill="#FFF7A8"/>
  `, `
    <linearGradient id="cartGrad" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#4AD4FF"/><stop offset="100%" stop-color="#1A7BE8"/>
    </linearGradient>
  `);
}

// 19. RUBY HEALTH POTION (Glowing Red Round Flask + Cork + Bubbles)
function svgRubyPotion() {
  const fp = "M 102 82 L 154 82 L 152 104 C 186 116 206 146 206 180 C 206 214 174 232 128 232 C 82 232 50 214 50 180 C 50 146 70 116 104 104 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <rect x="104" y="34" width="48" height="44" rx="10"/>
      <rect x="92" y="68" width="72" height="22" rx="10"/>
      <path d="${fp}"/>
    </g>
    <!-- Wooden Cork -->
    <rect x="104" y="34" width="48" height="42" rx="10" fill="url(#potCork)"/>
    <!-- Glass Rim Collar -->
    <rect x="92" y="68" width="72" height="22" rx="10" fill="#E3F4FF"/>
    <!-- Glass Body Background -->
    <path d="${fp}" fill="#C4EBFF"/>
    <!-- Rich Glowing Ruby Potion Liquid -->
    <path d="M 62 152 C 92 140 164 164 194 152 C 204 174 202 222 128 222 C 54 222 52 174 62 152 Z" fill="url(#rubyLiq)"/>
    <!-- Bright Liquid Surface Meniscus -->
    <ellipse cx="128" cy="154" rx="64" ry="12" fill="#FF7EA1" opacity="0.82"/>
    <!-- Floating Magic Bubbles -->
    <circle cx="114" cy="186" r="10" fill="#FF9EB8" opacity="0.80"/>
    <circle cx="148" cy="174" r="7" fill="#FFD1DE" opacity="0.88"/>
    <circle cx="136" cy="204" r="5" fill="#FFFFFF" opacity="0.85"/>
    <!-- Curved White Glass Highlight Bean -->
    <path d="M 74 148 C 72 128 88 112 106 110 C 110 110 110 118 104 122 C 90 128 84 140 82 154 C 80 160 74 156 74 148 Z" fill="#FFFFFF" opacity="0.92"/>
  `, `
    <linearGradient id="potCork" x1="0.0" y1="0.5" x2="1.0" y2="0.5">
      <stop offset="0%" stop-color="#E6933E"/><stop offset="100%" stop-color="#A34F12"/>
    </linearGradient>
    <linearGradient id="rubyLiq" x1="0.2" y1="0.0" x2="0.8" y2="1.0">
      <stop offset="0%" stop-color="#FF3D6E"/><stop offset="60%" stop-color="#E61248"/><stop offset="100%" stop-color="#A80732"/>
    </linearGradient>
  `);
}

// 20. CHAMPION MEDAL (Gold Star Ribbon Badge — Leaderboard / Achievement)
function svgMedal() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="74,28 118,28 134,116 92,116"/>
      <polygon points="182,28 138,28 122,116 164,116"/>
      <circle cx="128" cy="158" r="68"/>
    </g>
    <!-- Crimson & Royal Ribbon Straps -->
    <polygon points="74,28 118,28 134,116 92,116" fill="#FF2E5B"/>
    <polygon points="182,28 138,28 122,116 164,116" fill="#D41345"/>
    <polygon points="88,28 104,28 120,116 104,116" fill="#FF7596" opacity="0.65"/>
    <!-- Outer Golden Rim -->
    <circle cx="128" cy="158" r="68" fill="url(#medGold)"/>
    <!-- Inner Recessed Coin Well -->
    <circle cx="128" cy="158" r="50" fill="#E67E0C"/>
    <circle cx="128" cy="161" r="46" fill="url(#medInner)"/>
    <!-- Center Raised Gold Star -->
    <polygon points="128,124 138,146 162,149 144,165 149,189 128,177 107,189 112,165 94,149 118,146" fill="#FFF494"/>
    <!-- Diagonal Gloss Streak -->
    <path d="M 80 120 C 94 102 114 92 138 92 C 118 104 98 118 82 140 Z" fill="#FFFFFF" opacity="0.72"/>
  `, `
    <linearGradient id="medGold" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#FFF26E"/><stop offset="55%" stop-color="#FFC217"/><stop offset="100%" stop-color="#EB7D09"/>
    </linearGradient>
    <linearGradient id="medInner" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#FFD438"/><stop offset="100%" stop-color="#F29310"/>
    </linearGradient>
  `);
}

async function main() {
  // Strip Board 1's dark fill too (in case Board 1 V2 recreated it)
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const kids = page.children || [];
  for (const c of kids) {
    if (c.name.includes("1:1 Pro Figma Vector Icon Mastery") || c.name.includes("Reverse-Engineered Roblox Asset Library")) {
      await rpc("set_properties", { nodeId: c.id, fills: [] });
      const sub = await rpc("get_node", { nodeId: c.id, depth: 1 });
      for (const ch of (sub.children || [])) {
        if (ch.type === "TEXT") await rpc("set_properties", { nodeId: ch.id, fills: "#1A1D29" });
      }
    }
  }

  // Delete old Row 4 if re-running
  const oldRow4 = kids.filter((c) => c.name.startsWith("CustomRobloxRow4_")).map((c) => c.id);
  if (oldRow4.length) await rpc("delete_nodes", { nodeIds: oldRow4 });

  const moreIcons = [
    { key: "cash",    label: "Cash Stack",     fn: svgCashStack },
    { key: "hammer",  label: "Upgrade Hammer", fn: svgHammer },
    { key: "dice",    label: "RNG Dice",       fn: svgRngDice },
    { key: "pack",    label: "Backpack",       fn: svgBackpack },
    { key: "axe",     label: "Battle Axe",     fn: svgBattleAxe },
    { key: "cart",    label: "Shop Cart",      fn: svgShopCart },
    { key: "ruby",    label: "Ruby Potion",    fn: svgRubyPotion },
    { key: "medal",   label: "Champion Medal", fn: svgMedal },
  ];

  const sheetRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: "CustomRobloxRow4_8MoreIcons",
        x: 48,
        y: 2960,
        width: 2480,
        height: 340,
        fills: [],
        clipsContent: false,
      },
    ],
  });
  const sheetId = sheetRes.nodes[0].id;

  for (let i = 0; i < moreIcons.length; i++) {
    const it = moreIcons[i];
    const ix = i * 310;
    await rpc("import_svg", {
      parentId: sheetId,
      name: `CustomVec_${it.key}`,
      x: ix,
      y: 0,
      width: 256,
      height: 256,
      svg: it.fn(),
    });
    await rpc("create_nodes", {
      parentId: sheetId,
      nodes: [
        {
          type: "TEXT",
          name: `Label_${it.key}`,
          x: ix,
          y: 266,
          characters: it.label,
          fontName: { family: "Inter", style: "Bold" },
          fontSize: 16,
          fills: "#1E2233",
        },
      ],
    });
    console.log(`Placed custom Roblox vector #${13 + i}: ${it.label}`);
  }

  const exp = await rpc("export_image", { nodeId: sheetId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "custom_8more_roblox_vectors_v1.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
}

main().catch((err) => { console.error("FATAL:", err); process.exit(1); });
