const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const PACK_ROOT = "D:\\Assets\\04 Asset Library\\BuiltByBit\\Roblox UI\\Free Icon Pack\\Free Icon Pack 3.0.1 (Basic)";
const OUT = "#040435";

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

function svgWrap(body, defs = "") {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256"><defs>${defs}</defs>${body}</svg>`;
}

// 1. BLUE DIAMOND (Blue Diamond 1st Outline 256px.png)
function svgBlueDiamond() {
  const outer = "128,31 191,43 231,77 242,113 128,236 14,113 25,77 65,43";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="${outer}"/>
    </g>
    <!-- Top table facet -->
    <polygon points="128,31 191,43 197,67 128,85 62,67 65,43" fill="#32BDFF"/>
    <!-- Left upper crown bevel -->
    <polygon points="65,43 62,67 14,113 25,77" fill="#3BB2FF"/>
    <!-- Right upper crown bevel -->
    <polygon points="191,43 231,77 242,113 197,67" fill="#2A84FF"/>
    <!-- Front-left bright cyan facet -->
    <polygon points="62,67 128,85 128,149 14,113" fill="#4DD2FF"/>
    <!-- Front-right medium blue facet -->
    <polygon points="128,85 197,67 242,113 128,149" fill="#2DA8FF"/>
    <!-- Bottom-left pavilion -->
    <polygon points="14,113 128,149 128,236" fill="#2AB5FF"/>
    <!-- Bottom-right deep royal pavilion -->
    <polygon points="242,113 128,149 128,236" fill="#2F7FFF"/>
    <!-- Upper-left crisp white star glint -->
    <polygon points="64,47 64,65 84,73 61,72 47,81 59,66" fill="#FFFFFF"/>
    <!-- Center-left facet corner white glint -->
    <polygon points="128,101 128,149 84,135 121,140" fill="#FFFFFF"/>
  `);
}

// 2. GOLDEN COIN (Golden Coin 2nd Outline 256px.png)
function svgGoldenCoin() {
  const frontPoly = "125,14 194,39 231,102 216,179 162,222 89,222 32,174 20,101 56,39";
  const sideExtrude = "20,101 20,120 34,193 89,240 163,240 218,195 231,120 231,102 216,179 162,222 89,222 32,174";
  const innerRim = "125,49 171,67 196,109 184,159 150,185 101,185 66,156 56,108 80,65";
  const innerFloor = "125,63 166,79 190,117 181,159 150,185 101,185 66,156 59,115 82,78";

  // Stylized chunky Roblox $ sign (matched 1:1 to original proportions & slight tilt)
  const dollarPath =
    "M 115 68 L 135 68 L 135 80 L 159 94 L 145 113 L 128 103 L 118 107 L 118 115 " +
    "L 142 110 L 160 136 L 136 164 L 136 177 L 116 177 L 116 165 L 93 156 L 101 135 " +
    "L 124 142 L 134 136 L 132 128 L 102 133 L 95 88 L 115 79 Z";

  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <polygon points="${frontPoly}"/>
      <polygon points="${sideExtrude}"/>
    </g>
    <!-- 3D bottom orange extrusion -->
    <polygon points="${sideExtrude}" fill="#FF791A"/>
    <!-- Front bright gold face -->
    <polygon points="${frontPoly}" fill="#FFC91A"/>
    <!-- Right-side deeper gold shading band -->
    <g clip-path="url(#coinFrontClip)">
      <polygon points="172,22 246,22 246,236 86,236 156,198 198,154 205,94" fill="#FFA414"/>
    </g>
    <!-- Inner recessed octagon shadow rim -->
    <polygon points="${innerRim}" fill="#FF791A"/>
    <!-- Inner recessed floor -->
    <polygon points="${innerFloor}" fill="#FFA414"/>
    <!-- Crisp white specular wedges on inner rim -->
    <polygon points="125,49 171,67 171,81 163,70" fill="#FFFFFF"/>
    <polygon points="59,118 66,156 97,181 55,159" fill="#FFFFFF"/>
    <!-- 3D extruded shadow under $ sign -->
    <path d="${dollarPath}" transform="translate(0, 9)" fill="#FF791A"/>
    <!-- Front bright gold $ sign -->
    <path d="${dollarPath}" fill="#FFD21A"/>
  `, `
    <clipPath id="coinFrontClip"><polygon points="${frontPoly}"/></clipPath>
  `);
}

