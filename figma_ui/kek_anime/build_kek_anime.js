// Kek "anime TD unit inventory" (BeNTYzzQVcA) rebuilt in Figma. Irregular shapes = pen-traced paths (study/shapes.json).
// Layout + values from study/STEPS.md. Usage: node build_kek_anime.js <pageId> <xoffset> [vN]
const http = require("node:http"), path = require("node:path"), fs = require("node:fs");
const PAGE = process.argv[2], OX = Number(process.argv[3] || 10000), VER = process.argv[4] || "v1";
const A = "C:\\Users\\Eriol\\figma-mcp\\assets", K = path.join(A, "KekUIEssentials");
const REF = path.join(A, "ref_kek_anime", "ref_1920.png");
const SH = Object.fromEntries(JSON.parse(fs.readFileSync(path.join(__dirname, "study", "shapes.json"))).map((s) => [s.name, s]));
const W = 1920, H = 979;
let rid = 1;
const rpc = (m, p) => new Promise((res, rej) => { const b = JSON.stringify({ jsonrpc: "2.0", id: rid++, method: m, params: p });
  const q = http.request({ host: "127.0.0.1", port: 3056, path: "/mcp", method: "POST", headers: { "content-type": "application/json", accept: "application/json", "content-length": Buffer.byteLength(b) } },
    (r) => { let s = ""; r.on("data", (c) => (s += c)); r.on("end", () => { try { res(JSON.parse(s)); } catch (e) { rej(new Error(s.slice(0, 200))); } }); }); q.on("error", rej); q.end(b); });
const TF = (deg) => { const r = deg * Math.PI / 180, c = Math.cos(r), sn = Math.sin(r); return [[c, sn, 0.5 - 0.5 * c - 0.5 * sn], [-sn, c, 0.5 + 0.5 * sn - 0.5 * c]]; };
const fixG = (n) => { for (const k of ["fills", "strokes"]) { const f = n[k]; if (f && f.type === "GRADIENT_LINEAR" && f.stops) n[k] = { type: "GRADIENT_LINEAR", gradientTransform: TF(f.angle === 90 ? 90 : f.angle), gradientStops: f.stops }; } return n; };
async function call(n, a) { if (a && a.nodes) a.nodes.forEach(fixG); const r = await rpc("tools/call", { name: n, arguments: a }); const t = r.result.content.map((c) => c.text || "").join("");
  if (r.result.isError) throw new Error(n + ": " + t); try { return JSON.parse(t); } catch { return t; } }
function idOf(o) { if (!o || typeof o !== "object") return null; if (typeof o.id === "string" && /\d+:\d+/.test(o.id)) return o.id;
  for (const k of ["node", "nodes", "created", "result", "results"]) { const v = o[k]; if (v) { const r = idOf(Array.isArray(v) ? v[0] : v); if (r) return r; } } return null; }

const F = { family: "Fredoka One", style: "Regular" };
const poly = (pts) => "M" + pts.map((p) => p.join(",")).join(" L") + " Z";
const M = { family: "Montserrat", style: "ExtraBold" };
const svgDoc = (body, defs = "") => `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}"><defs>${defs}</defs>${body}</svg>`;
const lin = (id, stops, x2 = 1, y2 = 0) => `<linearGradient id="${id}" x1="0" y1="0" x2="${x2}" y2="${y2}">${stops.map(([o, c]) => `<stop offset="${o}" stop-color="${c}"/>`).join("")}</linearGradient>`;
const TIER = [["#E0305A", "#5A0F22"], ["#F8B655", "#6B3A08"], ["#B6FF52", "#2F5A0A"]];

