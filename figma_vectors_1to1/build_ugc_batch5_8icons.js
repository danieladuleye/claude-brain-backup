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

// 1. BUNNY PET (1:1 Bunny 1st Outline 256px.png — Pet Sim Cube Pet!)
function svgBunny() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="52,98 164,98 202,110 202,216 146,236 92,238 58,196"/>
      <polygon points="104,228 134,222 142,240 112,246"/>
      <polygon points="154,218 182,212 190,228 162,234"/>
      <path d="M 86,112 C 80,58 88,16 108,14 C 126,12 132,54 130,112 Z"/>
      <path d="M 160,116 C 154,62 162,20 182,18 C 200,16 206,58 204,116 Z"/>
    </g>
    <!-- Little Cube Feet -->
    <polygon points="104,226 134,220 144,238 114,244" fill="#F272A8"/>
    <polygon points="154,216 184,210 192,226 164,232" fill="#F272A8"/>
    <!-- Left Extruded Side Wall of Pink Cube -->
    <polygon points="54,98 92,114 92,238 58,198" fill="#F274AA"/>
    <!-- Top Narrow Pink Cube Face -->
    <polygon points="54,98 164,98 202,114 92,114" fill="#FF9BC6"/>
    <!-- Front Main Pink Cube Face -->
    <polygon points="92,114 202,114 202,218 92,238" fill="#FF84B8"/>
    <!-- Subtle Bottom-Right Shadow Wedge -->
    <polygon points="194,114 202,114 202,218 136,230 192,208" fill="#F06EA4"/>
    <!-- Tall Pink Bunny Ears (With Shaded Left Thickness) -->
    <path d="M 84,114 C 78,60 86,16 108,14 C 126,12 130,54 128,114 Z" fill="#FF84B8"/>
    <path d="M 84,114 C 78,60 86,16 104,15 C 94,30 92,68 94,114 Z" fill="#F06EA4"/>
    <path d="M 158,116 C 152,62 160,20 182,18 C 200,16 204,58 202,116 Z" fill="#FF84B8"/>
    <path d="M 158,116 C 152,62 160,20 178,19 C 168,34 166,70 168,116 Z" fill="#F06EA4"/>
    <!-- Crisp Top-Left & Bottom-Left White/Blush Cube Edge Glints -->
    <polygon points="72,106 92,114 92,136 86,116" fill="#FFFFFF"/>
    <polygon points="92,206 92,238 118,233 96,228" fill="#FFD1E6"/>
    <!-- Cute Big White Eyes with Navy Pupils -->
    <circle cx="128" cy="166" r="19" fill="#FFFFFF"/>
    <circle cx="132" cy="166" r="11" fill="${OUT}"/>
    <circle cx="174" cy="162" r="16" fill="#FFFFFF"/>
    <circle cx="172" cy="162" r="10" fill="${OUT}"/>
    <!-- Rosy Cheek Blushes -->
    <circle cx="114" cy="196" r="11" fill="#FFC4DE"/>
    <circle cx="188" cy="186" r="10" fill="#FFC4DE"/>
    <!-- Cute "w" Bunny Mouth & Little Nose -->
    <path d="M 148,186 L 156,186 L 152,191 Z" fill="${OUT}"/>
    <path d="M 142,192 C 142,200 152,200 152,191 C 152,200 162,200 162,192" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  `);
}

// 2. CAT PET (1:1 Cat 1st Outline 256px.png — Pet Sim Cube Pet!)
function svgCat() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 38,54 C 30,22 72,8 106,36 C 122,48 134,68 136,84 L 46,66 Z"/>
      <polygon points="40,68 166,68 218,86 218,210 144,236 84,238 46,194"/>
      <polygon points="104,226 144,218 152,238 112,246"/>
      <polygon points="164,214 200,206 208,224 172,232"/>
      <path d="M 74,84 C 78,44 96,26 112,30 C 126,34 134,58 134,84 Z"/>
      <path d="M 162,84 C 166,44 188,26 204,32 C 218,38 220,64 218,86 Z"/>
    </g>
    <!-- Curled Grey-Teal Tail Behind -->
    <path d="M 38,54 C 28,20 74,6 108,36 C 122,48 132,68 134,82 L 46,66 Z" fill="#4E7B94"/>
    <ellipse cx="48" cy="48" rx="16" ry="20" transform="rotate(-24 48 48)" fill="#5688A3"/>
    <!-- Little Cube Feet -->
    <polygon points="104,226 144,218 152,238 112,246" fill="#6F9BB8"/>
    <polygon points="164,214 200,206 208,224 172,232" fill="#6F9BB8"/>
    <!-- Left Extruded Side Wall of Slate-Blue Cube -->
    <polygon points="40,68 86,86 86,238 46,194" fill="#6693B0"/>
    <!-- Top Face -->
    <polygon points="40,68 166,68 218,86 86,86" fill="#82AFCB"/>
    <!-- Front Main Face -->
    <polygon points="86,86 218,86 218,210 86,238" fill="#77A3C2"/>
    <!-- Pointed Cat Ears -->
    <path d="M 72,88 C 76,46 96,26 112,30 C 126,34 134,58 134,88 Z" fill="#77A3C2"/>
    <path d="M 72,88 C 76,46 94,28 106,30 C 92,42 86,64 86,88 Z" fill="#638FA8"/>
    <path d="M 162,88 C 166,46 188,26 204,32 C 218,38 220,64 218,88 Z" fill="#77A3C2"/>
    <path d="M 162,88 C 166,46 186,28 198,32 C 184,44 176,66 176,88 Z" fill="#638FA8"/>
    <!-- Crisp Top-Left & Bottom-Left White/Ice Edge Glints -->
    <polygon points="62,76 86,86 86,112 80,88" fill="#FFFFFF"/>
    <polygon points="86,198 86,238 122,230 92,226" fill="#C4DCEB"/>
    <!-- Almond Cat Eyes -->
    <path d="M 102,146 C 116,122 146,122 152,144 C 146,168 116,172 102,146 Z" fill="#FFFFFF"/>
    <circle cx="132" cy="146" r="14" fill="${OUT}"/>
    <path d="M 168,142 C 176,120 202,120 212,140 C 202,164 176,166 168,142 Z" fill="#FFFFFF"/>
    <circle cx="188" cy="142" r="13" fill="${OUT}"/>
    <!-- Cute Whiskers & Cat Mouth -->
    <g stroke="${OUT}" stroke-width="4.5" stroke-linecap="round">
      <line x1="98" y1="166" x2="106" y2="168"/><line x1="96" y1="174" x2="106" y2="174"/><line x1="98" y1="182" x2="106" y2="180"/>
      <line x1="208" y1="158" x2="216" y2="156"/><line x1="208" y1="165" x2="218" y2="165"/><line x1="208" y1="172" x2="216" y2="174"/>
    </g>
    <rect x="155" y="168" width="10" height="5" rx="2.5" fill="${OUT}"/>
    <path d="M 146,176 C 146,188 160,188 160,176 C 160,188 174,188 174,176" fill="none" stroke="${OUT}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
  `);
}

