const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const BASE = "D:\\Assets\\04 Asset Library\\BuiltByBit\\Roblox UI\\Free Icon Pack\\Free Icon Pack 3.0.1 (Basic)";
const EGGS = "D:\\Assets\\04 Asset Library\\BuiltByBit\\Roblox UI\\Eggs Icon Pack\\Eggs Icon Pack v2 (Basic)";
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

// 1. AVOCADO (1:1 Avocado 1st Outline 256px.png)
function svgAvocado() {
  const outerB = "M 134,58 C 102,58 72,72 64,104 C 58,124 38,144 38,176 C 38,214 70,242 122,242 C 174,242 216,210 216,162 C 216,132 198,112 190,94 C 180,68 162,58 134,58 Z";
  const frontR = "M 148,60 C 118,60 100,82 94,108 C 88,128 66,148 66,178 C 66,216 98,242 140,242 C 186,242 216,210 216,162 C 216,134 198,114 190,94 C 180,68 168,60 148,60 Z";
  const flesh  = "M 148,74 C 124,74 110,94 104,116 C 98,134 80,152 80,178 C 80,210 106,228 140,228 C 178,228 202,202 202,162 C 202,138 188,120 180,102 C 172,82 164,74 148,74 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${outerB}"/>
      <path d="M 142,64 C 142,46 154,32 178,34 C 166,46 158,56 154,66 Z"/>
      <path d="M 148,50 C 128,16 102,14 92,20 C 92,46 114,62 148,50 Z"/>
    </g>
    <!-- Dark Green 3/4 Extruded Outer Skin -->
    <path d="${outerB}" fill="#228C2C"/>
    <!-- Crisp White Bottom-Left Edge Glint -->
    <path d="M 64,186 C 68,208 82,226 98,236 C 82,228 68,214 64,186 Z" fill="#FFFFFF"/>
    <!-- Bright Green Cut Rind Border -->
    <path d="${frontR}" fill="#32BA42"/>
    <!-- Golden-Yellow Avocado Flesh -->
    <clipPath id="avClip"><path d="${flesh}"/></clipPath>
    <path d="${flesh}" fill="#FFC414"/>
    <g clip-path="url(#avClip)">
      <path d="M 184,116 C 174,174 134,204 82,206 L 82,234 L 210,234 L 210,116 Z" fill="#FF9E14"/>
    </g>
    <!-- Brown Avocado Pit with Subtle Lower Shadow -->
    <ellipse cx="144" cy="170" rx="38" ry="38" fill="#A64628"/>
    <path d="M 110,180 C 126,196 164,196 178,168 C 180,192 162,210 140,208 C 122,206 112,196 110,180 Z" fill="#8C381E"/>
    <!-- Brown Stem & Green Leaf on Top -->
    <path d="M 140,64 C 140,44 154,30 180,34 C 168,46 158,56 152,66 Z" fill="#B54926"/>
    <path d="M 150,50 C 134,14 102,12 92,18 C 92,48 118,64 150,50 Z" fill="#32BA42"/>
    <path d="M 96,20 C 118,24 136,36 148,48 C 132,42 114,32 96,20 Z" fill="#269E34"/>
  `);
}

// 2. BLUEBERRY (1:1 Blueberry 1st Outline 256px.png)
function svgBlueberry() {
  const starCrown = (cx, cy, r, rot = 0) => `<polygon points="${cx},${cy-r} ${cx+r*0.4},${cy-r*0.4} ${cx+r},${cy-r*0.2} ${cx+r*0.5},${cy+r*0.3} ${cx+r*0.6},${cy+r*0.9} ${cx},${cy+r*0.55} ${cx-r*0.6},${cy+r*0.9} ${cx-r*0.5},${cy+r*0.3} ${cx-r},${cy-r*0.2} ${cx-r*0.4},${cy-r*0.4}" transform="rotate(${rot} ${cx} ${cy})"/>`;
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 128,84 C 136,38 170,18 196,16 C 228,44 238,88 214,124 Z"/>
      <path d="M 76,126 C 42,134 22,150 18,164 C 24,194 52,212 88,208 Z"/>
      <circle cx="110" cy="126" r="54"/>
      <circle cx="182" cy="154" r="54"/>
      <circle cx="116" cy="194" r="54"/>
    </g>
    <!-- Top-Right Green Leaf -->
    <path d="M 128,84 C 136,38 170,18 196,16 C 228,44 238,88 214,124 Z" fill="#228C2C"/>
    <path d="M 128,84 C 136,42 164,26 192,26 C 216,52 222,92 204,120 Z" fill="#32BA42"/>
    <path d="M 192,26 C 176,56 164,84 156,106 L 146,98 C 158,72 174,46 192,26 Z" fill="#28A336"/>
    <path d="M 148,40 C 166,22 184,16 196,16 C 208,30 214,48 216,66 C 210,44 202,32 192,26 C 174,26 160,32 148,40 Z" fill="#FFFFFF"/>
    <!-- Bottom-Left Green Leaf -->
    <path d="M 76,126 C 42,134 22,150 18,164 C 24,194 52,212 88,208 Z" fill="#228C2C"/>
    <path d="M 76,126 C 46,136 28,150 22,164 C 34,186 58,198 84,196 Z" fill="#32BA42"/>
    <!-- Back Top-Left Blueberry -->
    <circle cx="110" cy="126" r="54" fill="#4628D4"/>
    <circle cx="106" cy="126" r="46" fill="#5938EB"/>
    <g fill="#4222C4">${starCrown(104, 92, 16, -15)}</g>
    <!-- Right Blueberry -->
    <circle cx="182" cy="154" r="54" fill="#4E30DB"/>
    <circle cx="174" cy="154" r="44" fill="#684AF2"/>
    <g fill="#4222C4">${starCrown(214, 160, 16, 18)}</g>
    <!-- Front Bottom-Left Hero Blueberry -->
    <circle cx="116" cy="194" r="54" fill="#5436E3"/>
    <circle cx="112" cy="188" r="44" fill="#6F52F7"/>
    <g fill="#5234DB">${starCrown(120, 162, 16, 0)}</g>
    <path d="M 72,190 C 70,214 84,234 106,242 C 88,232 76,214 72,190 Z" fill="#C4B5FF"/>
  `);
}

