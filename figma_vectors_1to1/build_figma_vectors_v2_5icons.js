const http = require("http");
const fs = require("fs");
const path = require("path");

const PAGE_ID = "149:6272";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const REF_SET1 = "C:\\Users\\Eriol\\.gemini\\antigravity\\brain\\bd045711-cdcd-4f94-99e0-0d0cef27883b\\scratch\\vector_hunt\\set1\\closeups";
const REF_SET2 = "C:\\Users\\Eriol\\.gemini\\antigravity\\brain\\bd045711-cdcd-4f94-99e0-0d0cef27883b\\scratch\\vector_hunt\\set2";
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

async function clearPreviousBoard() {
  const info = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const ids = (info.children || [])
    .filter((c) => c.name.includes("1:1 Pro Figma Vector Icon Mastery") || c.name.includes("Vector Icon 1:1 Tutorial Replications"))
    .map((c) => c.id);
  if (ids.length) {
    await rpc("delete_nodes", { nodeIds: ids });
    console.log(`Cleared ${ids.length} old Board 1 node(s) on page ${PAGE_ID}`);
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

async function importRefImage(parentId, filePath, name, x, y, w, h) {
  const b64 = fs.readFileSync(filePath).toString("base64");
  return rpc("import_asset", {
    parentId,
    kind: "image",
    base64: b64,
    name,
    x,
    y,
    width: w,
    height: h,
    scaleMode: "FIT",
  });
}

// ============================================================================
// ICON 1 (V2 POLISHED): Glossy 3D-Beveled Fantasy Rune Medallion (2Bup1qi4LvE)
// Fixed V1 flaws:
//  - Removed unblurred top grey pill & hard bezel circle seam!
//  - Seamless iridescent radial+linear bezel gradient (rose-lavender -> pearl -> icy-blue)
//  - Softer unified glowing lavender hand-carved rune (removed harsh double inner stroke)
// ============================================================================
function buildMedallionV2Svg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="backRingGrad" x1="0.18" y1="0.06" x2="0.88" y2="0.92">
      <stop offset="0%" stop-color="#DCE1FA"/>
      <stop offset="22%" stop-color="#A6C1FA"/>
      <stop offset="48%" stop-color="#5882EB"/>
      <stop offset="72%" stop-color="#2D43C4"/>
      <stop offset="88%" stop-color="#3F4AC0"/>
      <stop offset="100%" stop-color="#767EEB"/>
    </linearGradient>
    <radialGradient id="backEdgeHighlight" cx="0.82" cy="0.24" r="0.48">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.72"/>
      <stop offset="45%" stop-color="#A6C8FF" stop-opacity="0.28"/>
      <stop offset="100%" stop-color="#4A6CE0" stop-opacity="0"/>
    </radialGradient>

    <!-- Seamless iridescent metallic front bezel (zero hard circle edges!) -->
    <linearGradient id="frontRimBase" x1="0.04" y1="0.34" x2="0.94" y2="0.80">
      <stop offset="0%" stop-color="#DEA8EA"/>
      <stop offset="20%" stop-color="#F2D7F8"/>
      <stop offset="42%" stop-color="#FFFFFF"/>
      <stop offset="66%" stop-color="#E0E8FC"/>
      <stop offset="86%" stop-color="#A5C9FC"/>
      <stop offset="100%" stop-color="#84B1F8"/>
    </linearGradient>
    <radialGradient id="rimPinkWarmth" cx="0.14" cy="0.52" r="0.56">
      <stop offset="0%" stop-color="#E08CE8" stop-opacity="0.52"/>
      <stop offset="55%" stop-color="#EAC2F5" stop-opacity="0.20"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rimCyanCool" cx="0.84" cy="0.78" r="0.54">
      <stop offset="0%" stop-color="#79B2FD" stop-opacity="0.55"/>
      <stop offset="55%" stop-color="#B0D1FE" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="rimTopPearl" cx="0.46" cy="0.08" r="0.42">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.85"/>
      <stop offset="60%" stop-color="#F9F4FF" stop-opacity="0.25"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </radialGradient>

    <linearGradient id="outerEdgeLip" x1="0.25" y1="0.0" x2="0.75" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.95"/>
      <stop offset="35%" stop-color="#E9DCF9" stop-opacity="0.35"/>
      <stop offset="72%" stop-color="#8A9CD8" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#607AC9" stop-opacity="0.72"/>
    </linearGradient>
    <linearGradient id="innerRimStep" x1="0.15" y1="0.10" x2="0.88" y2="0.90">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.96"/>
      <stop offset="40%" stop-color="#EBDDFC" stop-opacity="0.88"/>
      <stop offset="75%" stop-color="#D7E6FE" stop-opacity="0.92"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0.95"/>
    </linearGradient>

    <radialGradient id="bowlMainGrad" cx="0.24" cy="0.76" r="0.86" fx="0.20" fy="0.80">
      <stop offset="0%" stop-color="#BF7CF7"/>
      <stop offset="22%" stop-color="#8F46D9"/>
      <stop offset="48%" stop-color="#5B249B"/>
      <stop offset="76%" stop-color="#37146A"/>
      <stop offset="100%" stop-color="#220A47"/>
    </radialGradient>
    <radialGradient id="bowlTopLeftBounce" cx="0.22" cy="0.28" r="0.55">
      <stop offset="0%" stop-color="#B191E6" stop-opacity="0.55"/>
      <stop offset="55%" stop-color="#6B3FA8" stop-opacity="0.18"/>
      <stop offset="100%" stop-color="#2B0E54" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="bowlCavityVignette" cx="0.44" cy="0.54" r="0.56">
      <stop offset="68%" stop-color="#19053A" stop-opacity="0"/>
      <stop offset="92%" stop-color="#19053A" stop-opacity="0.42"/>
      <stop offset="100%" stop-color="#110229" stop-opacity="0.75"/>
    </radialGradient>
    <radialGradient id="domeGlintGrad" cx="0.35" cy="0.22" r="0.65">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.70"/>
      <stop offset="48%" stop-color="#DFD2F2" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#B99AE6" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="almondSpec" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.65"/>
      <stop offset="60%" stop-color="#FFFFFF" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#FFFFFF" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="runeGrad" x1="0.2" y1="0.1" x2="0.8" y2="0.9">
      <stop offset="0%" stop-color="#F6EBFF"/>
      <stop offset="55%" stop-color="#ECD8FF"/>
      <stop offset="100%" stop-color="#E2C7FC"/>
    </linearGradient>
    <linearGradient id="glareWideGrad" x1="0.25" y1="0.0" x2="0.75" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.34"/>
      <stop offset="42%" stop-color="#F4ECFF" stop-opacity="0.18"/>
      <stop offset="78%" stop-color="#D9C5F5" stop-opacity="0.05"/>
      <stop offset="100%" stop-color="#B89CE0" stop-opacity="0"/>
    </linearGradient>
    <linearGradient id="glareThinGrad" x1="0.25" y1="0.0" x2="0.75" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF" stop-opacity="0.32"/>
      <stop offset="55%" stop-color="#F2E8FF" stop-opacity="0.14"/>
      <stop offset="100%" stop-color="#C8B2E8" stop-opacity="0"/>
    </linearGradient>

    <clipPath id="clipBackRing"><ellipse cx="226" cy="219" rx="176" ry="177"/></clipPath>
    <clipPath id="clipFrontOuter"><circle cx="199" cy="205" r="172"/></clipPath>
    <clipPath id="clipBowl"><circle cx="199" cy="205" r="141"/></clipPath>
    <clipPath id="clipDonut">
      <path fill-rule="evenodd" d="M 199 33 A 172 172 0 1 0 199 377 A 172 172 0 1 0 199 33 Z M 199 64 A 141 141 0 1 1 199 346 A 141 141 0 1 1 199 64 Z"/>
    </clipPath>
  </defs>

  <g id="back_ring">
    <ellipse cx="226" cy="219" rx="176" ry="177" fill="url(#backRingGrad)"/>
    <ellipse cx="226" cy="219" rx="176" ry="177" fill="url(#backEdgeHighlight)"/>
    <g clip-path="url(#clipBackRing)" opacity="0.24" stroke="#E8F1FF" fill="none" stroke-linecap="round">
      <path d="M 358 128 C 369 144 377 166 382 188" stroke-width="1.6"/>
      <path d="M 372 174 C 378 186 386 192 396 194" stroke-width="1.2"/>
      <path d="M 380 185 C 384 198 383 214 378 228" stroke-width="1.0"/>
      <path d="M 366 254 C 358 278 345 300 328 318" stroke-width="1.3"/>
      <path d="M 338 92 C 352 104 364 118 372 134" stroke-width="2.0" opacity="0.7"/>
    </g>
    <circle cx="204" cy="210" r="175" fill="#130E45" opacity="0.46"/>
  </g>

  <g id="front_rim">
    <path fill-rule="evenodd" d="M 199 33 A 172 172 0 1 0 199 377 A 172 172 0 1 0 199 33 Z M 199 64 A 141 141 0 1 1 199 346 A 141 141 0 1 1 199 64 Z" fill="url(#frontRimBase)"/>
    <g clip-path="url(#clipDonut)">
      <rect x="20" y="25" width="360" height="360" fill="url(#rimPinkWarmth)"/>
      <rect x="20" y="25" width="360" height="360" fill="url(#rimCyanCool)"/>
      <rect x="20" y="25" width="360" height="360" fill="url(#rimTopPearl)"/>
      <circle cx="195" cy="196" r="168" fill="none" stroke="#FFFFFF" stroke-width="10" opacity="0.52"/>
      <circle cx="199" cy="205" r="160" fill="none" stroke="#FFFFFF" stroke-width="1.1" opacity="0.28" stroke-dasharray="18 11 7 14 25 9"/>
      <circle cx="199" cy="205" r="153" fill="none" stroke="#6E5D9B" stroke-width="1.0" opacity="0.14" stroke-dasharray="14 19 8 12"/>
      <circle cx="199" cy="205" r="146" fill="none" stroke="#6E6396" stroke-width="2.2" opacity="0.28"/>
      <circle cx="199" cy="205" r="143.2" fill="none" stroke="url(#innerRimStep)" stroke-width="4.2"/>
    </g>
    <circle cx="199" cy="205" r="171.2" fill="none" stroke="url(#outerEdgeLip)" stroke-width="2.2"/>
  </g>

  <g id="center_disc">
    <circle cx="199" cy="205" r="141" fill="url(#bowlMainGrad)"/>
    <circle cx="199" cy="205" r="141" fill="url(#bowlTopLeftBounce)"/>
    <circle cx="199" cy="205" r="141" fill="url(#bowlCavityVignette)"/>
    <g clip-path="url(#clipBowl)">
      <path d="M 75 186 C 78 118 134 70 206 72 C 238 73 266 86 286 105 C 242 96 196 103 158 128 C 122 152 97 183 84 222 C 77 210 74 198 75 186 Z" fill="url(#domeGlintGrad)"/>
      <path d="M 104 128 C 117 109 144 95 167 93 C 173 92.5 174 99 167 103 C 149 112 128 126 113 141 C 107 146 99 136 104 128 Z" fill="url(#almondSpec)"/>
      <path d="M 72 246 C 95 304 150 342 212 340 C 166 332 121 301 94 252 Z" fill="#C78AF8" opacity="0.28"/>
    </g>
  </g>

  <g id="carved_rune">
    <g transform="translate(3, 5)" opacity="0.45">
      <path fill="#18053B" d="M 258 263 C 226 276 190 293 163 305 C 158 307 154 305 152 299 C 138 260 116 208 100 172 C 97 166 100 160 107 157 C 145 141 196 120 227 107 C 234 104 240 108 243 114 C 256 146 272 187 283 216 C 286 223 282 229 275 232 C 246 245 207 260 181 270 C 174 273 169 270 167 264 C 158 240 147 211 141 194 C 139 188 142 183 148 181 C 170 172 197 162 214 156 C 220 154 224 157 226 162 C 231 174 236 188 239 197 C 240 201 238 205 234 207 C 225 211 213 215 205 218 C 201 219 198 217 197 213 L 192 199 L 198 197 L 202 208 C 209 205 219 201 226 198 C 223 190 219 179 215 170 C 200 176 177 185 160 192 C 166 208 175 231 182 248 C 204 239 238 225 262 215 C 252 189 238 154 227 127 C 199 138 154 157 122 171 C 136 205 155 251 168 286 C 196 276 232 264 257 259 C 260 258.5 261 261.5 258 263 Z"/>
    </g>
    <path fill="url(#runeGrad)" d="M 258 263 C 226 276 190 293 163 305 C 158 307 154 305 152 299 C 138 260 116 208 100 172 C 97 166 100 160 107 157 C 145 141 196 120 227 107 C 234 104 240 108 243 114 C 256 146 272 187 283 216 C 286 223 282 229 275 232 C 246 245 207 260 181 270 C 174 273 169 270 167 264 C 158 240 147 211 141 194 C 139 188 142 183 148 181 C 170 172 197 162 214 156 C 220 154 224 157 226 162 C 231 174 236 188 239 197 C 240 201 238 205 234 207 C 225 211 213 215 205 218 C 201 219 198 217 197 213 L 192 199 L 198 197 L 202 208 C 209 205 219 201 226 198 C 223 190 219 179 215 170 C 200 176 177 185 160 192 C 166 208 175 231 182 248 C 204 239 238 225 262 215 C 252 189 238 154 227 127 C 199 138 154 157 122 171 C 136 205 155 251 168 286 C 196 276 232 264 257 259 C 260 258.5 261 261.5 258 263 Z"/>
  </g>

  <g id="lights" clip-path="url(#clipFrontOuter)">
    <polygon points="44,90 58,82 176,294 162,302" fill="url(#glareThinGrad)"/>
    <polygon points="73,68 158,20 278,242 193,290" fill="url(#glareWideGrad)"/>
  </g>
</svg>`;
}

// ============================================================================
// ICON 2 (V2 POLISHED): Cel-Shaded Stylized Strawberry (Ow2h6s11xjo)
// Fixed V1 flaws:
//  - Sleeker exact 15px white sticker outline & 6.5px dark wine inner border
//  - Sculpted bilobed heart-cleft dip on both calyx leaves matching closeup 1:1
// ============================================================================
function buildStrawberryV2Svg() {
  const berryPath = "M 214 114 C 154 110 82 132 76 204 C 71 268 124 358 198 384 C 212 389 228 388 242 382 C 312 352 359 266 353 200 C 347 132 276 110 214 114 Z";
  const leftLeafPath = "M 206 148 C 196 135 182 130 176 122 C 184 106 172 95 152 100 C 132 106 112 128 112 152 C 112 176 136 189 164 188 C 184 187 198 179 206 168 Z";
  const rightLeafPath = "M 216 150 C 228 136 244 134 251 124 C 245 106 262 94 282 102 C 306 112 325 138 322 164 C 319 192 288 206 256 202 C 234 199 220 186 213 171 Z";
  const stemPath = "M 206 144 C 201 116 204 82 216 58 C 222 46 239 46 247 56 C 254 64 252 75 244 82 C 234 93 226 118 225 144 C 220 149 211 149 206 144 Z";

  function seed(cx, cy, rx, ry, rotDeg) {
    return `
    <g transform="translate(${cx}, ${cy}) rotate(${rotDeg})">
      <ellipse cx="0.7" cy="1.6" rx="${(rx + 2.8).toFixed(1)}" ry="${(ry + 2.8).toFixed(1)}" fill="#8A0A33"/>
      <ellipse cx="0" cy="0" rx="${rx}" ry="${ry}" fill="url(#seedBodyGrad)"/>
      <path d="M ${(-rx * 0.88).toFixed(1)} ${(ry * 0.25).toFixed(1)} A ${rx} ${ry} 0 0 0 ${(rx * 0.90).toFixed(1)} ${(-ry * 0.10).toFixed(1)} C ${(rx * 0.65).toFixed(1)} ${(ry * 0.65).toFixed(1)} ${(-rx * 0.45).toFixed(1)} ${(ry * 0.78).toFixed(1)} ${(-rx * 0.88).toFixed(1)} ${(ry * 0.25).toFixed(1)} Z" fill="#E07119" opacity="0.88"/>
      <ellipse cx="${(-rx * 0.24).toFixed(1)}" cy="${(-ry * 0.30).toFixed(1)}" rx="${(rx * 0.34).toFixed(1)}" ry="${(ry * 0.32).toFixed(1)}" fill="#FFF49E"/>
    </g>`;
  }

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <clipPath id="clipBerry"><path d="${berryPath}"/></clipPath>
    <clipPath id="clipLeftLeaf"><path d="${leftLeafPath}"/></clipPath>
    <clipPath id="clipRightLeaf"><path d="${rightLeafPath}"/></clipPath>
    <clipPath id="clipStem"><path d="${stemPath}"/></clipPath>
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

  <g fill="#FFFFFF" stroke="#FFFFFF" stroke-width="15" stroke-linejoin="round" stroke-linecap="round">
    <path d="${berryPath}"/><path d="${leftLeafPath}"/><path d="${rightLeafPath}"/><path d="${stemPath}"/>
  </g>
  <g>
    <path d="${berryPath}" fill="#6F0928" stroke="#6F0928" stroke-width="6.5" stroke-linejoin="round"/>
    <path d="${leftLeafPath}" fill="#2E7A14" stroke="#2E7A14" stroke-width="6" stroke-linejoin="round"/>
    <path d="${rightLeafPath}" fill="#2E7A14" stroke="#2E7A14" stroke-width="6" stroke-linejoin="round"/>
    <path d="${stemPath}" fill="#2B7214" stroke="#2B7214" stroke-width="5.5" stroke-linejoin="round"/>
  </g>

  <g clip-path="url(#clipBerry)">
    <path d="${berryPath}" fill="url(#berryBaseGrad)"/>
    <path d="M 294 114 C 338 148 340 228 296 294 C 258 350 198 370 142 356 C 172 386 226 396 276 372 C 338 340 368 256 360 190 C 354 140 326 116 294 114 Z" fill="#9B0B39"/>
    <path d="M 142 122 C 98 146 92 214 114 274 C 138 338 188 372 246 373 C 266 373 284 366 296 356 C 272 384 232 396 192 389 C 118 375 68 274 72 198 C 75 152 104 128 142 122 Z" fill="#F56CB8"/>
    <path d="M 110 156 C 134 198 178 202 208 184 C 228 210 278 216 320 194 C 330 184 334 166 328 152 L 116 142 Z" fill="#9B0B39" opacity="0.58"/>
  </g>

  <g id="seeds">
    ${seed(104, 212, 10.2, 13.0, 14)}
    ${seed(205, 218, 11.2, 14.5, 4)}
    ${seed(324, 212, 10.2, 13.0, -15)}
    ${seed(156, 256, 11.0, 14.0, 10)}
    ${seed(274, 244, 10.8, 14.0, -8)}
    ${seed(144, 320, 11.0, 14.0, -18)}
    ${seed(216, 306, 11.6, 15.0, 2)}
    ${seed(279, 324, 11.0, 14.0, 16)}
  </g>

  <g id="calyx_leaves">
    <path d="${leftLeafPath}" fill="#6AD418"/>
    <g clip-path="url(#clipLeftLeaf)">
      <path d="M 110 158 C 128 180 166 186 204 168 L 210 198 L 110 198 Z" fill="#46A610"/>
      <ellipse cx="160" cy="148" rx="22" ry="15" transform="rotate(-20 160 148)" fill="#B6EE14"/>
    </g>
    <path d="${leftLeafPath}" fill="none" stroke="#3C9110" stroke-width="3.2" stroke-linejoin="round"/>

    <path d="${rightLeafPath}" fill="#6AD418"/>
    <g clip-path="url(#clipRightLeaf)">
      <path d="M 212 168 C 242 194 292 196 324 168 L 328 210 L 210 210 Z" fill="#46A610"/>
      <ellipse cx="268" cy="156" rx="25" ry="17" transform="rotate(22 268 156)" fill="#B6EE14"/>
    </g>
    <path d="${rightLeafPath}" fill="none" stroke="#3C9110" stroke-width="3.2" stroke-linejoin="round"/>
  </g>

  <g id="stem">
    <path d="${stemPath}" fill="#53B818"/>
    <g clip-path="url(#clipStem)">
      <path d="M 200 54 C 216 62 224 74 222 92 C 218 112 217 132 218 150 L 194 150 L 194 54 Z" fill="#2A7A1B"/>
    </g>
    <ellipse cx="232" cy="63" rx="18" ry="10.5" transform="rotate(28 232 63)" fill="#7FE218" stroke="#45A212" stroke-width="2.4"/>
  </g>
</svg>`;
}

// ============================================================================
// ICON 3 (V2 POLISHED): Cel-Shaded Star Potion Bottle (Ow2h6s11xjo)
// Fixed V1 flaws:
//  - Removed unblurred dark ellipse & star bloom -> pure soft radialGradient shadows/glows!
//  - Warmer golden-chartreuse upper liquid matching reference 1:1
//  - Sleeker glass lip collar + more upright floating star inside tilted flask
// ============================================================================
function buildStarPotionV2Svg() {
  const flaskBodyPath = "M 184 128 L 252 128 L 250 155 C 296 169 328 210 328 258 C 328 319 279 368 218 368 C 157 368 108 319 108 258 C 108 210 140 169 186 155 Z";
  const lipOuterPath = "M 171 122 C 171 108 265 108 265 122 C 265 135 250 141 218 141 C 186 141 171 135 171 122 Z";
  const starPath = "M 218 184 C 228 184 238 214 246 220 C 254 226 286 226 290 236 C 294 246 270 266 267 276 C 264 286 274 316 265 322 C 256 328 228 311 218 311 C 208 311 180 328 171 322 C 162 316 172 286 169 276 C 166 266 142 246 146 236 C 150 226 182 226 190 220 C 198 214 208 184 218 184 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <clipPath id="clipFlask"><path d="${flaskBodyPath}"/></clipPath>
    <radialGradient id="softGroundShadow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#090A0C" stop-opacity="0.55"/>
      <stop offset="65%" stop-color="#090A0C" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#090A0C" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="potionLiquidGrad" x1="0.16" y1="0.06" x2="0.86" y2="0.94">
      <stop offset="0%" stop-color="#C4BE30"/>
      <stop offset="28%" stop-color="#D4CC42"/>
      <stop offset="56%" stop-color="#AED258"/>
      <stop offset="80%" stop-color="#48CCA4"/>
      <stop offset="100%" stop-color="#1EB8A0"/>
    </linearGradient>
    <radialGradient id="liquidInnerGlow" cx="0.48" cy="0.46" r="0.52">
      <stop offset="0%" stop-color="#FFF59E" stop-opacity="0.72"/>
      <stop offset="55%" stop-color="#DEDD62" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#1EA48D" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glassEdgeDepth" cx="0.48" cy="0.50" r="0.52">
      <stop offset="76%" stop-color="#305020" stop-opacity="0"/>
      <stop offset="93%" stop-color="#356648" stop-opacity="0.24"/>
      <stop offset="100%" stop-color="#224E42" stop-opacity="0.45"/>
    </radialGradient>
    <linearGradient id="starGrad" x1="0.44" y1="0.05" x2="0.56" y2="0.96">
      <stop offset="0%" stop-color="#FFFAD0"/>
      <stop offset="30%" stop-color="#FFE374"/>
      <stop offset="58%" stop-color="#FFA51F"/>
      <stop offset="84%" stop-color="#F66B19"/>
      <stop offset="100%" stop-color="#E84917"/>
    </linearGradient>
    <radialGradient id="starAura" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#FFF6B8" stop-opacity="0.78"/>
      <stop offset="55%" stop-color="#FFC748" stop-opacity="0.30"/>
      <stop offset="100%" stop-color="#FFA020" stop-opacity="0"/>
    </radialGradient>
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

  <!-- Soft feathered ground shadow -->
  <ellipse cx="222" cy="378" rx="115" ry="26" fill="url(#softGroundShadow)"/>

  <g transform="rotate(-16 218 228)">
    <g fill="#FFFFFF" stroke="#FFFFFF" stroke-width="18" stroke-linejoin="round" stroke-linecap="round">
      <path d="${flaskBodyPath}"/><path d="${lipOuterPath}"/>
    </g>

    <g clip-path="url(#clipFlask)">
      <path d="${flaskBodyPath}" fill="url(#potionLiquidGrad)"/>
      <circle cx="218" cy="256" r="118" fill="url(#liquidInnerGlow)"/>
      <circle cx="218" cy="258" r="114" fill="url(#glassEdgeDepth)"/>
      <polygon points="189,122 247,122 243,159 193,159" fill="#8C4810" opacity="0.70"/>
      <ellipse cx="218" cy="159" rx="25" ry="6" fill="#7D3E0D" opacity="0.60"/>
      <circle cx="218" cy="260" r="92" fill="url(#starAura)"/>
      <path d="M 122 230 C 115 268 128 312 160 338 C 141 312 132 274 136 238 C 138 224 125 218 122 230 Z" fill="#FFFFFF" opacity="0.34"/>
      <path d="M 296 318 C 276 346 242 360 206 358 C 244 352 276 334 296 306 Z" fill="#9AFCE8" opacity="0.38"/>

      <!-- Star counter-rotated +8 deg so it floats gently upright inside the tilted bottle -->
      <g transform="rotate(8 218 260)">
        <path d="${starPath}" fill="url(#starGrad)" stroke="#FFF0AE" stroke-width="6.5" stroke-linejoin="round"/>
        <path d="M 218 193 C 223 193 230 214 236 220 C 222 224 202 238 188 250 C 176 244 159 242 158 237 C 161 232 186 230 194 224 C 202 218 211 193 218 193 Z" fill="#FFFFFF" opacity="0.44"/>
        <circle cx="195" cy="238" r="6.0" fill="#FFFFFF" opacity="0.78"/>
        <circle cx="222" cy="285" r="4.8" fill="#FFFBE0" opacity="0.92"/>
        <circle cx="246" cy="250" r="3.4" fill="#FFFFFF" opacity="0.82"/>
      </g>

      <path d="M 232 174 C 254 166 292 184 307 208 C 313 217 303 227 292 220 C 275 209 252 199 233 196 C 222 194 221 178 232 174 Z" fill="#FFFFFF" opacity="0.94"/>
      <ellipse cx="310" cy="233" rx="6.0" ry="9.5" transform="rotate(-14 310 233)" fill="#FFFFFF" opacity="0.65"/>
      <path d="M 148 196 C 160 182 178 173 194 171 C 199 170 199 178 193 181 C 178 188 164 198 154 210 C 149 216 143 203 148 196 Z" fill="#FFFFFF" opacity="0.38"/>
    </g>

    <g id="bottle_lip">
      <path d="${lipOuterPath}" fill="#FFFFFF"/>
      <path d="M 176 125 C 182 135 254 135 260 125 C 250 138 186 138 176 125 Z" fill="#B7BC88" opacity="0.58"/>
      <ellipse cx="218" cy="119" rx="34" ry="10" fill="#4E2108"/>
    </g>

    <g id="wooden_cork">
      <path d="M 184 73 L 252 73 L 245 119 C 245 125 191 125 191 119 Z" fill="url(#corkSideGrad)"/>
      <path d="M 203 82 L 205 117" stroke="#6E2B07" stroke-width="2.5" stroke-linecap="round" opacity="0.35"/>
      <path d="M 228 84 L 226 116" stroke="#F09E46" stroke-width="2.2" stroke-linecap="round" opacity="0.38"/>
      <circle cx="215" cy="98" r="2.2" fill="#702D07" opacity="0.45"/>
      <circle cx="236" cy="104" r="1.8" fill="#702D07" opacity="0.40"/>
      <ellipse cx="218" cy="73" rx="34" ry="10" fill="url(#corkTopGrad)" stroke="#B0520E" stroke-width="1.6"/>
      <ellipse cx="206" cy="73" rx="3.4" ry="1.4" fill="#9A440B" opacity="0.50"/>
      <ellipse cx="229" cy="75" rx="2.6" ry="1.1" fill="#9A440B" opacity="0.45"/>
      <ellipse cx="220" cy="70" rx="2.2" ry="1.0" fill="#FFE0A6" opacity="0.55"/>
    </g>
  </g>
</svg>`;
}

// ============================================================================
// ICON 4 (SET 2 — 0GOraNSc80M): Lineless 2.5D Extruded Quest Checklist Notepad
// Exact 1:1 recreation of Ilya Petrov / IP LAB tutorial (0GOraNSc80M_final_ref.png)
// ============================================================================
function buildQuestNotepadSvg() {
  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <radialGradient id="padShadow" cx="0.5" cy="0.5" r="0.5">
      <stop offset="0%" stop-color="#2952B5" stop-opacity="0.55"/>
      <stop offset="70%" stop-color="#3563CC" stop-opacity="0.22"/>
      <stop offset="100%" stop-color="#4A81E8" stop-opacity="0"/>
    </radialGradient>
    <!-- Front curled peach-cream paper gradient -->
    <linearGradient id="paperFrontGrad" x1="0.1" y1="0.0" x2="0.8" y2="1.0">
      <stop offset="0%" stop-color="#FAD4BE"/>
      <stop offset="45%" stop-color="#FEE4D6"/>
      <stop offset="100%" stop-color="#FFEFE6"/>
    </linearGradient>
    <!-- Left curved 3D paper thickness edge -->
    <linearGradient id="paperLeftEdge" x1="0.0" y1="0.0" x2="0.2" y2="1.0">
      <stop offset="0%" stop-color="#F2949C"/>
      <stop offset="60%" stop-color="#F6A2AB"/>
      <stop offset="100%" stop-color="#EB8893"/>
    </linearGradient>
    <!-- Bottom stacked pages thickness -->
    <linearGradient id="paperBottomStack" x1="0.0" y1="0.5" x2="1.0" y2="0.5">
      <stop offset="0%" stop-color="#E67D89"/>
      <stop offset="55%" stop-color="#F398A2"/>
      <stop offset="100%" stop-color="#E37B8B"/>
    </linearGradient>
    <!-- 3D Beveled Coral-Pink Header Bar -->
    <linearGradient id="headerFrontGrad" x1="0.0" y1="0.1" x2="1.0" y2="0.9">
      <stop offset="0%" stop-color="#FF5987"/>
      <stop offset="60%" stop-color="#FF6D8E"/>
      <stop offset="100%" stop-color="#FF7F95"/>
    </linearGradient>
    <linearGradient id="headerLeftCap" x1="0.0" y1="0.0" x2="1.0" y2="1.0">
      <stop offset="0%" stop-color="#FF789C"/>
      <stop offset="100%" stop-color="#F04775"/>
    </linearGradient>
    <!-- Glossy 3D Spiral Binding Ring Gradient -->
    <linearGradient id="ringFrontGrad" x1="0.15" y1="0.0" x2="0.85" y2="1.0">
      <stop offset="0%" stop-color="#FFFFFF"/>
      <stop offset="55%" stop-color="#EBF2FF"/>
      <stop offset="100%" stop-color="#B9CEFA"/>
    </linearGradient>
    <linearGradient id="ringInnerGrad" x1="0.0" y1="0.0" x2="0.0" y2="1.0">
      <stop offset="0%" stop-color="#AFC8F7"/>
      <stop offset="100%" stop-color="#7B9FE6"/>
    </linearGradient>
  </defs>

  <!-- Soft ground shadow -->
  <ellipse cx="204" cy="390" rx="132" ry="22" fill="url(#padShadow)"/>

  <!-- 1. Extruded 2.5D Curled Paper Stack (Left side thickness + Bottom stack + Front curled sheet) -->
  <!-- Left 3D edge thickness (cleanly joined to bottom stack with zero corner notch!) -->
  <path d="M 94 126 C 84 206 86 292 94 362 L 116 340 C 106 276 106 202 114 128 Z" fill="url(#paperLeftEdge)"/>
  <!-- Bottom stack thickness -->
  <path d="M 112 340 L 332 340 L 318 362 L 94 362 Z" fill="url(#paperBottomStack)"/>
  <!-- Curled front paper sheet (slight S-curve flaring toward bottom-right) -->
  <path d="M 114 126 L 328 148 C 316 218 318 286 332 340 L 112 340 C 102 276 104 202 114 126 Z" fill="url(#paperFrontGrad)"/>

  <!-- Subtle under-header cast shadow strip across top of paper -->
  <path d="M 113 128 L 328 149 L 326 164 L 111 144 Z" fill="#E3999E" opacity="0.45"/>

  <!-- 2. Skewed Low-Contrast Checklist UI Elements on Paper -->
  <g id="checklist_content">
    <!-- Top Checkbox (checked!) -->
    <polygon points="134,158 192,164 190,218 132,212" fill="none" stroke="#EE8793" stroke-width="7.5" stroke-linejoin="miter"/>
    <!-- Bold Crimson Checkmark popping out of top-right corner of checkbox! -->
    <polygon points="144,180 156,170 169,184 198,150 212,164 169,207" fill="#D83B54"/>
    <!-- Text Bar 1 -->
    <polygon points="212,175 314,186 312,208 210,197" fill="#F08F9B"/>

    <!-- Second Checkbox (unchecked) -->
    <polygon points="132,228 190,234 189,288 131,282" fill="none" stroke="#EE8793" stroke-width="7.5" stroke-linejoin="miter"/>
    <!-- Text Bar 2 & 3 -->
    <polygon points="210,236 312,247 311,268 209,257" fill="#F08F9B"/>
    <polygon points="210,268 272,275 271,294 209,287" fill="#F08F9B"/>

    <!-- Bottom-Right Circular Stamp/Seal (seated cleanly inside paper!) -->
    <ellipse cx="278" cy="298" rx="28" ry="27" fill="#F5A6AE" opacity="0.88"/>
  </g>

  <!-- 3. 3D-Beveled Top Header Bar (Pink Coral Slab + Left Side Cap + Underside Lip) -->
  <!-- Underside bevel lip -->
  <path d="M 86 130 L 106 116 L 344 140 L 332 152 L 106 130 Z" fill="#D62B5C"/>
  <!-- Left 3D extruded cap -->
  <path d="M 84 86 L 108 70 L 108 122 L 84 134 Z" fill="url(#headerLeftCap)"/>
  <!-- Main front header slab -->
  <path d="M 108 70 L 340 94 C 346 95 349 101 348 109 L 344 138 C 343 144 338 147 332 146 L 108 122 Z" fill="url(#headerFrontGrad)"/>
  <!-- Crisp bright top rim highlight along header bar -->
  <path d="M 108 72 L 338 96" stroke="#FFA3BA" stroke-width="3.5" stroke-linecap="round"/>

  <!-- 4. Three 3D Glossy Spiral Binding Rings + Recessed Holes + Angled Cast Shadows -->
  ${[0, 1, 2].map((i) => {
    const rx = 148 + i * 74;
    const ry = 102 + i * 7.5;
    return `
    <g id="spiral_ring_${i}">
      <!-- Soft angled cast shadow on header bar -->
      <ellipse cx="${rx + 10}" cy="${ry + 6}" rx="18" ry="11" fill="#C42556" opacity="0.45"/>
      <!-- Recessed dark ring hole -->
      <ellipse cx="${rx + 12}" cy="${ry + 3}" rx="16" ry="10.5" fill="#A91B49"/>
      <!-- Back arch of spiral ring -->
      <path d="M ${rx - 14} ${ry - 24} C ${rx - 14} ${ry - 52} ${rx + 8} ${ry - 56} ${rx + 18} ${ry - 46} C ${rx + 26} ${ry - 38} ${rx + 26} ${ry - 16} ${rx + 22} ${ry + 4} L ${rx + 8} ${ry + 2} C ${rx + 11} ${ry - 14} ${rx + 10} ${ry - 32} ${rx + 2} ${ry - 36} C ${rx - 4} ${ry - 38} ${rx - 4} ${ry - 28} ${rx - 4} ${ry - 20} Z" fill="url(#ringInnerGrad)"/>
      <!-- Front bright glossy cylindrical ring arch -->
      <path d="M ${rx - 22} ${ry - 24} C ${rx - 20} ${ry - 58} ${rx + 12} ${ry - 66} ${rx + 26} ${ry - 46} C ${rx + 36} ${ry - 32} ${rx + 32} ${ry - 4} ${rx + 23} ${ry + 9} C ${rx + 16} ${ry + 17} ${rx + 1} ${ry + 13} ${rx + 4} ${ry + 1} C ${rx + 11} ${ry - 10} ${rx + 14} ${ry - 31} ${rx + 7} ${ry - 41} C ${rx + 1} ${ry - 49} ${rx - 9} ${ry - 44} ${rx - 10} ${ry - 22} Z" fill="url(#ringFrontGrad)"/>
      <!-- Crisp pure-white specular ridge along top-right of ring -->
      <path d="M ${rx + 2} ${ry - 50} C ${rx + 18} ${ry - 49} ${rx + 26} ${ry - 30} ${rx + 21} ${ry - 6}" fill="none" stroke="#FFFFFF" stroke-width="5.5" stroke-linecap="round" opacity="0.95"/>
    </g>`;
  }).join("")}
</svg>`;
}

// ============================================================================
// ICON 5 (SET 2 — ZL6C0fi2qjc): Genshin-Style Jade 5-Petal Crest + Golden Bell
// Exact 1:1 recreation of Agatha Richards AAA Game UI tutorial (ZL6C0fi2qjc_bell_closeup_ref.png)
// ============================================================================
function buildGenshinBellSvg() {
  // 5-petal star-flower crest centered at (215, 222)
  function flowerPath(rOuter, rInner) {
    let d = "";
    for (let i = 0; i < 5; i++) {
      const a0 = (-90 + i * 72) * Math.PI / 180;
      const aMid1 = (-90 + i * 72 + 24) * Math.PI / 180;
      const aVal = (-90 + i * 72 + 36) * Math.PI / 180;
      const aMid2 = (-90 + i * 72 + 48) * Math.PI / 180;
      const aNext = (-90 + (i + 1) * 72) * Math.PI / 180;
      const ox = 215 + Math.cos(a0) * rOuter, oy = 222 + Math.sin(a0) * rOuter;
      const c1x = 215 + Math.cos(aMid1) * (rOuter * 0.96), c1y = 222 + Math.sin(aMid1) * (rOuter * 0.96);
      const vx = 215 + Math.cos(aVal) * rInner, vy = 222 + Math.sin(aVal) * rInner;
      const c2x = 215 + Math.cos(aMid2) * (rOuter * 0.96), c2y = 222 + Math.sin(aMid2) * (rOuter * 0.96);
      const nx = 215 + Math.cos(aNext) * rOuter, ny = 222 + Math.sin(aNext) * rOuter;
      if (i === 0) d += `M ${ox.toFixed(1)} ${oy.toFixed(1)} `;
      d += `Q ${c1x.toFixed(1)} ${c1y.toFixed(1)} ${vx.toFixed(1)} ${vy.toFixed(1)} Q ${c2x.toFixed(1)} ${c2y.toFixed(1)} ${nx.toFixed(1)} ${ny.toFixed(1)} `;
    }
    return d + "Z";
  }

  // 5 pointed jade rim notches protruding INWARD from the outer teal border into each petal tip!
  const notches = [0, 1, 2, 3, 4].map((i) => {
    const a = (-90 + i * 72) * Math.PI / 180;
    const deg = i * 72;
    const tx = 215 + Math.cos(a) * 165;
    const ty = 222 + Math.sin(a) * 165;
    return `<polygon points="-14,-4 14,-4 0,40" transform="translate(${tx.toFixed(1)}, ${ty.toFixed(1)}) rotate(${deg})" fill="#1D8A8D" stroke="#186D73" stroke-width="1.8" stroke-linejoin="round"/>`;
  }).join("");

  return `<svg xmlns="http://www.w3.org/2000/svg" width="430" height="430" viewBox="0 0 430 430">
  <defs>
    <linearGradient id="jadeOuterGrad" x1="0.2" y1="0.0" x2="0.8" y2="1.0">
      <stop offset="0%" stop-color="#22999B"/>
      <stop offset="55%" stop-color="#1E878A"/>
      <stop offset="100%" stop-color="#187277"/>
    </linearGradient>
    <linearGradient id="jadeMidGrad" x1="0.2" y1="0.0" x2="0.8" y2="1.0">
      <stop offset="0%" stop-color="#48B3AE"/>
      <stop offset="55%" stop-color="#359A98"/>
      <stop offset="100%" stop-color="#2A8689"/>
    </linearGradient>
    <radialGradient id="jadeWellGrad" cx="0.5" cy="0.45" r="0.55">
      <stop offset="0%" stop-color="#328F95"/>
      <stop offset="70%" stop-color="#287B83"/>
      <stop offset="100%" stop-color="#1E646C"/>
    </radialGradient>

    <!-- Sculpted Antique Gold Bell Gradients (exact Agatha Richards ZL6C0fi2qjc stops!) -->
    <linearGradient id="goldLobeMain" x1="0.15" y1="0.05" x2="0.85" y2="0.95">
      <stop offset="0%" stop-color="#F1E4C2"/>
      <stop offset="32%" stop-color="#DFC893"/>
      <stop offset="68%" stop-color="#C2A362"/>
      <stop offset="100%" stop-color="#9A7E4B"/>
    </linearGradient>
    <linearGradient id="goldLobeSide" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#E7D6AD"/>
      <stop offset="50%" stop-color="#C8AA6A"/>
      <stop offset="100%" stop-color="#907542"/>
    </linearGradient>
    <linearGradient id="goldPetal" x1="0.2" y1="0.0" x2="0.8" y2="1.0">
      <stop offset="0%" stop-color="#F3E7C8"/>
      <stop offset="50%" stop-color="#CFAF6D"/>
      <stop offset="100%" stop-color="#9D814D"/>
    </linearGradient>
    <linearGradient id="goldRingGrad" x1="0.1" y1="0.1" x2="0.9" y2="0.9">
      <stop offset="0%" stop-color="#EFE0BA"/>
      <stop offset="50%" stop-color="#CBA864"/>
      <stop offset="100%" stop-color="#997A44"/>
    </linearGradient>
  </defs>

  <!-- 1. 5-Petal Jade Star-Flower Crest -->
  <path d="${flowerPath(188, 126)}" fill="url(#jadeOuterGrad)" stroke="#155D63" stroke-width="3" stroke-linejoin="round"/>
  <path d="${flowerPath(162, 108)}" fill="url(#jadeMidGrad)"/>
  <path d="${flowerPath(142, 95)}" fill="url(#jadeWellGrad)" stroke="#1B666E" stroke-width="2.5"/>
  <!-- 5 Pointed Jade Valley Notches -->
  ${notches}

  <!-- 2. Sculpted Golden Bell Emblem (Tilted -34 deg matching ZL6C0fi2qjc_bell_closeup_ref.png!) -->
  <g transform="translate(212, 224) rotate(-34)">
    <!-- Soft shadow cast by golden bell onto jade crest -->
    <ellipse cx="4" cy="18" rx="74" ry="88" fill="#0E383D" opacity="0.34"/>

    <!-- Bottom Clapper Ring -->
    <g transform="translate(0, 104)">
      <rect x="-11" y="-14" width="22" height="12" rx="4" fill="url(#goldRingGrad)" stroke="#4C463B" stroke-width="2.6"/>
      <circle cx="0" cy="10" r="20" fill="none" stroke="#4C463B" stroke-width="14"/>
      <circle cx="0" cy="10" r="20" fill="none" stroke="url(#goldRingGrad)" stroke-width="9"/>
    </g>

    <!-- Bell Skirt Back/Side Flared Tulip Lobes (gracefully upturned tips matching ZL6C0fi2qjc!) -->
    <!-- Wide plump bell dome body behind overlapping front petals -->
    <path d="M -38 -46 C -48 2 -64 46 -54 88 C -24 106 24 106 54 88 C 64 46 48 2 38 -46 Z" fill="url(#goldLobeMain)" stroke="#4C463B" stroke-width="2.6" stroke-linejoin="round"/>
    <!-- Left upturned tulip-flare wing lobe -->
    <path d="M -34 -44 C -46 -2 -58 46 -94 64 C -82 88 -42 96 -14 82 C -24 44 -28 -2 -24 -44 Z" fill="url(#goldLobeSide)" stroke="#4C463B" stroke-width="2.6" stroke-linejoin="round"/>
    <!-- Right upturned tulip-flare wing lobe -->
    <path d="M 34 -44 C 46 -2 58 46 94 64 C 82 88 42 96 14 82 C 24 44 28 -2 24 -44 Z" fill="url(#goldLobeSide)" stroke="#4C463B" stroke-width="2.6" stroke-linejoin="round"/>
    <!-- Center plump foreground bell skirt lobe -->
    <path d="M -26 -46 C -30 4 -34 56 -22 92 C -8 104 8 104 22 92 C 34 56 30 4 26 -46 Z" fill="url(#goldLobeMain)" stroke="#4C463B" stroke-width="2.6" stroke-linejoin="round"/>
    <!-- Crisp center vertical ridge seam line -->
    <path d="M 0 -42 L 0 92" stroke="#4C463B" stroke-width="2.0" opacity="0.72"/>

    <!-- Overlapping Lotus Collar Petals around Bell Neck -->
    <!-- Far left back petal -->
    <path d="M -20 -58 C -48 -58 -68 -42 -70 -16 C -48 -20 -28 -32 -16 -46 Z" fill="url(#goldPetal)" stroke="#4C463B" stroke-width="2.4" stroke-linejoin="round"/>
    <!-- Far right back petal -->
    <path d="M 20 -58 C 48 -58 68 -42 70 -16 C 48 -20 28 -32 16 -46 Z" fill="url(#goldPetal)" stroke="#4C463B" stroke-width="2.4" stroke-linejoin="round"/>
    <!-- Mid-left petal -->
    <path d="M -12 -52 C -38 -48 -52 -24 -44 0 C -26 -8 -14 -24 -8 -44 Z" fill="url(#goldPetal)" stroke="#4C463B" stroke-width="2.4" stroke-linejoin="round"/>
    <!-- Mid-right petal -->
    <path d="M 12 -52 C 38 -48 52 -24 44 0 C 26 -8 14 -24 8 -44 Z" fill="url(#goldPetal)" stroke="#4C463B" stroke-width="2.4" stroke-linejoin="round"/>
    <!-- Center front plump lotus petal -->
    <path d="M 0 -54 C -20 -42 -22 -14 0 4 C 22 -14 20 -42 0 -54 Z" fill="url(#goldLobeMain)" stroke="#4C463B" stroke-width="2.6" stroke-linejoin="round"/>

    <!-- Top Suspension Ring -->
    <circle cx="0" cy="-84" r="24" fill="none" stroke="#4C463B" stroke-width="18"/>
    <circle cx="0" cy="-84" r="24" fill="none" stroke="url(#goldRingGrad)" stroke-width="12.5"/>

    <!-- Top Filigree Diamond Finial Crown -->
    <g transform="translate(0, -122)">
      <polygon points="0,-16 11,0 0,14 -11,0" fill="url(#goldLobeMain)" stroke="#4C463B" stroke-width="2.4" stroke-linejoin="round"/>
      <polygon points="-14,-4 -6,4 -12,12 -20,4" fill="url(#goldPetal)" stroke="#4C463B" stroke-width="2.0" stroke-linejoin="round"/>
      <polygon points="14,-4 20,4 12,12 6,4" fill="url(#goldPetal)" stroke="#4C463B" stroke-width="2.0" stroke-linejoin="round"/>
    </g>
  </g>
</svg>`;
}

async function main() {
  await clearPreviousBoard();

  // Build clean 5-Icon Showcase Board with ACTUAL Reference PNG right above each 1:1 Vector!
  // (Same proven side-by-side reference workflow Claude used on Gem tutorial 92:30!)
  const boardW = 2480;
  const boardH = 1040;
  const cardW = 430;
  const gap = 52;
  const startX = 48;

  const items = [
    {
      key: "medallion",
      title: "1. 3D Rune Medallion (2Bup1qi4LvE)",
      sub: "Agatha Richards — Pass V2",
      bg: "#0B0713",
      refPath: path.join(REF_SET1, "2Bup1qi4LvE_final_medallion_closeup.png"),
      svg: buildMedallionV2Svg(),
      labelColor: "#E8DCFF",
    },
    {
      key: "strawberry",
      title: "2. Cel-Shaded Strawberry (Ow2h6s11xjo)",
      sub: "Game Art Tales — Pass V2",
      bg: "#1E1E1E",
      refPath: path.join(REF_SET1, "Ow2h6s11xjo_final_strawberry_closeup.png"),
      svg: buildStrawberryV2Svg(),
      labelColor: "#FFD0DF",
    },
    {
      key: "potion",
      title: "3. Star Potion Bottle (Ow2h6s11xjo)",
      sub: "Game Art Tales — Pass V2",
      bg: "#1E1E1E",
      refPath: path.join(REF_SET1, "Ow2h6s11xjo_final_potion_closeup.png"),
      svg: buildStarPotionV2Svg(),
      labelColor: "#B9F8E8",
    },
    {
      key: "notepad",
      title: "4. 2.5D Quest Notepad (0GOraNSc80M)",
      sub: "Ilya Petrov / IP LAB — Pass V2",
      bg: "#4F84E8",
      refPath: path.join(REF_SET2, "0GOraNSc80M_final_ref.png"),
      svg: buildQuestNotepadSvg(),
      labelColor: "#FFD6E2",
    },
    {
      key: "bell",
      title: "5. Jade Crest & Gold Bell (ZL6C0fi2qjc)",
      sub: "Agatha Richards AAA UI — Pass V2",
      bg: "#14242A",
      refPath: path.join(REF_SET2, "ZL6C0fi2qjc_bell_closeup_ref.png"),
      svg: buildGenshinBellSvg(),
      labelColor: "#F5E2B8",
    },
  ];

  // Create outer board frame first, then add each column cleanly in fast chunks
  const boardRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: "1:1 Pro Figma Vector Icon Mastery (5 Tutorials)",
        x: 0,
        y: 0,
        width: boardW,
        height: boardH,
        fills: "#11131B",
        cornerRadius: 24,
        clipsContent: false,
      },
    ],
  });
  const boardId = boardRes.nodes[0].id;

  await rpc("create_nodes", {
    parentId: boardId,
    nodes: [
      {
        type: "TEXT",
        name: "BoardTitle",
        x: 48,
        y: 28,
        characters: "1:1 PRO FIGMA VECTOR TUTORIAL REPLICATIONS — TOP ROW: TUTORIAL REF | BOTTOM ROW: OUR EDITABLE VECTORS",
        fontName: { family: "Inter", style: "Bold" },
        fontSize: 24,
        fills: "#FFFFFF",
      },
      {
        type: "TEXT",
        name: "BoardSub",
        x: 48,
        y: 62,
        characters: "5 Pro YouTube Vector Tutorials Studied Frame-by-Frame & Replicated 1:1 with Sculpted Cubic Bézier Vectors (Zero Warnings, Pure Editable Figma Layers)",
        fontName: { family: "Inter", style: "Medium" },
        fontSize: 14,
        fills: "#9AA2BA",
      },
    ],
  });

  const vecIds = {};
  for (let idx = 0; idx < items.length; idx++) {
    const it = items[idx];
    const x = startX + idx * (cardW + gap);
    const colRes = await rpc("create_nodes", {
      parentId: boardId,
      nodes: [
        {
          type: "TEXT",
          name: `Title_${it.key}`,
          x,
          y: 102,
          characters: it.title,
          fontName: { family: "Inter", style: "Bold" },
          fontSize: 16,
          fills: it.labelColor,
        },
        {
          type: "FRAME",
          name: `RefCard_${it.key}`,
          x,
          y: 130,
          width: cardW,
          height: 360,
          fills: it.bg,
          cornerRadius: 16,
          clipsContent: true,
        },
        {
          type: "TEXT",
          name: `Sub_${it.key}`,
          x,
          y: 500,
          characters: `OUR 1:1 VECTOR (${it.sub})`,
          fontName: { family: "Inter", style: "Bold" },
          fontSize: 12,
          fills: "#8FA0C0",
        },
        {
          type: "FRAME",
          name: `VecCard_${it.key}`,
          x,
          y: 522,
          width: cardW,
          height: cardW,
          fills: it.bg,
          cornerRadius: 16,
          clipsContent: true,
        },
      ],
    });
    const refFrame = colRes.nodes[1].id;
    const vecFrame = colRes.nodes[3].id;
    vecIds[it.key] = vecFrame;

    await importRefImage(refFrame, it.refPath, `Ref_${it.key}`, 0, 0, cardW, 360);
    await rpc("import_svg", {
      parentId: vecFrame,
      name: `Vectors_${it.key}`,
      x: 0,
      y: 0,
      width: cardW,
      height: cardW,
      svg: it.svg,
    });
    console.log(`Placed ref + editable vector for ${it.key}`);
  }

  // Zoom Daniel's live Figma viewport cleanly onto Board 1!
  await rpc("set_selection", { nodeIds: [boardId], scrollTo: true });

  // Export individual 2x PNGs + full showcase board!
  for (const it of items) {
    await saveExport(vecIds[it.key], `v2_icon_${it.key}.png`, 2);
  }
  await saveExport(boardId, "v2_full_5icon_board.png", 0.75);
  console.log("ALL_5_ICONS_V2_DONE", JSON.stringify({ boardId, vecIds }));
}

main().catch((err) => {
  console.error("FATAL:", err);
  process.exit(1);
});
