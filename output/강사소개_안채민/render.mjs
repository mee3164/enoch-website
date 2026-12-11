// cards.html → thumb.png (1080×1080) · feed_01.png · feed_02.png (1080×1350)
// CHROMIUM_PATH=... node output/강사소개_안채민/render.mjs
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 4000 } });
await p.goto(pathToFileURL(path.join(dir, "cards.html")).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
for (const [id, f] of [["thumb", "thumb"], ["f1", "feed_01"], ["f2", "feed_02"]]) await (await p.$("#" + id)).screenshot({ path: path.join(dir, f + ".png") });
await b.close(); console.log("ok");
