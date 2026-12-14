const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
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
        headers: {
          "Content-Type": "application/json",
          "Content-Length": Buffer.byteLength(body),
        },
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
            reject(new Error(`${tool} bad JSON: ${e.message} :: ${chunks.slice(0, 300)}`));
          }
        });
      }
    );
    req.on("error", reject);
    req.on("timeout", () => {
      req.destroy();
      reject(new Error(`${tool} timed out`));
    });
    req.write(body);
    req.end();
  });
}

// ============================================================================
// 12 BRAND-NEW 100% ORIGINAL CUSTOM ROBLOX-STYLE GAME VECTORS (NO BLACK BOXES!)
// Inspired by Daniel's 3 uploaded pro Roblox icon sheets:
//  - Bold dark navy-indigo sticker outline (#040435), zero internal black outlines
//  - True 3/4 extruded depth (darker saturated side/bottom extrusion)
//  - Vibrant juicy two-tone / multi-stop cel shading + crisp diagonal white sheen
//  - Clean, readable silhouette at 64px–256px Roblox UI scale!
// ============================================================================
const OUT = "#040435";

function svgWrap(body, defs = "") {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><defs>${defs}</defs>${body}</svg>`;
}

// 1. POWERUP MAGNET (Glossy Red 3/4 Horseshoe Magnet + Metallic Tips + Electric Cyan Sparks)
function svgMagnet() {
  const uOuter = "M 64 56 L 64 140 C 64 186 96 214 134 214 C 172 214 204 186 204 140 L 204 56 L 162 56 L 162 138 C 162 158 150 170 134 170 C 118 170 106 158 106 138 L 106 56 Z";
  const uBack  = "M 52 66 L 52 150 C 52 196 84 224 122 224 C 160 224 192 196 192 150 L 192 66 L 150 66 L 150 148 C 150 168 138 180 122 180 C 106 180 94 168 94 148 L 94 66 Z";
  return svgWrap(`
    <!-- Unified thick #040435 outer sticker outline -->
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="${uBack}"/><path d="${uOuter}"/>
    </g>
    <!-- 3/4 Extruded Deep Crimson Side Wall -->
    <path d="${uBack}" fill="#A60C36"/>
    <!-- Metallic Tip Extrusions -->
    <rect x="52" y="66" width="42" height="36" rx="4" fill="#6E84A3"/>
    <rect x="150" y="66" width="42" height="36" rx="4" fill="#6E84A3"/>
    <!-- Front Glossy Ruby Horseshoe Face -->
    <path d="${uOuter}" fill="url(#magRed)"/>
    <!-- Crisp Inner Arch Rim Shadow -->
    <path d="M 106 100 L 106 138 C 106 158 118 170 134 170 C 146 170 156 163 160 150 C 155 168 143 178 128 178 C 110 178 98 164 98 142 L 98 100 Z" fill="#C41242"/>
    <!-- Silver Metallic Magnet Tips -->
    <rect x="64" y="56" width="42" height="36" rx="4" fill="url(#magSilver)"/>
    <rect x="162" y="56" width="42" height="36" rx="4" fill="url(#magSilver)"/>
    <!-- Tip top bright edge bevels -->
    <rect x="68" y="60" width="34" height="8" rx="3" fill="#FFFFFF" opacity="0.88"/>
    <rect x="166" y="60" width="34" height="8" rx="3" fill="#FFFFFF" opacity="0.88"/>
    <!-- Glossy Pink-White Highlight Strips on Red Arms -->
    <path d="M 73 102 L 85 102 L 85 142 C 85 162 94 178 108 188 C 86 180 73 160 73 136 Z" fill="#FF7EA1" opacity="0.72"/>
    <path d="M 75 104 L 82 104 L 82 136 C 82 146 84 155 88 162 C 79 154 75 144 75 132 Z" fill="#FFFFFF" opacity="0.82"/>
    <path d="M 172 102 L 182 102 L 182 140 L 172 140 Z" fill="#FF7EA1" opacity="0.45"/>
    <!-- Electric Cyan Spark Bolts hovering above tips -->
    <polygon points="124,20 138,20 130,38 142,38 118,62 125,44 114,44" fill="#3DF0FF" stroke="${OUT}" stroke-width="7" stroke-linejoin="round"/>
    <polygon points="124,20 138,20 130,38 142,38 118,62 125,44 114,44" fill="#3DF0FF"/>
  `, `
    <linearGradient id="magRed" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#FF3B66"/><stop offset="65%" stop-color="#E8184B"/><stop offset="100%" stop-color="#C90E3D"/>
    </linearGradient>
    <linearGradient id="magSilver" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#F2F8FF"/><stop offset="55%" stop-color="#C8DAF0"/><stop offset="100%" stop-color="#96B0D1"/>
    </linearGradient>
  `);
}

// 2. ROCKET BOOST (Chunky Retro 3/4 Space Rocket + Cyan Porthole + Blazing Flame)
function svgRocket() {
  return svgWrap(`
    <g transform="rotate(42 128 128)">
      <!-- Unified Bold #040435 Outline -->
      <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
        <path d="M 128 24 C 158 52 170 96 164 158 L 92 158 C 86 96 98 52 128 24 Z"/>
        <path d="M 94 118 L 62 158 L 72 178 L 100 162 Z"/>
        <path d="M 162 118 L 194 158 L 184 178 L 156 162 Z"/>
        <path d="M 102 162 L 154 162 L 146 182 L 110 182 Z"/>
        <path d="M 106 184 C 102 206 114 226 128 238 C 142 226 154 206 150 184 Z"/>
      </g>
      <!-- Blazing Multi-Layer Exhaust Flame -->
      <path d="M 106 182 C 102 206 114 226 128 238 C 142 226 154 206 150 182 Z" fill="#FF5E1A"/>
      <path d="M 114 182 C 112 200 120 214 128 222 C 136 214 144 200 142 182 Z" fill="#FFD224"/>
      <path d="M 120 182 C 120 194 124 202 128 206 C 132 202 136 194 136 182 Z" fill="#FFF8B8"/>
      <!-- Side Crimson Rocket Fins -->
      <path d="M 94 118 L 62 158 L 72 178 L 100 162 Z" fill="#FF2E5B"/>
      <path d="M 162 118 L 194 158 L 184 178 L 156 162 Z" fill="#C91242"/>
      <!-- Nozzle Base -->
      <path d="M 102 162 L 154 162 L 146 182 L 110 182 Z" fill="#4E5B78"/>
      <!-- Main Pearl-White Rocket Fuselage -->
      <path d="M 128 24 C 158 52 170 96 164 158 L 92 158 C 86 96 98 52 128 24 Z" fill="url(#rockBody)"/>
      <!-- Shaded Right Half of Fuselage -->
      <path d="M 134 30 C 160 58 170 98 164 158 L 138 158 C 144 102 140 60 134 30 Z" fill="#B8CCE8" opacity="0.65"/>
      <!-- Crimson Nose Cone -->
      <path d="M 128 24 C 145 40 155 56 160 74 L 96 74 C 101 56 111 40 128 24 Z" fill="url(#rockRed)"/>
      <!-- Crisp White Fuselage Gloss Strip -->
      <path d="M 104 82 C 102 104 102 128 104 148 L 114 148 C 112 128 112 104 114 82 Z" fill="#FFFFFF" opacity="0.88"/>
      <!-- Glossy Cyan Porthole Window -->
      <circle cx="128" cy="112" r="24" fill="#3B5075"/>
      <circle cx="128" cy="112" r="18" fill="url(#rockGlass)"/>
      <ellipse cx="122" cy="105" rx="7" ry="4.5" transform="rotate(-35 122 105)" fill="#FFFFFF" opacity="0.92"/>
    </g>
  `, `
    <linearGradient id="rockBody" x1="0.1" y1="0.2" x2="0.9" y2="0.8">
      <stop offset="0%" stop-color="#FFFFFF"/><stop offset="60%" stop-color="#E4EEFA"/><stop offset="100%" stop-color="#BDCEE6"/>
    </linearGradient>
    <linearGradient id="rockRed" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FF476F"/><stop offset="100%" stop-color="#D41345"/>
    </linearGradient>
    <linearGradient id="rockGlass" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#9EF8FF"/><stop offset="55%" stop-color="#28C2FF"/><stop offset="100%" stop-color="#147CE0"/>
    </linearGradient>
  `);
}

// 3. GOLDEN PADLOCK (Extruded 3/4 Gold Lock + Steel Shackle + Recessed Keyhole)
function svgPadlock() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 88 114 L 88 76 C 88 46 106 32 132 32 C 158 32 176 46 176 76 L 176 114 L 154 114 L 154 78 C 154 62 145 54 132 54 C 119 54 110 62 110 78 L 110 114 Z"/>
      <rect x="50" y="108" width="144" height="114" rx="22"/>
      <rect x="62" y="98" width="144" height="114" rx="22"/>
    </g>
    <!-- Steel Shackle -->
    <path d="M 88 114 L 88 76 C 88 46 106 32 132 32 C 158 32 176 46 176 76 L 176 114 L 154 114 L 154 78 C 154 62 145 54 132 54 C 119 54 110 62 110 78 L 110 114 Z" fill="url(#shackleGrad)"/>
    <path d="M 96 96 L 96 76 C 96 54 110 42 132 42" fill="none" stroke="#FFFFFF" stroke-width="6" stroke-linecap="round" opacity="0.82"/>
    <!-- 3/4 Extruded Deep Orange Lock Body Side -->
    <rect x="50" y="108" width="144" height="114" rx="22" fill="#E86A0C"/>
    <!-- Main Golden Front Lock Slab -->
    <rect x="62" y="98" width="144" height="114" rx="22" fill="url(#lockGold)"/>
    <!-- Bottom Warm Amber Bevel Lip -->
    <path d="M 66 186 C 66 200 76 210 90 210 L 182 210 C 196 210 206 200 206 186 L 206 192 C 206 204 196 212 184 212 L 84 212 C 72 212 62 204 62 192 Z" fill="#F08B10"/>
    <!-- Diagonal Specular Glint Band -->
    <polygon points="88,98 122,98 76,212 62,212 62,164" fill="#FFF3A1" opacity="0.52"/>
    <rect x="74" y="106" width="120" height="9" rx="4.5" fill="#FFF7B8" opacity="0.72"/>
    <!-- Recessed Dark Keyhole -->
    <circle cx="134" cy="144" r="15" fill="#7D3604"/>
    <polygon points="126,152 142,152 146,184 122,184" fill="#7D3604"/>
    <circle cx="136" cy="146" r="12" fill="#3B1702"/>
    <polygon points="129,152 143,152 146,182 126,182" fill="#3B1702"/>
  `, `
    <linearGradient id="shackleGrad" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#EBF4FF"/><stop offset="50%" stop-color="#A6C2E6"/><stop offset="100%" stop-color="#6B88B0"/>
    </linearGradient>
    <linearGradient id="lockGold" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#FFE44D"/><stop offset="55%" stop-color="#FFBD1C"/><stop offset="100%" stop-color="#F28A0C"/>
    </linearGradient>
  `);
}

