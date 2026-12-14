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

// ============================================================================
// V2 AAA CUSTOM ROBLOX VECTORS — BUILT WITH @classicdivines PRO RULES:
//  - Dynamic 3/4 perspective tilt (-10° to +14°), NEVER flat straight-on 2D!
//  - Chunky extruded 3D side/bottom walls (warm orange/crimson/indigo)
//  - Crisp HARD-EDGED geometric cel-shading facets & 45° diagonal sheen bands
//  - Razor-sharp white corner glints + bold unified #040435 outer sticker outline
// ============================================================================

// 1. V2 MAGNET (Tilted -14° 3/4 Extruded Horseshoe + Hard Facet Sheen + Glowing Bolt)
function svgMagnetV2() {
  const uFront = "M 66 56 L 66 138 C 66 184 98 210 134 210 C 170 210 202 184 202 138 L 202 56 L 160 56 L 160 136 C 160 156 148 168 134 168 C 120 168 108 156 108 136 L 108 56 Z";
  const uBack  = "M 50 68 L 50 150 C 50 196 82 222 118 222 C 154 222 186 196 186 150 L 186 68 L 144 68 L 144 148 C 144 168 132 180 118 180 C 104 180 92 168 92 148 L 92 68 Z";
  return svgWrap(`
    <g transform="rotate(-14 128 132)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
        <path d="${uBack}"/><path d="${uFront}"/>
      </g>
      <clipPath id="magClip"><path d="${uFront}"/></clipPath>
      <!-- Chunky 3/4 Extruded Deep Crimson & Steel Side Wall -->
      <path d="${uBack}" fill="#A80B3B"/>
      <polygon points="50,68 66,56 66,94 50,106" fill="#6F8CB8"/>
      <polygon points="144,68 160,56 160,94 144,106" fill="#6F8CB8"/>
      <!-- Front Vibrant Ruby Face -->
      <path d="${uFront}" fill="#F22256"/>
      <g clip-path="url(#magClip)">
        <!-- Hard-Edged 45° Diagonal Bright Coral Sheen Band -->
        <polygon points="36,110 144,24 176,24 68,144" fill="#FF5C82"/>
        <polygon points="54,174 184,70 214,70 84,206" fill="#FF4772"/>
        <!-- Deep Bottom-Right Shadow Crescent -->
        <path d="M 184 94 L 210 94 L 210 218 L 104 218 C 154 206 184 174 184 134 Z" fill="#C70E43"/>
        <!-- Metallic Tips (Crisp Two-Tone Sky Silver) -->
        <rect x="64" y="54" width="46" height="40" fill="#B5D2F2"/>
        <polygon points="64,54 110,54 96,94 64,94" fill="#E8F4FF"/>
        <rect x="158" y="54" width="46" height="40" fill="#B5D2F2"/>
        <polygon points="158,54 204,54 190,94 158,94" fill="#E8F4FF"/>
        <!-- Razor-Sharp Top-Left White Corner Glints -->
        <polygon points="68,58 94,58 68,84" fill="#FFFFFF"/>
        <polygon points="162,58 186,58 162,80" fill="#FFFFFF"/>
      </g>
    </g>
    <!-- Chunky Electric Cyan Bolt Floating Above -->
    <polygon points="138,16 160,16 146,42 166,42 126,76 138,50 120,50" fill="${OUT}" stroke="${OUT}" stroke-width="14" stroke-linejoin="round"/>
    <polygon points="138,16 160,16 146,42 166,42 126,76 138,50 120,50" fill="#2EEBFF"/>
    <polygon points="140,20 152,20 132,48 124,48" fill="#FFFFFF"/>
  `);
}