// 3. CARROT (1:1 Carrot 1st Outline 256px.png)
function svgCarrot() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 122,68 C 114,42 132,20 148,18 C 158,12 174,10 186,16 C 194,26 196,36 196,42 C 210,40 220,44 218,58 C 228,62 238,70 240,78 C 234,92 224,96 218,100 C 226,108 230,116 226,126 C 212,134 196,136 182,126 Z"/>
      <path d="M 134,64 C 154,68 188,102 190,124 C 192,148 92,238 44,242 C 22,244 16,232 18,210 C 22,162 110,60 134,64 Z"/>
    </g>
    <!-- Lush Green Leaf Crown -->
    <path d="M 122,68 C 114,42 132,20 148,18 C 158,12 174,10 186,16 C 194,26 196,36 196,42 C 210,40 220,44 218,58 C 228,62 238,70 240,78 C 234,92 224,96 218,100 C 226,108 230,116 226,126 C 212,134 196,136 182,126 Z" fill="#228C2C"/>
    <path d="M 130,68 C 134,42 146,26 164,34 C 174,40 176,52 176,56 C 192,38 212,38 216,58 C 216,74 206,86 198,92 C 218,92 228,108 226,124 C 210,132 192,132 178,122 Z" fill="#32BA42"/>
    <path d="M 132,56 C 134,36 142,24 148,18 C 158,24 166,32 172,40 C 160,34 150,30 144,32 C 138,38 134,46 132,56 Z" fill="#FFFFFF"/>
    <!-- Plump Curved Orange Carrot Body -->
    <path d="M 134,64 C 154,68 188,102 190,124 C 192,148 92,238 44,242 C 22,244 16,232 18,210 C 22,162 110,60 134,64 Z" fill="#FF7314"/>
    <!-- Soft Peach Tip & Bright Golden-Orange Front -->
    <path d="M 24,186 C 18,210 20,236 42,240 C 64,242 86,226 102,212 C 62,232 28,228 24,186 Z" fill="#FFD1A6"/>
    <path d="M 138,68 C 160,74 188,104 188,124 C 188,148 94,230 48,230 C 30,230 24,218 26,202 C 30,164 114,62 138,68 Z" fill="#FF9814"/>
    <!-- Subtle Deeper Orange Carrot Crease Notches -->
    <polygon points="104,140 128,164 120,170" fill="#F27A10"/>
    <polygon points="62,138 82,156 76,162" fill="#F27A10"/>
    <polygon points="44,174 68,194 60,198" fill="#F27A10"/>
    <!-- Long Soft Cream-Gold Specular Highlight Streak -->
    <path d="M 42,196 C 68,154 110,104 138,84 C 148,78 156,88 148,96 C 122,118 76,168 42,196 Z" fill="#FFE4B5" opacity="0.88"/>
  `);
}

// 4. LEMON (1:1 Lemon 1st Outline 256px.png)
function svgLemon() {
  const lp = "M 132,50 C 174,48 202,76 196,120 C 192,158 176,196 140,222 C 102,248 54,246 32,226 C 14,208 18,184 26,168 C 26,124 54,68 110,54 C 118,52 126,50 132,50 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${lp}"/>
      <path d="M 124,48 C 132,22 158,16 176,28 C 184,14 202,16 206,36 C 224,34 240,46 238,62 L 226,74 C 218,56 204,54 194,68 C 178,84 150,82 136,68 C 126,60 122,54 124,48 Z"/>
    </g>
    <!-- Deep Orange-Gold Left Rim -->
    <path d="${lp}" fill="#FF7E1A"/>
    <!-- Crisp White Bottom-Left Edge Glint -->
    <path d="M 40,210 C 42,228 56,238 74,240 C 56,242 40,234 36,216 Z" fill="#FFFFFF"/>
    <!-- Main Sunny Yellow-Gold Lemon Body -->
    <path d="M 142,64 C 178,66 198,90 194,128 C 190,164 172,196 138,220 C 104,242 62,240 48,220 C 34,200 44,148 76,104 C 98,74 122,62 142,64 Z" fill="#FFC914"/>
    <!-- Deeper Warm Amber Right Shadow Crescent -->
    <path d="M 176,72 C 182,126 160,186 96,226 C 124,234 156,216 176,184 C 196,152 200,100 176,72 Z" fill="#FFA214"/>
    <!-- Soft Cream-Yellow Gloss Bean -->
    <path d="M 60,166 C 64,124 98,84 136,78 C 146,78 148,86 140,92 C 108,112 78,144 64,172 C 60,176 58,172 60,166 Z" fill="#FFEBA6"/>
    <!-- Lush Green Lemon Leaves & Curled Stem -->
    <path d="M 176,40 C 184,16 204,16 206,42 L 194,62 Z" fill="#228C2C"/>
    <path d="M 192,48 C 210,30 238,40 238,60 L 226,74 C 218,56 204,54 194,68 Z" fill="#32BA42"/>
    <path d="M 124,48 C 134,18 176,14 194,48 C 196,62 184,78 164,80 C 142,82 126,66 124,48 Z" fill="#32BA42"/>
    <path d="M 128,48 C 148,36 164,44 176,56 C 182,62 188,64 194,64 C 176,66 164,58 152,50 C 142,46 134,48 128,48 Z" fill="#269E34"/>
  `);
}

