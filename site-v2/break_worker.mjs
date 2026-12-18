// Run with TMPDIR pointing to scratch space. Keep the copies for inspection.
import { mkdtempSync, readFileSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { spawnSync } from "node:child_process";

const scratch = mkdtempSync(join(tmpdir(), "break-worker-"));
const here = name => fileURLToPath(new URL(name, import.meta.url));
const worker = here("worker.js"), config = here("wrangler.jsonc");
const film = "/assets/film/hail-v0.2.0.mp4 whole-file ";
const cases = [
  ["film omitted", "|assets\\/film", "", film + "first bytes"],
  ["past end", "status: 416", "status: 206", film + "416 bytes=1000-"],
  ["missing page", "|setup|", "|", "tracker /setup"],
  ["missing bare tree", "(?:\\/|$)", "\\/", "tracker /de"],
  ["blog redirected", "(de|", "(blog|de|", "local /blog/"],
  ["imprint redirected", "(how-it-works|", "(imprint|how-it-works|", "local /imprint.html"],
  ["temporary redirect", "url.search, 301", "url.search, 302", "tracker /de"],
  ["lost query", "url.pathname + url.search", "url.pathname", "tracker /de/index.html"],
  ["film bypass", ', "/assets/film/*.mp4"', "", "video patterns", config],
  ["exposed root", '"public"', '"."', "public directory", config],
];

let refused = 0;
for (const [name, before, after, check, source = worker] of cases) {
  const original = readFileSync(source, "utf8");
  const changed = original.replace(before, after);
  const copy = join(scratch, name + (source === worker ? ".js" : ".jsonc"));
  writeFileSync(copy, changed);
  const paths = source === worker ? [copy, config] : [worker, copy];
  const result = spawnSync(process.execPath, [here("test_worker.mjs"), ...paths], { encoding: "utf8" });
  if (changed !== original && result.status === 1 &&
      result.stdout.split("\n").some(line => line.startsWith("FAIL " + check + ": "))) {
    console.log(`ok break ${name}: refused by ${check}`);
    refused++;
  } else {
    console.log("MISS break " + name);
    if (result.stderr) console.error(result.stderr);
  }
}
console.log(`breaks: ${refused} of ${cases.length} refused`);
process.exitCode = refused === cases.length ? 0 : 1;