// 3. DOG PET (1:1 Dog 1st Outline 256px.png — Pet Sim Cube Pet!)
function svgDog() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 70,66 C 66,22 92,10 112,24 C 122,32 118,52 104,68 Z"/>
      <polygon points="36,72 162,72 214,90 214,210 144,234 80,236 42,192"/>
      <polygon points="100,224 140,216 148,236 108,244"/>
      <polygon points="160,212 196,204 204,222 168,230"/>
      <ellipse cx="106" cy="70" rx="34" ry="26" transform="rotate(14 106 70)"/>
      <ellipse cx="192" cy="72" rx="34" ry="26" transform="rotate(14 192 72)"/>
    </g>
    <!-- Cute Tail Behind -->
    <path d="M 70,66 C 66,22 92,10 112,24 C 122,32 118,52 104,68 Z" fill="#A63C14"/>
    <!-- Little Cube Feet -->
    <polygon points="100,224 140,216 148,236 108,244" fill="#D95D24"/>
    <polygon points="160,212 196,204 204,222 168,230" fill="#D95D24"/>
    <!-- Left Extruded Side Wall of Orange Cube -->
    <polygon points="36,72 80,90 80,236 42,192" fill="#D95D24"/>
    <!-- Top Face -->
    <polygon points="36,72 162,72 214,90 80,90" fill="#F27636"/>
    <!-- Front Main Face -->
    <polygon points="80,90 214,90 214,210 80,236" fill="#EB6C2C"/>
    <!-- Floppy Rounded Dog Ears -->
    <path d="M 68,80 C 74,44 106,36 124,52 C 138,66 134,88 112,92 C 92,96 76,88 68,80 Z" fill="#EB6324"/>
    <path d="M 156,82 C 162,46 194,38 212,54 C 226,68 222,90 200,94 C 180,98 164,90 156,82 Z" fill="#EB6324"/>
    <!-- Crisp Top-Left & Bottom-Left White/Peach Glints -->
    <polygon points="58,80 80,90 80,118 74,92" fill="#FFFFFF"/>
    <polygon points="80,196 80,236 116,228 86,224" fill="#FFCCB0"/>
    <!-- Big Round Puppy Eyes -->
    <circle cx="122" cy="152" r="22" fill="#FFFFFF"/>
    <circle cx="126" cy="152" r="13" fill="${OUT}"/>
    <circle cx="178" cy="146" r="19" fill="#FFFFFF"/>
    <circle cx="176" cy="146" r="12" fill="${OUT}"/>
    <!-- Cute Dog Nose, Smile & 3 Freckle Dots Each Cheek -->
    <path d="M 140,170 C 146,164 162,164 166,170 C 164,178 156,182 152,182 C 146,182 140,178 140,170 Z" fill="${OUT}"/>
    <path d="M 128,186 C 140,200 166,198 178,180" fill="none" stroke="${OUT}" stroke-width="5.5" stroke-linecap="round"/>
    <line x1="153" y1="180" x2="153" y2="194" stroke="${OUT}" stroke-width="5" stroke-linecap="round"/>
    <g fill="${OUT}">
      <circle cx="106" cy="182" r="4.5"/><circle cx="98" cy="192" r="4.5"/><circle cx="112" cy="190" r="4.5"/>
      <circle cx="196" cy="170" r="4.5"/><circle cx="190" cy="180" r="4.5"/><circle cx="202" cy="178" r="4.5"/>
    </g>
  `);
}

// 4. CLAW HAMMER (1:1 Hammer 1st Outline 256px.png)
function svgClawHammer() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 102,90 L 166,86 L 176,204 C 176,226 154,242 132,242 C 110,242 94,226 94,204 Z"/>
      <path d="M 48,30 L 114,18 C 174,10 218,30 242,84 C 216,68 188,64 168,72 L 168,94 L 106,96 L 80,86 C 68,100 50,104 34,98 C 18,92 14,68 16,48 C 18,32 32,26 48,30 Z"/>
    </g>
    <!-- Faceted Wooden Handle -->
    <path d="M 102,88 L 166,84 L 176,204 C 176,226 154,242 132,242 C 110,242 94,226 94,204 Z" fill="#B84F1E"/>
    <path d="M 102,88 L 122,88 L 114,236 C 102,230 94,218 94,204 Z" fill="#993C14"/>
    <path d="M 150,86 L 166,84 L 176,204 C 176,218 166,232 152,238 Z" fill="#993C14"/>
    <!-- Curved Steel Claw Hammer Head -->
    <path d="M 48,30 L 114,18 C 174,10 218,30 242,84 C 216,68 188,64 168,72 L 168,94 L 106,96 L 80,86 C 68,100 50,104 34,98 C 18,92 14,68 16,48 C 18,32 32,26 48,30 Z" fill="#1E7B96"/>
    <!-- Cylindrical Left Striking Head (Dark Teal Side + Sky-Blue Front Face) -->
    <path d="M 48,30 C 30,28 16,38 16,64 C 16,90 30,102 48,100 L 66,98 L 66,30 Z" fill="#23697D"/>
    <path d="M 52,32 C 40,34 34,48 34,66 C 34,86 42,100 58,98 L 106,94 L 106,32 Z" fill="#6BB6D9"/>
    <path d="M 70,32 C 80,44 96,46 106,36 L 106,96 L 76,84 C 84,72 82,48 70,32 Z" fill="#529FC4"/>
    <!-- Main Claw Body -->
    <path d="M 110,30 C 162,20 212,32 242,84 C 216,68 188,64 168,72 L 168,94 L 110,96 Z" fill="#6BB6D9"/>
    <!-- Crisp Bright White Triangular Highlight on Head Corner -->
    <polygon points="110,30 162,24 128,44 110,84" fill="#FFFFFF"/>
  `);
}

