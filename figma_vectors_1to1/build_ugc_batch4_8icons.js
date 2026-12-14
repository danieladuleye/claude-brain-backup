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

// 1. BURGER (1:1 Burger 1st Outline 256px.png)
function svgBurger() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 32,116 C 32,58 76,34 128,34 C 180,34 224,58 224,116 C 236,124 242,134 240,142 C 232,146 236,154 242,162 C 234,174 226,180 220,186 C 218,214 176,222 128,222 C 80,222 38,214 36,186 C 26,180 18,170 14,158 C 22,150 22,142 18,136 C 20,126 26,120 32,116 Z"/>
    </g>
    <!-- Bottom Bun -->
    <path d="M 42,174 L 214,174 C 220,198 198,216 128,216 C 58,216 36,198 42,174 Z" fill="#FFAB1A"/>
    <path d="M 42,188 C 60,206 196,206 214,188 C 212,208 184,216 128,216 C 72,216 44,208 42,188 Z" fill="#F28F14"/>
    <!-- Lower Lettuce Tips -->
    <path d="M 28,162 L 228,162 L 236,174 L 204,178 C 194,196 184,198 174,182 L 146,182 C 136,202 124,202 114,182 L 82,182 C 72,198 62,196 54,178 L 22,172 Z" fill="#30CC40"/>
    <!-- Beef Patty -->
    <path d="M 34,154 C 34,144 68,140 128,140 C 188,140 222,144 222,154 C 226,176 196,190 128,190 C 60,190 30,176 34,154 Z" fill="#A64632"/>
    <path d="M 34,162 C 56,178 200,178 222,162 C 220,180 190,190 128,190 C 66,190 36,180 34,162 Z" fill="#913726"/>
    <!-- Melted Yellow Cheese Triangle -->
    <polygon points="16,156 128,196 240,156 226,136 30,136" fill="#FFE01A"/>
    <!-- Tomato Slice -->
    <path d="M 40,136 C 40,126 80,122 128,122 C 176,122 216,126 216,136 C 216,156 184,168 128,168 C 72,168 40,156 40,136 Z" fill="#E83358"/>
    <path d="M 42,144 C 66,158 190,158 214,144 C 210,160 178,168 128,168 C 78,168 46,160 42,144 Z" fill="#CC1E44"/>
    <!-- White Mayo Drip on Left -->
    <path d="M 52,144 C 58,164 68,168 78,158 L 88,148 Z" fill="#FFFFFF"/>
    <!-- Upper Wavy Lettuce Frill -->
    <path d="M 22,134 C 38,118 68,122 96,124 L 160,124 C 190,122 218,118 238,136 C 226,144 204,142 194,154 C 182,168 168,146 154,148 C 140,150 134,168 124,166 C 112,164 106,146 92,148 C 76,150 64,154 54,144 C 42,138 28,140 22,134 Z" fill="#32CF42"/>
    <!-- Top Plump Golden Sesame Bun -->
    <path d="M 32,114 C 32,58 76,40 128,40 C 180,40 224,58 224,114 C 224,136 184,144 128,144 C 72,144 32,136 32,114 Z" fill="#FFC41A"/>
    <!-- Subtle Warm Orange Bun Lower Rim -->
    <path d="M 32,110 C 60,130 196,130 224,110 C 224,134 184,144 128,144 C 72,144 32,134 32,110 Z" fill="#FFA814"/>
    <!-- Top-Left Bun Glossy Crescent -->
    <path d="M 50,104 C 52,70 80,50 116,54 C 98,66 72,82 54,108 Z" fill="#FFE875"/>
    <!-- Sesame Seeds -->
    <g fill="#FFE0B0">
      <ellipse cx="102" cy="76" rx="14" ry="7" transform="rotate(14 102 76)"/>
      <ellipse cx="148" cy="70" rx="14" ry="7" transform="rotate(18 148 70)"/>
      <ellipse cx="74" cy="112" rx="14" ry="7" transform="rotate(-62 74 112)"/>
      <ellipse cx="106" cy="114" rx="14" ry="7" transform="rotate(20 106 114)"/>
      <ellipse cx="138" cy="98" rx="14" ry="7" transform="rotate(-68 138 98)"/>
      <ellipse cx="166" cy="120" rx="14" ry="7" transform="rotate(-24 166 120)"/>
      <ellipse cx="190" cy="100" rx="14" ry="7" transform="rotate(32 190 100)"/>
      <ellipse cx="58" cy="90" rx="13" ry="7" transform="rotate(-30 58 90)" fill="#FFF2D6"/>
    </g>
  `);
}

// 2. PIZZA (1:1 Pizza 1st Outline 256px.png)
function svgPizza() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 102,38 C 154,26 218,58 240,102 C 248,118 232,132 210,140 L 146,162 C 142,178 136,192 128,180 C 122,196 118,214 108,200 C 98,196 86,200 76,204 L 34,226 C 20,230 14,218 18,196 C 24,142 54,84 96,52 C 98,42 98,38 102,38 Z"/>
    </g>
    <!-- Crust Bottom Rim & Rounded Golden Crust Arch -->
    <path d="M 22,216 L 160,136 C 194,116 220,106 238,104 C 244,118 228,132 204,142 L 138,166 L 22,222 Z" fill="#FFB366"/>
    <path d="M 96,54 C 92,38 106,30 134,32 C 180,34 226,64 240,98 C 246,112 232,118 218,108 C 196,76 154,54 104,56 Z" fill="#FF921F"/>
    <!-- Red Tomato Sauce Wavy Collar -->
    <path d="M 86,58 C 142,50 198,74 220,112 L 182,126 C 174,112 162,102 150,112 C 140,104 128,94 118,106 C 106,96 96,86 84,96 Z" fill="#E82A52"/>
    <!-- Melted Golden Cheese Slice with Dripping Bottom Edge -->
    <path d="M 84,64 C 90,78 98,86 108,74 C 118,62 120,88 130,86 C 142,84 150,74 158,88 C 166,102 178,94 186,104 L 188,112 L 154,146 C 146,162 146,180 138,176 C 132,172 126,162 122,180 C 118,198 120,210 112,204 C 104,198 98,186 92,194 C 84,204 72,188 64,194 C 46,204 28,214 20,204 C 14,186 24,132 84,64 Z" fill="#FFC41A"/>
    <!-- Pepperoni Circles -->
    <circle cx="98" cy="100" r="16" fill="#D41B46"/>
    <circle cx="92" cy="146" r="17" fill="#D41B46"/>
    <circle cx="46" cy="176" r="17" fill="#D41B46"/>
    <circle cx="150" cy="126" r="18" fill="#D41B46"/>
    <path d="M 42,108 C 52,114 58,128 52,140 C 44,148 34,148 26,142 C 28,128 34,116 42,108 Z" fill="#D41B46"/>
    <!-- Creamy Mushroom Slices -->
    <path d="M 122,86 C 134,76 150,82 148,96 C 146,106 138,108 134,100 L 126,106 C 118,104 118,92 122,86 Z" fill="#FFF7EB"/>
    <path d="M 34,146 C 46,132 64,138 62,152 C 66,158 64,166 56,166 C 48,166 44,158 38,164 C 30,162 30,152 34,146 Z" fill="#FFF7EB"/>
    <path d="M 118,138 C 128,126 140,130 138,144 C 136,152 124,154 118,146 Z" fill="#FFF7EB"/>
    <!-- Green Bell Pepper Ribbons -->
    <path d="M 62,116 C 64,102 74,104 76,92" fill="none" stroke="#30C946" stroke-width="8" stroke-linecap="round"/>
    <path d="M 102,114 C 110,110 116,122 124,116" fill="none" stroke="#30C946" stroke-width="8" stroke-linecap="round"/>
    <path d="M 66,154 C 78,158 76,172 88,172" fill="none" stroke="#30C946" stroke-width="8" stroke-linecap="round"/>
  `);
}

