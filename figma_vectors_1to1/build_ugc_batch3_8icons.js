const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const BASE = "D:\\Assets\\04 Asset Library\\BuiltByBit\\Roblox UI\\Free Icon Pack\\Free Icon Pack 3.0.1 (Basic)";
const OUT = "#040435";

function rpc(tool, params, timeoutMs = 120000) {
  return new Promise((resolve, reject) => {
    const body = JSON.stringify({ tool, params, timeoutMs });
    const req = http.request(
      { hostname: "127.0.0.1", port: 3056, path: "/rpc", method: "POST",
        headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) }, timeout: timeoutMs + 5000 },
      (res) => {
        let chunks = "";
        res.on("data", (d) => (chunks += d));
        res.on("end", () => {
          const parsed = JSON.parse(chunks);
          if (!parsed.ok) return reject(new Error(`${tool} failed: ${parsed.error || chunks}`));
          resolve(parsed.result);
        });
      }
    );
    req.on("error", reject);
    req.on("timeout", () => { req.destroy(); reject(new Error(`${tool} timed out`)); });
    req.write(body);
    req.end();
  });
}

function wrap(body) {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">${body}</svg>`;
}

// 1. BLUE CASH (1:1 Blue Cash 1st Outline 256px.png)
function svgBlueCash() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="26" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="14,126 140,38 242,84 242,140 116,228 14,180"/>
      <polygon points="52,92 100,58 206,108 206,166 162,202 52,148"/>
    </g>
    <!-- Front-Left Blue Side Wall -->
    <polygon points="14,126 116,174 116,228 14,180" fill="#2A7BFF"/>
    <!-- Front-Right Deep Indigo Wall -->
    <polygon points="116,174 242,84 242,140 116,228" fill="#324AFF"/>
    <!-- Top Crisp Sky-Blue Bill Face -->
    <polygon points="14,126 140,38 242,84 116,174" fill="#32BFFF"/>
    <!-- Inner Recessed Bill Art on Left & Right Exposed Ends -->
    <polygon points="34,124 88,86 150,114 96,154" fill="#2B87FF"/>
    <ellipse cx="92" cy="119" rx="18" ry="11" transform="rotate(-32 92 119)" fill="#32BFFF"/>
    <polygon points="104,76 142,49 222,86 184,114" fill="#2B87FF"/>
    <ellipse cx="163" cy="81" rx="18" ry="11" transform="rotate(-32 163 81)" fill="#32BFFF"/>
    <!-- Crisp Soft Highlight Strip along Bottom Front Edge of Top Face -->
    <polygon points="78,156 116,174 140,157 116,166" fill="#99E6FF"/>
    <!-- Wrap-Around Golden Paper Currency Band -->
    <polygon points="52,92 100,58 206,108 160,144" fill="#FFB814"/>
    <polygon points="52,92 100,58 142,78 96,112" fill="#FFD124"/>
    <polygon points="52,92 160,144 160,202 150,197 150,149 52,102" fill="#FF7E14"/>
    <polygon points="160,144 206,108 206,166 160,202" fill="#FF9614"/>
    <!-- Crisp Top-Left White Band Edge + 3-Point Corner Starburst Glint -->
    <polygon points="76,75 100,58 128,71 102,66" fill="#FFFFFF"/>
    <polygon points="132,128 160,134 186,122 166,144 160,174 156,144" fill="#FFFFFF"/>
  `);
}

// 2. BRONZE INGOT (1:1 Bronze 1st Outline 256px.png)
function svgBronzeIngot() {
  return wrap(`
    <polygon points="138,40 222,74 242,114 116,206 14,160 36,112" fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round"/>
    <!-- Left Sloped Front Face -->
    <polygon points="36,112 116,152 116,206 14,160" fill="#DE6D1D"/>
    <path d="M 30,166 C 32,138 52,134 62,150 C 74,166 96,152 102,174 C 104,186 102,196 98,198 L 30,166 Z" fill="#C45614"/>
    <!-- Right Long Sloped Side Face -->
    <polygon points="116,152 222,74 242,114 116,206" fill="#B55010"/>
    <path d="M 134,174 C 138,154 190,114 234,98 L 242,114 L 134,192 Z" fill="#A0430C"/>
    <!-- Top Flat Trapezoidal Face -->
    <polygon points="36,112 138,40 222,74 116,152" fill="#F27D24"/>
    <path d="M 60,96 C 84,96 96,112 112,112 C 128,112 146,90 174,90 C 194,90 202,76 212,70 L 138,40 L 60,96 Z" fill="#FA8F2E"/>
    <!-- Top-Right Corner Warm Peach Highlight -->
    <polygon points="190,62 222,74 234,98 214,82 194,94 210,76" fill="#FFE0C2"/>
    <!-- Crisp 3-Point White Starburst Glint at Front-Center Vertex -->
    <polygon points="76,132 116,143 158,122 122,156 116,184 110,156" fill="#FFFFFF"/>
  `);
}

// 3. GOLDEN ROBUX (1:1 Golden Robux 1st Outline 256px.png)
function svgGoldenRobux() {
  const outerB = "M 122,16 L 222,68 L 222,188 L 122,240 L 22,188 L 22,68 Z";
  const outerF = "M 140,22 L 234,72 L 234,184 L 140,234 L 46,184 L 46,72 Z";
  const midIn  = "M 140,56 L 204,90 L 204,166 L 140,200 L 76,166 L 76,90 Z";
  const coreF  = "M 144,68 L 198,96 L 198,162 L 144,190 L 90,162 L 90,96 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round">
      <path d="${outerB}"/><path d="${outerF}"/>
    </g>
    <!-- 3/4 Extruded Deep Orange Left Side Wall -->
    <path d="${outerB}" fill="#FF7B14"/>
    <polygon points="22,68 122,16 140,22 46,72" fill="#FF981A"/>
    <!-- Main Front Outer Gold Hex Ring -->
    <path d="${outerF}" fill="#FFBA14"/>
    <polygon points="46,72 140,22 178,42 74,148 46,134" fill="#FFD124"/>
    <!-- Inner Recessed Groove -->
    <path d="${midIn}" fill="#FF7A14"/>
    <!-- Dark Navy Cutout Arcs Top-Right & Bottom-Left in Recessed Groove -->
    <polygon points="122,62 140,54 194,84 194,100 132,68" fill="${OUT}"/>
    <polygon points="66,158 76,174 134,202 148,194 76,160" fill="${OUT}"/>
    <!-- Raised Center Hex Island -->
    <path d="${coreF}" fill="#FFBF14"/>
    <polygon points="90,96 144,68 176,84 106,154 90,146" fill="#FFD124"/>
    <!-- Center Square Cutout Hole (Dark Left + Orange Right + White Glint) -->
    <rect x="122" y="114" width="36" height="36" rx="4" fill="#FF7D14"/>
    <polygon points="122,114 138,114 138,136 122,140" fill="${OUT}"/>
    <polygon points="122,140 138,136 158,150 122,150" fill="#FFA21A"/>
    <polygon points="158,128 158,150 136,150 152,145" fill="#FFFFFF"/>
    <!-- Crisp Top & Inner-Left White Edge Glints -->
    <polygon points="108,38 134,24 144,28 122,38" fill="#FFFFFF"/>
    <polygon points="80,122 80,104 104,90 88,106" fill="#FFFFFF"/>
  `);
}