// 4. GIFT BOX (3/4 Isometric Vibrant Blue Box + Golden Ribbon + Puffy Bow)
function svgGiftBox() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="44,108 212,108 206,214 50,214"/>
      <rect x="36" y="76" width="184" height="44" rx="10"/>
      <path d="M 128 76 C 102 36 62 38 66 64 C 70 80 104 82 128 76 Z"/>
      <path d="M 128 76 C 154 36 194 38 190 64 C 186 80 152 82 128 76 Z"/>
    </g>
    <!-- Box Lower Body (Two-Tone 3/4 Blue) -->
    <polygon points="46,114 134,114 134,214 52,214" fill="#229CFF"/>
    <polygon points="134,114 210,114 204,214 134,214" fill="#126CE0"/>
    <!-- Under-Lid Drop Shadow -->
    <polygon points="46,114 210,114 209,130 47,130" fill="#0B47A6" opacity="0.55"/>
    <!-- Vertical Golden Ribbon Band on Body -->
    <rect x="108" y="114" width="40" height="100" fill="url(#giftGold)"/>
    <rect x="134" y="114" width="14" height="100" fill="#E87A0C" opacity="0.55"/>
    <!-- Lid Slab (Bright Cyan-Blue Top + Rich Mid-Blue Side) -->
    <rect x="36" y="76" width="184" height="42" rx="10" fill="url(#giftBlue)"/>
    <rect x="108" y="76" width="40" height="42" fill="url(#giftGold)"/>
    <rect x="44" y="82" width="56" height="8" rx="4" fill="#9CEAFF" opacity="0.75"/>
    <!-- Puffy Golden Bow Loops -->
    <path d="M 128 78 C 102 32 58 36 64 64 C 68 82 104 84 128 78 Z" fill="url(#giftGold)"/>
    <path d="M 128 78 C 154 32 198 36 192 64 C 188 82 152 84 128 78 Z" fill="#F59314"/>
    <path d="M 80 54 C 92 48 106 54 116 66 C 100 66 86 64 80 54 Z" fill="#FFF5AD" opacity="0.85"/>
    <circle cx="128" cy="74" r="16" fill="#FFE042"/>
    <circle cx="124" cy="70" r="6" fill="#FFFFFF" opacity="0.78"/>
  `, `
    <linearGradient id="giftBlue" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#47C8FF"/><stop offset="55%" stop-color="#1D94F7"/><stop offset="100%" stop-color="#1066D6"/>
    </linearGradient>
    <linearGradient id="giftGold" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FFE854"/><stop offset="55%" stop-color="#FFB919"/><stop offset="100%" stop-color="#F07D0C"/>
    </linearGradient>
  `);
}

// 5. LUCKY 4-LEAF CLOVER (2x Luck Powerup — Juicy Emerald/Lime Leaves + Stem + Sparkle)
function svgClover() {
  const leaf = (deg) => `<path d="M 128 124 C 106 86 92 48 112 36 C 122 30 128 42 128 48 C 128 42 134 30 144 36 C 164 48 150 86 128 124 Z" transform="rotate(${deg} 128 124)"/>`;
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 128 128 C 128 168 118 202 98 224 L 118 230 C 136 204 144 168 140 128 Z"/>
      ${leaf(-45)}${leaf(45)}${leaf(135)}${leaf(225)}
    </g>
    <!-- Curved Stem -->
    <path d="M 128 128 C 128 168 118 202 98 224 L 118 230 C 136 204 144 168 140 128 Z" fill="#1D8A24"/>
    <!-- 4 Glossy Plump Clover Leaves -->
    <g fill="url(#cloverDark)">${leaf(135)}${leaf(225)}</g>
    <g fill="url(#cloverBright)">${leaf(-45)}${leaf(45)}</g>
    <!-- Glossy Lime Highlights on Upper Leaves -->
    <ellipse cx="92" cy="84" rx="18" ry="10" transform="rotate(-38 92 84)" fill="#C6FF47" opacity="0.82"/>
    <ellipse cx="164" cy="84" rx="16" ry="9" transform="rotate(38 164 84)" fill="#B5FA3C" opacity="0.72"/>
    <ellipse cx="92" cy="158" rx="14" ry="8" transform="rotate(35 92 158)" fill="#9BF03A" opacity="0.58"/>
    <!-- Center Bright Knot + 4-Point Sparkle -->
    <circle cx="128" cy="124" r="14" fill="#6BE026"/>
    <polygon points="128,104 133,119 148,124 133,129 128,144 123,129 108,124 123,119" fill="#FFFFFF" opacity="0.92"/>
  `, `
    <linearGradient id="cloverBright" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#92F22A"/><stop offset="60%" stop-color="#45C71E"/><stop offset="100%" stop-color="#22961C"/>
    </linearGradient>
    <linearGradient id="cloverDark" x1="0.1" y1="0.0" x2="0.9" y2="1.0">
      <stop offset="0%" stop-color="#68DE24"/><stop offset="60%" stop-color="#2EAD1D"/><stop offset="100%" stop-color="#18781A"/>
    </linearGradient>
  `);
}