// 3. RED GIFT (Red Gift 2nd Outline 256px.png)
function svgRedGift() {
  const leftBow = "M 122 44 C 102 22, 62 20, 48 44 C 46 54, 52 62, 52 68 C 48 80, 32 90, 29 98 C 36 109, 90 112, 122 92 Z";
  const rightBow = "M 134 44 C 154 14, 198 6, 208 38 C 210 50, 204 60, 204 68 C 208 80, 224 90, 227 98 C 220 109, 166 112, 134 92 Z";
  const leftTail = "M 124 88 L 90 92 C 84 116, 70 135, 53 149 L 84 145 L 89 165 C 105 152, 118 134, 126 108 Z";
  const rightTail = "M 132 88 L 166 92 C 172 116, 186 135, 203 149 L 172 145 L 167 165 C 151 152, 138 134, 130 108 Z";

  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <rect x="43" y="128" width="170" height="110" rx="4"/>
      <rect x="31" y="69" width="194" height="60" rx="4"/>
      <rect x="104" y="106" width="48" height="136" rx="2"/>
      <path d="${leftBow}"/>
      <path d="${rightBow}"/>
      <ellipse cx="128" cy="66" rx="14" ry="33"/>
    </g>
    <!-- Box body -->
    <rect x="43" y="128" width="170" height="110" fill="#F4335B"/>
    <!-- Crisp white bottom-left reflection wedge -->
    <polygon points="43,188 55,224 79,238 43,238" fill="#FFFFFF"/>
    <!-- Dark crimson shadow under lid -->
    <rect x="43" y="128" width="170" height="21" fill="#BD163E"/>
    <!-- Lid -->
    <rect x="31" y="69" width="194" height="60" fill="#F4335B"/>
    <!-- Center vertical golden ribbon -->
    <g clip-path="url(#giftRibbonClip)">
      <rect x="104" y="96" width="48" height="146" fill="#FFA41B"/>
      <polygon points="104,174 152,126 152,182 104,230" fill="#FFB829"/>
      <polygon points="104,230 152,182 152,242 104,242" fill="#FF8C14"/>
    </g>
    <!-- Bow tails -->
    <path d="${leftTail}" fill="#FF6E1E"/>
    <path d="${rightTail}" fill="#FF6E1E"/>
    <!-- Left bow loop -->
    <g clip-path="url(#leftBowClip)">
      <path d="${leftBow}" fill="#FFA418"/>
      <path d="M 38 14 L 130 14 L 130 70 C 102 72, 66 72, 42 64 Z" fill="#FFCB1F"/>
      <path d="M 46 44 C 58 22, 92 18, 114 30 C 90 24, 62 30, 48 48 Z" fill="#FFFFFF"/>
    </g>
    <!-- Right bow loop -->
    <g clip-path="url(#rightBowClip)">
      <path d="${rightBow}" fill="#FFA418"/>
      <path d="M 126 6 L 222 6 L 214 66 C 188 73, 154 73, 126 70 Z" fill="#FFCB1F"/>
      <polygon points="212,84 232,96 226,110 196,108" fill="#FFFFFF"/>
    </g>
    <!-- Center vertical bow knot -->
    <ellipse cx="128" cy="66" rx="14" ry="33" fill="#FF921B"/>
  `, `
    <clipPath id="giftRibbonClip"><rect x="104" y="96" width="48" height="146"/></clipPath>
    <clipPath id="leftBowClip"><path d="${leftBow}"/></clipPath>
    <clipPath id="rightBowClip"><path d="${rightBow}"/></clipPath>
  `);
}

// 4. ROCKET (Rocket 2nd Outline 256px.png)
function svgRocket() {
  const body = "M 128 14 C 174 14, 198 68, 198 118 C 198 158, 178 184, 128 188 C 78 184, 58 158, 58 118 C 58 68, 82 14, 128 14 Z";
  const leftFin = "M 66 86 C 36 98, 14 134, 14 162 C 14 179, 26 184, 42 181 L 74 174 L 74 148 Z";
  const rightFin = "M 190 86 C 220 98, 242 134, 242 162 C 242 179, 230 184, 214 181 L 182 174 L 182 148 Z";
  const nozzle = "M 86 177 L 170 177 L 166 202 C 162 213, 94 213, 90 202 Z";
  const flame = "M 101 200 L 155 200 C 155 224, 142 243, 128 243 C 114 243, 101 224, 101 200 Z";

  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${leftFin}"/>
      <path d="${rightFin}"/>
      <path d="${flame}"/>
      <path d="${nozzle}"/>
      <path d="${body}"/>
    </g>
    <!-- Exhaust flame -->
    <path d="${flame}" fill="#FF891A"/>
    <path d="M 110 201 L 146 201 C 146 218, 137 232, 128 232 C 119 232, 110 218, 110 201 Z" fill="#FFCA1A"/>
    <!-- Thruster nozzle -->
    <g clip-path="url(#rocketNozzleClip)">
      <path d="${nozzle}" fill="#2E82FF"/>
      <path d="M 86 176 L 170 176 L 164 196 C 142 204, 114 204, 92 196 Z" fill="#32B8FF"/>
      <path d="M 156 177 L 171 177 L 165 204 L 138 206 C 150 200, 155 190, 156 177 Z" fill="#FFFFFF"/>
    </g>
    <!-- Left fin + bottom 3D bevel -->
    <g clip-path="url(#leftFinClip)">
      <path d="${leftFin}" fill="#F4335B"/>
      <path d="M 10 156 C 16 172, 26 175, 42 172 L 76 164 L 76 186 L 10 186 Z" fill="#C41942"/>
    </g>
    <!-- Right fin + bottom 3D bevel -->
    <g clip-path="url(#rightFinClip)">
      <path d="${rightFin}" fill="#F4335B"/>
      <path d="M 246 156 C 240 172, 230 175, 214 172 L 180 164 L 180 186 L 246 186 Z" fill="#C41942"/>
    </g>
    <!-- Rocket fuselage bottom cyan bevel -->
    <path d="M 73 166 C 90 184, 166 184, 183 166 L 183 177 C 166 196, 90 196, 73 177 Z" fill="#9CDCEB"/>
    <!-- Main fuselage -->
    <g clip-path="url(#rocketBodyClip)">
      <path d="${body}" fill="#E8FAFF"/>
      <!-- Red nose cone -->
      <path d="M 52 10 L 204 10 L 204 64 C 174 96, 82 96, 52 64 Z" fill="#F4335B"/>
      <!-- Crisp white specular slice on left of nose cone -->
      <polygon points="84,42 79,66 96,82 68,66" fill="#FFFFFF"/>
    </g>
    <!-- Porthole 3D dark crimson rim -->
    <ellipse cx="128" cy="132" rx="37" ry="39" fill="#C41942"/>
    <!-- Porthole bright red front rim -->
    <ellipse cx="128" cy="125" rx="37" ry="37" fill="#F4335B"/>
    <!-- Porthole sky-blue glass -->
    <circle cx="128" cy="125" r="23" fill="#2CB8FF"/>
  `, `
    <clipPath id="rocketBodyClip"><path d="${body}"/></clipPath>
    <clipPath id="leftFinClip"><path d="${leftFin}"/></clipPath>
    <clipPath id="rightFinClip"><path d="${rightFin}"/></clipPath>
    <clipPath id="rocketNozzleClip"><path d="${nozzle}"/></clipPath>
  `);
}

