const http = require("http");
const fs = require("fs");
const path = require("path");
const { execFileSync } = require("child_process");

const PAGE_ID = "149:6272";
const BOARD_NAME = "2. Reverse-Engineered Roblox Asset Library Vectors (1:1)";
const OUT_DIR = "C:\\Users\\Eriol\\.gemini\\antigravity\\scratch\\roblox_3d_craft\\figma_vectors_1to1";
const PACK_ROOT = "D:\\Assets\\04 Asset Library\\BuiltByBit\\Roblox UI\\Free Icon Pack\\Free Icon Pack 3.0.1 (Basic)\\Item";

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

// Delete ONLY any previous instance of Board 2; never touch Board 1 or other page content.
async function clearPreviousBoard2() {
  const info = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const ids = (info.children || [])
    .filter((c) => c.name === BOARD_NAME)
    .map((c) => c.id);
  if (ids.length) {
    await rpc("delete_nodes", { nodeIds: ids });
    console.log(`Removed ${ids.length} previous "${BOARD_NAME}" frame(s) on page ${PAGE_ID}`);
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
// 1. CROWN (Crown 2nd Outline 256px.png)
// Sculpted royal gold crown with back orange arch, red velvet cushions,
// diagonal gold sheen band, curved orange rim shadow, and #040435 sticker outline.
// ============================================================================
function buildCrownSvg() {
  const backPeak = "M 128 51 L 166 102 L 90 102 Z";
  const leftTipBack = "M 14 82 C 28 84, 44 92, 54 103 L 40 112 L 15 91 Z";
  const rightTipBack = "M 242 82 C 228 84, 212 92, 202 103 L 216 112 L 241 91 Z";
  const leftCushion = "M 45 110 C 49 92, 82 88, 98 106 C 106 117, 108 145, 96 158 C 82 167, 56 162, 50 144 Z";
  const rightCushion = "M 211 110 C 207 92, 174 88, 158 106 C 150 117, 148 145, 160 158 C 174 167, 200 162, 206 144 Z";
  const crownFront =
    "M 15 88 " +
    "C 32 95, 53 116, 58 144 " +
    "C 61 159, 86 166, 98 154 " +
    "C 107 145, 105 131, 95 125 " +
    "C 87 119, 88 104, 99 94 " +
    "L 128 76 L 157 94 " +
    "C 168 104, 169 119, 161 125 " +
    "C 151 131, 149 145, 158 154 " +
    "C 170 166, 195 159, 198 144 " +
    "C 203 116, 224 95, 241 88 " +
    "C 234 106, 221 125, 223 145 " +
    "C 225 164, 229 181, 225 198 " +
    "C 192 204, 160 205, 128 205 " +
    "C 96 205, 64 204, 31 198 " +
    "C 27 181, 31 164, 33 145 " +
    "C 35 125, 22 106, 15 88 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" viewBox="0 0 256 256">
  <defs>
    <clipPath id="crownFrontClip">
      <path d="${crownFront}"/>
    </clipPath>
    <clipPath id="leftCushClip">
      <path d="${leftCushion}"/>
    </clipPath>
    <clipPath id="rightCushClip">
      <path d="${rightCushion}"/>
    </clipPath>
  </defs>

  <!-- Unified #040435 sticker outline -->
  <g fill="#040435" stroke="#040435" stroke-width="25" stroke-linejoin="round" stroke-linecap="round">
    <path d="${backPeak}"/>
    <path d="${leftTipBack}"/>
    <path d="${rightTipBack}"/>
    <path d="${leftCushion}"/>
    <path d="${rightCushion}"/>
    <path d="${crownFront}"/>
  </g>

  <!-- Back center arch + crisp white peak -->
  <path d="${backPeak}" fill="#FF7E27"/>
  <path d="M 128 59 L 156 96 L 100 96 Z" fill="#FFFFFF"/>

  <!-- Back left & right tight orange tip extrusions -->
  <path d="${leftTipBack}" fill="#FF7E27"/>
  <path d="${rightTipBack}" fill="#FF7E27"/>

  <!-- Velvet cushions with outer crimson shadow & smooth pink crescent highlight -->
  <g clip-path="url(#leftCushClip)">
    <path d="${leftCushion}" fill="#D31E49"/>
    <path d="M 48 117 C 58 106, 86 105, 98 116 C 102 128, 96 150, 82 153 C 68 156, 52 146, 48 117 Z" fill="#F7375C"/>
    <path d="M 48 114 C 60 103, 85 103, 98 113 L 96 117 C 84 110, 62 110, 50 119 Z" fill="#FDC1CD"/>
  </g>
  <g clip-path="url(#rightCushClip)">
    <path d="${rightCushion}" fill="#D31E49"/>
    <path d="M 208 117 C 198 106, 170 105, 158 116 C 154 128, 160 150, 174 153 C 188 156, 204 146, 208 117 Z" fill="#F7375C"/>
    <path d="M 208 114 C 196 103, 171 103, 158 113 L 160 117 C 172 110, 194 110, 206 119 Z" fill="#FDC1CD"/>
  </g>

  <!-- Front gold crown body + diagonal sheen + sharp bottom rim shadow -->
  <path d="${crownFront}" fill="#FFC41D"/>
  <g clip-path="url(#crownFrontClip)">
    <path d="M 148 78 L 184 112 L 122 196 L 38 196 Z" fill="#FFD41F"/>
    <path d="M 31 198 C 76 179, 180 179, 225 198 L 225 212 L 31 212 Z" fill="#FF9124"/>
  </g>
</svg>`;
}

// ============================================================================
// 2. SWORD (Sword 2nd Outline 256px.png)
// Chunky 45-deg diamond-bevel cyan broadsword with 3D extruded gold crossguard,
// white specular glints on blade & grip, and #040435 sticker outline.
// ============================================================================
function buildSwordSvg() {
  const bladeSilhouette = "M 83 124 L 164 14 L 228 20 L 236 86 L 132 169 Z";
  const guardTop = "M 48 126 L 75 103 L 100 147 L 144 172 L 123 199 L 84 199 L 69 178 L 48 161 Z";
  const guardUnder = "M 48 161 L 69 178 L 84 199 L 123 199 L 144 172 L 144 187 L 122 214 L 82 214 L 67 199 L 48 178 Z";
  const gripSilhouette = "M 53 176 L 68 175 L 77 188 L 62 204 L 46 189 Z";
  const pommelFull = "M 21 201 L 43 180 L 69 206 L 69 220 L 47 241 L 21 215 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" viewBox="0 0 256 256">
  <!-- Unified #040435 sticker outline -->
  <g fill="#040435" stroke="#040435" stroke-width="25" stroke-linejoin="round" stroke-linecap="round">
    <path d="${bladeSilhouette}"/>
    <path d="${guardTop}"/>
    <path d="${guardUnder}"/>
    <path d="${gripSilhouette}"/>
    <path d="${pommelFull}"/>
  </g>

  <!-- Cyan broadsword blade facets (matched thicker lower-right bevel & broader white glint) -->
  <path d="M 83 124 L 164 14 L 228 20 L 99 147 Z" fill="#4DC9FF"/>
  <path d="M 99 147 L 228 20 L 236 86 L 132 169 Z" fill="#33A8FF"/>
  <path d="M 118 158 L 234 68 L 236 86 L 132 169 Z" fill="#3386FF"/>
  <!-- Crisp white upper-left blade specular highlight -->
  <path d="M 164 14 L 204 18 L 164 31 L 126 65 Z" fill="#FFFFFF"/>

  <!-- 3D extruded guard underside -->
  <path d="${guardUnder}" fill="#FF6724"/>

  <!-- Grip between guard and pommel -->
  <path d="M 55 174 L 68 177 L 75 190 L 62 203 L 48 188 Z" fill="#FF941F"/>
  <path d="M 58 174 L 75 189 L 61 203 L 65 188 Z" fill="#FFFFFF"/>

  <!-- Gold crossguard top faces -->
  <path d="M 48 126 L 75 103 L 100 147 L 69 178 L 48 161 Z" fill="#FFB41F"/>
  <path d="M 100 147 L 144 172 L 123 199 L 84 199 L 69 178 Z" fill="#FF941F"/>

  <!-- Chunky 3D square pommel -->
  <path d="M 21 201 L 47 227 L 69 206 L 69 220 L 47 241 L 21 215 Z" fill="#FF6724"/>
  <path d="M 21 201 L 43 180 L 69 206 L 47 227 Z" fill="#FFB41F"/>
</svg>`;
}

// ============================================================================
// 3. CHEST (Chest 2nd Outline 256px.png)
// Crisp royal crimson & gold treasure chest with diagonal gold sheen,
// 3D orange lip extrusions, keyhole emblem, white glints, and #040435 outline.
// ============================================================================
function buildChestSvg() {
  const outerBox =
    "M 14 35 L 50 35 L 50 40 L 205 40 L 205 35 L 241 35 " +
    "L 241 156 L 224 156 L 224 220 L 188 220 L 188 215 L 67 215 L 67 220 L 31 220 L 31 156 L 14 156 Z";

  const goldBodyClip =
    "M 14 35 L 50 35 L 50 103 L 205 103 L 205 35 L 241 35 " +
    "L 241 146 L 224 146 L 224 210 L 188 210 L 188 146 L 159 146 L 159 177 L 96 177 L 96 146 " +
    "L 67 146 L 67 210 L 31 210 L 31 146 L 14 146 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" viewBox="0 0 256 256">
  <defs>
    <clipPath id="chestGoldClip">
      <path d="${goldBodyClip}"/>
    </clipPath>
  </defs>

  <!-- Unified #040435 sticker outline -->
  <path d="${outerBox}" fill="#040435" stroke="#040435" stroke-width="25" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- Crimson lid panels (top darker band + lower bright band) -->
  <path d="M 49 40 L 206 40 L 206 70 L 49 70 Z" fill="#E02250"/>
  <path d="M 49 70 L 206 70 L 206 104 L 49 104 Z" fill="#F7375C"/>

  <!-- Lower crimson body recess + dark maroon base strip -->
  <path d="M 66 146 L 189 146 L 189 206 L 66 206 Z" fill="#F7375C"/>
  <path d="M 66 206 L 189 206 L 189 215 L 66 215 Z" fill="#9B1045"/>

  <!-- Gold frame & center lock plate -->
  <path d="${goldBodyClip}" fill="#FFB41F"/>

  <!-- Diagonal bright gold sheen across upper-left of gold frame (pure 45-deg parallel band) -->
  <g clip-path="url(#chestGoldClip)">
    <path d="M 50 70 L 106 103 L 31 178 L 14 178 L 14 106 Z" fill="#FFC41D"/>
  </g>

  <!-- 3D orange underside lip shadows -->
  <path d="M 14 146 L 31 146 L 31 156 L 14 156 Z" fill="#FF7B22"/>
  <path d="M 224 146 L 241 146 L 241 156 L 224 156 Z" fill="#FF7B22"/>
  <path d="M 67 146 L 96 146 L 96 156 L 67 156 Z" fill="#FF7B22"/>
  <path d="M 159 146 L 188 146 L 188 156 L 159 156 Z" fill="#FF7B22"/>
  <path d="M 96 177 L 159 177 L 159 188 L 96 188 Z" fill="#FF7B22"/>
  <path d="M 31 210 L 67 210 L 67 220 L 31 220 Z" fill="#FF7B22"/>
  <path d="M 188 210 L 224 210 L 224 220 L 188 220 Z" fill="#FF7B22"/>

  <!-- Center orange keyhole -->
  <path d="M 128 119 C 136.5 119, 143 125.5, 143 134 C 143 139.5, 140 144.2, 135.5 146.8 L 139.5 162.5 C 140.2 165.2, 138.2 167.5, 135.4 167.5 L 120.6 167.5 C 117.8 167.5, 115.8 165.2, 116.5 162.5 L 120.5 146.8 C 116 144.2, 113 139.5, 113 134 C 113 125.5, 119.5 119, 128 119 Z" fill="#FF7B22"/>

  <!-- Crisp white corner & lock plate specular glints -->
  <path d="M 14 35 L 49 35 L 22 48 L 14 73 Z" fill="#FFFFFF"/>
  <path d="M 159 146 L 159 177 L 127 177 L 150 169 Z" fill="#FFFFFF"/>
</svg>`;
}

// ============================================================================
// 4. SHIELD (Shield 2nd Outline 256px.png)
// Faceted icy-steel heraldic shield with 6 crisp bevel planes, 3D dark teal
// lower rim, recessed warm bronze crest with curved shadow, and white glints.
// ============================================================================
function buildShieldSvg() {
  const outerShield =
    "M 128 14 " +
    "C 148 48, 191 58, 224 36 " +
    "C 224 88, 215 146, 204 196 " +
    "L 128 241 L 52 196 " +
    "C 41 146, 32 88, 32 36 " +
    "C 65 58, 108 48, 128 14 Z";

  const innerCrest =
    "M 128 63 " +
    "C 140 84, 162 89, 179 77 " +
    "C 178 106, 174 132, 169 152 " +
    "L 128 177 L 87 152 " +
    "C 82 132, 78 106, 77 77 " +
    "C 94 89, 116 84, 128 63 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" viewBox="0 0 256 256">
  <defs>
    <clipPath id="shieldCrestClip">
      <path d="${innerCrest}"/>
    </clipPath>
  </defs>

  <!-- Unified #040435 sticker outline -->
  <path d="${outerShield}" fill="#040435" stroke="#040435" stroke-width="24" stroke-linejoin="round" stroke-linecap="round"/>

  <!-- 3D dark teal lower/outer extrusion base -->
  <path d="${outerShield}" fill="#266E7F"/>

  <!-- Top-left bright icy-blue bevel facet -->
  <path d="M 128 14 C 108 48, 65 58, 32 36 L 77 77 C 94 89, 116 84, 128 63 Z" fill="#71CBEA"/>
  <!-- Top-right steel-blue bevel facet -->
  <path d="M 128 14 L 128 63 C 140 84, 162 89, 179 77 L 224 36 C 191 58, 148 48, 128 14 Z" fill="#6BB5D6"/>
  <!-- Left side bevel facet (with subtle 3px outer dark rim reveal) -->
  <path d="M 32 36 C 35 84, 43 138, 55 180 L 87 152 C 82 132, 78 106, 77 77 Z" fill="#6BB5D6"/>
  <!-- Right side bevel facet (with subtle 3px outer dark rim reveal) -->
  <path d="M 224 36 L 179 77 C 178 106, 174 132, 169 152 L 201 180 C 213 138, 221 84, 224 36 Z" fill="#4AA6C6"/>
  <!-- Bottom-left bevel facet -->
  <path d="M 55 180 L 87 152 L 128 177 L 128 224 Z" fill="#4AA6C6"/>
  <!-- Bottom-right bevel facet -->
  <path d="M 201 180 L 128 224 L 128 177 L 169 152 Z" fill="#307D91"/>

  <!-- Recessed inner bronze emblem + wider curved right shadow -->
  <path d="${innerCrest}" fill="#B7522A"/>
  <g clip-path="url(#shieldCrestClip)">
    <path d="M 151 72 C 156 112, 143 148, 108 172 L 185 182 L 185 70 Z" fill="#AA4826"/>
  </g>

  <!-- Crisp white bevel specular glints (bold 2-leg top-left chevron + bottom-right corner) -->
  <path d="M 56 56 L 80 76 L 104 83 L 77 82 L 80 109 L 69 78 Z" fill="#FFFFFF"/>
  <path d="M 173 128 L 169 152 L 147 166 L 162 149 Z" fill="#FFFFFF"/>
</svg>`;
}

// ============================================================================
// 5. GOLDEN TROPHY (Golden Trophy 1st Outline 256px.png)
// Chunky 3D golden goblet with dual orange C-handles, brown inner hollow,
// diagonal bright gold rim sheen, crisp white cup glint, and #040435 outline.
// ============================================================================
function buildTrophySvg() {
  const leftHandleOuter = "M 64 90 C 28 88, 14 108, 14 132 C 14 166, 38 183, 72 175 L 92 163 L 76 144 C 66 150, 52 149, 46 141 C 41 134, 44 123, 56 122 L 68 122 Z";
  const rightHandleOuter = "M 192 90 C 228 88, 242 108, 242 132 C 242 166, 218 183, 184 175 L 164 163 L 180 144 C 190 150, 204 149, 210 141 C 215 134, 212 123, 200 122 L 188 122 Z";
  const cupBody = "M 50 108 L 206 108 C 194 158, 165 189, 128 189 C 91 189, 62 158, 50 108 Z";
  const rimWall = "M 34 58 L 222 58 L 218 96 C 215 117, 176 129, 128 129 C 80 129, 41 117, 38 96 Z";
  const baseSilhouette = "M 111 182 L 145 182 L 149 200 C 162 201, 170 204, 173 210 L 179 232 C 149 241, 107 241, 77 232 L 83 210 C 86 204, 94 201, 107 200 Z";

  return `<svg xmlns="http://www.w3.org/2000/svg" width="360" height="360" viewBox="0 0 256 256">
  <defs>
    <clipPath id="trophyRimTopClip">
      <ellipse cx="128" cy="58" rx="94" ry="41"/>
    </clipPath>
    <clipPath id="trophyInnerHollowClip">
      <ellipse cx="128" cy="58" rx="65" ry="24"/>
    </clipPath>
    <clipPath id="trophyCupClip">
      <path d="${cupBody}"/>
    </clipPath>
    <clipPath id="trophyBaseClip">
      <path d="M 83 210 C 86 202, 99 199, 128 199 C 157 199, 170 202, 173 210 L 179 232 C 149 241, 107 241, 77 232 Z"/>
    </clipPath>
  </defs>

  <!-- Unified #040435 sticker outline -->
  <g fill="#040435" stroke="#040435" stroke-width="25" stroke-linejoin="round" stroke-linecap="round">
    <path d="${leftHandleOuter}"/>
    <path d="${rightHandleOuter}"/>
    <path d="${baseSilhouette}"/>
    <path d="${cupBody}"/>
    <path d="${rimWall}"/>
    <ellipse cx="128" cy="58" rx="94" ry="41"/>
  </g>

  <!-- Left & Right C-handles (orange + deep orange top/inner edge accents) -->
  <path d="${leftHandleOuter}" fill="#FF6700"/>
  <path d="M 64 98 C 31 96, 16 113, 16 135 C 16 166, 40 182, 72 174 L 89 163 L 76 146 C 65 153, 50 152, 44 142 C 39 133, 44 120, 56 120 L 67 120 Z" fill="#FF9100"/>
  <path d="M 43 134 C 42 148, 56 156, 73 150 L 68 143 C 56 146, 47 141, 43 134 Z" fill="#FF6700"/>

  <path d="${rightHandleOuter}" fill="#FF6700"/>
  <path d="M 192 98 C 225 96, 240 113, 240 135 C 240 166, 216 182, 184 174 L 167 163 L 180 146 C 191 153, 206 152, 212 142 C 217 133, 212 120, 200 120 L 189 120 Z" fill="#FF9100"/>
  <path d="M 213 134 C 214 148, 200 156, 183 150 L 188 143 C 200 146, 209 141, 213 134 Z" fill="#FF6700"/>

  <!-- Pedestal base + stem -->
  <g clip-path="url(#trophyBaseClip)">
    <rect x="74" y="196" width="108" height="48" fill="#FFC41D"/>
    <path d="M 76 196 L 180 196 L 180 210 C 154 216, 102 216, 76 210 Z" fill="#FF9100"/>
    <ellipse cx="128" cy="202" rx="34" ry="7" fill="#FF6700"/>
  </g>
  <path d="M 111 182 L 145 182 L 149 205 C 136 208, 120 208, 107 205 Z" fill="#FFA522"/>

  <!-- Golden goblet bowl + under-rim shadow + crisp white lightning highlight -->
  <path d="${cupBody}" fill="#FFC41D"/>
  <g clip-path="url(#trophyCupClip)">
    <path d="M 46 106 L 210 106 L 204 128 C 168 140, 88 140, 52 128 Z" fill="#FFA522"/>
    <path d="M 50 112 L 95 126 L 67 132 L 80 167 L 54 146 Z" fill="#FFFFFF"/>
  </g>

  <!-- Thick cylindrical top rim wall -->
  <path d="${rimWall}" fill="#FFB41F"/>

  <!-- Top elliptical rim face (bright left half #FFD41F + warm right half #FFC41D, matched tilt) -->
  <ellipse cx="128" cy="58" rx="94" ry="41" fill="#FFC41D"/>
  <g clip-path="url(#trophyRimTopClip)">
    <path d="M 24 14 L 122 14 L 136 58 L 124 104 L 24 104 Z" fill="#FFD41F"/>
  </g>

  <!-- Inner cup hollow (deep brown upper shadow + warmer brown lower floor) -->
  <ellipse cx="128" cy="58" rx="65" ry="24" fill="#AA4826"/>
  <g clip-path="url(#trophyInnerHollowClip)">
    <ellipse cx="128" cy="72" rx="63" ry="21" fill="#CA6332"/>
  </g>
</svg>`;
}

function stitchComparison(refPng, vecPng, bgHex, outName) {
  const outPath = path.join(OUT_DIR, outName);
  // VecCard is 430x430 exported @2x = 860x860, with the icon placed at 35,35 size 360x360 -> @2x that's 70,70 size 720x720!
  // Composite the original 256x256 PNG scaled to 720x720 centered on an 860x860 matching background, then hstack!
  const bg = bgHex.replace("#", "0x");
  execFileSync("ffmpeg", [
    "-y",
    "-f", "lavfi", "-i", `color=c=${bg}:s=860x860:d=1`,
    "-i", refPng,
    "-i", vecPng,
    "-filter_complex",
    "[1:v]scale=720:720:flags=lanczos[ref];[0:v][ref]overlay=70:70[left];[left][2:v]hstack=inputs=2[out]",
    "-map", "[out]",
    "-frames:v", "1",
    outPath,
  ], { stdio: "pipe" });
  console.log(`Stitched comparison ${outName}`);
  return outPath;
}

async function main() {
  const passTag = process.argv[2] || "v1";
  await clearPreviousBoard2();

  const boardW = 2480;
  const boardH = 1040;
  const cardW = 430;
  const gap = 52;
  const startX = 48;

  const items = [
    {
      key: "crown",
      title: "1. Royal Crown (2nd Outline)",
      sub: `@classicdivines Free Pack 3.0.1 — Pass ${passTag.toUpperCase()}`,
      bg: "#171A2E",
      refPath: path.join(PACK_ROOT, "Crown", "256px", "Crown 2nd Outline 256px.png"),
      svg: buildCrownSvg(),
      labelColor: "#FFD41F",
    },
    {
      key: "sword",
      title: "2. Diamond Sword (2nd Outline)",
      sub: `@classicdivines Free Pack 3.0.1 — Pass ${passTag.toUpperCase()}`,
      bg: "#141D30",
      refPath: path.join(PACK_ROOT, "Sword", "256px", "Sword 2nd Outline 256px.png"),
      svg: buildSwordSvg(),
      labelColor: "#4DC9FF",
    },
    {
      key: "chest",
      title: "3. Treasure Chest (2nd Outline)",
      sub: `@classicdivines Free Pack 3.0.1 — Pass ${passTag.toUpperCase()}`,
      bg: "#1E1629",
      refPath: path.join(PACK_ROOT, "Chest", "256px", "Chest 2nd Outline 256px.png"),
      svg: buildChestSvg(),
      labelColor: "#FF94B2",
    },
    {
      key: "shield",
      title: "4. Faceted Shield (2nd Outline)",
      sub: `@classicdivines Free Pack 3.0.1 — Pass ${passTag.toUpperCase()}`,
      bg: "#121D26",
      refPath: path.join(PACK_ROOT, "Shield", "256px", "Shield 2nd Outline 256px.png"),
      svg: buildShieldSvg(),
      labelColor: "#71CBEA",
    },
    {
      key: "trophy",
      title: "5. Golden Trophy (1st Outline)",
      sub: `@classicdivines Free Pack 3.0.1 — Pass ${passTag.toUpperCase()}`,
      bg: "#1E1924",
      refPath: path.join(PACK_ROOT, "Trophy", "256w", "Golden Trophy 1st Outline 256px.png"),
      svg: buildTrophySvg(),
      labelColor: "#FFC41D",
    },
  ];

  const children = [
    {
      type: "TEXT",
      name: "BoardTitle",
      x: 48,
      y: 28,
      characters: "2. REVERSE-ENGINEERED ROBLOX ASSET LIBRARY VECTORS (1:1) — TOP: ORIGINAL 256px PNG | BOTTOM: EDITABLE FIGMA VECTORS",
      fontName: { family: "Montserrat", style: "ExtraBold" },
      fontSize: 22,
      fills: "#FFFFFF",
    },
    {
      type: "TEXT",
      name: "BoardSub",
      x: 48,
      y: 62,
      characters: "Free Icon Pack 3.0.1 (@classicdivines) Reverse-Engineered into 100% Editable, Sculpted Cubic Bézier Vectors with Exact Palette, 3/4 Extrusions & #040435 Sticker Outlines",
      fontName: { family: "Inter", style: "Medium" },
      fontSize: 14,
      fills: "#9AA2BA",
    },
  ];

  items.forEach((it, idx) => {
    const x = startX + idx * (cardW + gap);
    children.push(
      {
        type: "TEXT",
        name: `Title_${it.key}`,
        x,
        y: 102,
        characters: it.title,
        fontName: { family: "Montserrat", style: "Bold" },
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
      }
    );
  });

  const boardRes = await rpc("create_nodes", {
    parentId: PAGE_ID,
    nodes: [
      {
        type: "FRAME",
        name: BOARD_NAME,
        x: 0,
        y: 1120,
        width: boardW,
        height: boardH,
        fills: "#11131B",
        cornerRadius: 24,
        clipsContent: false,
        children,
      },
    ],
  });
  if (boardRes.warnings && boardRes.warnings.length) {
    console.log("Board warnings:", boardRes.warnings);
  }

  const boardId = boardRes.nodes[0].id;
  const boardTree = await rpc("get_node", { nodeId: boardId, depth: 2 });

  const vecIds = {};
  for (const it of items) {
    const refFrame = boardTree.children.find((n) => n.name === `RefCard_${it.key}`).id;
    const vecFrame = boardTree.children.find((n) => n.name === `VecCard_${it.key}`).id;
    vecIds[it.key] = vecFrame;

    await importRefImage(refFrame, it.refPath, `Ref_${it.key}`, 35, 0, 360, 360);
    await rpc("import_svg", {
      parentId: vecFrame,
      name: `Vectors_${it.key}`,
      x: 35,
      y: 35,
      width: 360,
      height: 360,
      svg: it.svg,
    });
    console.log(`Placed ref + editable vector for ${it.key}`);
  }

  await rpc("set_selection", { nodeIds: [boardId], scrollTo: true });

  const comparisons = {};
  for (const it of items) {
    const vecPng = await saveExport(vecIds[it.key], `ugc_${passTag}_${it.key}.png`, 2);
    comparisons[it.key] = stitchComparison(it.refPath, vecPng, it.bg, `compare_ugc_${passTag}_${it.key}.png`);
  }
  const boardPng = await saveExport(boardId, `ugc_${passTag}_board.png`, 0.75);

  console.log("UGC_BUILD_DONE", JSON.stringify({ passTag, boardId, vecIds, boardPng, comparisons }));
}

main().catch((err) => {
  console.error("FATAL:", err);
  process.exit(1);
});