// 6. HEALTH HEART (Plump Glossy Ruby 3/4 Heart + Warm Pink Specular Bean)
function svgHeart() {
  const hp = "M 132 214 C 132 214 48 164 48 100 C 48 64 74 42 104 42 C 122 42 132 54 132 64 C 132 54 142 42 160 42 C 190 42 216 64 216 100 C 216 164 132 214 132 214 Z";
  const hb = "M 122 222 C 122 222 38 172 38 108 C 38 72 64 50 94 50 C 112 50 122 62 122 72 C 122 62 132 50 150 50 C 180 50 206 72 206 108 C 206 172 122 222 122 222 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="${hb}"/><path d="${hp}"/>
    </g>
    <!-- 3/4 Extruded Deep Crimson Side Wall -->
    <path d="${hb}" fill="#A60B35"/>
    <!-- Main Glossy Ruby Heart -->
    <path d="${hp}" fill="url(#heartGrad)"/>
    <!-- Bottom-Right Deep Rim Shadow -->
    <path d="M 206 96 C 208 154 132 206 132 206 C 132 206 164 176 184 140 C 198 116 202 104 206 96 Z" fill="#BD0D3D" opacity="0.72"/>
    <!-- Juicy Top-Left White-Pink Gloss Bean -->
    <path d="M 68 88 C 66 68 84 54 102 58 C 108 60 108 69 101 72 C 88 76 78 86 76 98 C 74 104 68 98 68 88 Z" fill="#FFFFFF" opacity="0.90"/>
    <circle cx="72" cy="112" r="5.5" fill="#FFB3C9" opacity="0.85"/>
    <path d="M 152 60 C 166 56 182 64 188 78 C 178 72 164 68 152 68 Z" fill="#FF8AA8" opacity="0.65"/>
  `, `
    <linearGradient id="heartGrad" x1="0.15" y1="0.05" x2="0.85" y2="0.95">
      <stop offset="0%" stop-color="#FF597D"/><stop offset="45%" stop-color="#F71E50"/><stop offset="100%" stop-color="#C90D3D"/>
    </linearGradient>
  `);
}

// 7. GOLD STAR (Chunky 3/4 Extruded VIP / Rating Star)
function svgGoldStar() {
  const sp = "M 134 30 C 142 30 156 80 164 86 C 172 92 222 92 226 102 C 230 112 190 144 186 154 C 182 164 198 212 188 218 C 178 224 142 194 134 194 C 126 194 90 224 80 218 C 70 212 86 164 82 154 C 78 144 38 112 42 102 C 46 92 96 92 104 86 C 112 80 126 30 134 30 Z";
  const sb = "M 122 40 C 130 40 144 90 152 96 C 160 102 210 102 214 112 C 218 122 178 154 174 164 C 170 174 186 222 176 228 C 166 234 130 204 122 204 C 114 204 78 234 68 228 C 58 222 74 174 70 164 C 66 154 26 122 30 112 C 34 102 84 102 92 96 C 100 90 114 40 122 40 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="${sb}"/><path d="${sp}"/>
    </g>
    <path d="${sb}" fill="#E6710B"/>
    <path d="${sp}" fill="url(#starGoldGrad)"/>
    <!-- Crisp Diagonal White Sheen across Star Face -->
    <path d="M 134 42 C 139 42 148 76 155 86 C 132 104 104 124 84 144 C 72 132 52 114 54 106 C 58 100 96 98 106 92 C 114 86 127 42 134 42 Z" fill="#FFF8BD" opacity="0.65"/>
    <ellipse cx="116" cy="96" rx="18" ry="8" transform="rotate(-38 116 96)" fill="#FFFFFF" opacity="0.88"/>
  `, `
    <linearGradient id="starGoldGrad" x1="0.15" y1="0.05" x2="0.85" y2="0.95">
      <stop offset="0%" stop-color="#FFF066"/><stop offset="55%" stop-color="#FFC414"/><stop offset="100%" stop-color="#F5870A"/>
    </linearGradient>
  `);
}

