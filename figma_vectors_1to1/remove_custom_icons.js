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
          if (!parsed.ok) return reject(new Error(parsed.error || chunks));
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
  const toDel = (page.children || [])
    .filter((c) => c.name.startsWith("CustomRoblox"))
    .map((c) => c.id);
  if (toDel.length) {
    await rpc("delete_nodes", { nodeIds: toDel });
    console.log("Deleted custom icon nodes:", toDel);
  }
  // Move UGCBatch2_Header & UGCBatch2_8Icons up cleanly to y=2240 / 2284 so there's zero empty gap!
  for (const c of (page.children || [])) {
    if (c.name === "UGCBatch2_Header") await rpc("set_properties", { nodeId: c.id, y: 2240 });
    if (c.name === "UGCBatch2_8Icons") await rpc("set_properties", { nodeId: c.id, y: 2284 });
  }
  console.log("CLEANED_CUSTOM_ICONS_OK");
}

main().catch((e) => { console.error(e); process.exit(1); });
