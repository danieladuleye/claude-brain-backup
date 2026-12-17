// gfxcomet "Full Anime Inventory UI" (xpGabSL3TKM) traced into Figma. Geometry from study/ref_1920.png, values from study/STEPS.md.
// Usage: node build_anime_inventory.js <pageId> <x offset>
const http = require("node:http"), path = require("node:path");
const PAGE = process.argv[2], OX = Number(process.argv[3] || 6000);
const A = "C:\\Users\\Eriol\\figma-mcp\\assets";
const HT = path.join(A, "KekUIEssentials", "kek_circle_halftone_3.png");
const HT_TAB = path.join(A, "KekUIEssentials", "kek_circle_halftone_4.png");
const LOCK = path.join(A, "icons_pets", "lock_white.png"), MAG = path.join(A, "icons_pets", "magnifier_white.png");
const REF = path.join(A, "ref_anime", "ref_1920.png");
let rid = 1;
const rpc = (m, p) => new Promise((res, rej) => { const b = JSON.stringify({ jsonrpc: "2.0", id: rid++, method: m, params: p });
  const q = http.request({ host: "127.0.0.1", port: 3056, path: "/mcp", method: "POST", headers: { "content-type": "application/json", accept: "application/json", "content-length": Buffer.byteLength(b) } },
    (r) => { let s = ""; r.on("data", (c) => (s += c)); r.on("end", () => { try { res(JSON.parse(s)); } catch (e) { rej(new Error(s.slice(0, 200))); } }); }); q.on("error", rej); q.end(b); });
async function call(n, a) { try { return await call0(n, a); } catch (e) {
    if (!/took too long/.test(e.message) || !["create_nodes", "import_svg", "import_asset"].includes(n)) throw e;
    const nm = (a.nodes && a.nodes[0] && a.nodes[0].name) || a.name; const sc = a.parentId;
    for (let t = 0; t < 8; t++) { await new Promise((r) => setTimeout(r, 3000));
      try { const f = await call0("find_nodes", sc ? { scope: sc, name: nm, limit: 50 } : { name: nm, limit: 50 }); const ns = (f.nodes || []).filter((x) => x.name === nm); if (ns.length) return { id: ns[ns.length - 1].id }; } catch (e2) {} }
    throw e; } }
async function call0(n, a) { const r = await rpc("tools/call", { name: n, arguments: a }); const t = r.result.content.map((c) => c.text || "").join("");
  if (r.result.isError) throw new Error(n + ": " + t); try { return JSON.parse(t); } catch { return t; } }
function idOf(o) { if (!o || typeof o !== "object") return null; if (typeof o.id === "string" && /\d+:\d+/.test(o.id)) return o.id;
  for (const k of ["node", "nodes", "created", "result", "results"]) { const v = o[k]; if (v) { const r = idOf(Array.isArray(v) ? v[0] : v); if (r) return r; } } return null; }

const F = { family: "Fredoka One", style: "Regular" };
const poly = (pts) => typeof pts === "string" ? pts : "M" + pts.map((p) => p.join(",")).join(" L") + " Z";
const SHP = Object.fromEntries(JSON.parse(require("fs").readFileSync(require("path").join(__dirname, "study", "shapes.json"))).map((x) => [x.name, x.svg]));
// skewed panel (top edge shifted right vs bottom), measured off his final frame
const BASE = SHP.Base;
const RIM = SHP.Blue_Rim, SHADOW = SHP.Outer_Shadow;   // blue shows on the right and bottom edges like his
const TAB = SHP.Title_Tab;
const EQUIP = SHP.Equip;
const svgOf = (pts, fill, stroke, sw) => `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><path d="${poly(pts)}" fill="${fill}"${stroke ? ` stroke="${stroke}" stroke-width="${sw}" stroke-linejoin="round"` : ""}/></svg>`;