// 8. CARTOON BOMB (Glossy Navy Bomb + Fuse Collar + Curved Rope + Blazing Spark)
function svgBomb() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <circle cx="116" cy="146" r="72"/>
      <polygon points="136,78 164,96 152,112 124,94"/>
      <path d="M 154 84 C 168 62 184 54 198 62" fill="none" stroke-width="28"/>
      <polygon points="204,24 212,48 236,52 216,66 222,90 202,74 182,88 190,64 172,48 196,46"/>
    </g>
    <!-- Curved Rope Fuse -->
    <path d="M 152 84 C 166 62 184 54 198 62" fill="none" stroke="#D99B52" stroke-width="11" stroke-linecap="round"/>
    <!-- Metallic Fuse Collar -->
    <polygon points="136,78 166,98 152,116 122,96" fill="#637494"/>
    <polygon points="138,82 152,91 144,104 130,95" fill="#9BB0D4"/>
    <!-- Glossy Spherical Navy Bomb Body -->
    <circle cx="116" cy="146" r="72" fill="url(#bombGrad)"/>
    <!-- Bottom-Right Rim Bounce Light -->
    <path d="M 168 184 C 154 202 126 212 96 208 C 128 206 154 194 170 174 Z" fill="#5D77B0" opacity="0.55"/>
    <!-- Juicy Upper-Left Curved Gloss Highlight -->
    <path d="M 68 134 C 66 106 86 84 114 84 C 122 84 124 94 115 98 C 96 104 82 118 80 138 C 78 146 68 144 68 134 Z" fill="#FFFFFF" opacity="0.88"/>
    <circle cx="75" cy="154" r="6" fill="#B5CEFF" opacity="0.78"/>
    <!-- Blazing Star Spark at Fuse Tip -->
    <polygon points="204,24 212,48 236,52 216,66 222,90 202,74 182,88 190,64 172,48 196,46" fill="#FF6A14"/>
    <polygon points="204,36 209,51 224,54 212,63 216,78 203,68 190,76 195,62 184,52 199,50" fill="#FFE640"/>
    <circle cx="204" cy="58" r="7" fill="#FFFFFF"/>
  `, `
    <radialGradient id="bombGrad" cx="0.34" cy="0.30" r="0.72">
      <stop offset="0%" stop-color="#586A94"/><stop offset="45%" stop-color="#2D3759"/><stop offset="100%" stop-color="#171C36"/>
    </radialGradient>
  `);
}

// 9. FIRE / FLAME BOOST (Layered 3-Tone Stylized Flame)
function svgFire() {
  const outer = "M 128 26 C 158 56 176 74 166 108 C 178 98 188 86 190 74 C 210 104 212 148 192 184 C 176 212 152 224 128 224 C 90 224 54 196 52 154 C 50 118 72 90 84 70 C 86 86 92 94 100 98 C 94 68 108 42 128 26 Z";
  return svgWrap(`
    <path d="${outer}" fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round"/>
    <path d="${outer}" fill="url(#fireOuter)"/>
    <!-- Mid Vibrant Tangerine Flame -->
    <path d="M 128 74 C 152 100 176 130 174 166 C 172 198 152 216 128 216 C 98 216 78 192 80 162 C 82 132 108 108 128 74 Z" fill="url(#fireMid)"/>
    <!-- Glowing Sunlit Yellow Inner Core -->
    <path d="M 128 124 C 144 142 154 162 152 184 C 150 202 140 212 128 212 C 112 212 102 198 104 180 C 106 160 116 142 128 124 Z" fill="#FFF475"/>
    <ellipse cx="128" cy="186" rx="14" ry="18" fill="#FFFFFF" opacity="0.72"/>
  `, `
    <linearGradient id="fireOuter" x1="0.3" y1="0.0" x2="0.7" y2="1.0">
      <stop offset="0%" stop-color="#FF781F"/><stop offset="55%" stop-color="#FF3B1A"/><stop offset="100%" stop-color="#D4132C"/>
    </linearGradient>
    <linearGradient id="fireMid" x1="0.5" y1="0.0" x2="0.5" y2="1.0">
      <stop offset="0%" stop-color="#FFE033"/><stop offset="100%" stop-color="#FF8C14"/>
    </linearGradient>
  `);
}

// 10. LIGHTNING BOLT (Speed Boost — Dynamic Extruded Electric Yellow Bolt)
function svgLightning() {
  const f = "M 148 26 L 68 134 L 122 134 L 104 226 L 194 110 L 138 110 Z";
  const b = "M 138 36 L 58 144 L 112 144 L 94 236 L 184 120 L 128 120 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
      <path d="${b}"/><path d="${f}"/>
    </g>
    <path d="${b}" fill="#EB7309"/>
    <path d="${f}" fill="url(#boltGrad)"/>
    <!-- Crisp Electric White Specular Ridge -->
    <polygon points="142,40 82,126 106,126 146,66" fill="#FFFFFF" opacity="0.88"/>
    <polygon points="134,118 180,118 118,202 148,136" fill="#FFF8B0" opacity="0.55"/>
  `, `
    <linearGradient id="boltGrad" x1="0.2" y1="0.0" x2="0.8" y2="1.0">
      <stop offset="0%" stop-color="#FFF46B"/><stop offset="55%" stop-color="#FFC714"/><stop offset="100%" stop-color="#FF8E0D"/>
    </linearGradient>
  `);
}