// 2. V2 ROCKET BOOST (Chunky Fat 3/4 Cartoon Rocket, Sharp Facets & Diagonal Sheen)
function svgRocketV2() {
  const hull = "M 128 22 C 164 50 176 98 168 162 L 88 162 C 80 98 92 50 128 22 Z";
  return svgWrap(`
    <g transform="rotate(38 128 130)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
        <path d="${hull}"/>
        <path d="M 92 114 L 54 158 L 68 184 L 100 164 Z"/>
        <path d="M 164 114 L 202 158 L 188 184 L 156 164 Z"/>
        <path d="M 98 164 L 158 164 L 148 184 L 108 184 Z"/>
        <path d="M 102 184 C 98 208 112 228 128 242 C 144 228 158 208 154 184 Z"/>
      </g>
      <clipPath id="rockClip"><path d="${hull}"/></clipPath>
      <!-- Multi-Tone Hard-Edged Flame -->
      <path d="M 102 182 C 98 208 112 228 128 242 C 144 228 158 208 154 182 Z" fill="#FF5514"/>
      <path d="M 112 182 C 110 202 118 218 128 226 C 138 218 146 202 144 182 Z" fill="#FFD41F"/>
      <path d="M 120 182 C 120 194 124 204 128 208 C 132 204 136 194 136 182 Z" fill="#FFFFFF"/>
      <!-- Bold Ruby Fins -->
      <path d="M 92 114 L 54 158 L 68 184 L 100 164 Z" fill="#FF2B5E"/>
      <polygon points="92,114 60,154 74,160 96,134" fill="#FF6B8E"/>
      <path d="M 164 114 L 202 158 L 188 184 L 156 164 Z" fill="#C70E42"/>
      <!-- Nozzle -->
      <path d="M 98 162 L 158 162 L 148 184 L 108 184 Z" fill="#3D4C70"/>
      <polygon points="98,162 126,162 122,184 108,184" fill="#6378A8"/>
      <!-- Main Hull (Crisp Faceted Cel-Shading!) -->
      <path d="${hull}" fill="#E6F2FF"/>
      <g clip-path="url(#rockClip)">
        <polygon points="134,20 180,20 180,170 138,170" fill="#A6C4E8"/>
        <polygon points="74,20 120,20 112,170 74,170" fill="#FFFFFF"/>
        <!-- Crimson Nose Cone with Sharp Specular Slice -->
        <rect x="74" y="18" width="110" height="58" fill="#F22256"/>
        <polygon points="132,18 184,18 184,76 138,76" fill="#C70E42"/>
        <polygon points="90,22 126,22 114,76 84,76" fill="#FF5C82"/>
        <!-- Gold Waist Stripe -->
        <rect x="74" y="146" width="110" height="18" fill="#FFB814"/>
        <rect x="136" y="146" width="48" height="18" fill="#E67A0B"/>
      </g>
      <!-- Chunky Extruded Porthole Window -->
      <circle cx="128" cy="110" r="27" fill="#2A3E69"/>
      <circle cx="128" cy="110" r="20" fill="#1FA8FF"/>
      <path d="M 110 104 A 20 20 0 0 1 144 98 L 116 126 A 20 20 0 0 1 110 104 Z" fill="#6BE6FF"/>
      <polygon points="114,96 128,92 112,112" fill="#FFFFFF"/>
    </g>
  `);
}

// 3. V2 GOLDEN PADLOCK (Tilted -10° 3/4 Extruded Chunky Gold Lock + Crisp 45° Sheen!)
function svgPadlockV2() {
  return svgWrap(`
    <g transform="rotate(-10 128 134)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
        <path d="M 86 112 L 86 72 C 86 42 106 28 132 28 C 158 28 178 42 178 72 L 178 112 L 154 112 L 154 74 C 154 58 145 50 132 50 C 119 50 110 58 110 74 L 110 112 Z"/>
        <rect x="46" y="108" width="144" height="114" rx="22"/>
        <rect x="62" y="96" width="144" height="114" rx="22"/>
      </g>
      <!-- Two-Tone Metallic Shackle -->
      <path d="M 86 112 L 86 72 C 86 42 106 28 132 28 C 158 28 178 42 178 72 L 178 112 L 154 112 L 154 74 C 154 58 145 50 132 50 C 119 50 110 58 110 74 L 110 112 Z" fill="#8BAAD4"/>
      <path d="M 86 106 L 86 72 C 86 42 106 28 132 28 C 142 28 150 30 156 34 C 146 34 134 38 122 48 C 112 56 108 66 108 78 L 108 106 Z" fill="#E3F2FF"/>
      <polygon points="90,56 118,32 128,38 94,68" fill="#FFFFFF"/>
      <!-- 3/4 Extruded Deep Orange Side Block -->
      <rect x="46" y="108" width="144" height="114" rx="22" fill="#FF7314"/>
      <!-- Front Golden Lock Slab (Clipped Hard Facets!) -->
      <clipPath id="lockClip"><rect x="62" y="96" width="144" height="114" rx="22"/></clipPath>
      <rect x="62" y="96" width="144" height="114" rx="22" fill="#FFBA14"/>
      <g clip-path="url(#lockClip)">
        <!-- Crisp 45° Diagonal Bright Gold Sheen Band -->
        <polygon points="56,158 126,88 164,88 64,196" fill="#FFE63B"/>
        <polygon points="56,118 96,88 116,88 56,144" fill="#FFFFFF"/>
        <!-- Bottom Orange Shadow Bar -->
        <rect x="58" y="190" width="152" height="24" fill="#F28510"/>
        <!-- Right Rim Shadow -->
        <rect x="190" y="92" width="20" height="122" fill="#F28510"/>
      </g>
      <!-- Deep Extruded Keyhole -->
      <circle cx="134" cy="144" r="16" fill="#994006"/>
      <polygon points="124,152 144,152 148,184 120,184" fill="#994006"/>
      <circle cx="137" cy="147" r="13" fill="#4A1A03"/>
      <polygon points="128,154 146,154 149,182 125,182" fill="#4A1A03"/>
    </g>
  `);
}

