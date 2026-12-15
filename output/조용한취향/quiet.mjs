// 조용한 취향 No.01: quiet.html 각 section → 01.png ~ 07.png (흑백 사진 배경형, 2026-12-15)
// CHROMIUM_PATH=... node output/조용한취향/quiet.mjs
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await p.goto(pathToFileURL(path.join(dir, "quiet.html")).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
const ss = await p.$$("section");
for (const [i, s] of ss.entries()) await s.screenshot({ path: path.join(dir, `${String(i + 1).padStart(2, "0")}.png`) });
await b.close(); console.log(ss.length, "장");