// 3. COOKIE (1:1 Cookie 1st Outline 256px.png)
function svgCookie() {
  const c = "M 118,14 C 144,12 162,28 188,36 C 216,44 234,64 234,94 C 236,118 246,142 238,170 C 230,198 202,206 184,226 C 166,246 136,248 106,242 C 74,236 52,218 36,192 C 20,168 12,150 22,120 C 30,96 28,72 44,54 C 66,30 92,16 118,14 Z";
  return wrap(`
    <path d="${c}" fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round"/>
    <!-- Dark Baked Extruded Rim Left/Top -->
    <path d="${c}" fill="#A64218"/>
    <!-- Main Warm Golden-Brown Cookie Face -->
    <path d="M 134,26 C 156,28 176,42 198,50 C 222,58 232,80 232,108 C 234,132 240,152 232,176 C 224,200 198,208 182,226 C 166,244 136,244 108,238 C 76,232 54,212 40,190 C 28,170 28,154 36,130 C 44,106 44,82 62,64 C 84,42 108,24 134,26 Z" fill="#C95E26"/>
    <!-- Subtle Deeper Right Baked Edge -->
    <path d="M 188,46 C 208,96 206,178 158,218 C 122,240 82,230 56,208 C 78,236 126,248 168,234 C 218,216 244,174 236,122 C 232,86 218,56 188,46 Z" fill="#BA521E"/>
    <!-- Crisp Top-Left White Bite/Glint Crescent -->
    <path d="M 42,66 C 62,64 86,52 104,42 C 78,58 58,76 48,116 C 44,98 42,80 42,66 Z" fill="#FFFFFF"/>
    <!-- 6 Chunky Dark Chocolate Chips -->
    <g fill="#5C2D1B">
      <ellipse cx="136" cy="66" rx="18" ry="16" transform="rotate(-12 136 66)"/>
      <ellipse cx="86" cy="108" rx="22" ry="14" transform="rotate(-18 86 108)"/>
      <ellipse cx="192" cy="96" rx="16" ry="15"/>
      <ellipse cx="144" cy="140" rx="19" ry="19"/>
      <ellipse cx="200" cy="158" rx="15" ry="19" transform="rotate(14 200 158)"/>
      <ellipse cx="82" cy="176" rx="17" ry="19" transform="rotate(-10 82 176)"/>
      <ellipse cx="142" cy="206" rx="11" ry="17" transform="rotate(10 142 206)"/>
    </g>
    <g fill="#6E3924">
      <ellipse cx="134" cy="63" rx="15" ry="13" transform="rotate(-12 134 63)"/>
      <ellipse cx="84" cy="105" rx="19" ry="11" transform="rotate(-18 84 105)"/>
      <ellipse cx="190" cy="93" rx="13" ry="12"/>
      <ellipse cx="142" cy="137" rx="16" ry="16"/>
      <ellipse cx="198" cy="155" rx="12" ry="16" transform="rotate(14 198 155)"/>
      <ellipse cx="80" cy="173" rx="14" ry="16" transform="rotate(-10 80 173)"/>
      <ellipse cx="140" cy="203" rx="9" ry="14" transform="rotate(10 140 203)"/>
    </g>
  `);
}