// 4. V2 DAILY GIFT BOX (True Isometric 3/4 Perspective Box + Crisp Facets + Puffy Gold Bow!)
function svgGiftBoxV2() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="44,104 128,144 212,104 206,192 128,230 50,192"/>
      <polygon points="34,82 128,42 222,82 222,114 128,154 34,114"/>
      <path d="M 128 74 C 102 32 62 36 66 64 C 70 80 104 82 128 74 Z"/>
      <path d="M 128 74 C 154 32 194 36 190 64 C 186 80 152 82 128 74 Z"/>
    </g>
    <!-- Isometric Left & Right Box Walls -->
    <polygon points="44,104 128,144 128,230 50,192" fill="#22A4FF"/>
    <polygon points="212,104 128,144 128,230 206,192" fill="#106EE0"/>
    <!-- Left & Right Golden Vertical Ribbon Strips -->
    <polygon points="74,118 100,131 100,217 77,205" fill="#FFC91C"/>
    <polygon points="156,131 182,118 179,205 156,217" fill="#FF8C14"/>
    <!-- Under-Lid Crisp Shadow Band -->
    <polygon points="44,104 128,144 212,104 211,122 128,162 45,122" fill="#0B47A6" opacity="0.55"/>
    <!-- Isometric Lid Sides & Bright Cyan Top Face -->
    <polygon points="34,82 128,122 128,154 34,114" fill="#32B8FF"/>
    <polygon points="222,82 128,122 128,154 222,114" fill="#147AE8"/>
    <polygon points="34,82 128,42 222,82 128,122" fill="#7CE4FF"/>
    <!-- Top Crossed Golden Ribbon Bands -->
    <polygon points="68,67 96,56 188,96 160,108" fill="#FFE038"/>
    <polygon points="160,56 188,67 96,108 68,96" fill="#FFC214"/>
    <polygon points="68,96 96,108 96,140 68,128" fill="#FFC91C"/>
    <polygon points="160,108 188,96 188,128 160,140" fill="#FF8C14"/>
    <!-- Crisp Top-Left White Corner Glint -->
    <polygon points="46,82 80,68 92,74 58,88" fill="#FFFFFF"/>
    <!-- Puffy Two-Tone Golden Bow -->
    <path d="M 128 76 C 102 28 58 34 64 64 C 68 82 104 84 128 76 Z" fill="#FFD926"/>
    <path d="M 128 76 C 154 28 198 34 192 64 C 188 82 152 84 128 76 Z" fill="#FF9814"/>
    <path d="M 76 52 C 92 44 108 52 118 66 C 100 66 84 64 76 52 Z" fill="#FFFFFF" opacity="0.90"/>
    <circle cx="128" cy="74" r="17" fill="#FFE84D"/>
    <circle cx="123" cy="69" r="6" fill="#FFFFFF"/>
  `);
}

// 5. V2 2x LUCK CLOVER (Chunky 3/4 Extruded Emerald Clover + Crisp Facet Highlights)
function svgCloverV2() {
  const leaf = (deg) => `<path d="M 128 122 C 102 82 86 44 110 32 C 122 26 128 40 128 46 C 128 40 134 26 146 32 C 170 44 154 82 128 122 Z" transform="rotate(${deg} 128 122)"/>`;
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 126 126 C 126 170 116 206 94 228 L 116 234 C 138 208 146 170 142 126 Z"/>
      <g transform="translate(-8, 10)">${leaf(-45)}${leaf(45)}${leaf(135)}${leaf(225)}</g>
      ${leaf(-45)}${leaf(45)}${leaf(135)}${leaf(225)}
    </g>
    <!-- 3/4 Extruded Deep Forest Depth -->
    <g transform="translate(-8, 10)" fill="#106B1C">${leaf(-45)}${leaf(45)}${leaf(135)}${leaf(225)}</g>
    <path d="M 126 126 C 126 170 116 206 94 228 L 116 234 C 138 208 146 170 142 126 Z" fill="#1C8C24"/>
    <!-- Front Vibrant Emerald Leaves -->
    <g fill="#26B824">${leaf(135)}${leaf(225)}</g>
    <g fill="#45DE26">${leaf(-45)}${leaf(45)}</g>
    <!-- Crisp Cel-Shaded Lime Facet Crescents -->
    <path d="M 70 72 C 78 58 96 58 108 72 L 90 96 C 76 92 66 82 70 72 Z" fill="#B5FF3B"/>
    <path d="M 150 66 C 164 56 180 62 184 76 L 162 94 C 150 86 144 74 150 66 Z" fill="#9BF531"/>
    <ellipse cx="82" cy="70" rx="10" ry="5" transform="rotate(-38 82 70)" fill="#FFFFFF"/>
    <!-- Center Sparkle Star -->
    <polygon points="128,96 135,115 154,122 135,129 128,148 121,129 102,122 121,115" fill="#FFFFFF"/>
  `);
}

