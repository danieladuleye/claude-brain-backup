const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
fs.mkdirSync(OUT_DIR, { recursive: true });

function rpc(tool, params) {
  return new Promise((resolve, reject) => {
    const body = JSON.stringify({ tool, params });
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
        timeout: 120000,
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

async function clearPage() {
  const info = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const ids = (info.children || []).map((c) => c.id);
  if (ids.length) {
    await rpc("delete_nodes", { nodeIds: ids });
    console.log(`Cleared ${ids.length} existing node(s) on page ${PAGE_ID}`);
  }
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
// ICON 1: Glossy 3D-Beveled Fantasy Rune Medallion (Agatha Richards 2Bup1qi4LvE)
// 1:1 recreation matching 2Bup1qi4LvE_final_medallion_closeup.png (430x430)
// ============================================================================
function buildMedallionBaseSvg() {
  // 430x430 coordinate system matching reference closeup proportions:
  // Back extruded 3D cylinder ellipse: cx=226, cy=219, rx=176, ry=177
  // Front outer beveled bezel circle:  cx=199, cy=205, r=172
  // Inner recessed bowl circle:        cx=199, cy=205, r=141 (rim width = 31px)
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <!-- 3D Extruded Back Ring metallic royal-blue to periwinkle gradient -->
    <linearGradient id="backRingGrad" x1="0.18" y1="0.06" x2="0.88" y2="0.92">
      <stop offset="0%" stop-color="#D9DEFA"/>
      <stop offset="22%" stop-color="#A5BFFA"/>
      <stop offset="48%" stop-color="#5880E8"/>
      <stop offset="72%" stop-color="#2D43C2"/>
      <stop offset="88%" stop-color="#3E49BE"/>
      <stop offset="100%" stop-color="#767DE8"/>
    </linearGradient>

    <!-- Secondary top-right specular sheen on the 3D back edge -->
    <radialGradient id="backEdgeHighlight" cx="0.82" cy="0.24" r="0.48">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.72"/>
      <stop offset="45%" stop-color="#A6C8FF" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#4A6CE0" stop-opacity="0"/>
    </radialGradient>

    <!-- Front Outer Bevel Rim: iridescent lavender-pink -> pearl white -> icy sky blue -->
    <linearGradient id="frontRimBase" x1="0.05" y1="0.30" x2="0.95" y2="0.82">
      <stop offset="0%" stop-color="#E2B2EC"/>
      <stop offset="24%" stop-color="#F7EEFC"/>
      <stop offset="44%" stop-color="#FFFFFF"/>
      <stop offset="68%" stop-color="#DDE6FB"/>
      <stop offset="88%" stop-color="#A3C7FB"/>
      <stop offset="100%" stop-color="#84AFF7"/>
    </linearGradient>

    <!-- Diagonal iridescence overlay across front rim (warm orchid top-left -> cool cyan bottom-right) -->
    <linearGradient id="frontRimAurora" x1="0.0" y1="0.45" x2="1.0" y2="0.55">
      <stop offset="0%" stop-color="#DB89E3" stop-opacity="0.55"/>
      <stop offset="30%" stop-color="#F1C7F5" stop-opacity="0.32"/>
      <stop offset="55%" stop-color="#FFFFFF" stop-opacity="0.15"/>
      <stop offset="80%" stop-color="#90BCFA" stop-opacity="0.40"/>
      <stop offset="100%" stop-color="#74A5F7" stop-opacity="0.58"/>
    </linearGradient>

    <!-- Outer metallic lip bevel shading (bright top arc, subtle cool shadow bottom-right) -->
    <linearGradient id="outerEdgeLip" x1="0.25" y1="0.0" x2="0.75" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.95"/>
      <stop offset="35%" stop-color="#E9DCF9" stop-opacity="0.35"/>
      <stop offset="72%" stop-color="#8A9CD8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#607AC9" stop-opacity="0.72"/>
    </linearGradient>

    <!-- Inner bright chrome step bevel bordering the recessed disc -->
    <linearGradient id="innerRimStep" x1="0.15" y1="0.10" x2="0.88" y2="0.90">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96"/>
      <stop offset="40%" stop-color="#EBDDFC" stop-opacity="0.88"/>
      <stop offset="75%" stop-color="#D7E6FE" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.95"/>
    </linearGradient>

    <!-- Recessed Center Bowl: deep plum-indigo top-right -> luminous glowing violet bottom-left -->
    <radialGradient id="bowlMainGrad" cx="0.24" cy="0.76" r="0.86" fx="0.20" fy="0.80">
      <stop offset="0%" stop-color="#B773F2"/>
      <stop offset="22%" stop-color="#8B43D4"/>
      <stop offset="48%" stop-color="#5B249B"/>
      <stop offset="76%" stop-color="#37146A"/>
      <stop offset="100%" stop-color="#220A47"/>
    </radialGradient>

    <!-- Secondary upper-left violet dome ambient bounce -->
    <radialGradient id="bowlTopLeftBounce" cx="0.22" cy="0.28" r="0.55">
      <stop offset="0%" stop-color="#AC8CE0" stop-opacity="0.55"/>
      <stop offset="55%" stop-color="#6B3FA8" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#2B0E54" stop-opacity="0"/>
    </radialGradient>

    <!-- Recessed concave shadow hugging top-right interior rim -->
    <radialGradient id="bowlCavityVignette" cx="0.44" cy="0.54" r="0.56">
      <stop offset="68%" stop-color="#19053A" stop-opacity="0"/>
      <stop offset="92%" stop-color="#19053A" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="#110229" stop-opacity="0.75"/>
    </radialGradient>

    <!-- Curved glossy dome reflection tucked inside upper-left of the glass bowl -->
    <radialGradient id="domeGlintGrad" cx="0.35" cy="0.22" r="0.65">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.72"/>
      <stop offset="48%" stop-color="#DFD2F2" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#B99AE6" stop-opacity="0"/>
    </radialGradient>

    <clipPath id="clipBackRing">
      <ellipse cx="226" cy="219" rx="176" ry="177"/>
    </clipPath>

    <clipPath id="clipFrontOuter">
      <circle cx="199" cy="205" r="172"/>
    </clipPath>

    <clipPath id="clipBowl">
      <circle cx="199" cy="205" r="141"/>
    </clipPath>

    <!-- Donut clip (outer r=172 minus inner r=141) using evenodd -->
    <clipPath id="clipDonut">
      <path fill-rule="evenodd" d="M 199 33 A 172 172 0 1 0 199 377 A 172 172 0 1 0 199 33 Z M 199 64 A 141 141 0 1 1 199 346 A 141 141 0 1 1 199 64 Z"/>
    </clipPath>

    <!-- Dual diagonal glass glare gradients -->
    <linearGradient id="glareWideGrad" x1="0.25" y1="0.0" x2="0.75" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.36"/>
      <stop offset="42%" stop-color="#F4ECFF" stop-opacity="0.20"/>
      <stop offset="78%" stop-color="#D9C5F5" stop-opacity="0.06"/>
      <stop offset="100%" stop-color="#B89CE0" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glareThinGrad" x1="0.25" y1="0.0" x2="0.75" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="55%" stop-color="#F2E8FF" stop-opacity="0.16"/>
      <stop offset="100%" stop-color="#C8B2E8" stop-opacity="0"/>
    </linearGradient>

    <!-- Subtle bright almond highlight inside top-left glass meniscus -->
    <linearGradient id="almondSpec" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.65"/>
      <stop offset="60%" stop-color="#FFFFFF" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
  </defs>

  <!-- 1. Extruded 3D Back Coin Cylinder -->
  <g id="back_ring">
    <ellipse cx="226" cy="219" rx="176" ry="177" fill="url(#backRingGrad)"/>
    <ellipse cx="226" cy="219" rx="176" ry="177" fill="url(#backEdgeHighlight)"/>
    <!-- Subtle weathered metallic scratches & grain arcs along exposed right 3D edge -->
    <g clip-path="url(#clipBackRing)" opacity="0.24" stroke="#E8F1FF" fill="none" stroke-linecap="round">
      <path d="M 358 128 C 369 144 377 166 382 188" stroke-width="1.6"/>
      <path d="M 372 174 C 378 186 386 192 396 194" stroke-width="1.2"/>
      <path d="M 380 185 C 384 198 383 214 378 228" stroke-width="1.0"/>
      <path d="M 366 254 C 358 278 345 300 328 318" stroke-width="1.3"/>
      <path d="M 338 92 C 352 104 364 118 372 134" stroke-width="2.0" opacity="0.7"/>
      <path d="M 390 198 C 392 216 389 235 383 252" stroke-width="1.4" opacity="0.6"/>
    </g>
    <!-- Soft dark contact shadow cast by front coin onto extruded back wall -->
    <circle cx="204" cy="210" r="175" fill="#130E45" opacity="0.46"/>
  </g>

  <!-- 2. Front Beveled Metallic Rim (Donut Base + Iridescent Wrap + Crisp Step Bevels) -->
  <g id="front_rim">
    <!-- Main beveled donut -->
    <path fill-rule="evenodd" d="M 199 33 A 172 172 0 1 0 199 377 A 172 172 0 1 0 199 33 Z M 199 64 A 141 141 0 1 1 199 346 A 141 141 0 1 1 199 64 Z" fill="url(#frontRimBase)"/>
    <path fill-rule="evenodd" d="M 199 33 A 172 172 0 1 0 199 377 A 172 172 0 1 0 199 33 Z M 199 64 A 141 141 0 1 1 199 346 A 141 141 0 1 1 199 64 Z" fill="url(#frontRimAurora)"/>

    <!-- Tactile brushed stone/metal subtle shading arcs inside donut -->
    <g clip-path="url(#clipDonut)">
      <!-- Bright pearl-white upper bevel band -->
      <circle cx="195" cy="196" r="168" fill="none" stroke="#FFFFFF" stroke-width="12" opacity="0.62"/>
      <!-- Soft rosy-lavender bottom-left bounce on bezel -->
      <circle cx="120" cy="235" r="118" fill="#E39CEB" opacity="0.28"/>
      <!-- Cool icy-blue bottom-right bounce on bezel -->
      <circle cx="298" cy="295" r="116" fill="#77B1FC" opacity="0.34"/>
      <!-- Fine silver hairline grain streaks around the bezel slope -->
      <circle cx="199" cy="205" r="161" fill="none" stroke="#FFFFFF" stroke-width="1.2" opacity="0.35" stroke-dasharray="18 11 7 14 25 9"/>
      <circle cx="199" cy="205" r="154" fill="none" stroke="#6E5D9B" stroke-width="1.1" opacity="0.16" stroke-dasharray="14 19 8 12"/>
      <circle cx="199" cy="205" r="149" fill="none" stroke="#FFFFFF" stroke-width="1.4" opacity="0.30" stroke-dasharray="22 15 10 18"/>
      <!-- Subtle dark chamfer groove separating outer bezel slope from inner chrome lip -->
      <circle cx="199" cy="205" r="146" fill="none" stroke="#6E6396" stroke-width="2.6" opacity="0.32"/>
      <!-- Bright crisp inner chrome lip ring -->
      <circle cx="199" cy="205" r="143.2" fill="none" stroke="url(#innerRimStep)" stroke-width="4.4"/>
    </g>

    <!-- Crisp outer metallic edge rim -->
    <circle cx="199" cy="205" r="171.2" fill="none" stroke="url(#outerEdgeLip)" stroke-width="2.2"/>
  </g>

  <!-- 3. Recessed Center Disc (Concave Gem Face) -->
  <g id="center_disc">
    <circle cx="199" cy="205" r="141" fill="url(#bowlMainGrad)"/>
    <circle cx="199" cy="205" r="141" fill="url(#bowlTopLeftBounce)"/>
    <circle cx="199" cy="205" r="141" fill="url(#bowlCavityVignette)"/>

    <!-- Inner glossy dome meniscus reflection (upper-left arc inside the bowl) -->
    <g clip-path="url(#clipBowl)">
      <path d="M 75 186 C 78 118 134 70 206 72 C 238 73 266 86 286 105 C 242 96 196 103 158 128 C 122 152 97 183 84 222 C 77 210 74 198 75 186 Z" fill="url(#domeGlintGrad)"/>
      <!-- Soft crisp almond specular blob at 10:30 inside glass dome -->
      <path d="M 104 128 C 117 109 144 95 167 93 C 173 92.5 174 99 167 103 C 149 112 128 126 113 141 C 107 146 99 136 104 128 Z" fill="url(#almondSpec)"/>
      <!-- Subtle glowing bottom-left violet rim bounce inside bowl -->
      <path d="M 72 246 C 95 304 150 342 212 340 C 166 332 121 301 94 252 Z" fill="#C78AF8" opacity="0.26"/>
    </g>
  </g>

  <!-- 4. Hand-Carved Tilted Square-Spiral Rune (Vector 265) -->
  <!-- Sculpted filled organic brushstroke polygon matching the exact 1:1 silhouette & tapered bottom tail -->
  <g id="carved_rune">
    <!-- Subtle carved shadow directly beneath rune -->
    <g transform="translate(3, 5)" opacity="0.48">
      <path fill="#18053B" d="
        M 258 263
        C 226 276 190 293 163 305
        C 158 307 154 305 152 299
        C 138 260 116 208 100 172
        C 97 166 100 160 107 157
        C 145 141 196 120 227 107
        C 234 104 240 108 243 114
        C 256 146 272 187 283 216
        C 286 223 282 229 275 232
        C 246 245 207 260 181 270
        C 174 273 169 270 167 264
        C 158 240 147 211 141 194
        C 139 188 142 183 148 181
        C 170 172 197 162 214 156
        C 220 154 224 157 226 162
        C 231 174 236 188 239 197
        C 240 201 238 205 234 207
        C 225 211 213 215 205 218
        C 201 219 198 217 197 213
        L 192 199
        L 198 197
        L 202 208
        C 209 205 219 201 226 198
        C 223 190 219 179 215 170
        C 200 176 177 185 160 192
        C 166 208 175 231 182 248
        C 204 239 238 225 262 215
        C 252 189 238 154 227 127
        C 199 138 154 157 122 171
        C 136 205 155 251 168 286
        C 196 276 232 264 257 259
        C 260 258.5 261 261.5 258 263 Z"/>
    </g>

    <!-- Main luminous carved lavender rune body -->
    <path fill="#EFE0FF" d="
      M 258 263
      C 226 276 190 293 163 305
      C 158 307 154 305 152 299
      C 138 260 116 208 100 172
      C 97 166 100 160 107 157
      C 145 141 196 120 227 107
      C 234 104 240 108 243 114
      C 256 146 272 187 283 216
      C 286 223 282 229 275 232
      C 246 245 207 260 181 270
      C 174 273 169 270 167 264
      C 158 240 147 211 141 194
      C 139 188 142 183 148 181
      C 170 172 197 162 214 156
      C 220 154 224 157 226 162
      C 231 174 236 188 239 197
      C 240 201 238 205 234 207
      C 225 211 213 215 205 218
      C 201 219 198 217 197 213
      L 192 199
      L 198 197
      L 202 208
      C 209 205 219 201 226 198
      C 223 190 219 179 215 170
      C 200 176 177 185 160 192
      C 166 208 175 231 182 248
      C 204 239 238 225 262 215
      C 252 189 238 154 227 127
      C 199 138 154 157 122 171
      C 136 205 155 251 168 286
      C 196 276 232 264 257 259
      C 260 258.5 261 261.5 258 263 Z"/>

    <!-- Inner bright white-lavender top highlight core along the carved rune -->
    <path fill="none" stroke="#FFFFFF" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" opacity="0.62"
      d="M 162 294 L 111 168 L 233 117 L 272 219 L 176 258 L 151 189 L 219 163 L 232 201 L 201 212"/>
  </g>

  <!-- 5. Dual Diagonal Glass Glare Streaks (clipped cleanly to outer front coin circle r=172) -->
  <g id="lights" clip-path="url(#clipFrontOuter)">
    <!-- Narrow sharp diagonal streak on the left -->
    <polygon points="44,90 58,82 176,294 162,302" fill="url(#glareThinGrad)"/>
    <!-- Wide soft crystal diagonal glare band beside it -->
    <polygon points="73,68 158,20 278,242 193,290" fill="url(#glareWideGrad)"/>
  </g>
</svg>`;
}

// ============================================================================
// ICON 2: Cel-Shaded Stylized Strawberry (Game Art Tales Ow2h6s11xjo)
// 1:1 recreation matching Ow2h6s11xjo_final_strawberry_closeup.png (430x430)
// ============================================================================
function buildStrawberrySvg() {
  // Proportions matching closeup (191x233 -> 288x352 centered inside 430x430)
  // Berry center X ~ 215, Berry top shoulder Y ~ 112, bottom tip Y ~ 384
  // Notice subtle natural organic asymmetry + double outline (White outer + Crimson berry / Dark Green leaf inner)
  const berryPath = "M 214 114 C 154 110 82 132 76 204 C 71 268 124 358 198 384 C 212 389 228 388 242 382 C 312 352 359 266 353 200 C 347 132 276 110 214 114 Z";
  const leftLeafPath = "M 206 154 C 194 134 190 112 175 103 C 158 94 136 105 123 125 C 110 145 113 169 135 181 C 157 193 188 189 204 172 Z";
  const rightLeafPath = "M 218 156 C 232 135 239 108 259 101 C 282 93 309 112 318 139 C 327 166 312 194 282 200 C 253 206 225 194 214 174 Z";
  const stemPath = "M 206 144 C 201 116 204 82 216 58 C 222 46 239 46 247 56 C 254 64 252 75 244 82 C 234 93 226 118 225 144 C 220 149 211 149 206 144 Z";

  // Helper to render one recessed golden seed with dark crimson socket + gradient amber body + inner cel-shadow + cream glint
  function seed(cx, cy, rx, ry, rotDeg) {
    return `
    <g transform="translate(${cx}, ${cy}) rotate(${rotDeg})">
      <!-- Outer recessed dark crimson dimple ring -->
      <ellipse cx="0.8" cy="1.8" rx="${(rx + 3.4).toFixed(1)}" ry="${(ry + 3.4).toFixed(1)}" fill="#8A0A33"/>
      <!-- Warm amber seed body -->
      <ellipse cx="0" cy="0" rx="${rx}" ry="${ry}" fill="url(#seedBodyGrad)"/>
      <!-- Hard bottom-right cel-shadow crescent inside seed (matches Inner Shadow Y:4 Blur:0) -->
      <path d="M ${(-rx * 0.88).toFixed(1)} ${(ry * 0.25).toFixed(1)} A ${rx} ${ry} 0 0 0 ${(rx * 0.90).toFixed(1)} ${(-ry * 0.10).toFixed(1)} C ${(rx * 0.65).toFixed(1)} ${(ry * 0.65).toFixed(1)} ${(-rx * 0.45).toFixed(1)} ${(ry * 0.78).toFixed(1)} ${(-rx * 0.88).toFixed(1)} ${(ry * 0.25).toFixed(1)} Z" fill="#E07119" opacity="0.88"/>
      <!-- Crisp bright cream-yellow specular glint dot at top-left -->
      <ellipse cx="${(-rx * 0.24).toFixed(1)}" cy="${(-ry * 0.30).toFixed(1)}" rx="${(rx * 0.34).toFixed(1)}" ry="${(ry * 0.32).toFixed(1)}" fill="#FFF49E"/>
    </g>`;
  }

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <clipPath id="clipBerry">
      <path d="${berryPath}"/>
    </clipPath>
    <clipPath id="clipLeftLeaf">
      <path d="${leftLeafPath}"/>
    </clipPath>
    <clipPath id="clipRightLeaf">
      <path d="${rightLeafPath}"/>
    </clipPath>
    <clipPath id="clipStem">
      <path d="${stemPath}"/>
    </clipPath>

    <linearGradient id="seedBodyGrad" x1="0.3" y1="0.0" x2="0.7" y2="1.0">
      <stop offset="0%" stop-color="#FFD24C"/>
      <stop offset="55%" stop-color="#FBA62E"/>
      <stop offset="100%" stop-color="#EB7A1D"/>
    </linearGradient>

    <linearGradient id="berryBaseGrad" x1="0.2" y1="0.1" x2="0.85" y2="0.9">
      <stop offset="0%" stop-color="#DF1957"/>
      <stop offset="65%" stop-color="#D4134E"/>
      <stop offset="100%" stop-color="#C41046"/>
    </linearGradient>
  </defs>

  <!-- 1. Outer Pure White Sticker Outline (Union of Berry + Leaves + Stem, thick rounded stroke) -->
  <g id="sticker_white_outline" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
    <path d="${berryPath}"/>
    <path d="${leftLeafPath}"/>
    <path d="${rightLeafPath}"/>
    <path d="${stemPath}"/>
  </g>

  <!-- 2. Inner Harmonized Colored Outlines (Deep Wine for Berry, Deep Forest Green for Leaves & Stem) -->
  <g id="colored_inner_outline">
    <path d="${berryPath}" fill="#6F0928" stroke="#6F0928" stroke-width="11" stroke-linejoin="round"/>
    <path d="${leftLeafPath}" fill="#2E7A14" stroke="#2E7A14" stroke-width="10" stroke-linejoin="round"/>
    <path d="${rightLeafPath}" fill="#2E7A14" stroke="#2E7A14" stroke-width="10" stroke-linejoin="round"/>
    <path d="${stemPath}" fill="#2B7214" stroke="#2B7214" stroke-width="9" stroke-linejoin="round"/>
  </g>

  <!-- 3. Sculpted Berry Body with Exact 4-Band Cel-Shading -->
  <g id="berry_body" clip-path="url(#clipBerry)">
    <!-- Base Vibrant Crimson -->
    <path d="${berryPath}" fill="url(#berryBaseGrad)"/>

    <!-- Deep Right-and-Bottom Shadow Crescent (#9B0B39) hugging right cheek & lower belly -->
    <path d="M 294 114 C 338 148 340 228 296 294 C 258 350 198 370 142 356 C 172 386 226 396 276 372 C 338 340 368 256 360 190 C 354 140 326 116 294 114 Z" fill="#9B0B39"/>

    <!-- Bright Candy-Pink Left-and-Bottom Reflected Rim Light Crescent (#F56CB8) -->
    <!-- Notice in closeup: hugs the ENTIRE left curve AND sweeps gracefully underneath the bottom tip! -->
    <path d="M 142 122 C 98 146 92 214 114 274 C 138 338 188 372 246 373 C 266 373 284 366 296 356 C 272 384 232 396 192 389 C 118 375 68 274 72 198 C 75 152 104 128 142 122 Z" fill="#F56CB8"/>

    <!-- Subtle Contact Shadow Cast Directly Beneath Calyx Leaves -->
    <path d="M 110 156 C 134 198 178 202 208 184 C 228 210 278 216 320 194 C 330 184 334 166 328 152 L 116 142 Z" fill="#9B0B39" opacity="0.62"/>
  </g>

  <!-- 4. Eight Staggered Recessed Golden Seeds (Exact positions from closeup!) -->
  <g id="seeds">
    <!-- Top row (3 seeds) -->
    ${seed(104, 212, 10.5, 13.5, 14)}
    ${seed(205, 218, 11.5, 15.0, 4)}
    ${seed(324, 212, 10.5, 13.5, -15)}
    <!-- Mid row (2 seeds) -->
    ${seed(156, 256, 11.5, 14.5, 10)}
    ${seed(274, 244, 11.0, 14.5, -8)}
    <!-- Bottom row (3 seeds) -->
    ${seed(144, 320, 11.5, 14.5, -18)}
    ${seed(216, 306, 12.0, 15.5, 2)}
    ${seed(279, 324, 11.5, 14.5, 16)}
  </g>

  <!-- 5. Plump Bilobed Calyx Leaves (Left & Right) -->
  <g id="calyx_leaves">
    <!-- Left Leaf -->
    <path d="${leftLeafPath}" fill="#6AD418"/>
    <g clip-path="url(#clipLeftLeaf)">
      <!-- Lower curved leaf shadow band -->
      <path d="M 112 156 C 128 178 166 184 204 166 L 210 198 L 112 198 Z" fill="#46A610"/>
      <!-- Glossy chartreuse-yellow inner highlight oval -->
      <ellipse cx="164" cy="144" rx="22" ry="15" transform="rotate(-22 164 144)" fill="#B6EE14"/>
    </g>
    <path d="${leftLeafPath}" fill="none" stroke="#3C9110" stroke-width="3.5" stroke-linejoin="round"/>

    <!-- Right Leaf (slightly larger & overlapping in front) -->
    <path d="${rightLeafPath}" fill="#6AD418"/>
    <g clip-path="url(#clipRightLeaf)">
      <!-- Lower curved leaf shadow band -->
      <path d="M 212 166 C 242 192 292 194 322 166 L 326 210 L 210 210 Z" fill="#46A610"/>
      <!-- Glossy chartreuse-yellow inner highlight oval -->
      <ellipse cx="268" cy="152" rx="25" ry="17" transform="rotate(20 268 152)" fill="#B6EE14"/>
    </g>
    <path d="${rightLeafPath}" fill="none" stroke="#3C9110" stroke-width="3.5" stroke-linejoin="round"/>
  </g>

  <!-- 6. Curved Tapered Stem (Dark forest-green left shade, lime right side, bright flat bevel cut top) -->
  <g id="stem">
    <path d="${stemPath}" fill="#53B818"/>
    <g clip-path="url(#clipStem)">
      <!-- Left darker forest-green side of curved stem -->
      <path d="M 200 54 C 216 62 224 74 222 92 C 218 112 217 132 218 150 L 194 150 L 194 54 Z" fill="#2A7A1B"/>
    </g>
    <!-- Angled bright cut top face of the stem -->
    <ellipse cx="232" cy="63" rx="18" ry="10.5" transform="rotate(28 232 63)" fill="#7FE218" stroke="#45A212" stroke-width="2.6"/>
  </g>
</svg>`;
}

// ============================================================================
// ICON 3: Cel-Shaded Star Potion Bottle (Game Art Tales Ow2h6s11xjo)
// 1:1 recreation matching Ow2h6s11xjo_final_potion_closeup.png (430x430)
// ============================================================================
function buildStarPotionSvg() {
  // Entire bottle tilted -16 deg counter-clockwise around center (218, 224)
  // Plump round flask bulb (cx=218, cy=252, r=114) + short flared neck + thick rounded white glass lip
  // + tapered warm wooden cork poking out above lip (with bottom half visible through glass neck!)
  // + big pillowy rounded 5-point star with sunlit-cream -> mango -> fiery-orange gradient + white glints!
  const flaskBodyPath = "M 183 128 L 253 128 L 251 154 C 296 168 330 209 330 258 C 330 320 280 370 218 370 C 156 370 106 320 106 258 C 106 209 140 168 185 154 Z";
  const lipOuterPath = "M 166 122 C 166 106 270 106 270 122 C 270 137 254 143 218 143 C 182 143 166 137 166 122 Z";
  // Soft plump rounded 5-point star centered at (218, 260), radius ~82
  const starPath = "M 218 184 C 228 184 238 214 246 220 C 254 226 286 226 290 236 C 294 246 270 266 267 276 C 264 286 274 316 265 322 C 256 328 228 311 218 311 C 208 311 180 328 171 322 C 162 316 172 286 169 276 C 166 266 142 246 146 236 C 150 226 182 226 190 220 C 198 214 208 184 218 184 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <clipPath id="clipFlask">
      <path d="${flaskBodyPath}"/>
    </clipPath>

    <!-- Iridescent potion liquid: olive-gold neck & top-left -> chartreuse -> glowing aqua-turquoise bottom-right -->
    <linearGradient id="potionLiquidGrad" x1="0.16" y1="0.06" x2="0.86" y2="0.94">
      <stop offset="0%" stop-color="#B8B631"/>
      <stop offset="22%" stop-color="#CBC93C"/>
      <stop offset="48%" stop-color="#B0CF4B"/>
      <stop offset="76%" stop-color="#4ACBA2"/>
      <stop offset="100%" stop-color="#1AB79F"/>
    </linearGradient>

    <!-- Luminous inner core glow inside liquid -->
    <radialGradient id="liquidInnerGlow" cx="0.48" cy="0.48" r="0.52">
      <stop offset="0%" stop-color="#FFF282" stop-opacity="0.65"/>
      <stop offset="55%" stop-color="#D7D956" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#1EA48D" stop-opacity="0"/>
    </radialGradient>

    <!-- Thick glass inner edge shading -->
    <radialGradient id="glassEdgeDepth" cx="0.48" cy="0.50" r="0.52">
      <stop offset="74%" stop-color="#305020" stop-opacity="0"/>
      <stop offset="93%" stop-color="#356648" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#224E42" stop-opacity="0.52"/>
    </radialGradient>

    <!-- Plump Glowing Star vertical gradient: sunlit butter-cream -> bright mango -> fiery orange-red -->
    <linearGradient id="starGrad" x1="0.42" y1="0.06" x2="0.58" y2="0.96">
      <stop offset="0%" stop-color="#FFF9C9"/>
      <stop offset="30%" stop-color="#FFE275"/>
      <stop offset="58%" stop-color="#FFA51F"/>
      <stop offset="84%" stop-color="#F66B19"/>
      <stop offset="100%" stop-color="#E84917"/>
    </linearGradient>

    <!-- Soft golden aura behind star -->
    <radialGradient id="starAura" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#FFF3A0" stop-opacity="0.72"/>
      <stop offset="60%" stop-color="#FFC240" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#FFA020" stop-opacity="0"/>
    </radialGradient>

    <!-- Tapered wooden cork cylinder gradient -->
    <linearGradient id="corkSideGrad" x1="0.0" y1="0.5" x2="1.0" y2="0.5">
      <stop offset="0%" stop-color="#7B3309"/>
      <stop offset="28%" stop-color="#B85610"/>
      <stop offset="68%" stop-color="#DA741C"/>
      <stop offset="92%" stop-color="#B9540E"/>
      <stop offset="100%" stop-color="#87380A"/>
    </linearGradient>

    <linearGradient id="corkTopGrad" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#F2AA52"/>
      <stop offset="60%" stop-color="#DF8328"/>
      <stop offset="100%" stop-color="#C66616"/>
    </linearGradient>
  </defs>

  <!-- Whole tilted potion bottle group (-16 deg counter-clockwise) -->
  <g transform="rotate(-16 218 228)">
    <!-- 1. Pure White Sticker Outline wrapping glass bulb, neck, and lip collar (NOT cork top!) -->
    <g id="bottle_white_sticker" fill="#FFFFFF" stroke="#FFFFFF" stroke-width="24" stroke-linejoin="round" stroke-linecap="round">
      <path d="${flaskBodyPath}"/>
      <path d="${lipOuterPath}"/>
    </g>

    <!-- 2. Translucent Glass & Potion Liquid Interior -->
    <g id="flask_interior" clip-path="url(#clipFlask)">
      <!-- Main Olive-Gold to Aqua-Turquoise Magical Liquid -->
      <path d="${flaskBodyPath}" fill="url(#potionLiquidGrad)"/>
      <circle cx="218" cy="256" r="118" fill="url(#liquidInnerGlow)"/>
      <circle cx="218" cy="258" r="114" fill="url(#glassEdgeDepth)"/>

      <!-- Bottom half of cork visible through translucent yellow neck glass! -->
      <polygon points="189,122 247,122 243,159 193,159" fill="#8C4810" opacity="0.72"/>
      <ellipse cx="218" cy="159" rx="25" ry="6" fill="#7D3E0D" opacity="0.62"/>
      <!-- Soft neck meniscus shading -->
      <path d="M 183 128 L 253 128 L 252 146 C 234 152 202 152 184 146 Z" fill="#8F7D1E" opacity="0.28"/>

      <!-- Luminous warm halo behind floating star -->
      <circle cx="218" cy="260" r="88" fill="url(#starAura)"/>

      <!-- Soft glass inner rim light along left wall -->
      <path d="M 122 230 C 115 268 128 312 160 338 C 141 312 132 274 136 238 C 138 224 125 218 122 230 Z" fill="#FFFFFF" opacity="0.34"/>
      <!-- Subtle turquoise rim bounce along lower-right glass curve -->
      <path d="M 296 318 C 276 346 242 360 206 358 C 244 352 276 334 296 306 Z" fill="#9AFCE8" opacity="0.35"/>

      <!-- 3. Big Pillowy Glowing 5-Point Star Floating Inside -->
      <g id="floating_star">
        <!-- Soft cream-yellow rim glow -->
        <path d="${starPath}" fill="url(#starGrad)" stroke="#FFF0AE" stroke-width="6.5" stroke-linejoin="round"/>
        <!-- Subtle top-left sunlit highlight inside the star -->
        <path d="M 218 193 C 223 193 230 214 236 220 C 222 224 202 238 188 250 C 176 244 159 242 158 237 C 161 232 186 230 194 224 C 202 218 211 193 218 193 Z" fill="#FFFFFF" opacity="0.42"/>
        <!-- Tiny floating glowing magic sparkles / bubbles inside & around star -->
        <circle cx="195" cy="238" r="6.2" fill="#FFFFFF" opacity="0.72"/>
        <circle cx="222" cy="285" r="4.8" fill="#FFFBE0" opacity="0.90"/>
        <circle cx="246" cy="250" r="3.4" fill="#FFFFFF" opacity="0.82"/>
        <circle cx="204" cy="266" r="2.6" fill="#FFFFFF" opacity="0.65"/>
      </g>

      <!-- 4. Hero Juicy Curved White Glass Specular Highlight (Upper-Right Shoulder) -->
      <path d="M 232 174 C 254 166 292 184 307 208 C 313 217 303 227 292 220 C 275 209 252 199 233 196 C 222 194 221 178 232 174 Z" fill="#FFFFFF" opacity="0.94"/>
      <!-- Secondary tiny glass glint dot right below main specular bean -->
      <ellipse cx="310" cy="233" rx="6.5" ry="10.5" transform="rotate(-14 310 233)" fill="#FFFFFF" opacity="0.65"/>
      <!-- Soft upper-left translucent glass dome reflection -->
      <path d="M 148 196 C 160 182 178 173 194 171 C 199 170 199 178 193 181 C 178 188 164 198 154 210 C 149 216 143 203 148 196 Z" fill="#FFFFFF" opacity="0.38"/>
    </g>

    <!-- 5. Glass Bottle Lip Collar & Dark Recessed Neck Hole -->
    <g id="bottle_lip">
      <!-- Crisp white thick glass lip ring -->
      <path d="${lipOuterPath}" fill="#FFFFFF"/>
      <!-- Subtle olive-gray inner underside shading on glass lip -->
      <path d="M 172 126 C 178 137 258 137 264 126 C 254 140 182 140 172 126 Z" fill="#B7BC88" opacity="0.60"/>
      <!-- Dark recessed neck mouth opening surrounding the cork -->
      <ellipse cx="218" cy="119" rx="35" ry="10.5" fill="#4E2108"/>
    </g>

    <!-- 6. Tapered Wooden Cork Stopper -->
    <g id="wooden_cork">
      <!-- Main cork cylinder body -->
      <path d="M 183 73 L 253 73 L 246 119 C 246 125 190 125 190 119 Z" fill="url(#corkSideGrad)"/>
      <!-- Subtle vertical wood-grain streaks on cork -->
      <path d="M 203 82 L 205 117" stroke="#6E2B07" stroke-width="2.5" stroke-linecap="round" opacity="0.35"/>
      <path d="M 228 84 L 226 116" stroke="#F09E46" stroke-width="2.2" stroke-linecap="round" opacity="0.38"/>
      <circle cx="215" cy="98" r="2.2" fill="#702D07" opacity="0.45"/>
      <circle cx="236" cy="104" r="1.8" fill="#702D07" opacity="0.40"/>
      <!-- Bright oval cork top face -->
      <ellipse cx="218" cy="73" rx="35" ry="10.5" fill="url(#corkTopGrad)" stroke="#B0520E" stroke-width="1.6"/>
      <!-- Tiny cork top pore details -->
      <ellipse cx="206" cy="73" rx="3.4" ry="1.4" fill="#9A440B" opacity="0.50"/>
      <ellipse cx="229" cy="75" rx="2.6" ry="1.1" fill="#9A440B" opacity="0.45"/>
      <ellipse cx="220" cy="70" rx="2.2" ry="1.0" fill="#FFE0A6" opacity="0.55"/>
    </g>
  </g>
</svg>`;
}

async function main() {
  await clearPage();

  // Create Master Showcase Frame containing all 3 1:1 Vector Icon Cards
  const boardRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: "Vector Icon 1:1 Tutorial Replications (Set 1 — V1)",
        x: 0,
        y: 0,
        width: 1500,
        height: 620,
        fills: "#12131A",
        cornerRadius: 24,
        clipsContent: false,
        children: [
          {
            type: "TEXT",
            name: "BoardTitle",
            x: 48,
            y: 28,
            characters: "1:1 PRO FIGMA VECTOR TUTORIAL REPLICATIONS — PASS V1",
            fontName: { family: "Montserrat", style: "ExtraBold" },
            fontSize: 24,
            fills: "#FFFFFF",
          },
          {
            type: "TEXT",
            name: "BoardSub",
            x: 48,
            y: 60,
            characters: "Replicated frame-by-frame from Agatha Richards (2Bup1qi4LvE) & Game Art Tales (Ow2h6s11xjo) — Sculpted Bézier paths + Native Figma Shadows & Blurs",
            fontName: { family: "Inter", style: "Medium" },
            fontSize: 13,
            fills: "#9AA0B8",
          },
          // Card 1: Medallion (430x430 matching closeup!)
          {
            type: "FRAME",
            name: "Icon1_FantasyRuneMedallion",
            x: 48,
            y: 104,
            width: 430,
            height: 430,
            fills: "#0B0713",
            cornerRadius: 18,
            clipsContent: true,
          },
          {
            type: "TEXT",
            name: "Label1",
            x: 48,
            y: 550,
            characters: "1. Glossy 3D Rune Medallion (2Bup1qi4LvE)",
            fontName: { family: "Montserrat", style: "Bold" },
            fontSize: 15,
            fills: "#E8DCFF",
          },
          // Card 2: Strawberry (430x430 matching closeup!)
          {
            type: "FRAME",
            name: "Icon2_StylizedStrawberry",
            x: 534,
            y: 104,
            width: 430,
            height: 430,
            fills: "#1E1E1E",
            cornerRadius: 18,
            clipsContent: true,
          },
          {
            type: "TEXT",
            name: "Label2",
            x: 534,
            y: 550,
            characters: "2. Cel-Shaded Strawberry (Ow2h6s11xjo)",
            fontName: { family: "Montserrat", style: "Bold" },
            fontSize: 15,
            fills: "#FFD0DF",
          },
          // Card 3: Star Potion Bottle (430x430 matching closeup!)
          {
            type: "FRAME",
            name: "Icon3_StarPotionBottle",
            x: 1020,
            y: 104,
            width: 430,
            height: 430,
            fills: "#1E1E1E",
            cornerRadius: 18,
            clipsContent: true,
            children: [
              // Native Figma soft blurred ground shadow underneath potion bottle
              {
                type: "ELLIPSE",
                name: "GroundShadow",
                x: 112,
                y: 356,
                width: 210,
                height: 36,
                fills: "#080A0C88",
                effects: [{ type: "LAYER_BLUR", radius: 22 }],
              },
            ],
          },
          {
            type: "TEXT",
            name: "Label3",
            x: 1020,
            y: 550,
            characters: "3. Cel-Shaded Star Potion (Ow2h6s11xjo)",
            fontName: { family: "Montserrat", style: "Bold" },
            fontSize: 15,
            fills: "#B9F8E8",
          },
        ],
      },
    ],
  });

  if (boardRes.warnings && boardRes.warnings.length) {
    console.log("Board warnings:", boardRes.warnings);
  }

  const boardId = boardRes.nodes[0].id;
  const boardTree = await rpc("get_node", { nodeId: boardId, depth: 2 });
  const card1 = boardTree.children.find((n) => n.name === "Icon1_FantasyRuneMedallion").id;
  const card2 = boardTree.children.find((n) => n.name === "Icon2_StylizedStrawberry").id;
  const card3 = boardTree.children.find((n) => n.name === "Icon3_StarPotionBottle").id;

  // Import sculpted SVG vector art directly into each card as editable Figma vector layers
  const m1 = await rpc("import_svg", {
    parentId: card1,
    name: "Medallion_Vectors",
    x: 0,
    y: 0,
    width: 430,
    height: 430,
    svg: buildMedallionBaseSvg(),
  });
  console.log("Imported Medallion:", m1.nodeId || (m1.nodes && m1.nodes[0] && m1.nodes[0].id));

  // Add native Figma soft lavender bloom & recessed bevel shadows on top of Medallion!
  await rpc("create_nodes", {
    parentId: card1,
    nodes: [
      {
        type: "ELLIPSE",
        name: "Native_SoftLowerLeftGlow",
        x: 68,
        y: 230,
        width: 110,
        height: 92,
        fills: "#C78AFF44",
        blendMode: "SCREEN",
        effects: [{ type: "LAYER_BLUR", radius: 28 }],
      },
      {
        type: "ELLIPSE",
        name: "Native_TopRimSpecularBloom",
        x: 132,
        y: 28,
        width: 134,
        height: 22,
        fills: "#FFFFFF55",
        blendMode: "SCREEN",
        effects: [{ type: "LAYER_BLUR", radius: 14 }],
      },
    ],
  });

  const m2 = await rpc("import_svg", {
    parentId: card2,
    name: "Strawberry_Vectors",
    x: 0,
    y: 0,
    width: 430,
    height: 430,
    svg: buildStrawberrySvg(),
  });
  console.log("Imported Strawberry:", m2.nodeId || (m2.nodes && m2.nodes[0] && m2.nodes[0].id));

  const m3 = await rpc("import_svg", {
    parentId: card3,
    name: "StarPotion_Vectors",
    x: 0,
    y: 0,
    width: 430,
    height: 430,
    svg: buildStarPotionSvg(),
  });
  console.log("Imported StarPotion:", m3.nodeId || (m3.nodes && m3.nodes[0] && m3.nodes[0].id));

  // Add native Figma luminous glass bloom inside Star Potion!
  await rpc("create_nodes", {
    parentId: card3,
    nodes: [
      {
        type: "ELLIPSE",
        name: "Native_StarMagicBloom",
        x: 158,
        y: 194,
        width: 118,
        height: 118,
        fills: "#FFF5A848",
        blendMode: "SCREEN",
        effects: [{ type: "LAYER_BLUR", radius: 26 }],
      },
    ],
  });

  // Zoom Daniel's live Figma viewport cleanly onto the new Vector Showcase!
  await rpc("set_selection", { nodeIds: [boardId], scrollTo: true });

  // Export all 3 individual icons + full board for ruthless side-by-side comparison!
  await saveExport(card1, "v1_icon1_medallion.png", 2);
  await saveExport(card2, "v1_icon2_strawberry.png", 2);
  await saveExport(card3, "v1_icon3_potion.png", 2);
  await saveExport(boardId, "v1_board_set1.png", 1);

  console.log("ALL_SET1_V1_DONE", JSON.stringify({ boardId, card1, card2, card3 }));
}

main().catch((err) => {
  console.error("FATAL:", err);
  process.exit(1);
});
