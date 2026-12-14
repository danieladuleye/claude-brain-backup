const http = require("http");
const PAGE_ID = "149:6272";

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
          const parsed = JSON.parse(chunks);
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

async function main() {
  const page = await rpc("get_node", { nodeId: PAGE_ID, depth: 1 });
  const kids = page.children || [];

  // Order sections cleanly top-to-bottom with guaranteed ZERO overlap!
  const order = [
    { header: null,               frame: "1:1 Pro Figma Vector Icon Mastery (5 Tutorials)" },
    { header: null,               frame: "2. Reverse-Engineered Roblox Asset Library Vectors (1:1)" },
    { header: "UGCBatch2_Header", frame: "UGCBatch2_8Icons" },
    { header: "UGCBatch3_Header", frame: "UGCBatch3_8Icons" },
    { header: "UGCBatch4_Header", frame: "UGCBatch4_8Icons" },
    { header: "UGCBatch5_Header", frame: "UGCBatch5_8Icons" },
    { header: "UGCBatch6_Header", frame: "UGCBatch6_8Icons" },
  ];

  let curY = 0;
  const placed = new Set();
  for (const sec of order) {
    const hdr = sec.header ? kids.find((k) => k.name === sec.header) : null;
    const frm = kids.find((k) => k.name === sec.frame);
    if (hdr) {
      await rpc("set_properties", { nodeId: hdr.id, x: 48, y: curY });
      placed.add(hdr.id);
      curY += Math.ceil(hdr.height || 28) + 18;
    }
    if (frm) {
      await rpc("set_properties", { nodeId: frm.id, x: frm.name.startsWith("UGCBatch") ? 48 : 0, y: curY });
      placed.add(frm.id);
      console.log(`Placed ${frm.name} at y=${curY} (h=${frm.height})`);
      curY += Math.ceil(frm.height || 600) + 140;
    }
  }
  // Place any additional top-level sections cleanly below with zero overlap
  const rest = kids.filter((k) => !placed.has(k.id)).sort((a, b) => (a.y || 0) - (b.y || 0));
  for (const node of rest) {
    await rpc("set_properties", { nodeId: node.id, x: 48, y: curY });
    console.log(`Placed ${node.name} at y=${curY} (h=${node.height})`);
    curY += Math.ceil(node.height || 600) + 140;
  }
  console.log("ZERO_OVERLAP_LAYOUT_DONE next_free_y=", curY);
}

main().catch((e) => { console.error(e); process.exit(1); });