// 4. PANCAKE (1:1 Pancake 1st Outline 256px.png)
function svgPancake() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <ellipse cx="128" cy="166" rx="98" ry="74"/>
      <ellipse cx="128" cy="138" rx="102" ry="74"/>
      <ellipse cx="128" cy="104" rx="106" ry="84"/>
    </g>
    <!-- Bottom Pancake Layer -->
    <ellipse cx="128" cy="176" rx="96" ry="62" fill="#B84F1E"/>
    <ellipse cx="128" cy="162" rx="96" ry="60" fill="#FFD28A"/>
    <!-- Middle Pancake Layer -->
    <ellipse cx="128" cy="148" rx="100" ry="62" fill="#B84F1E"/>
    <ellipse cx="128" cy="134" rx="100" ry="60" fill="#FFD28A"/>
    <ellipse cx="128" cy="126" rx="94" ry="54" fill="#F2851E"/>
    <!-- Top Pancake Layer -->
    <ellipse cx="128" cy="112" rx="104" ry="66" fill="#B84F1E"/>
    <ellipse cx="128" cy="98" rx="104" ry="64" fill="#FFD28A"/>
    <ellipse cx="128" cy="90" rx="104" ry="64" fill="#F5861D"/>
    <!-- Thick Dripping Maple Syrup Blanket -->
    <path d="M 46,66 C 68,26 178,22 204,60 C 216,78 214,98 228,110 C 242,122 238,148 226,162 C 216,174 226,136 218,122 C 208,108 188,116 178,136 C 170,152 168,188 158,198 C 148,208 144,174 132,146 C 118,112 78,104 54,108 C 36,112 30,124 22,126 C 16,112 18,98 28,88 C 36,80 40,76 46,66 Z" fill="#C45C2B"/>
    <!-- Lighter Warm Syrup Highlight Pool on Top -->
    <path d="M 74,56 C 98,34 166,34 176,56 C 184,74 170,84 190,94 C 208,104 196,120 174,116 C 148,112 128,96 98,90 C 74,86 64,74 74,56 Z" fill="#E66C44"/>
    <!-- Melted Butter Pat Square on Top -->
    <path d="M 92,66 L 106,96 L 154,88 C 162,86 164,76 160,64 Z" fill="#FF9814"/>
    <rect x="92" y="38" width="68" height="44" rx="14" transform="rotate(6 126 60)" fill="#FFD11A"/>
    <!-- Crisp White Corner Glint on Butter Pat & Left Edge -->
    <polygon points="92,58 110,78 146,78 114,84 108,96 102,82" fill="#FFFFFF"/>
    <path d="M 22,126 C 18,138 22,150 28,154 L 34,122 Z" fill="#FFFFFF"/>
  `);
}

// 5. ANGEL HEART (1:1 Angel Heart 1st Outline 256px.png)
function svgAngelHeart() {
  const heart = "M 128,188 C 128,188 70,150 70,112 C 70,88 88,76 106,76 C 118,76 126,84 128,92 C 130,84 138,76 150,76 C 168,76 186,88 186,112 C 186,150 128,188 128,188 Z";
  const lw = "M 92,98 C 68,84 44,96 42,114 C 24,114 10,122 14,132 C 18,142 36,144 48,144 C 38,150 38,158 50,160 C 56,162 66,164 78,162 C 88,162 100,152 104,142 Z";
  const rw = "M 164,98 C 188,84 212,96 214,114 C 232,114 246,122 242,132 C 238,142 220,144 208,144 C 218,150 218,158 206,160 C 200,162 190,164 178,162 C 168,162 156,152 152,142 Z";
  const star = (cx, cy, r) => `<polygon points="${cx},${cy-r} ${cx+r*0.32},${cy-r*0.32} ${cx+r},${cy} ${cx+r*0.32},${cy+r*0.32} ${cx},${cy+r} ${cx-r*0.32},${cy+r*0.32} ${cx-r},${cy} ${cx-r*0.32},${cy-r*0.32}"/>`;
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${lw}"/><path d="${rw}"/><path d="${heart}"/>
      <ellipse cx="128" cy="70" rx="38" ry="12" fill="none" stroke-width="28"/>
      ${star(56,92,16)}${star(198,92,16)}${star(64,162,16)}${star(196,158,16)}
    </g>
    <!-- Fluffy White Angel Wings with Subtle Sky-Grey Feather Lines -->
    <path d="${lw}" fill="#FFFFFF"/>
    <path d="${rw}" fill="#FFFFFF"/>
    <path d="M 42,126 C 54,126 62,120 68,128 C 60,136 66,144 82,142" fill="none" stroke="#DCE8F2" stroke-width="5" stroke-linecap="round"/>
    <path d="M 214,126 C 202,126 194,120 188,128 C 196,136 190,144 174,142" fill="none" stroke="#DCE8F2" stroke-width="5" stroke-linecap="round"/>
    <!-- Plump Crimson-Rose Center Heart -->
    <clipPath id="ahClip"><path d="${heart}"/></clipPath>
    <path d="${heart}" fill="#ED2956"/>
    <g clip-path="url(#ahClip)">
      <path d="M 70,76 L 106,76 C 88,98 84,144 106,184 L 68,184 Z" fill="#FF3D68"/>
      <path d="M 150,76 L 188,76 L 188,188 L 118,188 C 148,164 162,118 150,76 Z" fill="#DB1F4B"/>
    </g>
    <!-- Floating Golden Halo Ring -->
    <ellipse cx="128" cy="70" rx="38" ry="11" fill="none" stroke="#FFC414" stroke-width="11"/>
    <!-- 4 Golden Sparkle Stars & 4 Yellow Dots -->
    <g fill="#FFBA14">${star(56,92,16)}${star(198,92,16)}${star(64,162,16)}${star(196,158,16)}</g>
    <g fill="#FFE024">
      <circle cx="52" cy="116" r="7"/><circle cx="82" cy="168" r="7"/>
      <circle cx="176" cy="92" r="7"/><circle cx="222" cy="124" r="7"/><circle cx="180" cy="168" r="7"/>
    </g>
  `);
}