(async () => {
  await rpc("initialize", { protocolVersion: "2025-06-18", capabilities: {} });
  if (!process.argv[4]) { const r = await call("import_asset", { path: REF, parentId: PAGE, x: OX, y: 1200, width: W, height: H, name: "REF Kek anime inventory 30:31" });
    await call("set_properties", { nodeId: idOf(r), props: { locked: true } }); }
  const name = "Kek Anime Inventory (" + VER + ")";
  let root; try { root = idOf(await call("create_nodes", { parentId: PAGE, nodes: [{ type: "FRAME", name, x: OX, y: Number(process.env.OY || 3200), width: W, height: H, fills: "#3D423C", clipsContent: true }] })); } catch (e) {}
  for (let t = 0; !root && t < 5; t++) { await new Promise((r) => setTimeout(r, 4000)); try { root = idOf(await call("find_nodes", { name, type: "FRAME", limit: 1 })); } catch (e) {} }
  if (!root) throw new Error("root frame not found");
  const svg = async (nm, doc, props) => { const id = idOf(await call("import_svg", { svg: doc, parentId: root, name: nm, x: 0, y: 0 })); if (props) await call("set_properties", { nodeId: id, props }); return id; };
  const img = async (nm, file, x, y, w, h, props) => { const id = idOf(await call("import_asset", { path: path.join(K, file), parentId: root, name: nm, x, y, width: w, height: h })); if (props) await call("set_properties", { nodeId: id, props }); return id; };
  const glow = (c, r, s = 0) => ({ type: "DROP_SHADOW", color: c, offset: { x: 0, y: 0 }, radius: r, spread: s });

  // 0:46-3:00 base: near-black violet, pink stroke, outer glow, inner glow 15% (=white inner shadow), notched under the header (pen path)
  await svg("MainPanel", svgDoc(`<path d="${SH.Main_Panel.svg}" fill="url(#g)" stroke="#D6A3DB" stroke-width="5" stroke-linejoin="round"/>`,
    lin("g", [[0, "#1A0B22"], [0.55, "#0F0714"], [1, "#24102E"]], 1, 1)), { effects: [glow("#E7B8F0AA", 40, 4), glow("#000000FF", 0, 9)] });
  // 3:26 bottom grid strip: square halftone in Color Dodge (purple dots)
  // 3:26 bottom strip: dark band + square (diamond) halftone in Color Dodge, big on the left shrinking to the right
  await svg("BottomStrip", svgDoc(`<rect x="222" y="792" width="1016" height="118" fill="url(#s)"/>`, lin("s", [[0, "#12081C"], [0.3, "#2A0C44"], [1, "#6A22A8"]], 0, 1)));
  // 17:00 his file kek_square_halftone_3 (radial diamonds, white), masked to the bottom-left of the panel: first copy Normal 30%, copies Overlay 30-50%
  const strip = idOf(await call("create_nodes", { parentId: root, nodes: [{ type: "FRAME", name: "StripHalftones", x: 222, y: 792, width: 1016, height: 118, fills: [], clipsContent: true }] }));
  const KA = "..\\kek_anime_assets\\";
  for (const [x, y, sz, bm, op] of [[-170, -150, 394, "OVERLAY", 0.9], [792, -150, 394, "OVERLAY", 0.9]])
    await call("set_properties", { nodeId: idOf(await call("import_asset", { path: path.join(K, KA + "bottom_strip_pattern_kek_square_halftone_3.png"), parentId: strip, name: "kek_square_halftone_3", x, y, width: sz, height: sz })), props: { blendMode: bm, opacity: op } });

  // inspector column boxes
  for (const [nm, x, y, w, h] of [["InspectTitle", 1286, 196, 390, 133], ["InspectButtons", 1286, 700, 390, 218]])
    await call("create_nodes", { parentId: root, nodes: [{ type: "RECTANGLE", name: nm, x, y, width: w, height: h, cornerRadius: 12, fills: "#0F0714", strokes: "#FFFFFF", strokeWeight: 5, strokeAlign: "INSIDE", effects: [glow("#E7B8F088", 30, 2)] }] });

  // 24:00 unit slots live in a ScrollingFrame (clips): all rows full 128 px, row 3 cut by the frame, not shortened
  const FX = 262, FY = 372, FW = 942, FH = 418;
  const scroll = idOf(await call("create_nodes", { parentId: root, nodes: [{ type: "FRAME", name: "ScrollingFrame", x: FX, y: FY, width: FW, height: FH, fills: [], clipsContent: true }] }));
  const slots = []; let hatch = "", clips = "";
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) {
    const x = 270 + c * 153.5 - FX, y = 382 + r * 152 - FY, [hi, lo] = TIER[r];
    slots.push({ type: "RECTANGLE", name: `Slot_${r}_${c}`, x, y, width: 128, height: 128, cornerRadius: 8, fills: { type: "GRADIENT_LINEAR", angle: 135, stops: [{ position: 0, color: hi }, { position: 1, color: lo }] },
      strokes: c === 0 && r === 0 ? "#FFFFFF" : hi, strokeWeight: 4, strokeAlign: "INSIDE", effects: [glow("#000000CC", 0, 4)] });
    clips += `<clipPath id="c${r}${c}"><rect x="${x + 6}" y="${y + 6}" width="116" height="116" rx="5"/></clipPath>`;
    hatch += `<g clip-path="url(#c${r}${c})">${[...Array(12)].map((_, i) => `<path d="M${x - 128 + i * 22},${y + 128} l128,-128 l10,0 l-128,128 Z"/>`).join("")}</g>`;
  }
  await call("create_nodes", { parentId: scroll, nodes: slots });
  const st = idOf(await call("import_svg", { svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${FW}" height="${FH}" viewBox="0 0 ${FW} ${FH}" fill="#FFFFFF"><defs>${clips}</defs>${hatch}</svg>`, parentId: scroll, name: "SlotStripes", x: 0, y: 0 }));
  await call("set_properties", { nodeId: st, props: { opacity: 0.18 } });

  // 4:00 search, filter, lock
  await call("create_nodes", { parentId: root, nodes: [
    { type: "RECTANGLE", name: "SearchBar", x: 248, y: 278, width: 492, height: 62, cornerRadius: 10, fills: "#000000", opacity: 0.55 },
    { type: "TEXT", name: "SearchText", characters: "Search...", x: 300, y: 294, fontSize: 28, fontName: M, fills: "#8C8394" },
    ...[[762, "Filter"], [848, "Lock"]].map(([x, n]) => ({ type: "RECTANGLE", name: n + "Btn", x, y: 274, width: 70, height: 70, cornerRadius: 10,
      fills: { type: "GRADIENT_LINEAR", angle: 90, stops: [{ position: 0, color: "#FFFFFF" }, { position: 0.35, color: "#D17EE6" }, { position: 1, color: "#C21BD6" }] }, strokes: "#1A0A22", strokeWeight: 4, strokeAlign: "OUTSIDE" })),
    { type: "TEXT", name: "Count", characters: "49", x: 995, y: 218, fontSize: 40, fontName: M, fills: "#FFFFFF" },
    { type: "TEXT", name: "CountMax", characters: "/100", x: 1050, y: 218, fontSize: 40, fontName: M, fills: "#B34BE8" },
  ] });
  await img("SearchIcon", "../icons_pets/magnifier_white.png", 262, 292, 32, 32, { opacity: 0.6 });
  await img("LockIcon", "../icons_pets/lock_white.png", 866, 290, 34, 38);

  // 4:30-8:00 header blade (pen path): shadow copy, gradient body, halftone tips, glimmers, halftone
  await svg("HeaderShadow", svgDoc(`<path d="${SH.Header_Shadow.svg}" fill="#1A0A20" opacity="0.85"/>`));
  await svg("HeaderBlade", svgDoc(`<path d="${SH.Header_Blade.svg}" fill="url(#h)" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="miter" stroke-miterlimit="8"/>`,
    lin("h", [[0, "#E6C6F2"], [0.3, "#F2C4F2"], [0.55, "#F47DF8"], [0.78, "#C040E0"], [1, "#7A1FB8"]])), { effects: [{ type: "DROP_SHADOW", color: "#00000073", offset: { x: 0, y: 4 }, radius: 0, spread: 0 }, glow("#F47DF855", 24, 0)] });
  // 6:48 / 7:32 his textures clipped to the blade: circle_halftone_3 Overlay 30%, scorch_3 claw (Overlay copy + dark shadow copy)
  const hdr = idOf(await call("create_nodes", { parentId: root, nodes: [{ type: "FRAME", name: "HeaderTextures", x: 0, y: 0, width: W, height: H, fills: [], clipsContent: false }] }));
  // his textures, pre-cut to the blade shape in Python (premask.py) so nothing leaks outside it
  const TEX = [["t_ht_left", "header_circle_halftone_kek_circle_halftone_3.png", 60, 95, 230, 212, "OVERLAY", 0.4], ["t_ht_right", "header_circle_halftone_kek_circle_halftone_3.png", 830, 140, 200, 184, "OVERLAY", 0.55],
    ["t_claw_shadow", "header_claw_texture_kek_scorch_3.png", 560, 64, 420, 420, "MULTIPLY", 0.5], ["t_claw_refl", "header_claw_texture_kek_scorch_3.png", 560, 57, 420, 420, "OVERLAY", 0.35]];
  require("node:child_process").execFileSync("py", ["-3", path.join(__dirname, "premask.py"), JSON.stringify(TEX.map((t) => t.slice(0, 6)))]);
  for (const [nm, , , , , , bm, op] of TEX) {
    const id = idOf(await call("import_asset", { path: path.join(A, "kek_anime_assets", "masked", nm + ".png"), parentId: hdr, name: nm, x: 0, y: 0, width: W, height: H }));
    await call("set_properties", { nodeId: id, props: { blendMode: bm, opacity: op } }); }
  // 7:47 glimmers: 3 slashes, thick / mid / skinny, Overlay
  await svg("Glimmers", svgDoc(["Glimmer_L", "Glimmer_M", "Glimmer_R"].map((n) => `<path d="${SH[n].svg}" fill="#FFFFFF"/>`).join("")), { blendMode: "OVERLAY", effects: [glow("#FFFFFFAA", 10)] });
  await svg("GlimmersCore", svgDoc(["Glimmer_L", "Glimmer_M", "Glimmer_R"].map((n) => `<path d="${SH[n].svg}" fill="#FFFFFF"/>`).join("")), { opacity: 0.8 });
  // 9:00 title inverted: panel-colour text with a thick white stroke
  await call("create_nodes", { parentId: root, nodes: [{ type: "TEXT", name: "Title", characters: "Inventory", x: 205, y: 160, fontSize: 56, fontName: M, fills: "#140A1C", strokes: "#FFFFFF", strokeWeight: 6, strokeAlign: "OUTSIDE" }] });
  // 11:00 close splat (pen path)
  // 12:44-14:00 close: one pen shape twice - white copy behind (rot -5, scale 1.02, shifted), red on top with gradient, white X
  await svg("CloseWhite", svgDoc(`<path d="${SH.Close_White.svg_abs || SH.Close_White.svg}" fill="#FFFFFF"/>`), { effects: [glow("#00000080", 6)] });
  await svg("CloseRed", svgDoc(`<path d="${SH.Close_Red.svg}" fill="url(#cg)"/>`, lin("cg", [[0, "#F351C3"], [0.33, "#F942A8"], [0.66, "#F72D65"], [1, "#F60D1E"]], 0, 1)));
  { let bx = SH.Close_X.box_build; if (typeof bx === "string") bx = JSON.parse(bx.replace(/'/g, '"')); if (Array.isArray(bx)) bx = { x: bx[0], y: bx[1], w: bx[2], h: bx[3] }; await call("create_nodes", { parentId: root, nodes: [{ type: "TEXT", name: "CloseX", characters: "X", x: bx.x - 10, y: bx.y - 14, width: bx.w + 20, fontSize: 58, fontName: M, textAlignHorizontal: "CENTER", fills: "#FFFFFF" }] }); }
  // 18:45-20:00 Kek button (study/BUTTONS.md): flat colour + hand-painted white wash (=white polygon) + slash,
  // Overlay -9 deg deepen, inverted-satin light band, Bevel Down as inner shadows, #1A0A22 spread outline, #F020E0 glow
  const BC = { green: "#30F83C", pink: "#E030D8", yellow: "#F8C030", red: "#F04050", orange: "#F89040", blue: "#40A0F0" };
  const makeBtn = async (n, t, x, y, w, h, col, fs) => {
    const sx = w / 197, sy = h / 58, P = (px, py) => `${(px * sx).toFixed(1)},${(py * sy).toFixed(1)}`;
    await call("create_nodes", { parentId: root, nodes: [{ type: "RECTANGLE", name: n + "_Outline", x, y, width: w, height: h, cornerRadius: 9, fills: "#1A0A22",
      effects: [glow("#1A0A22FF", 3, 3), glow("#F020E040", 12), { type: "DROP_SHADOW", color: "#00000059", offset: { x: 0, y: 3 }, radius: 0, spread: 0 }] }] });
    const face = idOf(await call("create_nodes", { parentId: root, nodes: [{ type: "FRAME", name: n, x, y, width: w, height: h, cornerRadius: 9, clipsContent: true, fills: BC[col],
      effects: [{ type: "INNER_SHADOW", color: "#00000040", offset: { x: 0, y: -3 }, radius: 2, spread: 0 }, { type: "INNER_SHADOW", color: "#FFFFFF59", offset: { x: 0, y: 1 }, radius: 1, spread: 0 }] }] }));
    // painted wash = white with a feathered lower edge that rises to the right (his brushed glow), soft slash streak, light satin band
    await call("import_svg", { parentId: face, name: "Paint", x: 0, y: 0, svg: `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}" viewBox="0 0 ${w} ${h}"><defs>
      <linearGradient id="wv" x1="0" y1="0" x2="0.35" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.72"/><stop offset="0.4" stop-color="#FFFFFF" stop-opacity="0.62"/><stop offset="0.6" stop-color="#FFFFFF" stop-opacity="0.3"/><stop offset="0.74" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
      <linearGradient id="sl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.45"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></linearGradient>
      <radialGradient id="sb"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.2"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"/></radialGradient></defs>
      <path d="M${P(0, 0)} L${P(178, 0)} L${P(150, 58)} L${P(0, 58)} Z" fill="url(#wv)"/>
      <path d="M${P(185, 0)} L${P(191, 0)} L${P(163, 58)} L${P(157, 58)} Z" fill="url(#sl)"/>
      <ellipse cx="${(95 * sx).toFixed(1)}" cy="${(50 * sy).toFixed(1)}" rx="${(70 * sx).toFixed(1)}" ry="${(9 * sy).toFixed(1)}" fill="url(#sb)"/></svg>` });
    await call("create_nodes", { parentId: face, nodes: [{ type: "RECTANGLE", name: "SideDeepen", x: 0, y: 0, width: w, height: h, blendMode: "OVERLAY",
      fills: { type: "GRADIENT_LINEAR", gradientTransform: [[0.988, 0.156, 0], [-0.156, 0.988, 0.08]], gradientStops: [{ position: 0, color: "#00000000" }, { position: 1, color: "#0000002E" }] } }] });
    await call("create_nodes", { parentId: root, nodes: [{ type: "TEXT", name: n + "_Text", characters: t, x, y: y + h / 2 - fs * 0.64, width: w, fontSize: fs, fontName: { family: "Montserrat", style: "Black" },
      textAlignHorizontal: "CENTER", fills: "#FFFFFF", strokes: "#100814", strokeWeight: 3, strokeAlign: "OUTSIDE", effects: [{ type: "DROP_SHADOW", color: "#10081499", offset: { x: 0, y: 2 }, radius: 0, spread: 0 }] }] });
  };
  for (const a of [["EquipBest", "Equip Best", 408, 830, 197, 58, "green", 27], ["Teams", "Teams", 632, 830, 197, 58, "pink", 27], ["SellMode", "Sell Mode", 856, 830, 197, 58, "yellow", 27],
    ...[["Equip", "green"], ["Favorite", "orange"], ["Feed", "red"], ["Upgrade", "pink"], ["Lock", "blue"], ["Sell", "yellow"]].map(([t, c], i) => ["I_" + t, t, [1315, 1490][i % 2], [725, 787, 849][i >> 1], 155, 48, c, 22])])
    await makeBtn(...a);
  await call("create_nodes", { parentId: root, nodes: [
    // inspector title
    { type: "TEXT", name: "UnitName", characters: "Executioner", x: 1310, y: 210, fontSize: 38, fontName: M, fills: "#FFFFFF" },
    { type: "TEXT", name: "Rarity", characters: "Mythical", x: 1310, y: 252, fontSize: 24, fontName: M, fills: "#F0208A" },
    { type: "TEXT", name: "Level", characters: "Lv. 25", x: 1310, y: 290, fontSize: 18, fontName: M, fills: "#C9A6E6" },
    { type: "TEXT", name: "Tradable", characters: "Tradable Unit", x: 1520, y: 290, fontSize: 18, fontName: M, fills: "#7CF262" },
  ] });
  await call("import_asset", { path: path.join(A, "kek_anime_assets", "placeholder_character.png"), parentId: root, name: "Placeholder_Character", x: 1290, y: 345, width: 360, height: 355 });
  // 21:00 stat pills: gradient fill + gradient stroke, icon breaks the outline, tier on the stroke
  const PILL = [["256.2K", "SSS+", "#3BD16F"], ["18.5s", "A+", "#F04A8A"], ["144", "B+", "#8A4AF0"]];
  await call("create_nodes", { parentId: root, nodes: PILL.flatMap(([v, t, c], i) => { const y = [365, 443, 520][i]; return [
    { type: "RECTANGLE", name: "Pill" + i, x: 1640, y, width: 225, height: 58, cornerRadius: 29, fills: { type: "GRADIENT_LINEAR", angle: 0, stops: [{ position: 0, color: c }, { position: 1, color: "#1A0A22" }] }, strokes: c, strokeWeight: 5, strokeAlign: "INSIDE", effects: [glow("#000000FF", 0, 4)] },
    { type: "ELLIPSE", name: "PillIcon" + i, x: 1620, y: y - 8, width: 74, height: 74, fills: c, strokes: "#1A0A22", strokeWeight: 4 },
    { type: "TEXT", name: "PillVal" + i, characters: v, x: 1700, y: y + 12, width: 150, fontSize: 30, fontName: M, textAlignHorizontal: "CENTER", fills: "#FFFFFF", strokes: "#1A0A22", strokeWeight: 3, strokeAlign: "OUTSIDE" },
    { type: "TEXT", name: "PillTier" + i, characters: t, x: 1760, y: y - 12, fontSize: 18, fontName: M, fills: "#FFFFFF", strokes: "#1A0A22", strokeWeight: 3, strokeAlign: "OUTSIDE" }]; }) });
  // placeholders for art I don't have (character render, unit portraits)
  // placeholders (cut from his final frame): character render + unit portrait in every slot
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) {
    const id = idOf(await call("import_asset", { path: path.join(A, "kek_anime_assets", "placeholder_portrait.png"), parentId: scroll, name: `Placeholder_Portrait_${r}_${c}`, x: 270 + c * 153.5 - FX + 6, y: 382 + r * 152 - FY + 6, width: 116, height: 116 }));
    await call("set_properties", { nodeId: id, props: { cornerRadius: 5, opacity: 0.9 } }); }
  console.log(JSON.stringify({ root }));
})().catch((e) => { console.error(e.message); process.exit(1); });