// 6. V2 HEALTH HEART (Tilted -8° Chunky 3/4 Extruded Ruby Heart + Crisp Diagonal Sheen)
function svgHeartV2() {
  const hp = "M 134 214 C 134 214 48 164 48 98 C 48 62 74 40 106 40 C 124 40 134 54 134 64 C 134 54 144 40 162 40 C 194 40 220 62 220 98 C 220 164 134 214 134 214 Z";
  const hb = "M 118 224 C 118 224 32 174 32 108 C 32 72 58 50 90 50 C 108 50 118 64 118 74 C 118 64 128 50 146 50 C 178 50 204 72 204 108 C 204 174 118 224 118 224 Z";
  return svgWrap(`
    <g transform="rotate(-8 128 130)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
        <path d="${hb}"/><path d="${hp}"/>
      </g>
      <clipPath id="hClip"><path d="${hp}"/></clipPath>
      <path d="${hb}" fill="#A60A38"/>
      <path d="${hp}" fill="#F51E54"/>
      <g clip-path="url(#hClip)">
        <!-- Crisp 45° Diagonal Coral Sheen Band -->
        <polygon points="40,126 146,24 186,24 68,164" fill="#FF547E"/>
        <!-- Deep Right Rim Shadow -->
        <path d="M 206 72 C 214 136 146 196 122 214 L 228 214 L 228 72 Z" fill="#C70D42"/>
        <!-- Razor-Sharp Top-Left White Gloss Bean -->
        <path d="M 68 88 C 66 66 86 52 106 56 C 112 58 112 68 104 72 C 88 76 78 86 76 98 C 74 106 68 98 68 88 Z" fill="#FFFFFF"/>
        <circle cx="72" cy="112" r="6" fill="#FFFFFF"/>
      </g>
    </g>
  `);
}

