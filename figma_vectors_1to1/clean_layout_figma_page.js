// Lays out every top-level section on the mastery page in one clean column.
// NOTE: bridge set_properties wants { props: {...} } -- passing x/y at top level
// silently does nothing, which is why earlier "fixes" never moved anything.
// We use move_nodes and then read positions back to prove it worked.
const http = require("http");
const PAGE_ID = "149:6272";
const GAP = 160;
const LEFT = 0;

function rpc(tool, params, timeoutMs = 120000) {
  return new Promise((resolve, reject) => {
    const body = JSON.stringify({ tool, params, timeoutMs });
    const req = http.request(
      { hostname: "127.0.0.1", port: 3056, path: "/rpc", method: "POST",
        headers: { "Content-Type": "application/json", "Content-Length": Buffer.byteLength(body) }, timeout: timeoutMs + 5000 },
      (res) => {
        let chunks = "";
        res.on("data", (d) => (chunks += d));
        res.on("end", () => {
          let parsed;
          try { parsed = JSON.parse(chunks); } catch (e) { return reject(new Error(`${tool}: bad JSON ${chunks.slice(0, 200)}`)); }
          if (!parsed.ok) return reject(new Error(`${tool} failed: ${parsed.error || chunks}`));
          resolve(parsed.result);
        });
      }
    );
    req.on("error", reject);
    req.write(body);
    req.end();
  });
}

// Real visual height: frames don't always clip, so children can spill past frame.height.
function visualHeight(node) {
  let h = node.height || 0;
  for (const c of node.children || []) {
    if (typeof c.y === "number" && typeof c.height === "number") h = Math.max(h, c.y + c.height);
  }
  return Math.ceil(h);
}

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 2 });
  const kids = page.children || [];

  // Pair loose headers (e.g. "UGCBatch3_Header") with their frame ("UGCBatch3_8Icons").
  const headers = new Map();
  const sections = [];
  for (const k of kids) {
    if (/_Header$/.test(k.name)) headers.set(k.name.replace(/_Header$/, ""), k);
  }
  for (const k of kids) {
    if (/_Header$/.test(k.name)) continue;
    const key = k.name.split("_")[0];
    sections.push({ frame: k, header: headers.get(key) || null });
  }

  // Keep a stable, logical order: tutorial board, UGC board, batches 2..N, then sets.
  const rank = (name) => {
    if (name.startsWith("1:1 Pro")) return 0;
    if (name.startsWith("2. Reverse")) return 1;
    const b = name.match(/^UGCBatch(\d+)/);
    if (b) return 10 + Number(b[1]);
    const s = name.match(/^(\d+)\./);
    if (s) return 100 + Number(s[1]);
    return 1000;
  };
  sections.sort((a, b) => rank(a.frame.name) - rank(b.frame.name) || (a.frame.y - b.frame.y));

  let curY = 0;
  const plan = [];
  for (const sec of sections) {
    if (sec.header) {
      plan.push({ id: sec.header.id, name: sec.header.name, y: curY, h: Math.ceil(sec.header.height || 28) });
      curY += Math.ceil(sec.header.height || 28) + 16;
    }
    const h = visualHeight(sec.frame);
    plan.push({ id: sec.frame.id, name: sec.frame.name, y: curY, h });
    curY += h + GAP;
  }

  for (const p of plan) {
    await rpc("move_nodes", { nodeIds: [p.id], x: LEFT, y: p.y });
  }

  // Read back and check for any vertical overlap between consecutive items.
  const after = await rpc("get_node", { nodeId: PAGE_ID, depth: 2 });
  const byId = new Map((after.children || []).map((c) => [c.id, c]));
  let bad = 0;
  let prevBottom = -Infinity;
  let prevName = "";
  for (const p of plan) {
    const n = byId.get(p.id);
    if (!n) { console.log(`MISSING ${p.name}`); bad++; continue; }
    const top = n.y;
    const bottom = n.y + visualHeight(n);
    const ok = Math.abs(n.y - p.y) < 0.5 && top >= prevBottom;
    if (!ok) bad++;
    console.log(`${ok ? "OK " : "BAD"} ${p.name.padEnd(70)} y=${top} bottom=${bottom}${top < prevBottom ? `  <-- overlaps ${prevName}` : ""}`);
    prevBottom = bottom;
    prevName = p.name;
  }
  console.log(bad ? `LAYOUT_HAS_PROBLEMS count=${bad}` : `ZERO_OVERLAP_VERIFIED next_free_y=${curY}`);
  if (bad) process.exit(2);
}

main().catch((e) => { console.error(e); process.exit(1); });
