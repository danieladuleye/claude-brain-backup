// Trace of Kek's "The Greatest Cartoony UI Tutorial on Roblox (w/ Figma)" (z16zs2v-FNI) final INVENTORY! screen.
// Geometry measured off his last frame scaled to his 1920x1080 slide (ref_1920.png); recipe from the study note.
// Builds on its own page (never the page another agent is using). Usage: node build_kek_inventory.js <pageId> [version]
const http = require("node:http");
const path = require("node:path");
const PAGE = process.argv[2];
const VER = process.argv[3] || "v1";
const ASSETS = "C:\\Users\\Eriol\\figma-mcp\\assets";
const HALFTONE = path.join(ASSETS, "KekUIEssentials", "kek_circle_halftone_3.png");
const HALFTONE2 = path.join(ASSETS, "KekUIEssentials", "kek_circle_halftone_4.png");  // even dot grid for the header right
const ZOOMHT = path.join(ASSETS, "KekUIEssentials", "kek_circle_halftone_3.png");  // v1 used the speed-line burst by mistake
const REF = path.join(ASSETS, "ref_kek_cartoony", "ref_1920.png");

let rid = 1;
function rpc(method, params) {
  return new Promise((res, rej) => {
    const body = JSON.stringify({ jsonrpc: "2.0", id: rid++, method, params });
    const req = http.request({ host: "127.0.0.1", port: 3056, path: "/mcp", method: "POST",
      headers: { "content-type": "application/json", accept: "application/json", "content-length": Buffer.byteLength(body) } },
      (r) => { let b = ""; r.on("data", (c) => (b += c)); r.on("end", () => { try { res(JSON.parse(b)); } catch (e) { rej(new Error(b.slice(0, 300))); } }); });
    req.on("error", rej); req.end(body);
  });
}
async function call(name, args) {
  const r = await rpc("tools/call", { name, arguments: args });
  if (r.error) throw new Error(name + ": " + JSON.stringify(r.error));
  const t = (r.result.content || []).filter((c) => c.type === "text").map((c) => c.text).join("\n");
  if (r.result.isError) throw new Error(name + ": " + t);
  try { return JSON.parse(t); } catch { return t; }
}

function idOf(o) {                                      // tool results differ in shape: find the first node id
  if (!o || typeof o !== "object") return null;
  if (typeof o.id === "string" && /\d+:\d+/.test(o.id)) return o.id;
  for (const k of ["node", "nodes", "created", "result", "results"]) { const v = o[k]; if (v) { const r = Array.isArray(v) ? idOf(v[0]) : idOf(v); if (r) return r; } }
  return null;
}
const V = [[0, 1, 0], [-1, 0, 1]];                       // vertical gradient, top -> bottom
const grad = (a, b) => ({ type: "GRADIENT_LINEAR", gradientTransform: V,
  gradientStops: [{ position: 0, color: a }, { position: 1, color: b }] });
const R = 10;
const hardShadow = (y = 3) => [{ type: "DROP_SHADOW", color: "#000000", offset: { x: 0, y }, radius: 0, spread: 0 }];

function label(chars, x, y, w, size, extra = {}) {
  return Object.assign({ type: "TEXT", name: "Text", characters: chars, x, y, width: w, fontSize: size,
    fontName: { family: "Fredoka One", style: "Regular" }, textAlignHorizontal: "CENTER", textAutoResize: "HEIGHT",
    fills: "#FFFFFF", strokes: "#000000", strokeWeight: 3, strokeAlign: "OUTSIDE", effects: hardShadow(3) }, extra);
}

// Kek's 5-layer sandwich: WhiteStroke (opt) > BlackStroke > BottomLip > TopFace (gradient + inside highlight) > GroupMask
function bevel(name, x, y, w, h, o) {
  const lip = o.lipH ?? 8, kids = [];
  if (o.whiteRim) kids.push({ type: "RECTANGLE", name: "WhiteStroke", x: 0, y: 0, width: w, height: h + lip, cornerRadius: R,
    fills: [], strokes: "#FFFFFF", strokeWeight: 6, strokeAlign: "OUTSIDE",
    effects: [{ type: "DROP_SHADOW", color: "#00000040", offset: { x: 0, y: 0 }, radius: 7.5, spread: 0 }] });
  kids.push({ type: "RECTANGLE", name: "BlackStroke", x: 0, y: 0, width: w, height: h + lip, cornerRadius: R,
    fills: [], strokes: "#000000", strokeWeight: 3, strokeAlign: "OUTSIDE" });
  kids.push({ type: "RECTANGLE", name: "BottomLip", x: 0, y: lip, width: w, height: h, cornerRadius: R, fills: o.lip });
  kids.push({ type: "RECTANGLE", name: "TopFace", x: 0, y: 0, width: w, height: h, cornerRadius: R,
    fills: grad(o.top, o.bottom), strokes: o.hi, strokeWeight: 4, strokeAlign: "INSIDE" });
  // Kek's glimmers: white bars in the group mask, Soft light, placed by their CENTRE (rotation pivots on the
  // top-left corner, so placing by x alone drifts the bar sideways). spec: [centre x fraction, bar width px]
  const th = Math.abs(o.tilt ?? 22) * Math.PI / 180, H = 2.6 * Math.max(w, h);
  const shines = (o.shines || [[0.38, w * 0.2], [0.56, w * 0.07]]).map(([cx, bw]) => ({
    type: "RECTANGLE", name: "Shine", width: bw, height: H, rotation: -Math.abs(o.tilt ?? 22),
    x: w * cx - (bw / 2 * Math.cos(th) - H / 2 * Math.sin(th)),
    y: h / 2 - (bw / 2 * Math.sin(th) + H / 2 * Math.cos(th)),
    fills: "#FFFFFF", opacity: o.shineOp ?? 1, blendMode: "SOFT_LIGHT" }));
  kids.push({ type: "FRAME", name: "GroupMask", x: 0, y: 0, width: w, height: h, cornerRadius: R, clipsContent: true,
    fills: [], children: shines });
  if (o.content) kids.push(...o.content);
  return { type: "FRAME", name, x, y, width: w, height: h + lip, fills: [], clipsContent: false, children: kids };
}

