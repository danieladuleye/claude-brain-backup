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
  let root; try { root = idOf(await call("create_nodes", { parentId: PAGE, nodes: [{ type: "FRAME", name, x: OX, y: 0, width: W, height: H, fills: "#3D423C", clipsContent: true }] })); } catch (e) {}
  if (!root) root = idOf(await call("find_nodes", { parentId: PAGE, name }));
  const svg = async (nm, doc, props) => { const id = idOf(await call("import_svg", { svg: doc, parentId: root, name: nm, x: 0, y: 0 })); if (props) await call("set_properties", { nodeId: id, props }); return id; };
  const img = async (nm, file, x, y, w, h, props) => { const id = idOf(await call("import_asset", { path: path.join(K, file), parentId: root, name: nm, x, y, width: w, height: h })); if (props) await call("set_properties", { nodeId: id, props }); return id; };
  const glow = (c, r, s = 0) => ({ type: "DROP_SHADOW", color: c, offset: { x: 0, y: 0 }, radius: r, spread: s });

  // 0:46-3:00 base: near-black violet, pink stroke, outer glow, inner glow 15% (=white inner shadow), notched under the header (pen path)
  await svg("MainPanel", svgDoc(`<path d="${SH.Main_Panel.svg}" fill="url(#g)" stroke="#D6A3DB" stroke-width="5" stroke-linejoin="round"/>`,
    lin("g", [[0, "#1A0B22"], [0.55, "#0F0714"], [1, "#24102E"]], 1, 1)), { effects: [glow("#E7B8F0AA", 40, 4), glow("#000000FF", 0, 9)] });
  // 3:26 bottom grid strip: square halftone in Color Dodge (purple dots)
  await svg("GridStrip", svgDoc(`<rect x="222" y="800" width="1016" height="108" fill="url(#s)"/>`, lin("s", [[0, "#5A1F7800"], [1, "#7A2AA8"]], 0, 1)));
  await img("GridHalftone", "kek_circle_halftone_7.png", 222, 790, 1016, 125, { blendMode: "COLOR_DODGE", opacity: 0.6 });
  // inspector column boxes
  for (const [nm, x, y, w, h] of [["InspectTitle", 1286, 196, 390, 133], ["InspectButtons", 1286, 700, 390, 218]])
    await call("create_nodes", { parentId: root, nodes: [{ type: "RECTANGLE", name: nm, x, y, width: w, height: h, cornerRadius: 12, fills: "#0F0714", strokes: "#FFFFFF", strokeWeight: 5, strokeAlign: "INSIDE", effects: [glow("#E7B8F088", 30, 2)] }] });

  // 24:00 unit slots: 6 cols, tier frame gradient + diagonal stripes inside
  const slots = [];
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) {
    const x = 270 + c * 153.5, y = 382 + r * 152, [hi, lo] = TIER[r], s = r === 2 ? 0.7 : 1;
    slots.push({ type: "RECTANGLE", name: `Slot_${r}_${c}`, x, y, width: 128, height: 128 * s, cornerRadius: 8, fills: { type: "GRADIENT_LINEAR", angle: 135, stops: [{ position: 0, color: hi }, { position: 1, color: lo }] },
      strokes: c === 0 && r === 0 ? "#FFFFFF" : hi, strokeWeight: 4, strokeAlign: "INSIDE", effects: [glow("#000000CC", 0, 4)] });
  }
  await call("create_nodes", { parentId: root, nodes: slots });
  // stripes: one svg, clipped by slot rects in the path itself (diagonal hatch, Overlay)
  let hatch = "";
  for (let r = 0; r < 3; r++) for (let c = 0; c < 6; c++) { const x = 270 + c * 153.5, y = 382 + r * 152, h = r === 2 ? 90 : 128;
    hatch += `<g clip-path="url(#c${r}${c})">${[...Array(12)].map((_, i) => `<path d="M${x - 128 + i * 22},${y + h} l${h},-${h} l10,0 l-${h},${h} Z"/>`).join("")}</g>`;
    hatch = `<clipPath id="c${r}${c}"><rect x="${x + 6}" y="${y + 6}" width="116" height="${h - 12}" rx="5"/></clipPath>` + hatch; }
  await svg("SlotStripes", `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${H}" viewBox="0 0 ${W} ${H}" fill="#FFFFFF">${hatch}</svg>`, { opacity: 0.18 });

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
  await svg("HeaderBlade", svgDoc(`<path d="${SH.Header_Blade.svg}" fill="url(#h)" stroke="#FFFFFF" stroke-width="3" stroke-linejoin="round"/>`,
    lin("h", [[0, "#EAD2F3"], [0.3, "#F9D1F5"], [0.55, "#F47DF8"], [0.78, "#C040E0"], [1, "#7A1FB8"]])), { effects: [glow("#F47DF866", 30, 0)] });
  await img("HeaderHalftoneL", "kek_circle_halftone_3.png", 70, 110, 220, 200, { blendMode: "SOFT_LIGHT", opacity: 0.8, rotation: -20 });
  // 7:47 glimmers: 3 slashes, thick / mid / skinny, Overlay
  await svg("Glimmers", svgDoc(["Glimmer_L", "Glimmer_M", "Glimmer_R"].map((n) => `<path d="${SH[n].svg}" fill="#FFFFFF"/>`).join("")), { blendMode: "OVERLAY", effects: [glow("#FFFFFFAA", 10)] });
  await svg("GlimmersCore", svgDoc(["Glimmer_L", "Glimmer_M", "Glimmer_R"].map((n) => `<path d="${SH[n].svg}" fill="#FFFFFF"/>`).join("")), { opacity: 0.8 });
  await img("HeaderHalftoneR", "kek_circle_halftone_4.png", 820, 120, 180, 140, { blendMode: "SOFT_LIGHT", opacity: 0.9, rotation: -20 });
  // 9:00 title inverted: panel-colour text with a thick white stroke
  await call("create_nodes", { parentId: root, nodes: [{ type: "TEXT", name: "Title", characters: "Inventory", x: 205, y: 160, fontSize: 56, fontName: M, fills: "#140A1C", strokes: "#FFFFFF", strokeWeight: 6, strokeAlign: "OUTSIDE" }] });
  // 11:00 close splat (pen path)
  await svg("CloseSplat", svgDoc(`<path d="${SH.Close_Splat.svg}" fill="#E61569" stroke="#FFFFFF" stroke-width="5" stroke-linejoin="round"/>`), { effects: [glow("#000000FF", 0, 4)] });
  await call("create_nodes", { parentId: root, nodes: [{ type: "TEXT", name: "CloseX", characters: "X", x: 1190, y: 170, fontSize: 60, fontName: M, fills: "#FFFFFF", strokes: "#1A0A22", strokeWeight: 4, strokeAlign: "OUTSIDE" }] });

  // 19:31 buttons: colour gradient, dark spread-13 outline, magenta outer glow, hard top shine (Color Dodge)
  const BTN = { green: ["#9CFF7A", "#2FC24A"], pink: ["#FFB0F4", "#D62BD0"], yellow: ["#FFF08A", "#F2A72A"], red: ["#FF8A9A", "#E0304A"], blue: ["#9EE6FF", "#2C8EF0"], orange: ["#FFD09A", "#F07A2A"] };
  const btn = (n, t, x, y, w, h, col, fs) => [
    { type: "RECTANGLE", name: n, x, y, width: w, height: h, cornerRadius: 10, fills: { type: "GRADIENT_LINEAR", angle: -9, stops: [{ position: 0, color: BTN[col][0] }, { position: 1, color: BTN[col][1] }] },
      strokes: "#1A0A22", strokeWeight: 6, strokeAlign: "OUTSIDE", effects: [glow("#F020E096", 16), { type: "INNER_SHADOW", color: "#00000078", offset: { x: 0, y: -6 }, radius: 0, spread: 0 }] },
    { type: "RECTANGLE", name: n + "_Shine", x: x + 4, y: y + 4, width: w - 8, height: h * 0.42, cornerRadius: 7, fills: "#FFFFFF", opacity: 0.35, blendMode: "COLOR_DODGE" },
    { type: "TEXT", name: n + "_Text", characters: t, x, y: y + h / 2 - fs * 0.62, width: w, fontSize: fs, fontName: M, textAlignHorizontal: "CENTER", fills: "#FFFFFF", strokes: "#1A0A22", strokeWeight: 4, strokeAlign: "OUTSIDE" }];
  await call("create_nodes", { parentId: root, nodes: [
    ...btn("EquipBest", "Equip Best", 408, 830, 197, 58, "green", 26), ...btn("Teams", "Teams", 632, 830, 197, 58, "pink", 26), ...btn("SellMode", "Sell Mode", 856, 830, 197, 58, "yellow", 26),
    ...[["Equip", "green"], ["Favorite", "orange"], ["Feed", "red"], ["Upgrade", "pink"], ["Lock", "blue"], ["Sell", "yellow"]].flatMap(([t, c], i) => btn("I_" + t, t, [1315, 1490][i % 2], [725, 787, 849][i >> 1], 155, 48, c, 22)),
    // inspector title
    { type: "TEXT", name: "UnitName", characters: "Executioner", x: 1310, y: 210, fontSize: 38, fontName: M, fills: "#FFFFFF" },
    { type: "TEXT", name: "Rarity", characters: "Mythical", x: 1310, y: 252, fontSize: 24, fontName: M, fills: "#F0208A" },
    { type: "TEXT", name: "Level", characters: "Lv. 25", x: 1310, y: 290, fontSize: 18, fontName: M, fills: "#C9A6E6" },
    { type: "TEXT", name: "Tradable", characters: "Tradable Unit", x: 1520, y: 290, fontSize: 18, fontName: M, fills: "#7CF262" },
  ] });
  // 21:00 stat pills: gradient fill + gradient stroke, icon breaks the outline, tier on the stroke
  const PILL = [["256.2K", "SSS+", "#3BD16F"], ["18.5s", "A+", "#F04A8A"], ["144", "B+", "#8A4AF0"]];
  await call("create_nodes", { parentId: root, nodes: PILL.flatMap(([v, t, c], i) => { const y = [365, 443, 520][i]; return [
    { type: "RECTANGLE", name: "Pill" + i, x: 1640, y, width: 225, height: 58, cornerRadius: 29, fills: { type: "GRADIENT_LINEAR", angle: 0, stops: [{ position: 0, color: c }, { position: 1, color: "#1A0A22" }] }, strokes: c, strokeWeight: 5, strokeAlign: "INSIDE", effects: [glow("#000000FF", 0, 4)] },
    { type: "ELLIPSE", name: "PillIcon" + i, x: 1620, y: y - 8, width: 74, height: 74, fills: c, strokes: "#1A0A22", strokeWeight: 4 },
    { type: "TEXT", name: "PillVal" + i, characters: v, x: 1700, y: y + 12, width: 150, fontSize: 30, fontName: M, textAlignHorizontal: "CENTER", fills: "#FFFFFF", strokes: "#1A0A22", strokeWeight: 3, strokeAlign: "OUTSIDE" },
    { type: "TEXT", name: "PillTier" + i, characters: t, x: 1760, y: y - 12, fontSize: 18, fontName: M, fills: "#FFFFFF", strokes: "#1A0A22", strokeWeight: 3, strokeAlign: "OUTSIDE" }]; }) });
  console.log(JSON.stringify({ root }));
})().catch((e) => { console.error(e.message); process.exit(1); });