// 5. BASIC EGG (1:1 Egg Outline 256px.png — Signature 3-Band Wavy Egg Shading!)
function svgBasicEgg() {
  const ep = "M 128,16 C 186,16 226,86 226,152 C 226,208 184,242 128,242 C 72,242 30,208 30,152 C 30,86 70,16 128,16 Z";
  return wrap(`
    <path d="${ep}" fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round"/>
    <clipPath id="beClip"><path d="${ep}"/></clipPath>
    <path d="${ep}" fill="#FFC091"/>
    <g clip-path="url(#beClip)">
      <!-- Signature S-Curve Mid-Tone Wave Band -->
      <path d="M 134,14 C 154,54 154,84 134,116 C 114,148 118,176 132,196 C 140,208 134,230 116,244 L 236,244 L 236,14 Z" fill="#FFB27A"/>
      <!-- Signature S-Curve Deep Right Wave Band -->
      <path d="M 186,44 C 176,80 180,108 188,130 C 196,154 178,178 172,198 C 166,216 176,232 186,244 L 236,244 L 236,44 Z" fill="#FFA466"/>
      <!-- Soft Cream-Peach Oval Top-Left Gloss -->
      <ellipse cx="96" cy="72" rx="46" ry="20" transform="rotate(-48 96 72)" fill="#FFE6D4"/>
    </g>
  `);
}