// 5. MAGNET (Magnet 2nd Outline 256px.png)
function svgMagnet() {
  const uBody =
    "M 23 58 L 85 58 L 85 132 A 43 43 0 0 0 171 132 L 171 58 L 233 58 " +
    "L 233 132 A 105 105 0 0 1 23 132 Z";
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="26" stroke-linejoin="round" stroke-linecap="round">
      <rect x="20" y="17" width="68" height="51" rx="2"/>
      <rect x="168" y="17" width="68" height="51" rx="2"/>
      <path d="${uBody}"/>
    </g>
    <!-- Red horseshoe body with diagonal shading & bottom curve shadow -->
    <g clip-path="url(#magUClip)">
      <path d="${uBody}" fill="#D61C45"/>
      <!-- Bright pink-red diagonal highlight band -->
      <polygon points="24,178 168,58 234,58 234,86 96,220" fill="#F4335B"/>
      <!-- Bottom outer ruby shadow rim -->
      <path d="M 18 132 A 110 110 0 0 0 238 132 L 238 250 L 18 250 Z" fill="none" stroke="#A81337" stroke-width="28"/>
      <!-- Top-right crisp white specular glint on right arm -->
      <polygon points="190,56 235,56 235,96 220,67" fill="#FFFFFF"/>
    </g>
    <!-- Left silver/ice-blue tip -->
    <rect x="20" y="17" width="68" height="41" fill="#E6FAFF"/>
    <rect x="20" y="58" width="4" height="10" fill="#9CDCEB"/>
    <rect x="84" y="58" width="4" height="10" fill="#9CDCEB"/>
    <!-- Right silver/ice-blue tip -->
    <rect x="168" y="17" width="68" height="41" fill="#E6FAFF"/>
    <rect x="168" y="58" width="4" height="10" fill="#9CDCEB"/>
    <rect x="232" y="58" width="4" height="10" fill="#9CDCEB"/>
  `, `
    <clipPath id="magUClip"><path d="${uBody}"/></clipPath>
  `);
}

// 6. BOMB (Bomb 1st Outline 256px.png)
function svgBomb() {
  const fusePath =
    "M 84 95 C 69 78, 76 34, 114 20 C 148 9, 184 30, 178 60 " +
    "C 175 74, 160 80, 152 69 C 148 63, 152 50, 138 47 " +
    "C 120 43, 108 56, 114 76 C 117 86, 102 103, 84 95 Z";

  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="26" stroke-linejoin="round" stroke-linecap="round">
      <circle cx="128" cy="154" r="86"/>
      <ellipse cx="97" cy="91" rx="35" ry="22" transform="rotate(-24 97 91)"/>
      <path d="${fusePath}"/>
      <!-- Extra outline envelope over right side of fuse loop -->
      <path d="M 155 24 C 186 32, 198 64, 174 78 L 154 70 Z"/>
    </g>
    <!-- White negative-space crescent under fuse tip -->
    <path d="M 164 26 C 186 38, 194 64, 172 75 L 159 71 C 175 64, 178 44, 164 26 Z" fill="#FFFFFF"/>
    <!-- Bomb main sphere -->
    <g clip-path="url(#bombSphereClip)">
      <circle cx="128" cy="154" r="86" fill="#4B4B8C"/>
      <!-- Lower-right crescent shadow -->
      <path d="M 192 86 C 204 148, 152 212, 74 192 C 54 187, 42 174, 38 164 L 42 246 L 222 246 L 222 86 Z" fill="#37376E"/>
    </g>
    <!-- Fuse collar (tilted cylinder on top-left of sphere) -->
    <g transform="rotate(-24 98 92)">
      <path d="M 61 92 L 61 112 A 37 22 0 0 0 135 112 L 135 92 Z" fill="#35356B"/>
      <ellipse cx="98" cy="92" rx="37" ry="22" fill="#4D4D8F"/>
      <ellipse cx="98" cy="90" rx="23" ry="13" fill="#2A2A59"/>
    </g>
    <!-- Crisp white diamond glint on upper-left bomb shoulder -->
    <polygon points="66,105 74,115 84,116 74,118 74,125 69,115" fill="#FFFFFF"/>
    <!-- Striped orange rope fuse -->
    <g clip-path="url(#bombFuseClip)">
      <path d="${fusePath}" fill="#FFA15C"/>
      <!-- Rope twist bands -->
      <path d="M 74 86 C 85 72, 102 68, 118 72" fill="none" stroke="#FF7824" stroke-width="7" stroke-linecap="round"/>
      <path d="M 76 46 C 92 40, 108 44, 118 55" fill="none" stroke="#FF7824" stroke-width="7" stroke-linecap="round"/>
      <path d="M 122 14 C 136 24, 140 38, 136 52" fill="none" stroke="#FF7824" stroke-width="7" stroke-linecap="round"/>
      <path d="M 164 26 C 169 42, 164 56, 150 66" fill="none" stroke="#FF7824" stroke-width="7" stroke-linecap="round"/>
    </g>
  `, `
    <clipPath id="bombSphereClip"><circle cx="128" cy="154" r="86"/></clipPath>
    <clipPath id="bombFuseClip"><path d="${fusePath}"/></clipPath>
  `);
}