// 6. VIP BADGE (1:1 VIP 1st Outline 256px.png)
function svgVipOrig() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="148,16 218,72 178,100 120,66"/>
      <polygon points="204,126 238,166 198,238 148,202"/>
      <polygon points="44,174 86,204 72,146 28,176"/>
      <path d="M 32,84 C 54,84 62,102 66,118 L 132,68 C 122,52 110,34 104,22 C 98,42 94,58 84,64 C 76,56 68,46 56,42 C 56,60 58,72 52,80 C 44,80 38,80 32,84 Z"/>
      <polygon points="64,114 134,64 164,66 196,108 182,164 198,196 92,234 68,184 74,132"/>
      <polygon points="56,120 66,138 82,142 66,152 62,170 54,154 38,148 52,138"/>
      <polygon points="198,168 208,186 226,194 208,202 200,222 192,202 174,194 190,186"/>
    </g>
    <!-- Crimson Ribbon Wings Behind -->
    <polygon points="146,16 218,72 182,94 126,64" fill="#F52C5A"/>
    <polygon points="164,46 206,78 182,94 150,74" fill="#D91B48"/>
    <polygon points="204,126 238,166 184,188 178,156" fill="#D91B48"/>
    <polygon points="234,194 212,240 150,210 176,192" fill="#F52C5A"/>
    <polygon points="40,178 82,204 74,142" fill="#F52C5A"/>
    <!-- Crimson Circle Behind Crown -->
    <circle cx="88" cy="76" r="28" fill="#F52C5A"/>
    <!-- Tilted Golden Crown Perched on Top-Left -->
    <path d="M 24,84 C 46,84 56,104 64,118 L 134,66 C 122,52 110,36 104,20 C 96,42 92,58 84,64 C 76,56 68,46 56,42 C 56,60 58,74 50,82 C 42,80 32,80 24,84 Z" fill="#FFC414"/>
    <!-- Main Peach-Gold Angled VIP Ticket/Card -->
    <polygon points="64,114 134,64 164,66 196,108 182,164 198,196 92,234 68,184 74,132" fill="#FFA86B"/>
    <!-- Diagonal Soft Sheen Across VIP Card -->
    <polygon points="64,114 134,64 164,66 176,82 88,224 68,184 74,132" fill="#FFB880"/>
    <!-- Bold Tilted "VIP" Typography -->
    <text x="132" y="160" text-anchor="middle" font-family="Arial Black, Impact, sans-serif" font-weight="900" font-size="48" fill="#E67A2E" transform="rotate(-14 132 150)">VIP</text>
    <!-- Crisp White 4-Point Sparkle Stars -->
    <polygon points="56,118 66,136 84,142 66,152 60,170 52,152 36,146 52,138" fill="#FFFFFF"/>
    <polygon points="198,166 208,186 226,194 208,202 198,222 190,202 172,194 190,186" fill="#FFFFFF"/>
  `);
}

// 7. BALLOON (1:1 Balloon 1st Outline 256px.png)
function svgBalloon() {
  const bp = "M 134,16 C 186,16 218,56 218,106 C 218,154 182,192 140,196 C 98,192 56,150 56,102 C 56,52 84,16 134,16 Z";
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${bp}"/>
      <path d="M 118,194 L 154,194 L 160,210 C 148,222 124,222 112,210 Z"/>
      <path d="M 140,218 C 138,236 106,244 96,226 C 86,208 58,200 50,224" fill="none" stroke-width="34"/>
    </g>
    <!-- Curled Light-Blue Balloon String -->
    <path d="M 140,216 C 138,236 106,244 96,226 C 86,208 58,200 50,224" fill="none" stroke="#B5E6F2" stroke-width="18" stroke-linecap="round"/>
    <!-- Knot Base -->
    <path d="M 116,192 L 154,192 L 160,208 C 148,222 122,222 110,208 Z" fill="#C40E52"/>
    <!-- Plump Hot-Pink Balloon Body -->
    <clipPath id="balClip"><path d="${bp}"/></clipPath>
    <path d="${bp}" fill="#FF2B7A"/>
    <g clip-path="url(#balClip)">
      <!-- Curved Deep Magenta Lower-Right Shadow Crescent -->
      <path d="M 188,36 C 206,94 176,156 96,154 C 76,154 62,148 52,142 L 60,202 L 222,202 L 222,36 Z" fill="#DF1764"/>
      <!-- Soft Oval Top-Left Blush Highlight -->
      <ellipse cx="100" cy="60" rx="30" ry="14" transform="rotate(-44 100 60)" fill="#FFB3CE"/>
    </g>
  `);
}