(async () => {
  await rpc("initialize", { protocolVersion: "2025-06-18", capabilities: {} });
  if (!process.argv[4]) { const ref = await call("import_asset", { path: REF, parentId: PAGE, x: OX, y: 1300, width: 1920, height: 1080, name: "REF anime Units 15:49" });
  await call("set_properties", { nodeId: idOf(ref), props: { locked: true } }); }
  const root = idOf(await call("create_nodes", { parentId: PAGE, nodes: [{ type: "FRAME", name: "Anime Units Inventory (" + (process.argv[4] || "v1") + ")", x: OX, y: Number(process.env.OY || 1600), width: 1920, height: 1080, fills: "#111111", clipsContent: true }] }));
  const svg = async (name, pts, fill, stroke, sw, props) => { const r = await call("import_svg", { svg: svgOf(pts, fill, stroke, sw), parentId: root, name, x: 0, y: 0 });
    const id = idOf(r); if (props) await call("set_properties", { nodeId: id, props }); return id; };

  // 05:35 glow: blue copy of the base, PS blur 159 -> Figma layer blur ~80, under everything
  // layer blur on an imported SVG frame doesn't render; a 0/0 drop shadow on the shape does (same as his outer glow)
  await svg("BaseGlow", RIM, "#1E92FF", null, 0, { effects: [{ type: "DROP_SHADOW", color: "#1E92FFCC", offset: { x: 0, y: 0 }, radius: 90, spread: 10 }] });
  await svg("Backing", SHADOW, "#000000", null, 0);
  await svg("Accent", RIM, "#1E92FF", "#000000", 6);                     // 02:45 offset copy -> thick blue L edges
  const base = await svg("MainBase", BASE, "#1B1B1B", "#000000", 6);     // 00:40 skewed base #1B1B1B
  // 02:00 halftone corners: white dots, very low opacity = his inverted (dark) dots, bottom-left and top-right
  for (const [x, y, w, rot] of [[400, 640, 300, 0], [1500, 520, 260, 180]]) {   // rotation pivots top-left: 180 puts it up-left of (x,y)
    const r = await call("import_asset", { path: HT, parentId: root, name: "MainTexture", x, y, width: w, height: w * 461 / 500 });
    await call("set_properties", { nodeId: idOf(r), props: { opacity: 0.07, rotation: rot } });
  }
  await svg("Title", TAB, "#1E92FF", "#000000", 5);                      // 02:45-05:30 skewed blue tab
  const th = await call("import_asset", { path: HT_TAB, parentId: root, name: "TabHalftone", x: 640, y: 204, width: 200, height: 104 });
  await call("set_properties", { nodeId: idOf(th), props: { opacity: 0.35, blendMode: "OVERLAY" } });

  const nodes = [
    { type: "TEXT", name: "TitleText", characters: "Units", x: 470, y: 214, fontSize: 66, fontName: F, fills: "#0B0B0B" },
    // 07:00 close
    { type: "ELLIPSE", name: "Close", x: 1539, y: 232, width: 90, height: 90, fills: "#D03231", strokes: "#000000", strokeWeight: 5, strokeAlign: "INSIDE",
      effects: [{ type: "INNER_SHADOW", color: "#00000055", offset: { x: 0, y: -5 }, radius: 0, spread: 0 }] },
    { type: "TEXT", name: "CloseX", characters: "X", x: 1539, y: 236, width: 90, fontSize: 64, fontName: F, textAlignHorizontal: "CENTER", fills: "#FFFFFF", strokes: "#000000", strokeWeight: 4, strokeAlign: "OUTSIDE" },
    // 07:45-11:15 search + counter
    { type: "RECTANGLE", name: "SearchBar", x: 894, y: 292, width: 337, height: 69, cornerRadius: 10, fills: "#282828" },
    { type: "TEXT", name: "SearchText", characters: "Search a unit", x: 965, y: 309, fontSize: 26, fontName: F, fills: "#9C9C9C" },
    { type: "RECTANGLE", name: "Counter", x: 1245, y: 292, width: 271, height: 69, cornerRadius: 10, fills: "#282828" },
    { type: "TEXT", name: "CounterText", characters: "Units: 50/100", x: 1245, y: 309, width: 271, fontSize: 28, fontName: F, textAlignHorizontal: "CENTER", fills: "#FFFFFF" },
    // 12:45 scrollbar
    { type: "RECTANGLE", name: "ScrollTrack", x: 1384, y: 399, width: 16, height: 319, cornerRadius: 8, fills: "#151515" },
    { type: "RECTANGLE", name: "ScrollThumb", x: 1386, y: 399, width: 12, height: 64, cornerRadius: 6, fills: "#1E92FF" },
  ];
  // 11:15-12:45 grid 5x2, 148 cells, pitch 170
  for (let r = 0; r < 2; r++) for (let c = 0; c < 5; c++) {
    const sel = r === 0 && c === 0, x = 520 + c * 170, y = r ? 568 : 399;
    nodes.push({ type: "FRAME", name: sel ? "Card Selected" : "Card Locked", x, y, width: 148, height: 148, cornerRadius: 15, clipsContent: true,
      fills: sel ? [{ type: "GRADIENT_RADIAL", gradientTransform: [[1, 0, 0], [0, 1, 0]], gradientStops: [{ position: 0, color: "#0B2941" }, { position: 1, color: "#03060B" }] }] : "#03060B",
      strokes: sel ? "#3BB0FF" : "#11314D", strokeWeight: sel ? 3 : 2, strokeAlign: "INSIDE",
      effects: sel ? [{ type: "DROP_SHADOW", color: "#1E92FFAA", offset: { x: 0, y: 0 }, radius: 18, spread: 0 }] : [],
      children: [
        { type: "TEXT", name: "Lv", characters: "Lv 1", x: 10, y: 6, fontSize: 18, fontName: F, fills: sel ? "#FFFFFF" : "#6A6A6A" },
        { type: "TEXT", name: "Name", characters: "Naruto", x: 10, y: 118, fontSize: 19, fontName: F, fills: sel ? "#FFFFFF" : "#6A6A6A" },
      ] });
  }
  // 14:00-15:40 equip text (shape below via svg)
  await call("create_nodes", { parentId: root, nodes });
  const eqSvg = `<svg xmlns="http://www.w3.org/2000/svg" width="1920" height="1080" viewBox="0 0 1920 1080"><defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7DF266"/><stop offset="1" stop-color="#5DE147"/></linearGradient></defs><path d="${poly(EQUIP)}" fill="url(#g)" stroke="#000000" stroke-width="6" stroke-linejoin="round"/></svg>`;
  const eq = idOf(await call("import_svg", { svg: eqSvg, parentId: root, name: "Equip", x: 0, y: 0 }));
  await call("set_properties", { nodeId: eq, props: { effects: [{ type: "DROP_SHADOW", color: "#5DE147CC", offset: { x: 0, y: 0 }, radius: 30, spread: 0 }] } });
  await call("create_nodes", { parentId: root, nodes: [{ type: "TEXT", name: "EquipText", characters: "Equip", x: 1117, y: 762, width: 287, fontSize: 60, fontName: F, textAlignHorizontal: "CENTER", fills: "#0E1A0C" }] });
  // icons from the Free Icon Pack
  const cards = await call("find_nodes", { scope: root, name: "Card Locked", limit: 20 });
  for (const c of (cards.nodes || cards)) {
    const r = await call("import_asset", { path: LOCK, parentId: c.id, name: "Lock", x: 38, y: 34, width: 72, height: 72 });
    await call("set_properties", { nodeId: idOf(r), props: { opacity: 0.9 } });
  }
  await call("import_asset", { path: MAG, parentId: root, name: "Magnifier", x: 918, y: 310, width: 34, height: 34 });
  console.log("done", root);
})().catch((e) => { console.error(e.message); process.exit(1); });
