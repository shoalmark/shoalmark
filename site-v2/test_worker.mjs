// node test_worker.mjs [WORKER [CONFIG]] on Node 18 or newer.
import { readFileSync } from "node:fs";

const workerPath = process.argv[2] || new URL("worker.js", import.meta.url);
const configPath = process.argv[3] || new URL("wrangler.jsonc", import.meta.url);
const source = readFileSync(workerPath).toString("base64");
const worker = (await import("data:text/javascript;base64," + source)).default;
const videos = ["/assets/film/hail-v0.2.0.mp4", "/blog/hail-1/hail-1.mp4"];
const bytes = Uint8Array.from({ length: 1000 }, (_, i) => (i * 7 + 3) % 256);
const local = ["/index.html", "/imprint.html", "/privacy.html", "/blog/index.html",
  "/products/index.html", "/assets/card.png", "/llms.txt", "/sitemap.xml",
  "/robots.txt", "/favicon.ico", "/404.html"];
const FILES = Object.fromEntries(local.map(path => [path, { body: path, type: "text/plain" }]));
for (const path of videos) FILES[path] = { body: bytes, type: "video/mp4", etag: '"v1"' };

// The asset layer: each file at its own path, 404 for any other, 304 for a matching If-None-Match. One that honours Range
// answers bytes=a-b and bytes=a- with 206, as the live one might; the other answers every Range with the whole file.
function assets(honoursRange, weak) {
  const asked = [];
  return {
    asked,
    async fetch(request) {
      const path = new URL(request.url).pathname, file = FILES[path];
      asked.push({ path, method: request.method, range: request.headers.get("Range") });
      if (!file) return new Response(null, { status: 404 });
      const body = typeof file.body === "string" ? new TextEncoder().encode(file.body) : file.body;
      const etag = weak ? 'W/"v1"' : file.etag;
      const headers = { "Content-Type": file.type, "Content-Length": String(body.length) };
      if (etag) headers.ETag = etag;
      if (etag && request.headers.get("If-None-Match") === etag)
        return new Response(null, { status: 304, headers: { ETag: etag } });
      const m = honoursRange ? /^bytes=(\d+)-(\d*)$/.exec(request.headers.get("Range") || "") : null;
      if (m && +m[1] < body.length) {
        const a = +m[1], b = m[2] === "" ? body.length - 1 : Math.min(+m[2], body.length - 1);
        return new Response(request.method === "HEAD" ? null : body.slice(a, b + 1),
          { status: 206, headers: { ...headers, "Content-Range": `bytes ${a}-${b}/${body.length}`, "Content-Length": String(b - a + 1) } });
      }
      return new Response(request.method === "HEAD" ? null : body, { status: 200, headers });
    },
  };
}

async function ask(path, { method = "GET", headers = {}, honoursRange = false, weak = false } = {}) {
  const env = { ASSETS: assets(honoursRange, weak) };
  const r = await worker.fetch(new Request("https://shoalmark.tools" + path, { method, headers }), env);
  const body = new Uint8Array(await r.arrayBuffer());
  return { status: r.status, h: Object.fromEntries(r.headers), body, text: new TextDecoder().decode(body), asked: env.ASSETS.asked };
}

let failed = 0;
let total = 0;
function check(name, ok, saw) {
  total++;
  if (!ok) failed++;
  console.log(ok ? "ok " + name : "FAIL " + name + ": " + JSON.stringify(saw));
}
const seen = r => ({ status: r.status, headers: r.h, length: r.body.length });