// 6. ANGEL EGG (1:1 Angel Egg Outline 256px.png)
function svgAngelEgg() {
  const ep = "M 128,60 C 168,60 194,108 194,154 C 194,196 166,222 128,222 C 90,222 62,196 62,154 C 62,108 88,60 128,60 Z";
  const lw = "M 86,86 C 64,62 40,68 38,88 C 20,80 10,88 12,100 C 14,112 28,120 40,122 C 26,124 24,134 34,140 C 26,146 32,156 46,158 L 74,158 Z";
  const rw = "M 170,86 C 192,62 216,68 218,88 C 236,80 246,88 244,100 C 242,112 228,120 216,122 C 230,124 232,134 222,140 C 230,146 224,156 210,158 L 182,158 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${lw}"/><path d="${rw}"/><path d="${ep}"/>
      <ellipse cx="128" cy="76" rx="52" ry="14" fill="none" stroke-width="28"/>
    </g>
    <!-- Fluffy White Wings with Pale Mint Inner Curves -->
    <path d="${lw}" fill="#FFFFFF"/>
    <path d="${rw}" fill="#FFFFFF"/>
    <path d="M 80,76 C 64,58 40,64 38,84 C 48,78 62,76 74,88 Z" fill="#DDF9F7"/>
    <path d="M 176,76 C 192,58 216,64 218,84 C 208,78 194,76 182,88 Z" fill="#DDF9F7"/>
    <!-- Pale Pearl-Mint Angel Egg with S-Curve Shading -->
    <clipPath id="aeClip"><path d="${ep}"/></clipPath>
    <path d="${ep}" fill="#EBFCFC"/>
    <g clip-path="url(#aeClip)">
      <path d="M 134,58 C 148,88 148,112 132,136 C 118,158 120,180 130,196 C 136,206 132,216 120,224 L 204,224 L 204,58 Z" fill="#DDF5F5"/>
      <path d="M 168,84 C 160,112 166,134 170,150 C 174,168 160,186 156,202 C 154,212 162,220 170,224 L 204,224 L 204,84 Z" fill="#CBEBEB"/>
    </g>
    <!-- Back Half of Halo Behind Crown, Front Half in Front -->
    <path d="M 76,76 A 52 14 0 0 1 180,76" fill="none" stroke="#FFD11A" stroke-width="11"/>
    <path d="M 76,76 A 52 14 0 0 0 180,76" fill="none" stroke="#FFD11A" stroke-width="12"/>
  `);
}

// 7. DEMON EGG (1:1 Demon Egg Outline 256px.png)
function svgDemonEgg() {
  const ep = "M 128,70 C 168,70 194,116 194,160 C 194,202 166,226 128,226 C 90,226 62,202 62,160 C 62,116 88,70 128,70 Z";
  const lhorn = "M 88,92 L 60,64 L 116,22 L 106,68 Z";
  const rhorn = "M 168,92 L 196,64 L 140,22 L 150,68 Z";
  const lwing = "M 78,100 L 46,66 L 12,96 L 18,144 L 40,148 L 48,162 L 72,162 Z";
  const rwing = "M 178,100 L 210,66 L 244,96 L 238,144 L 216,148 L 208,162 L 184,162 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${lhorn}"/><path d="${rhorn}"/><path d="${lwing}"/><path d="${rwing}"/><path d="${ep}"/>
    </g>
    <!-- Crimson & Gold Demon Horns -->
    <path d="${lhorn}" fill="#ED1E4A"/>
    <polygon points="88,44 116,22 106,54 96,46" fill="#FFBF14"/>
    <path d="${rhorn}" fill="#ED1E4A"/>
    <polygon points="168,44 140,22 150,54 160,46" fill="#FFBF14"/>
    <!-- Angular Crimson & Gold Demon Wings -->
    <path d="${lwing}" fill="#FFBF14"/>
    <path d="M 74,104 L 46,70 L 14,98 L 20,136 L 44,144 L 54,154 L 74,154 Z" fill="#F52C56"/>
    <path d="M 24,106 L 28,130 L 48,138 L 58,148 L 72,148" fill="none" stroke="#D91844" stroke-width="6"/>
    <path d="${rwing}" fill="#FFBF14"/>
    <path d="M 182,104 L 210,70 L 242,98 L 236,136 L 212,144 L 202,154 L 182,154 Z" fill="#F52C56"/>
    <path d="M 232,106 L 228,130 L 208,138 L 198,148 L 184,148" fill="none" stroke="#D91844" stroke-width="6"/>
    <!-- Crimson Demon Egg with S-Curve Shading -->
    <clipPath id="deClip"><path d="${ep}"/></clipPath>
    <path d="${ep}" fill="#F52C56"/>
    <g clip-path="url(#deClip)">
      <path d="M 134,68 C 148,98 148,122 132,146 C 118,168 120,190 130,206 C 136,214 132,222 120,228 L 204,228 L 204,68 Z" fill="#DF1844"/>
      <path d="M 168,94 C 160,122 166,144 170,160 C 174,178 160,196 156,212 C 154,220 162,226 170,228 L 204,228 L 204,94 Z" fill="#C4123C"/>
    </g>
  `);
}