// 8. BLUE CRYSTAL CLUSTER (1:1 Crystal Blue Outline 256px.png)
function svgBlueCrystal() {
  return wrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="118,18 160,76 146,236 112,236 52,72"/>
      <polygon points="18,120 76,130 96,210 24,174"/>
      <polygon points="204,64 238,124 148,226 144,106"/>
    </g>
    <!-- Left Small Crystal Shard -->
    <polygon points="18,120 76,130 96,210 24,174" fill="#2A8CFF"/>
    <polygon points="18,120 76,130 56,162 24,174" fill="#A6E6FF"/>
    <polygon points="18,120 76,130 62,146" fill="#29B3FF"/>
    <polygon points="28,128 56,154 70,136 56,144" fill="#FFFFFF"/>
    <!-- Right Angled Crystal Shard -->
    <polygon points="204,64 238,124 148,226 144,106" fill="#2B84FF"/>
    <polygon points="204,64 238,124 186,124" fill="#32BCFF"/>
    <polygon points="204,64 186,124 144,106" fill="#8FE0FF"/>
    <polygon points="186,124 148,226 144,106" fill="#36B2FF"/>
    <polygon points="204,64 184,112 162,100 182,120" fill="#FFFFFF"/>
    <!-- Center Hero Tall Crystal Shard -->
    <polygon points="118,18 160,76 146,236 112,236 52,72" fill="#2B84FF"/>
    <polygon points="118,18 52,72 110,98" fill="#A8E8FF"/>
    <polygon points="118,18 160,76 110,98" fill="#36BEFF"/>
    <polygon points="52,72 110,98 112,236 96,222" fill="#33ADFF"/>
    <!-- Crisp Bottom Center White Glint -->
    <polygon points="114,180 120,234 94,226 110,224" fill="#FFFFFF"/>
  `);
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const old = (page.children || []).filter((c) => c.name.startsWith("UGCBatch4_")).map((c) => c.id);
  if (old.length) await rpc("delete_nodes", { nodeIds: old });

  const items = [
    { key: "burger",     label: "Burger",       ref: path.join(BASE, "Food\\Burger\\256px\\Burger 1st Outline 256px.png"),             svg: svgBurger() },
    { key: "pizza",      label: "Pizza",        ref: path.join(BASE, "Food\\Pizza\\256px\\Pizza 1st Outline 256px.png"),               svg: svgPizza() },
    { key: "cookie",     label: "Cookie",       ref: path.join(BASE, "Food\\Cookie\\256px\\Cookie 1st Outline 256px.png"),             svg: svgCookie() },
    { key: "pancake",    label: "Pancake",      ref: path.join(BASE, "Food\\Pancake\\256px\\Pancake 1st Outline 256px.png"),           svg: svgPancake() },
    { key: "angelheart", label: "Angel Heart",  ref: path.join(BASE, "Exclusive\\Angel Heart\\256px\\Angel Heart 1st Outline 256px.png"), svg: svgAngelHeart() },
    { key: "vip",        label: "VIP",          ref: path.join(BASE, "Exclusive\\VIP\\256px\\VIP 1st Outline 256px.png"),              svg: svgVipOrig() },
    { key: "balloon",    label: "Balloon",      ref: path.join(BASE, "Item\\Balloon\\256px\\Balloon 1st Outline 256px.png"),           svg: svgBalloon() },
    { key: "crystal",    label: "Blue Crystal", ref: path.join(BASE, "Currency\\Crystal\\256w\\Crystal Blue Outline 256px.png"),       svg: svgBlueCrystal() },
  ];

  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "TEXT",
      name: "UGCBatch4_Header",
      x: 48,
      y: 3580,
      characters: "4. REVERSE-ENGINEERED ASSET LIBRARY BATCH 4 — 8 MORE 1:1 EDITABLE VECTORS (TOP: 256px ORIGINAL | BOTTOM: OUR VECTOR)",
      fontName: { family: "Inter", style: "Bold" },
      fontSize: 20,
      fills: "#141724",
    }],
  });

  const frameRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [{
      type: "FRAME",
      name: "UGCBatch4_8Icons",
      x: 48,
      y: 3620,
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
    console.log(`Placed Batch 4 #${i + 1}: ${it.label}`);
  }

  await rpc("set_selection", { nodeIds: [frameId], scrollTo: true });
  const exp = await rpc("export_image", { nodeId: frameId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "ugc_batch4_board.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED_BATCH4:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
}

main().catch((e) => { console.error("FATAL:", e); process.exit(1); });