// 7. V2 VIP GOLD STAR (Chunky 3/4 Extruded Faceted Star + 45° White Sheen!)
function svgGoldStarV2() {
  const sp = "M 136 28 C 144 28 158 78 166 84 C 174 90 224 90 228 100 C 232 110 192 142 188 152 C 184 162 200 210 190 216 C 180 222 144 192 136 192 C 128 192 92 222 82 216 C 72 210 88 162 84 152 C 80 142 40 110 44 100 C 48 90 98 90 106 84 C 114 78 128 28 136 28 Z";
  const sb = "M 118 42 C 126 42 140 92 148 98 C 156 104 206 104 210 114 C 214 124 174 156 170 166 C 166 176 182 224 172 230 C 162 236 126 206 118 206 C 110 206 74 236 64 230 C 54 224 70 176 66 166 C 62 156 22 124 26 114 C 30 104 80 104 88 98 C 96 92 110 42 118 42 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
      <path d="${sb}"/><path d="${sp}"/>
    </g>
    <clipPath id="stClip"><path d="${sp}"/></clipPath>
    <path d="${sb}" fill="#FF7314"/>
    <path d="${sp}" fill="#FFBF14"/>
    <g clip-path="url(#stClip)">
      <!-- Crisp 45° Diagonal Bright Gold Sheen Band -->
      <polygon points="36,134 156,18 196,18 68,166" fill="#FFE63B"/>
      <polygon points="88,188 220,62 242,84 114,216" fill="#FFD124"/>
      <!-- Bottom Warm Orange Shadow -->
      <path d="M 136 176 L 210 218 L 62 218 Z" fill="#F28510"/>
      <!-- Razor-Sharp Top Peak White Glint -->
      <polygon points="136,34 148,74 116,96 128,44" fill="#FFFFFF"/>
    </g>
  `);
}

// 8. V2 CARTOON BOMB (Crisp Cel-Shaded Navy Sphere + Extruded Collar + Blazing Star)
function svgBombV2() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
      <circle cx="116" cy="148" r="72"/>
      <polygon points="138,76 168,96 154,116 124,96"/>
      <path d="M 154 84 C 168 62 184 54 198 62" fill="none" stroke-width="28"/>
      <polygon points="204,22 213,47 238,51 217,67 223,92 202,75 181,90 189,65 170,48 195,46"/>
    </g>
    <path d="M 152 84 C 166 62 184 54 198 62" fill="none" stroke="#E8A24A" stroke-width="12" stroke-linecap="round"/>
    <polygon points="138,76 168,96 154,116 124,96" fill="#52658C"/>
    <polygon points="138,76 154,87 142,104 126,93" fill="#9BB6E0"/>
    <!-- Crisp Cel-Shaded Bomb Sphere (3 Distinct Value Bands!) -->
    <clipPath id="bClip"><circle cx="116" cy="148" r="72"/></clipPath>
    <circle cx="116" cy="148" r="72" fill="#2A365C"/>
    <g clip-path="url(#bClip)">
      <circle cx="102" cy="134" r="62" fill="#3F4F80"/>
      <!-- Deep Bottom-Right Shadow Crescent -->
      <path d="M 176 108 C 186 162 146 212 88 214 L 194 224 L 194 108 Z" fill="#18203D"/>
      <!-- Razor-Sharp Top-Left White Specular Crescent -->
      <path d="M 68 134 C 66 106 88 84 116 84 C 124 84 124 94 115 98 C 96 104 82 118 80 138 C 78 146 68 144 68 134 Z" fill="#FFFFFF"/>
      <circle cx="75" cy="154" r="6.5" fill="#9EC2FF"/>
    </g>
    <polygon points="204,22 213,47 238,51 217,67 223,92 202,75 181,90 189,65 170,48 195,46" fill="#FF5E14"/>
    <polygon points="204,35 209,50 224,53 212,63 216,78 203,68 190,76 195,62 184,52 199,50" fill="#FFE63B"/>
    <circle cx="204" cy="58" r="7.5" fill="#FFFFFF"/>
  `);
}

