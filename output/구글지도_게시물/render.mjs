// posts.html → post_01.png ~ post_05.png (1200×900, 구글 비즈니스 프로필 게시물용 4:3)
// CHROMIUM_PATH=... node output/구글지도_게시물/render.mjs
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1200, height: 5000 } });
await p.goto(pathToFileURL(path.join(dir, "posts.html")).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
const ss = await p.$$("section");
for (const [i, s] of ss.entries()) await s.screenshot({ path: path.join(dir, `post_0${i + 1}.png`) });
await b.close(); console.log(ss.length, "posts");