// 11. GOLDEN KEY (Chunky 3/4 Fantasy Key + Clover Bow + Notched Teeth)
function svgGoldenKey() {
  return svgWrap(`
    <g transform="rotate(-40 128 128)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round" stroke-linecap="round">
        <circle cx="76" cy="128" r="44"/>
        <rect x="110" y="114" width="110" height="28" rx="8"/>
        <rect x="164" y="138" width="18" height="30" rx="5"/>
        <rect x="192" y="138" width="22" height="38" rx="5"/>
      </g>
      <!-- 3/4 Extruded Amber Side -->
      <g transform="translate(0, 8)" fill="#E36E0A">
        <circle cx="76" cy="128" r="44"/>
        <rect x="110" y="114" width="110" height="28" rx="8"/>
        <rect x="164" y="138" width="18" height="30" rx="5"/>
        <rect x="192" y="138" width="22" height="38" rx="5"/>
      </g>
      <!-- Front Golden Key Body -->
      <circle cx="76" cy="128" r="44" fill="url(#keyGold)"/>
      <rect x="110" y="114" width="110" height="28" rx="8" fill="url(#keyGold)"/>
      <rect x="164" y="138" width="18" height="30" rx="5" fill="#FFA814"/>
      <rect x="192" y="138" width="22" height="38" rx="5" fill="#FFA814"/>
      <!-- Bow Cutout Hole with Outline -->
      <circle cx="76" cy="128" r="17" fill="${OUT}"/>
      <!-- Crisp Top Specular Highlights -->
      <path d="M 48 112 C 54 96 72 90 90 94" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round" opacity="0.88"/>
      <rect x="122" y="119" width="88" height="7" rx="3.5" fill="#FFF8B8" opacity="0.85"/>
    </g>
  `, `
    <linearGradient id="keyGold" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FFF066"/><stop offset="55%" stop-color="#FFBE17"/><stop offset="100%" stop-color="#F0830C"/>
    </linearGradient>
  `);
}