// 4. DIAMOND TICKET (1:1 Diamond Ticket 1st Outline 256px.png)
function svgDiamondTicket() {
  const f = "M 32,76 L 164,66 C 166,88 188,88 190,64 L 236,60 C 242,60 246,66 246,74 L 246,166 C 246,174 240,180 232,182 L 190,186 C 188,162 166,164 164,188 L 36,204 C 28,205 22,199 22,190 L 22,86 C 22,80 26,76 32,76 Z";
  const b = "M 18,68 L 150,58 C 152,80 174,80 176,56 L 222,52 L 238,60 L 238,168 L 182,184 L 166,176 L 24,196 C 14,194 10,186 10,176 L 10,78 C 10,72 13,68 18,68 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round">
      <path d="${b}"/><path d="${f}"/>
    </g>
    <clipPath id="tkClip"><path d="${f}"/></clipPath>
    <!-- 3/4 Extruded Deep Blue Side & Top Thickness -->
    <path d="${b}" fill="#2E6BFF"/>
    <polygon points="14,72 152,60 166,68 30,78" fill="#2E96FF"/>
    <polygon points="174,56 222,52 238,60 190,64" fill="#2E96FF"/>
    <!-- Front Bright Cyan Ticket Face -->
    <path d="${f}" fill="#30B8FF"/>
    <g clip-path="url(#tkClip)">
      <!-- Wide 45° Diagonal Lighter Cyan Sheen Band -->
      <polygon points="48,208 164,56 218,56 106,204" fill="#52CBFF"/>
      <!-- Rounded Deep Blue Ticket Text Bars -->
      <rect x="46" y="90" width="114" height="32" rx="12" transform="rotate(-4 103 106)" fill="#2B80FF"/>
      <rect x="52" y="132" width="78" height="20" rx="8" transform="rotate(-4 91 142)" fill="#2B6BFF"/>
      <rect x="54" y="158" width="78" height="10" rx="5" transform="rotate(-4 93 163)" fill="#2B6BFF"/>
      <!-- Bottom-Right Stub Badge with Crisp White Top-Left Rim -->
      <rect x="200" y="132" width="32" height="38" rx="10" transform="rotate(-4 216 151)" fill="#2B80FF"/>
      <path d="M 200,154 L 200,142 C 200,136 205,132 212,132 L 224,131 C 210,136 204,142 200,154 Z" fill="#FFFFFF"/>
    </g>
    <!-- Crisp Top-Left 3-Point White Corner Starburst -->
    <polygon points="16,74 34,82 62,80 36,88 30,114 26,88" fill="#FFFFFF"/>
  `);
}

// 5. AXE (1:1 Axe 1st Outline 256px.png)
function svgAxe() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 74,34 L 116,26 L 134,36 L 138,214 C 138,230 120,242 98,242 C 76,242 64,230 64,214 L 68,124 Z"/>
      <path d="M 52,48 C 110,44 150,24 176,14 C 194,8 206,20 208,42 C 212,74 208,108 202,126 C 198,136 188,138 176,132 C 148,120 108,126 76,126 C 50,126 42,102 44,74 C 46,56 48,48 52,48 Z"/>
    </g>
    <!-- Faceted Wooden Handle (Front Terracotta + Left/Right Shaded Sides) -->
    <path d="M 70,118 L 136,118 L 138,214 C 138,230 120,242 98,242 C 76,242 64,230 64,214 Z" fill="#B84F1E"/>
    <path d="M 70,118 L 90,118 L 86,238 C 72,234 64,224 64,214 Z" fill="#993C14"/>
    <path d="M 118,118 L 136,118 L 138,214 C 138,224 130,234 118,238 Z" fill="#993C14"/>
    <!-- Handle Top Nub Poking Above Blade -->
    <polygon points="74,34 114,26 134,36 134,60 74,60" fill="#B84F1E"/>
    <polygon points="74,34 114,26 134,36 100,46" fill="#D4642C"/>
    <polygon points="74,34 100,46 100,60 74,60" fill="#993C14"/>
    <!-- Curved Axe Head (3/4 Dark Teal Wrap + Sky Steel Face + Darker Cutting Bevel) -->
    <path d="M 52,48 C 110,44 150,24 176,14 C 194,8 206,20 208,42 C 212,74 208,108 202,126 C 198,136 188,138 176,132 C 148,120 108,126 76,126 C 50,126 42,102 44,74 C 46,56 48,48 52,48 Z" fill="#1E7B96"/>
    <!-- Left Deep Shadow Wrap around Handle -->
    <path d="M 52,48 C 46,58 44,74 44,90 C 44,112 56,126 76,126 C 66,114 64,96 66,76 C 68,62 66,52 52,48 Z" fill="#23697D"/>
    <!-- Main Front Sky-Blue Steel Blade Face -->
    <path d="M 64,84 C 66,58 84,52 126,50 C 160,48 186,28 200,24 C 208,22 210,36 210,64 C 210,94 206,118 200,128 C 194,136 184,134 172,128 C 148,118 112,126 82,126 C 68,126 62,108 64,84 Z" fill="#6BB6D9"/>
    <!-- Darker Curved Cutting Edge Bevel -->
    <path d="M 168,36 C 184,28 196,24 202,24 C 209,28 210,56 210,82 C 210,104 206,122 198,130 C 190,136 180,132 168,126 C 178,102 180,68 168,36 Z" fill="#529FC4"/>
    <!-- Bold Crisp White Top-Left Specular Crescent -->
    <path d="M 64,92 C 64,62 78,52 126,50 C 102,60 80,74 64,92 Z" fill="#FFFFFF"/>
  `);
}

