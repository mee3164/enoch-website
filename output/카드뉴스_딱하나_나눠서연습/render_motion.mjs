// 움직이는 카드뉴스 렌더: motion.html#1~#6 → m01.mp4 ~ m06.mp4 (1080×1350, 30fps, 무음)
// CHROMIUM_PATH=... node output/카드뉴스_딱하나_나눠서연습/render_motion.mjs [장 번호...]
import path from "node:path";
import { mkdirSync, rmSync } from "node:fs";
import { execFileSync } from "node:child_process";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const FPS = 30;
const cards = process.argv.slice(2).map(Number);
const list = cards.length ? cards : [1, 2, 3, 4, 5, 6];
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
for (const c of list) {
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
  await p.goto(pathToFileURL(path.join(dir, "motion.html")).href + "#" + c);
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
  const dur = await p.evaluate(() => window.DUR);
  const fr = path.join(dir, `_f${c}`); rmSync(fr, { recursive: true, force: true }); mkdirSync(fr);
  const el = await p.$(`#c${c}`);
  for (let i = 0; i < Math.round(FPS * dur); i++) {
    await p.evaluate((t) => setT(t), i / FPS);
    await el.screenshot({ path: path.join(fr, `${String(i).padStart(4, "0")}.png`) });
  }
  const out = `m${String(c).padStart(2, "0")}.mp4`;
  execFileSync("ffmpeg", ["-y", "-loglevel", "error", "-framerate", String(FPS), "-i", path.join(fr, "%04d.png"),
    "-c:v", "libx264", "-preset", "slow", "-crf", "16", "-pix_fmt", "yuv420p", "-movflags", "+faststart", path.join(dir, out)]);
  rmSync(fr, { recursive: true, force: true });
  await p.close();
  console.log(out, dur + "s");
}
await b.close();