// 12. MYSTERY PET EGG (Plump Glossy Pastel-Cyan Spotted Roblox Pet Egg + Cute Crack)
function svgPetEgg() {
  const ep = "M 128 34 C 176 34 206 100 206 154 C 206 202 172 224 128 224 C 84 224 50 202 50 154 C 50 100 80 34 128 34 Z";
  return svgWrap(`
    <path d="${ep}" fill="${OUT}" stroke="${OUT}" stroke-width="20" stroke-linejoin="round"/>
    <clipPath id="clipEgg"><path d="${ep}"/></clipPath>
    <path d="${ep}" fill="url(#eggGrad)"/>
    <g clip-path="url(#clipEgg)">
      <!-- Vibrant Spotted Pet Egg Polka Dots -->
      <ellipse cx="86" cy="108" rx="18" ry="22" transform="rotate(-14 86 108)" fill="#22A8F5"/>
      <ellipse cx="174" cy="130" rx="22" ry="26" transform="rotate(12 174 130)" fill="#1D94E8"/>
      <ellipse cx="106" cy="186" rx="24" ry="20" transform="rotate(-10 106 186)" fill="#1884D9"/>
      <ellipse cx="152" cy="74" rx="14" ry="16" fill="#35BDF7"/>
      <!-- Bottom-Right Curvature Cel-Shadow Crescent -->
      <path d="M 186 72 C 208 134 188 200 120 212 C 94 216 74 208 60 198 C 80 222 114 230 148 224 C 194 214 214 166 208 118 C 204 94 196 80 186 72 Z" fill="#1369BA" opacity="0.45"/>
      <!-- Cute Zigzag Hatch Crack -->
      <polyline points="68,142 96,154 114,136 138,154 162,138 188,152" fill="none" stroke="${OUT}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- Juicy Curved Upper-Left Egg Gloss -->
      <path d="M 78 106 C 82 74 102 50 124 48 C 130 48 130 58 122 62 C 104 70 92 88 88 112 C 86 118 77 114 78 106 Z" fill="#FFFFFF" opacity="0.92"/>
      <circle cx="84" cy="126" r="5.5" fill="#FFFFFF" opacity="0.85"/>
    </g>
  `, `
    <linearGradient id="eggGrad" x1="0.2" y1="0.05" x2="0.85" y2="0.95">
      <stop offset="0%" stop-color="#E8FBFF"/><stop offset="50%" stop-color="#A8EEFF"/><stop offset="100%" stop-color="#54CCF8"/>
    </linearGradient>
  `);
}