// 9. V2 LIGHTNING BOLT (Chunky Extruded 3/4 Speed Bolt + Sharp White Edge Facet)
function svgLightningV2() {
  const f = "M 152 24 L 66 134 L 122 134 L 102 226 L 198 108 L 140 108 Z";
  const b = "M 136 38 L 50 148 L 106 148 L 86 240 L 182 122 L 124 122 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
      <path d="${b}"/><path d="${f}"/>
    </g>
    <path d="${b}" fill="#FF7314"/>
    <path d="${f}" fill="#FFBF14"/>
    <polygon points="150,30 74,130 110,130 146,72" fill="#FFE842"/>
    <polygon points="146,36 86,124 102,124 146,56" fill="#FFFFFF"/>
    <polygon points="136,114 186,114 114,208 148,134" fill="#FFD926"/>
  `);
}

// 10. V2 MYSTERY PET EGG (Tilted -10° Glossy Faceted Roblox Pet Egg + Extruded Crack!)
function svgPetEggV2() {
  const ep = "M 128 32 C 178 32 208 98 208 154 C 208 204 174 226 128 226 C 82 226 48 204 48 154 C 48 98 78 32 128 32 Z";
  return svgWrap(`
    <g transform="rotate(-10 128 132)">
      <path d="${ep}" fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round"/>
      <clipPath id="egClip"><path d="${ep}"/></clipPath>
      <path d="${ep}" fill="#8CEBFF"/>
      <g clip-path="url(#egClip)">
        <!-- Crisp Cel-Shaded Left Bright Half + Right Deep Sky Shadow -->
        <path d="M 164 36 C 198 92 198 186 116 218 L 216 228 L 216 36 Z" fill="#35B8F8"/>
        <path d="M 184 68 C 208 132 186 200 106 218 L 216 228 L 216 68 Z" fill="#1884E0"/>
        <!-- Bold Vibrant Polka Spots -->
        <ellipse cx="86" cy="108" rx="19" ry="23" transform="rotate(-14 86 108)" fill="#1FA0F5"/>
        <ellipse cx="174" cy="130" rx="22" ry="26" transform="rotate(12 174 130)" fill="#1166C9"/>
        <ellipse cx="106" cy="188" rx="24" ry="20" transform="rotate(-10 106 188)" fill="#167AD9"/>
        <ellipse cx="150" cy="70" rx="14" ry="16" fill="#29B3FA"/>
        <!-- Crisp Zigzag Hatch Crack -->
        <polyline points="62,140 94,154 114,134 138,154 162,136 194,152" fill="none" stroke="${OUT}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/>
        <!-- Razor-Sharp White Egg Specular Bean -->
        <path d="M 76 104 C 80 72 102 48 124 46 C 130 46 130 56 122 60 C 104 68 90 86 86 110 C 84 118 75 114 76 104 Z" fill="#FFFFFF"/>
        <circle cx="82" cy="126" r="6" fill="#FFFFFF"/>
      </g>
    </g>
  `);
}

// 11. V2 GOLDEN KEY (Chunky 3/4 Extruded Key + Crisp 45° Sheen Band)
function svgKeyV2() {
  return svgWrap(`
    <g transform="rotate(-38 128 128)">
      <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
        <g transform="translate(0, 12)">
          <circle cx="76" cy="126" r="44"/><rect x="110" y="112" width="110" height="28" rx="8"/>
          <rect x="164" y="136" width="18" height="30" rx="5"/><rect x="192" y="136" width="22" height="38" rx="5"/>
        </g>
        <circle cx="76" cy="126" r="44"/><rect x="110" y="112" width="110" height="28" rx="8"/>
        <rect x="164" y="136" width="18" height="30" rx="5"/><rect x="192" y="136" width="22" height="38" rx="5"/>
      </g>
      <g transform="translate(0, 12)" fill="#FF7314">
        <circle cx="76" cy="126" r="44"/><rect x="110" y="112" width="110" height="28" rx="8"/>
        <rect x="164" y="136" width="18" height="30" rx="5"/><rect x="192" y="136" width="22" height="38" rx="5"/>
      </g>
      <circle cx="76" cy="126" r="44" fill="#FFC414"/>
      <rect x="110" y="112" width="110" height="28" rx="8" fill="#FFC414"/>
      <rect x="164" y="136" width="18" height="30" rx="5" fill="#FFA214"/>
      <rect x="192" y="136" width="22" height="38" rx="5" fill="#FFA214"/>
      <!-- Crisp Bright Gold Upper Facet & White Glint -->
      <path d="M 38 118 C 42 94 64 84 88 86 L 104 114 L 38 118 Z" fill="#FFE842"/>
      <path d="M 48 110 C 54 94 72 88 88 92" fill="none" stroke="#FFFFFF" stroke-width="8" stroke-linecap="round"/>
      <rect x="118" y="116" width="94" height="9" rx="4.5" fill="#FFF7A8"/>
      <circle cx="76" cy="126" r="17" fill="${OUT}"/>
    </g>
  `);
}

// 12. V2 VIP BADGE / CROWN SHIELD (Brand-New Custom Roblox Gamepass Icon!)
function svgVipBadge() {
  const hex = "M 128 24 L 214 70 L 214 166 L 128 226 L 42 166 L 42 70 Z";
  const hexB = "M 128 36 L 214 82 L 214 178 L 128 238 L 42 178 L 42 82 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="22" stroke-linejoin="round" stroke-linecap="round">
      <path d="${hexB}"/><path d="${hex}"/>
    </g>
    <clipPath id="vipClip"><path d="${hex}"/></clipPath>
    <path d="${hexB}" fill="#FF7314"/>
    <path d="${hex}" fill="#FFBF14"/>
    <g clip-path="url(#vipClip)">
      <polygon points="32,124 144,18 188,18 54,168" fill="#FFE63B"/>
      <polygon points="42,70 128,24 128,46 60,82" fill="#FFFFFF"/>
    </g>
    <!-- Recessed Royal Purple Gem Center -->
    <polygon points="128,44 194,80 194,156 128,204 62,156 62,80" fill="#6F1CE0"/>
    <polygon points="128,44 128,204 62,156 62,80" fill="#9A42FF"/>
    <!-- Bold Gold Mini-Crown Inside VIP Badge -->
    <polygon points="84,152 78,104 106,124 128,88 150,124 178,104 172,152" fill="#FFE038" stroke="${OUT}" stroke-width="10" stroke-linejoin="round"/>
    <polygon points="84,152 78,104 106,124 128,88 150,124 178,104 172,152" fill="#FFE038"/>
    <polygon points="128,88 150,124 178,104 172,152 128,152" fill="#FFA614"/>
    <polygon points="128,94 112,126 128,126" fill="#FFFFFF" opacity="0.88"/>
  `);
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const kids = page.children || [];
  // Replace old V1 CustomRoblox_12Icons_Canvas with V2 AAA Custom Vectors!
  const oldIds = kids.filter((c) => c.name === "CustomRoblox_12Icons_Canvas" || c.name === "CustomRoblox_Header").map((c) => c.id);
  if (oldIds.length) await rpc("delete_nodes", { nodeIds: oldIds });

  const baseY = 2240;
  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "TEXT",
        name: "CustomRoblox_Header",
        x: 48,
        y: baseY,
        characters: "3. CUSTOM ROBLOX-STYLE EDITABLE VECTORS — PASS V2 (3/4 TILT, HARD CEL FACETS, 45° SHEEN, ZERO BOXES)",
        fontName: { family: "Inter", style: "Bold" },
        fontSize: 22,
        fills: "#141724",
      },
    ],
  });

  const sheetRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: "CustomRoblox_12Icons_Canvas",
        x: 48,
        y: baseY + 46,
        width: 1920,
        height: 680,
        fills: [],
        clipsContent: false,
      },
    ],
  });
  const sheetId = sheetRes.nodes[0].id;

  const v2Icons = [
    { key: "magnet_v2",  label: "Magnet V2",      fn: svgMagnetV2 },
    { key: "rocket_v2",  label: "Rocket V2",      fn: svgRocketV2 },
    { key: "padlock_v2", label: "Padlock V2",     fn: svgPadlockV2 },
    { key: "giftbox_v2", label: "Iso Gift V2",    fn: svgGiftBoxV2 },
    { key: "clover_v2",  label: "2x Clover V2",   fn: svgCloverV2 },
    { key: "heart_v2",   label: "Heart V2",       fn: svgHeartV2 },
    { key: "star_v2",    label: "Gold Star V2",   fn: svgGoldStarV2 },
    { key: "bomb_v2",    label: "Bomb V2",        fn: svgBombV2 },
    { key: "bolt_v2",    label: "Speed Bolt V2",  fn: svgLightningV2 },
    { key: "egg_v2",     label: "Pet Egg V2",     fn: svgPetEggV2 },
    { key: "key_v2",     label: "Gold Key V2",    fn: svgKeyV2 },
    { key: "vip_v2",     label: "VIP Badge (New)",fn: svgVipBadge },
  ];

  for (let i = 0; i < v2Icons.length; i++) {
    const it = v2Icons[i];
    const col = i % 6;
    const row = Math.floor(i / 6);
    const ix = col * 310;
    const iy = row * 330;

    await rpc("import_svg", {
      parentId: sheetId,
      name: `CustomV2_${it.key}`,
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
  }

  await rpc("set_selection", { nodeIds: [sheetId], scrollTo: true });
  const exp = await rpc("export_image", { nodeId: sheetId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "custom_12_roblox_vectors_v2.png");
  fs.writeFileSync(outPng, Buffer.from(exp.base64, "base64"));
  console.log("EXPORTED_CUSTOM_V2:", outPng, Math.round(Buffer.from(exp.base64, "base64").length / 1024), "KB");
}

main().catch((err) => { console.error("FATAL:", err); process.exit(1); });