const GOLD = { top: "#FFEA00", bottom: "#FFA600", lip: "#C08414", hi: "#FFE658", whiteRim: true };
const PURPLE = { top: "#D556FF", bottom: "#E848E1", lip: "#8E2AA8", hi: "#F3A6FF", whiteRim: true };

function card(i, row, pal) {
  const x = 381 + i * 237, y = row ? 631 : 370, w = 179, h = 209;
  return bevel(row ? "PetFrame Rare" : "PetFrame", x, y, w, h, Object.assign({}, pal, {
    shines: [[0.50, 50], [0.76, 17]], tilt: 22, shineOp: 0.7,
    content: [label("Doggy", 0, 4, w, 36), label("Level 1", 0, 152, w, 36)] }));
}

// Kek's icon is "Pet Brown Outline 256" from ResourceHub; mine is drawn as vector paths (pen-tool equivalent)
const DOG_SVG = `<svg xmlns="http://www.w3.org/2000/svg" width="100" height="88" viewBox="0 0 120 106">
<g stroke="#000" stroke-width="5" stroke-linejoin="round">
<path d="M10 28 L32 14 L40 60 L16 70 Z" fill="#6E3517"/>
<path d="M110 28 L88 14 L80 60 L104 70 Z" fill="#6E3517"/>
<path d="M30 18 H90 Q101 18 102 30 L105 80 Q105 94 91 96 H29 Q15 94 15 80 L18 30 Q19 18 30 18 Z" fill="#B5612C"/>
</g>
<path d="M30 21 H90 Q99 21 99 31 L100 40 H20 L21 31 Q21 21 30 21 Z" fill="#CF7A3D"/>
<ellipse cx="44" cy="55" rx="13" ry="14" fill="#7F421E"/>
<rect x="39" y="62" width="42" height="28" rx="11" fill="#E9B57F" stroke="#000" stroke-width="3"/>
<ellipse cx="60" cy="69" rx="8" ry="5.5" fill="#24160F"/>
<path d="M60 74 V79 M52 80 Q60 86 68 80" fill="none" stroke="#24160F" stroke-width="3" stroke-linecap="round"/>
<circle cx="44" cy="54" r="6.5" fill="#141414"/><circle cx="76" cy="54" r="6.5" fill="#141414"/>
<circle cx="46.5" cy="51.5" r="2.3" fill="#FFF"/><circle cx="78.5" cy="51.5" r="2.3" fill="#FFF"/>
</svg>`;