for (const path of videos) {
  for (const honoursRange of [false, true]) {
    const prefix = path + (honoursRange ? " range-aware " : " whole-file ");
    async function range(name, value, status, first, end, { method = "GET", validator, weak = false } = {}) {
      const headers = {};
      if (value) headers.Range = value;
      if (validator) headers["If-Range"] = validator;
      const r = await ask(path, { headers, honoursRange, method, weak });
      const expected = bytes.slice(first, end);
      const contentRange = status === 416 ? "bytes */1000" :
        status === 206 ? `bytes ${first}-${end - 1}/1000` : undefined;
      const body = method === "HEAD" ? new Uint8Array() : expected;
      check(prefix + name, r.status === status && r.h["content-range"] === contentRange &&
        (r.h["content-length"] ?? "0") === String(expected.length) &&
        r.h["accept-ranges"] === "bytes" && r.h["content-type"] === "video/mp4" &&
        r.h.etag === (weak ? 'W/"v1"' : '"v1"') &&
        r.body.length === body.length && body.every((b, i) => r.body[i] === b), seen(r));
      if (name === "first bytes") {
        check(prefix + "single full GET", r.asked.length === 1 && r.asked[0].method === "GET" &&
          r.asked[0].path === path && r.asked[0].range === null, r.asked);
      }
    }
    await range("first bytes", "bytes=0-99", 206, 0, 100);
    await range("clipped", "bytes=990-2000", 206, 990, 1000);
    await range("open", "bytes=100-", 206, 100, 1000);
    await range("suffix", "bytes=-100", 206, 900, 1000);
    await range("long suffix", "bytes=-5000", 206, 0, 1000);
    for (const value of ["bytes=1000-", "bytes=2000-2100", "bytes=-0"])
      await range("416 " + value, value, 416, 0, 0);
    for (const value of ["", "bytes=5-2", "bytes=0-1,4-5", "items=0-1", "bytes=-"])
      await range("200 " + (value || "without Range"), value, 200, 0, 1000);
    await range("fresh", "bytes=0-99", 206, 0, 100, { validator: '"v1"' });
    await range("stale", "bytes=0-99", 200, 0, 1000, { validator: '"v0"' });
    await range("weak", "bytes=0-99", 200, 0, 1000, { validator: 'W/"v1"', weak: true });
    for (const value of ["", "bytes=0-99"])
      await range("HEAD " + (value || "without Range"), value, 200, 0, 1000, { method: "HEAD" });
  }
  const post = await ask(path, { method: "POST", headers: { Range: "bytes=0-99" } });
  check(path + " POST", post.status === 404 && post.text === "/404.html" && !post.h["content-range"], seen(post));
  const cached = await ask(path, { headers: { "If-None-Match": '"v1"' } });
  check(path + " cached", cached.status === 304 && !cached.body.length && cached.h.etag === '"v1"', seen(cached));
}

const trees = ["de", "agents", "seats", "feedback"];
const pages = ["how-it-works", "requirements", "setup", "signing", "skills", "standup", "triage", "why-shoalmark"];
const legacy = [
  ...trees.flatMap(name => ["/" + name, "/" + name + "/", "/" + name + "/index.html"]),
  ...pages.flatMap(name => ["/" + name, "/" + name + ".html", "/" + name + ".md"]),
];
const query = "?from=a%2Fb&x=1&x=2";
for (const path of legacy) {
  const r = await ask(path + query);
  check("tracker " + path, r.status === 301 && r.h.location === "https://tracker.shoalmark.tools" + path + query &&
    !r.asked.length, seen(r));
}

// Exact files normally bypass the Worker. Check the asset response and
// also probe the Worker directly for accidental redirects on those paths.
for (const path of local) {
  const file = await assets(false).fetch(new Request("https://shoalmark.tools" + path));
  check("asset " + path, file.status === 200 && await file.text() === path, file.status);
  const r = await ask(path);
  check("local " + path, r.status === 404 && r.text === "/404.html" && !r.h.location, seen(r));
}
for (const path of ["/", "/blog/", "/products/", "/privacy", "/imprint"]) {
  const r = await ask(path);
  const expected = path.endsWith("/") ? path + "index.html" : path + ".html";
  check("local " + path, r.status === 200 && r.text === expected && !r.h.location, seen(r));
}
for (const path of ["/assets/", "/assets/setup", "/blog/setup", "/products/setup", "/nowhere",
  "/blog/hail-1/gone.mp4", "/assets/film/gone.mp4"]) {
  const r = await ask(path, { headers: { Range: "bytes=0-99" } });
  check("missing " + path, r.status === 404 && r.text === "/404.html" && !r.h.location, seen(r));
}
const folder = await ask("/blog" + query);
check("folder slash", folder.status === 301 && folder.h.location === "https://shoalmark.tools/blog/" + query, seen(folder));

const config = JSON.parse(readFileSync(configPath, "utf8").replace(/^\s*\/\/.*$/gm, ""));
const first = config.assets?.run_worker_first;
check("video patterns", Array.isArray(first) && first.length === 2 &&
  first.includes("/blog/*/*.mp4") && first.includes("/assets/film/*.mp4"), first);
check("public directory", config.assets?.directory === "public", config.assets?.directory);

console.log(`test_worker: ${total} checks, ${failed} failed`);
process.exitCode = failed ? 1 : 0;