// 6. BACKPACK (1:1 Backpack 1st Outline 256px.png)
function svgBackpack() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 58,68 C 52,24 120,2 146,48 L 118,60 C 108,36 80,44 82,66 Z"/>
      <path d="M 42,76 C 92,38 168,32 204,76 C 222,98 222,126 208,142 C 224,162 232,196 222,220 C 212,242 150,248 104,238 C 72,238 40,234 34,202 L 30,104 C 30,88 34,82 42,76 Z"/>
    </g>
    <!-- Top Handle Loop -->
    <path d="M 56,70 C 48,22 122,0 148,50 L 122,60 C 110,32 76,40 80,68 Z" fill="#9E3F16"/>
    <!-- Left Extruded Side Wall -->
    <path d="M 42,76 L 86,98 L 96,236 C 68,240 38,234 34,202 L 30,104 C 30,88 34,82 42,76 Z" fill="#9E3F16"/>
    <path d="M 38,88 C 54,88 68,100 68,122 L 72,216 C 72,226 80,232 90,236 C 68,238 42,232 36,204 L 32,108 C 32,96 34,90 38,88 Z" fill="#AD471A"/>
    <!-- Lower Front Rounded Body -->
    <path d="M 78,136 L 204,132 C 222,154 232,194 220,218 C 208,242 144,248 100,238 C 82,234 76,216 76,184 Z" fill="#BA501E"/>
    <path d="M 180,144 C 204,164 212,202 194,228 C 214,222 226,204 222,178 C 218,158 208,142 198,134 Z" fill="#A64418"/>
    <!-- Plump Upper Flap Dome -->
    <path d="M 42,76 C 86,40 162,32 198,74 C 222,102 222,138 190,152 C 154,168 106,168 82,150 C 74,142 78,122 80,106 C 82,92 64,82 42,76 Z" fill="#CC5E24"/>
    <path d="M 124,42 C 166,46 198,78 198,124 C 198,138 192,148 184,154 C 214,142 222,108 200,76 C 180,50 152,40 124,42 Z" fill="#BC511F"/>
    <!-- 2 Dark Leather Oval Buckle Straps -->
    <ellipse cx="132" cy="158" rx="15" ry="29" transform="rotate(-4 132 158)" fill="#963914"/>
    <ellipse cx="182" cy="152" rx="14" ry="27" transform="rotate(-4 182 152)" fill="#963914"/>
    <!-- Crisp 3-Point White Specular Glint tucked in Left Flap Fold -->
    <polygon points="80,124 88,148 112,162 84,160 76,174 78,146" fill="#FFFFFF"/>
  `);
}

// 7. BLUE BOOK (1:1 Blue Book 1st Outline 256px.png)
function svgBlueBook() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="14,122 140,30 242,76 242,134 114,226 14,174"/>
      <path d="M 48,162 C 56,184 36,204 16,210 L 42,216 L 54,234 C 76,220 74,186 64,166 Z"/>
    </g>
    <!-- Bottom Cover Edge & Spine Wrap -->
    <polygon points="14,122 114,178 114,226 14,174" fill="#2A74FF"/>
    <polygon points="114,178 242,84 242,134 114,226" fill="#245CE8"/>
    <!-- Stacked Cream Pages (Warm Gold-Cream + Lower Shadow Band) -->
    <polygon points="28,144 114,190 236,102 236,120 114,210 28,162" fill="#FFCB66"/>
    <polygon points="114,196 236,108 236,122 114,212" fill="#F2AA44"/>
    <path d="M 28,144 L 114,190 L 114,210 L 28,162 C 22,158 22,148 28,144 Z" fill="#FFD478"/>
    <!-- Top Bright Sky-Blue Hardcover -->
    <polygon points="14,122 140,30 242,76 114,178" fill="#2FAFFF"/>
    <!-- Subtle Top-Right Curve & Recessed Cover Graphic Rectangles -->
    <polygon points="108,72 144,46 212,78 176,106" fill="#2B84FF"/>
    <polygon points="94,84 106,76 160,104 148,114" fill="#2B84FF"/>
    <polygon points="78,96 88,88 140,116 130,124" fill="#2B84FF"/>
    <!-- Crisp Top & Front White Corner Glints -->
    <polygon points="112,50 140,30 182,48 140,42" fill="#FFFFFF"/>
    <polygon points="88,154 114,164 158,136 114,178" fill="#FFFFFF"/>
    <!-- Forked Blue Ribbon Bookmark Poking Out Bottom-Left -->
    <path d="M 38,156 C 48,176 34,196 14,204 L 38,208 L 46,226 C 68,212 72,184 62,164 Z" fill="#2FAFFF"/>
    <path d="M 38,156 C 48,176 34,196 14,204 L 30,206 C 48,194 56,176 48,160 Z" fill="#2B7BFF"/>
  `);
}