// 5. BLUE POTION (1:1 Blue Potion 1st Outline 256px.png — Isometric Square Flask!)
function svgBluePotion() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="78,24 164,18 158,64 188,70 180,92 168,96 164,118 192,132 222,204 98,242 36,204 56,128 80,114 78,94 64,88 58,68 82,62"/>
    </g>
    <!-- Translucent Pale-Cyan Glass Bottle Shell -->
    <polygon points="56,128 100,144 98,242 36,204" fill="#C4EEFF"/>
    <polygon points="100,144 192,132 222,204 98,242" fill="#D9F5FF"/>
    <polygon points="56,128 80,114 164,118 192,132 100,144" fill="#9EE6FF"/>
    <!-- Bottle Neck & Rim Collar -->
    <polygon points="80,94 166,94 164,118 80,118" fill="#D4F2FF"/>
    <polygon points="80,94 102,98 102,120 80,116" fill="#B5E8FF"/>
    <polygon points="58,68 188,70 180,92 100,104 64,90" fill="#8FE0FF"/>
    <polygon points="58,68 148,58 188,70 100,82" fill="#47C2FF"/>
    <!-- Glowing Royal-Blue Isometric Potion Liquid Inside -->
    <polygon points="58,154 146,142 184,158 98,176" fill="#2CA4FF"/>
    <polygon points="58,154 98,176 98,224 50,196" fill="#3248FF"/>
    <polygon points="98,176 184,158 202,198 98,224" fill="#2A7BFF"/>
    <!-- Liquid Front-Corner 4-Point Ice Glint -->
    <polygon points="72,164 98,176 128,170 104,186 98,214 92,186" fill="#A6C8FF"/>
    <!-- Tapered Golden Cork Stopper -->
    <polygon points="78,24 104,30 100,72 82,66" fill="#FF8414"/>
    <polygon points="104,30 164,18 158,64 100,72" fill="#FFB814"/>
    <polygon points="78,24 136,16 164,18 104,30" fill="#FFD124"/>
    <!-- Crisp White Corner Starburst on Cork -->
    <polygon points="84,26 104,30 128,24 108,36 102,60 98,36" fill="#FFFFFF"/>
  `);
}

// 6. FIRE (1:1 Fire 1st Outline 256px.png — Clean Lineless Stylized Flame!)
function svgFireOrig() {
  return wrap(`
    <!-- Outer Crimson Flame Silhouette -->
    <path d="M 140,16 C 154,14 166,18 172,24 C 154,52 152,82 164,106 C 178,86 206,82 222,94 C 194,114 196,142 208,166 C 222,196 192,240 128,240 C 68,240 34,202 26,164 C 42,168 50,166 56,160 C 32,138 30,96 60,82 C 66,92 72,94 78,94 C 76,56 102,22 140,16 Z" fill="#F22C54"/>
    <!-- Dark Maroon Inner Crevice Shadows -->
    <path d="M 60,82 C 66,92 72,94 78,94 L 78,108 C 66,104 60,96 60,82 Z" fill="#8C0D33"/>
    <path d="M 26,164 C 42,168 50,166 56,160 L 62,172 C 46,178 36,174 26,164 Z" fill="#8C0D33"/>
    <path d="M 164,106 C 178,86 206,82 222,94 C 202,90 180,98 168,118 Z" fill="#8C0D33"/>
    <!-- Right Deeper Red Shading Half -->
    <path d="M 172,24 C 154,52 152,82 164,106 C 178,86 206,82 222,94 C 194,114 196,142 208,166 C 222,196 192,240 128,240 L 122,220 C 122,158 110,64 172,24 Z" fill="#D91E46"/>
    <!-- Vibrant Golden-Orange Inner Flame -->
    <path d="M 142,80 C 128,108 134,126 154,136 C 178,148 186,178 176,202 C 166,226 136,232 114,226 C 84,218 72,188 80,158 C 84,144 90,136 96,130 C 98,142 102,146 104,146 C 102,116 118,92 142,80 Z" fill="#FFB41A"/>
    <!-- Crisp White Inner Core Flame & Left Tongue -->
    <path d="M 134,162 C 128,176 136,188 148,192 C 160,196 160,212 144,218 C 126,224 108,214 108,196 C 108,178 122,168 134,162 Z" fill="#FFFFFF"/>
    <path d="M 104,132 C 108,144 110,156 108,164 C 98,160 94,152 94,142 C 98,146 100,148 102,148 Z" fill="#FFFFFF"/>
  `);
}

// 7. HEART (1:1 Heart 1st Outline 256px.png)
function svgHeartOrig() {
  const outer = "M 128,236 C 128,236 16,170 16,96 C 16,52 50,30 84,30 C 104,30 116,38 122,46 C 134,32 154,22 178,22 C 214,22 242,50 242,92 C 242,166 146,236 128,236 Z";
  return wrap(`
    <path d="${outer}" fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round"/>
    <!-- Deep Crimson Left/Top 3D Rim Wall -->
    <path d="${outer}" fill="#B81242"/>
    <!-- Bright Ruby Main Front Heart Face (Shifted Slightly Right-Down) -->
    <path d="M 134,234 C 134,234 40,174 40,112 C 40,74 70,56 100,56 C 118,56 130,66 138,76 C 150,58 172,44 196,44 C 224,44 242,66 242,96 C 242,166 150,234 134,234 Z" fill="#EB2654"/>
    <!-- Subtle Bright Left Blush Arc & Right Deeper Crescent -->
    <path d="M 40,112 C 40,74 70,56 100,56 C 72,72 56,104 62,144 C 66,174 88,200 114,220 C 78,196 40,154 40,112 Z" fill="#FF3866"/>
    <path d="M 176,48 C 204,96 196,174 140,228 C 180,202 242,152 242,96 C 242,64 216,44 176,48 Z" fill="#DE1D4A"/>
    <!-- Bold Curved Pure-White Top-Left Specular Arc -->
    <path d="M 42,134 C 32,96 58,56 104,56 C 68,66 46,98 46,134 Z" fill="#FFFFFF"/>
  `);
}

// 8. GOLD STAR (1:1 Star 1st Outline 256px.png)
function svgStarOrig() {
  const s = "M 132,20 L 166,86 L 238,98 L 186,150 L 198,224 L 132,190 L 66,224 L 78,150 L 26,98 L 98,86 Z";
  const sb = "M 120,28 L 154,94 L 226,106 L 174,158 L 186,232 L 120,198 L 54,232 L 66,158 L 14,106 L 86,94 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${sb}"/><path d="${s}"/>
    </g>
    <clipPath id="st5Clip"><path d="${s}"/></clipPath>
    <path d="${sb}" fill="#FF8414"/>
    <path d="${s}" fill="#FFBF14"/>
    <g clip-path="url(#st5Clip)">
      <polygon points="20,138 148,14 190,14 54,174" fill="#FFE02E"/>
      <polygon points="132,20 144,78 96,88 124,30" fill="#FFFFFF"/>
    </g>
  `);
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const old = (page.children || []).filter((c) => c.name.startsWith("UGCBatch5_")).map((c) => c.id);
  if (old.length) await rpc("delete_nodes", { nodeIds: old });

  const items = [
    { key: "bunny",  label: "Bunny Pet",   ref: path.join(BASE, "Animal\\Bunny\\256px\\Bunny 1st Outline 256px.png"),     svg: svgBunny() },
    { key: "cat",    label: "Cat Pet",     ref: path.join(BASE, "Animal\\Cat\\256px\\Cat 1st Outline 256px.png"),         svg: svgCat() },
    { key: "dog",    label: "Dog Pet",     ref: path.join(BASE, "Animal\\Dog\\256px\\Dog 1st Outline 256px.png"),         svg: svgDog() },
    { key: "hammer", label: "Claw Hammer", ref: path.join(BASE, "Item\\Hammer\\256px\\Hammer 1st Outline 256px.png"),     svg: svgClawHammer() },
    { key: "potion", label: "Blue Potion", ref: path.join(BASE, "Item\\Potion\\256px\\Blue Potion 1st Outline 256px.png"),svg: svgBluePotion() },
    { key: "fire",   label: "Fire Flame",  ref: path.join(BASE, "Main\\Fire\\256px\\Fire 1st Outline 256px.png"),         svg: svgFireOrig() },
    { key: "heart",  label: "Ruby Heart",  ref: path.join(BASE, "Main\\Heart\\256px\\Heart 1st Outline 256px.png"),       svg: svgHeartOrig() },
    { key: "star",   label: "Gold Star",   ref: path.join(BASE, "Main\\Star\\256px\\Golden Star 1st Outline 256px.png"),  svg: svgStarOrig() },
  ];

  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "TEXT",
      name: "UGCBatch5_Header",
      x: 48,
      y: 4240,
      characters: "5. REVERSE-ENGINEERED ASSET LIBRARY BATCH 5 — 8 MORE 1:1 EDITABLE VECTORS (42 PURE 1:1 VECTORS TOTAL!)",
      fontName: { family: "Inter", style: "Bold" },
      fontSize: 20,
      fills: "#141724",
    }],
  });

  const frameRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "FRAME",
      name: "UGCBatch5_8Icons",
      x: 48,
      y: 4280,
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
    console.log(`Placed Batch 5 #${i + 1}: ${it.label}`);
  }

  await rpc("set_selection", { nodeIds: [frameId], scrollTo: true });
  const exp = await rpc("export_image", { nodeId: frameId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "ugc_batch5_board.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED_BATCH5:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
}

main().catch((e) => { console.error("FATAL:", e); process.exit(1); });