async function main() {
  // 1. Inspect existing boards on page 149:6272 and strip giant dark boxes!
  //    Wait: even cleaner — read the existing vector builders OR place our 12 brand-new
  //    custom Roblox icons cleanly on the open canvas (NO black background frame, just
  //    clean dark text headers + raw editable vector icons!) right at y = 2240, AND also
  //    strip the giant black box fill from Board 1 & Board 2 so the whole page is clean!
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const kids = page.children || [];

  // Delete any previous custom row if re-running
  const oldCustom = kids.filter((c) => c.name.startsWith("CustomRoblox_")).map((c) => c.id);
  if (oldCustom.length) {
    await rpc("delete_nodes", { nodeIds: oldCustom });
  }

  // Strip the giant dark outer frame fills from Board 1 & Board 2 so there's zero wasted black box!
  for (const c of kids) {
    if (c.name.includes("1:1 Pro Figma Vector Icon Mastery") || c.name.includes("Reverse-Engineered Roblox Asset Library")) {
      await rpc("set_properties", { nodeId: c.id, fills: [] });
      // Also make board title text dark charcoal so it reads cleanly on Figma's light canvas!
      const sub = await rpc("get_node", { nodeId: c.id, depth: 1 });
      for (const ch of (sub.children || [])) {
        if (ch.type === "TEXT") {
          await rpc("set_properties", { nodeId: ch.id, fills: "#1A1D29" });
        }
      }
    }
  }

  // 2. Place 12 Brand-New 100% Original Custom Roblox Vectors cleanly on the open canvas (NO black boxes!)
  const customIcons = [
    { key: "magnet",    label: "Magnet Boost",   fn: svgMagnet },
    { key: "rocket",    label: "Rocket Boost",   fn: svgRocket },
    { key: "padlock",   label: "Golden Padlock", fn: svgPadlock },
    { key: "giftbox",   label: "Daily Gift Box", fn: svgGiftBox },
    { key: "clover",    label: "2x Luck Clover", fn: svgClover },
    { key: "heart",     label: "Health Heart",   fn: svgHeart },
    { key: "star",      label: "VIP Gold Star",  fn: svgGoldStar },
    { key: "bomb",      label: "Cartoon Bomb",   fn: svgBomb },
    { key: "fire",      label: "Fire Boost",     fn: svgFire },
    { key: "lightning", label: "Speed Bolt",     fn: svgLightning },
    { key: "key",       label: "Golden Key",     fn: svgGoldenKey },
    { key: "petegg",    label: "Mystery Egg",    fn: svgPetEgg },
  ];

  const baseY = 2240;
  // Section Header directly on open canvas (NO background frame!)
  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "TEXT",
        name: "CustomRoblox_Header",
        x: 48,
        y: baseY,
        characters: "3. 12 CUSTOM ROBLOX-STYLE EDITABLE VECTORS (ORIGINAL — NO REFERENCE, ZERO BACKGROUND BOXES)",
        fontName: { family: "Inter", style: "Bold" },
        fontSize: 24,
        fills: "#141724",
      },
    ],
  });

  // Also create a clean transparent export wrapper ONLY to capture a crisp PNG proof sheet,
  // while placing every icon cleanly spaced in 2 rows of 6!
  const sheetRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: "CustomRoblox_12Icons_Canvas",
        x: 48,
        y: baseY + 48,
        width: 1920,
        height: 680,
        fills: [],
        clipsContent: false,
      },
    ],
  });
  const sheetId = sheetRes.nodes[0].id;

  const cols = 6;
  const cellW = 310;
  const cellH = 330;

  for (let i = 0; i < customIcons.length; i++) {
    const it = customIcons[i];
    const col = i % cols;
    const row = Math.floor(i / cols);
    const ix = col * cellW;
    const iy = row * cellH;

    await rpc("import_svg", {
      parentId: sheetId,
      name: `CustomVec_${it.key}`,
      x: ix,
      y: iy,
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
          y: iy + 266,
          characters: it.label,
          fontName: { family: "Inter", style: "Bold" },
          fontSize: 16,
          fills: "#1E2233",
        },
      ],
    });
    console.log(`Placed custom Roblox vector: ${it.label}`);
  }

  await rpc("set_selection", { nodeIds: [sheetId], scrollTo: true });

  // Export transparent PNG proof sheet of all 12 custom Roblox vectors!
  const exp = await rpc("export_image", { nodeId: sheetId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "custom_12_roblox_vectors_v1.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
  console.log("CUSTOM_12_VECTORS_DONE", sheetId);
}

main().catch((err) => {
  console.error("FATAL:", err);
  process.exit(1);
});