(async () => {
  await rpc("initialize", { protocolVersion: "2025-06-18", capabilities: {} });
  const OX = VER === "v1" ? 2000 : 2000 + 2000 * (parseInt(VER.slice(1)) - 1);

  const EXIST = process.env.DECORATE_ONLY;              // resume after a create_nodes timeout (the batch still lands)
  if (VER === "v1" && !EXIST) {     // reference, once, locked
    const ref = await call("import_asset", { path: REF, parentId: PAGE, x: 0, y: 0, width: 1920, height: 1080, name: "REF Kek 41:50 (scaled to 1920)" });
    const refId = idOf(ref); console.log('ref result', JSON.stringify(ref).slice(0, 200));
    await call("set_properties", { nodeId: refId, props: { locked: true } });
  }

  const main = [
    { type: "RECTANGLE", name: "WhiteOutline", x: 344, y: 206, width: 1198, height: 680, cornerRadius: R, fills: "#FFFFFF",
      strokes: "#FFFFFF", strokeWeight: 6, strokeAlign: "OUTSIDE", effects: hardShadow(4).map((e) => ({ ...e, color: "#00000040" })) },
    { type: "RECTANGLE", name: "BaseFrame", x: 344, y: 206, width: 1198, height: 668, cornerRadius: R, fills: "#FFFFFF",
      strokes: "#1F90C0", strokeWeight: 6, strokeAlign: "INSIDE", dashPattern: [22, 14] },
  ];
  const search = { type: "FRAME", name: "SearchBar", x: 375, y: 250, width: 423, height: 78, fills: [], children: [
    { type: "RECTANGLE", name: "Box", x: 0, y: 0, width: 423, height: 78, cornerRadius: R, fills: "#FFFFFF",
      strokes: "#D4D4D4", strokeWeight: 4, strokeAlign: "INSIDE",
      effects: [{ type: "INNER_SHADOW", color: "#00000030", offset: { x: 2, y: 4 }, radius: 4, spread: 0 }] },
    { type: "TEXT", name: "Placeholder", characters: "Search...", x: 18, y: 14, fontSize: 40,
      fontName: { family: "Fredoka One", style: "Regular" }, fills: "#000000", opacity: 0.28 } ] };
  const btn = (name, x, w, pal, text) => bevel(name, x, 253, w, 66, Object.assign({ lipH: 6, tilt: 35, shines: [[0.36, w * 0.2], [0.55, w * 0.065]] }, pal, {
    content: [label(text, 0, 10, w, 36)] }));
  const buttons = [
    btn("EquipBest", 848, 227, { top: "#2CFF19", bottom: "#0BB700", lip: "#2D7A21", hi: "#93FF85" }, "Equip Best"),
    btn("DeleteMode", 1098, 227, { top: "#FB5151", bottom: "#E81717", lip: "#9E1212", hi: "#FF9C9C" }, "Delete Mode"),
    btn("Filter", 1346, 166, { top: "#E6E6E6", bottom: "#9A9A9A", lip: "#666666", hi: "#FFFFFF" }, "Filter"),
  ];
  const header = bevel("Header", 313, 127, 620, 97, { top: "#5DAAF2", bottom: "#2F6FD6", lip: "#1D3E8E", hi: "#91CBFF",
    shines: [[0.37, 64], [0.49, 24]], tilt: 40,
    content: [label("INVENTORY!", 26, 20, 360, 50, { textAlignHorizontal: "LEFT" })] });
  const close = bevel("Close", 1490, 148, 77, 77, { top: "#FB5151", bottom: "#E81717", lip: "#9E1212", hi: "#FF9C9C",
    shines: [[0.40, 18], [0.66, 7]], tilt: 35, content: [label("X", 0, 6, 77, 58)] });
  const cards = [];
  for (let i = 0; i < 5; i++) cards.push(card(i, 0, GOLD));
  for (let i = 0; i < 5; i++) cards.push(card(i, 1, PURPLE));

  const root = { type: "FRAME", name: `Kek Cartoony Inventory (${VER})`, x: OX, y: 0, width: 1920, height: 1080,
    fills: "#000000", clipsContent: true, children: [...main, search, ...buttons, ...cards, header, close] };
  let rootId = EXIST;
  if (!EXIST) {
    try { rootId = idOf(await call("create_nodes", { parentId: PAGE, nodes: [root] })); }
    catch (e) {                                   // the plugin times out on big batches but still lands them
      await new Promise((r) => setTimeout(r, 8000));
      const f = await call("find_nodes", { scope: PAGE, name: root.name, limit: 5 });
      rootId = idOf(f); if (!rootId) throw e;
    }
  }
  console.log("root", rootId);

  // halftone (Soft light) into every GroupMask; zoomed halftone along the header's right side
  const masks = await call("find_nodes", { scope: rootId, name: "GroupMask", limit: 50 });
  const list = masks.nodes || masks.results || masks;
  for (const m of list) {
    const big = m.width > 300;
    const spots = big
      ? [{ x: -20, y: -30, w: m.width * 0.42, src: HALFTONE2, op: 0.6 }, { x: m.width * 0.52, y: -40, w: m.width * 0.5, src: HALFTONE2 }]
      : [{ x: -32, y: m.height * 0.42, w: m.width > 150 ? 244 : m.width * 1.3, src: HALFTONE }];
    for (const sp of spots) {
      const r = await call("import_asset", { path: sp.src, parentId: m.id, name: "Halftone", x: sp.x, y: sp.y,
        width: sp.w, height: sp.w * 461 / 500 });
      await call("set_properties", { nodeId: idOf(r), props: { blendMode: "SOFT_LIGHT", opacity: sp.op ?? 1 } });
    }
  }
  // dog icon: one SVG import, cloned into every card
  const cardsFound = (await call("find_nodes", { scope: rootId, name: "PetFrame", limit: 20 }));
  const cl = (cardsFound.nodes || cardsFound.results || cardsFound).filter((n) => n.type === "FRAME");
  for (const c of cl) {
    const cl2 = await call("clone_nodes", { nodeIds: ["10:1263"], parentId: c.id });
    const nid = idOf(cl2);
    await call("set_properties", { nodeId: nid, props: { name: "PetIcon", x: 37, y: 50, width: 106, height: 106 } });
  }
  console.log("done", rootId, "masks", list.length, "cards", cl.length);
})().catch((e) => { console.error(e.message); process.exit(1); });