// 8. DRAGON EGG (1:1 Dragon Egg Outline 256px.png)
function svgDragonEgg() {
  const ep = "M 128,70 C 168,70 194,116 194,160 C 194,202 166,226 128,226 C 90,226 62,202 62,160 C 62,116 88,70 128,70 Z";
  const lhorn = "M 88,88 C 80,68 62,62 72,38 C 78,24 84,26 88,38 C 94,52 110,48 116,74 Z";
  const rhorn = "M 168,88 C 176,68 194,62 184,38 C 178,24 172,26 168,38 C 162,52 146,48 140,74 Z";
  const lwing = "M 74,98 C 46,74 14,90 14,116 C 14,126 24,124 30,130 C 34,136 32,144 40,144 C 50,142 54,152 64,146 Z";
  const rwing = "M 182,98 C 210,74 242,90 242,116 C 242,126 232,124 226,130 C 222,136 224,144 216,144 C 206,142 202,152 192,146 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${lhorn}"/><path d="${rhorn}"/><path d="${lwing}"/><path d="${rwing}"/>
      <ellipse cx="80" cy="206" rx="18" ry="22" transform="rotate(-18 80 206)"/>
      <ellipse cx="176" cy="206" rx="18" ry="22" transform="rotate(18 176 206)"/>
      <path d="${ep}"/>
    </g>
    <!-- Dark Forest Dragon Horns & Feet -->
    <path d="${lhorn}" fill="#0D7834"/>
    <path d="${rhorn}" fill="#0D7834"/>
    <ellipse cx="80" cy="206" rx="18" ry="22" transform="rotate(-18 80 206)" fill="#0D7834"/>
    <ellipse cx="176" cy="206" rx="18" ry="22" transform="rotate(18 176 206)" fill="#0D7834"/>
    <!-- Emerald Dragon Wings with Subtle Rib Lines -->
    <path d="${lwing}" fill="#32AB42"/>
    <g stroke="#248F34" stroke-width="3.5" stroke-linecap="round">
      <line x1="68" y1="98" x2="22" y2="112"/><line x1="68" y1="102" x2="38" y2="136"/><line x1="68" y1="106" x2="56" y2="144"/>
    </g>
    <path d="${rwing}" fill="#32AB42"/>
    <g stroke="#248F34" stroke-width="3.5" stroke-linecap="round">
      <line x1="188" y1="98" x2="234" y2="112"/><line x1="188" y1="102" x2="218" y2="136"/><line x1="188" y1="106" x2="200" y2="144"/>
    </g>
    <!-- Emerald Dragon Egg with S-Curve Shading + Pale Mint Gloss -->
    <clipPath id="drClip"><path d="${ep}"/></clipPath>
    <path d="${ep}" fill="#3BB54A"/>
    <g clip-path="url(#drClip)">
      <path d="M 134,68 C 148,98 148,122 132,146 C 118,168 120,190 130,206 C 136,214 132,222 120,228 L 204,228 L 204,68 Z" fill="#2FA340"/>
      <path d="M 168,94 C 160,122 166,144 170,160 C 174,178 160,196 156,212 C 154,220 162,226 170,228 L 204,228 L 204,94 Z" fill="#238F34"/>
      <ellipse cx="106" cy="108" rx="34" ry="14" transform="rotate(-46 106 108)" fill="#B8E8BE"/>
    </g>
  `);
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const old = (page.children || []).filter((c) => c.name.startsWith("UGCBatch6_")).map((c) => c.id);
  if (old.length) await rpc("delete_nodes", { nodeIds: old });

  const items = [
    { key: "avocado",   label: "Avocado",     ref: path.join(BASE, "Food\\Avocado\\256w\\Avocado 1st Outline 256px.png"),       svg: svgAvocado() },
    { key: "blueberry", label: "Blueberry",   ref: path.join(BASE, "Food\\Blueberry\\256w\\Blueberry 1st Outline 256px.png"),   svg: svgBlueberry() },
    { key: "carrot",    label: "Carrot",      ref: path.join(BASE, "Food\\Carrot\\256w\\Carrot 1st Outline 256px.png"),         svg: svgCarrot() },
    { key: "lemon",     label: "Lemon",       ref: path.join(BASE, "Food\\Lemon\\256w\\Lemon 1st Outline 256px.png"),           svg: svgLemon() },
    { key: "basicegg",  label: "Basic Egg",   ref: path.join(EGGS, "Basic Egg\\256w\\Egg Outline 256px.png"),                   svg: svgBasicEgg() },
    { key: "angelegg",  label: "Angel Egg",   ref: path.join(EGGS, "Angel Egg\\256w\\Angel Egg Outline 256px.png"),             svg: svgAngelEgg() },
    { key: "demonegg",  label: "Demon Egg",   ref: path.join(EGGS, "Demon Egg\\256w\\Demon Egg Outline 256px.png"),             svg: svgDemonEgg() },
    { key: "dragonegg", label: "Dragon Egg",  ref: path.join(EGGS, "Dragon Egg\\256w\\Dragon Egg Outline 256px.png"),           svg: svgDragonEgg() },
  ];

  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "TEXT",
      name: "UGCBatch6_Header",
      x: 48,
      y: 4900,
      characters: "6. REVERSE-ENGINEERED ASSET LIBRARY BATCH 6 — FOOD + EGGS PACK V2 (50 PURE 1:1 EDITABLE VECTORS TOTAL!)",
      fontName: { family: "Inter", style: "Bold" },
      fontSize: 20,
      fills: "#141724",
    }],
  });

  const frameRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "FRAME",
      name: "UGCBatch6_8Icons",
      x: 48,
      y: 4940,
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
    console.log(`Placed Batch 6 #${i + 1}: ${it.label}`);
  }

  await rpc("set_selection", { nodeIds: [frameId], scrollTo: true });
  const exp = await rpc("export_image", { nodeId: frameId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "ugc_batch6_board.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED_BATCH6:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
}

main().catch((e) => { console.error("FATAL:", e); process.exit(1); });