// 8. CARDBOARD BOX (1:1 Box 1st Outline 256px.png)
function svgBox() {
  return wrap(`
    <polygon points="128,16 242,36 226,184 128,242 28,184 14,36" fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round"/>
    <!-- Top Bright Peach-Orange Face -->
    <polygon points="128,16 242,36 128,74 14,36" fill="#FFAA64"/>
    <!-- Left Warm Orange Face -->
    <polygon points="14,36 128,74 128,242 28,184" fill="#FF9D52"/>
    <!-- Right Shaded Amber-Orange Face -->
    <polygon points="242,36 128,74 128,242 226,184" fill="#F28C3E"/>
    <!-- Packing Tape Strip across Top & Folding Down Right Face -->
    <polygon points="64,27 98,21 206,48 172,59" fill="#F2822E"/>
    <polygon points="172,59 206,48 202,102 172,114" fill="#E67322"/>
    <!-- Bottom-Right Subtle White Edge Reflection -->
    <polygon points="228,160 226,184 198,200 218,178" fill="#FFFFFF"/>
    <!-- Crisp Top-Left Corner Glint -->
    <polygon points="14,36 44,31 28,40 36,44" fill="#FFFFFF"/>
    <!-- Signature 3-Point Peach-White Starburst at Front Y-Vertex -->
    <polygon points="94,63 128,70 166,61 132,78 128,112 124,78" fill="#FFE8D4"/>
    <polygon points="110,68 128,72 148,66 130,76 128,96 126,76" fill="#FFFFFF"/>
  `);
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const old = (page.children || []).filter((c) => c.name.startsWith("UGCBatch3_")).map((c) => c.id);
  if (old.length) await rpc("delete_nodes", { nodeIds: old });

  const items = [
    { key: "cash",     label: "Blue Cash",      ref: path.join(BASE, "Currency\\Cash\\256px\\Blue Cash 1st Outline 256px.png"),       svg: svgBlueCash() },
    { key: "ingot",    label: "Bronze Ingot",   ref: path.join(BASE, "Currency\\Ingot\\256px\\Bronze 1st Outline 256px.png"),         svg: svgBronzeIngot() },
    { key: "robux",    label: "Golden Robux",   ref: path.join(BASE, "Currency\\Robux\\256px\\Golden Robux 1st Outline 256px.png"),   svg: svgGoldenRobux() },
    { key: "ticket",   label: "Diamond Ticket", ref: path.join(BASE, "Currency\\Ticket\\256px\\Diamond Ticket 1st Outline 256px.png"),svg: svgDiamondTicket() },
    { key: "axe",      label: "Wood Axe",       ref: path.join(BASE, "Item\\Axe\\256px\\Axe 1st Outline 256px.png"),                  svg: svgAxe() },
    { key: "backpack", label: "Backpack",       ref: path.join(BASE, "Item\\Backpack\\256px\\Backpack 1st Outline 256px.png"),        svg: svgBackpack() },
    { key: "book",     label: "Blue Book",      ref: path.join(BASE, "Item\\Book\\256px\\Blue Book 1st Outline 256px.png"),           svg: svgBlueBook() },
    { key: "box",      label: "Crate Box",      ref: path.join(BASE, "Item\\Box\\256px\\Box 1st Outline 256px.png"),                  svg: svgBox() },
  ];

  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "TEXT",
      name: "UGCBatch3_Header",
      x: 48,
      y: 2920,
      characters: "3. REVERSE-ENGINEERED ASSET LIBRARY BATCH 3 — 8 MORE 1:1 EDITABLE VECTORS (TOP: 256px ORIGINAL | BOTTOM: OUR VECTOR)",
      fontName: { family: "Inter", style: "Bold" },
      fontSize: 20,
      fills: "#141724",
    }],
  });

  const frameRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "FRAME",
      name: "UGCBatch3_8Icons",
      x: 48,
      y: 2960,
      width: 2356,
      height: 580,
      fills: [],
      clipsContent: false,
    }],
  });
  const frameId = frameRes.nodes[0].id;

  for (let i = 0; i < items.length; i++) {
    const it = items[i];
    const x = i * 300;
    const b64 = fs.readFileSync(it.ref).toString("base64");
    await rpc("import_asset", { parentId: frameId, kind: "image", base64: b64, name: `Ref_${it.key}`, x, y: 0, width: 256, height: 256, scaleMode: "FIT" });
    await rpc("import_svg", { parentId: frameId, name: `Vec_${it.key}`, x, y: 286, width: 256, height: 256, svg: it.svg });
    await rpc("create_nodes", {
      parentId: frameId,
      nodes: [{ type: "TEXT", name: `Lbl_${it.key}`, x, y: 552, characters: it.label, fontName: { family: "Inter", style: "Bold" }, fontSize: 15, fills: "#1E2233" }],
    });
    console.log(`Placed Batch 3 #${i + 1}: ${it.label}`);
  }

  await rpc("set_selection", { nodeIds: [frameId], scrollTo: true });
  const exp = await rpc("export_image", { nodeId: frameId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "ugc_batch3_board.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED_BATCH3:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
}

main().catch((e) => { console.error("FATAL:", e); process.exit(1); });