// 7. GOLDEN KEY (Golden Key 2nd Outline 256px.png)
function svgGoldenKey() {
  // Top face of chunky diagonal key (bow + collar + blade + 2 clean teeth)
  const bowTop =
    "M 110 50 C 134 26, 174 26, 198 50 L 222 74 C 246 98, 246 134, 222 158 " +
    "L 206 174 C 182 198, 144 198, 120 174 L 96 150 C 72 126, 72 88, 96 64 Z";
  const holePath =
    "M 145 78 C 152 71, 163 71, 170 78 L 188 96 C 195 103, 195 114, 188 121 " +
    "L 182 127 C 175 134, 164 134, 157 127 L 139 109 C 132 102, 132 91, 139 84 Z";
  const collarTop = "M 105 113 L 146 154 L 133 167 L 92 126 Z";
  const bladeTop =
    "M 96 134 L 126 164 L 68 222 C 56 234, 37 234, 25 222 C 19 216, 18 206, 22 198 " +
    "L 34 186 L 24 176 L 13 187 L 13 173 L 36 150 L 53 167 L 63 157 L 53 147 L 69 131 L 83 145 Z";

  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="26" stroke-linejoin="round" stroke-linecap="round">
      <path d="${bowTop}" transform="translate(0, 18)"/>
      <path d="${bowTop}"/>
      <path d="${collarTop}" transform="translate(0, 16)"/>
      <path d="${collarTop}"/>
      <path d="${bladeTop}" transform="translate(0, 18)"/>
      <path d="${bladeTop}"/>
      <!-- Top white crescent envelope -->
      <path d="M 116 38 C 140 16, 172 18, 194 40 L 155 46 Z"/>
    </g>
    <!-- Crisp white highlight crescent tucked cleanly above bow -->
    <path d="M 114 42 C 139 18, 171 20, 193 43 C 169 31, 139 31, 114 42 Z" fill="#FFFFFF"/>
    <!-- 3D vertical orange extrusion (shifted +18px down) -->
    <path d="${bowTop}" transform="translate(0, 18)" fill="#FF781A"/>
    <path d="${collarTop}" transform="translate(0, 16)" fill="#FF781A"/>
    <path d="${bladeTop}" transform="translate(0, 18)" fill="#FF781A"/>
    <!-- Front golden faces -->
    <path d="${bowTop}" fill="#FFB914"/>
    <!-- Inner hole: orange 3D upper wall + dark #040435 cutout -->
    <path d="${holePath}" transform="translate(0, -13)" fill="#FF781A"/>
    <path d="${holePath}" fill="${OUT}"/>
    <!-- Collar front -->
    <path d="${collarTop}" fill="#FF9814"/>
    <!-- Blade + teeth front -->
    <path d="${bladeTop}" fill="#FFB914"/>
    <!-- Crisp little white glint notch at blade-collar junction -->
    <polygon points="124,158 131,164 121,166 125,176 113,169" fill="#FFFFFF"/>
  `);
}

// 8. PADLOCK (Lock 2nd Outline 256px.png)
function svgPadlock() {
  return svgWrap(`
    <g fill="${OUT}" stroke="${OUT}" stroke-width="26" stroke-linejoin="round" stroke-linecap="round">
      <path d="M 65 82 A 63 66 0 0 1 191 82 L 191 92 L 65 92 Z"/>
      <rect x="39" y="78" width="178" height="162" rx="28"/>
    </g>
    <!-- Shackle outer steel-blue arch -->
    <path d="M 65 82 A 63 66 0 0 1 191 82 L 191 88 L 65 88 Z" fill="#779EB8"/>
    <!-- Shackle inner bevel ring -->
    <path d="M 88 82 A 40 42 0 0 1 168 82 L 168 88 L 88 88 Z" fill="#597F99"/>
    <!-- Shackle center dark hole -->
    <path d="M 101 82 A 27 28 0 0 1 155 82 L 155 88 L 101 88 Z" fill="${OUT}"/>
    <!-- Padlock body with 3 vertical golden bands & bottom orange bevel -->
    <g clip-path="url(#lockBodyClip)">
      <rect x="39" y="78" width="178" height="162" fill="#FFA614"/>
      <!-- Center bright sunshine gold face -->
      <rect x="77" y="78" width="102" height="162" fill="#FFD11A"/>
      <!-- Subtle bottom-right warm orange curve shadow -->
      <path d="M 179 216 C 202 204, 212 184, 217 154 L 217 240 L 179 240 Z" fill="#FF9214"/>
      <!-- Bottom 3D deep orange bevel rim -->
      <path d="M 39 206 C 42 222, 54 227, 74 227 L 182 227 C 202 227, 214 222, 217 206 L 217 244 L 39 244 Z" fill="#FF781A"/>
    </g>
    <!-- Recessed copper-brown keyhole (clean circle + tapered trapezoid + top inner shadow) -->
    <circle cx="128" cy="144" r="22" fill="#A64D22"/>
    <path d="M 115 154 L 141 154 L 147 185 C 148 189, 145 193, 141 193 L 115 193 C 111 193, 108 189, 109 185 Z" fill="#C96832"/>
    <g clip-path="url(#lockKeyCircleClip)">
      <circle cx="128" cy="149" r="22" fill="#C96832"/>
    </g>
  `, `
    <clipPath id="lockBodyClip"><rect x="39" y="78" width="178" height="162" rx="28"/></clipPath>
    <clipPath id="lockKeyCircleClip"><circle cx="128" cy="144" r="22"/></clipPath>
  `);
}

const ICONS = [
  {
    key: "diamond",
    label: "Blue Diamond",
    png: path.join(PACK_ROOT, "Currency", "Diamond", "256px", "Blue Diamond 1st Outline 256px.png"),
    svgFn: svgBlueDiamond,
  },
  {
    key: "coin",
    label: "Golden Coin",
    png: path.join(PACK_ROOT, "Currency", "Coin", "256px", "Golden Coin 2nd Outline 256px.png"),
    svgFn: svgGoldenCoin,
  },
  {
    key: "gift",
    label: "Red Gift",
    png: path.join(PACK_ROOT, "Item", "Gift", "256px", "Red Gift 2nd Outline 256px.png"),
    svgFn: svgRedGift,
  },
  {
    key: "rocket",
    label: "Rocket",
    png: path.join(PACK_ROOT, "Item", "Rocket", "256px", "Rocket 2nd Outline 256px.png"),
    svgFn: svgRocket,
  },
  {
    key: "magnet",
    label: "Magnet",
    png: path.join(PACK_ROOT, "Item", "Magnet", "256px", "Magnet 2nd Outline 256px.png"),
    svgFn: svgMagnet,
  },
  {
    key: "bomb",
    label: "Bomb",
    png: path.join(PACK_ROOT, "Item", "Bomb", "256px", "Bomb 1st Outline 256px.png"),
    svgFn: svgBomb,
  },
  {
    key: "key",
    label: "Golden Key",
    png: path.join(PACK_ROOT, "Item", "Key", "256px", "Golden Key 2nd Outline 256px.png"),
    svgFn: svgGoldenKey,
  },
  {
    key: "lock",
    label: "Padlock",
    png: path.join(PACK_ROOT, "Item", "Lock", "256px", "Lock 2nd Outline 256px.png"),
    svgFn: svgPadlock,
  },
];

async function main() {
  // Delete ONLY previous UGCBatch2_8Icons or UGCBatch2_Header on page 149:6272
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const toDelete = (page.children || [])
    .filter((c) => c.name === "UGCBatch2_8Icons" || c.name === "UGCBatch2_Header")
    .map((c) => c.id);
  if (toDelete.length) {
    await rpc("delete_nodes", { nodeIds: toDelete });
    console.log(`Deleted ${toDelete.length} previous UGCBatch2 node(s).`);
  }

  // Create clean dark text header at x: 48, y: 3360
  await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "TEXT",
        name: "UGCBatch2_Header",
        x: 48,
        y: 3360,
        characters: "UGC Batch 2 — 8 More 1:1 Sculpted Roblox Icons (Original PNG Top vs Editable Vector Bottom)",
        fontName: { family: "Inter", style: "Bold" },
        fontSize: 22,
        fills: "#1A1D29",
      },
    ],
  });

  // Create transparent frame UGCBatch2_8Icons at x: 48, y: 3404 (ZERO black background boxes!)
  const frameRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: "UGCBatch2_8Icons",
        x: 48,
        y: 3404,
        width: 2356,
        height: 580,
        fills: [],
        clipsContent: false,
      },
    ],
  });
  const frameId = frameRes.nodes[0].id;
  console.log("Created UGCBatch2_8Icons frame:", frameId);

  // Place each icon one at a time (fast per-icon RPC calls)
  for (let i = 0; i < ICONS.length; i++) {
    const it = ICONS[i];
    const ix = i * 300;
    const b64 = fs.readFileSync(it.png).toString("base64");

    // Top: Original 256px PNG
    await rpc("import_asset", {
      parentId: frameId,
      kind: "image",
      base64: b64,
      name: `RefPNG_${it.key}`,
      x: ix,
      y: 0,
      width: 256,
      height: 256,
      scaleMode: "FIT",
    });

    // Bottom: 1:1 Sculpted Editable SVG Vector
    await rpc("import_svg", {
      parentId: frameId,
      name: `Vec1to1_${it.key}`,
      x: ix,
      y: 280,
      width: 256,
      height: 256,
      svg: it.svgFn(),
    });

    // Clean dark label below
    await rpc("create_nodes", {
      parentId: frameId,
      nodes: [
        {
          type: "TEXT",
          name: `Label_${it.key}`,
          x: ix,
          y: 548,
          characters: it.label,
          fontName: { family: "Inter", style: "Bold" },
          fontSize: 16,
          fills: "#1E2233",
        },
      ],
    });
    console.log(`[${i + 1}/8] Placed ${it.label} at x=${ix}`);
  }

  // Export ugc_batch2_board.png (scale: 1)
  const exp = await rpc("export_image", { nodeId: frameId, format: "PNG", scale: 1 });
  const outPng = path.join(OUT_DIR, "ugc_batch2_board.png");
  const buf = Buffer.from(exp.base64, "base64");
  fs.writeFileSync(outPng, buf);
  console.log(`EXPORTED: ${outPng} (${Math.round(buf.length / 1024)} KB, ${exp.width}x${exp.height})`);
  console.log(`FRAME_ID=${frameId}`);
}

main().catch((err) => {
  console.error("FATAL:", err);
  process.exit(1);
});
