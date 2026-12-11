// CCTV 안내 (A4 세로, 인쇄용) — node output/안내문_CCTV/build.mjs → poster.html → poster.png (2480×3508)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const IV = "#F1EDE4", INK = "#111";
const FONTS = [["Light", 300], ["Regular", 400], ["SemiBold", 600], ["Bold", 700], ["Bold", 800]]
  .map(([w, n]) => `@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-${w}.woff2);font-weight:${n}}`).join("\n");
// 선으로 그린 CCTV 카메라
const S = `fill="none" stroke="${IV}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"`;
const cam = `<svg viewBox="0 0 300 200" width="360" height="240">
<path d="M40 20 V70 M20 20 H60" ${S}/><path d="M40 70 L70 92" ${S}/>
<path d="M70 70 L230 70 Q244 70 244 84 L244 124 Q244 138 230 138 L70 138 Z" ${S}/>
<path d="M244 88 L282 76 L282 132 L244 120" ${S}/><circle cx="262" cy="104" r="7" ${S}/>
<path d="M92 92 H170 M92 112 H140" ${S} opacity=".55"/><circle cx="208" cy="104" r="8" fill="${IV}"/>
</svg>`;
const REP = `24H CCTV &nbsp;—&nbsp; <i>촬영 중</i> &nbsp;—&nbsp; ENOCH MUSIC ACADEMY &nbsp;—&nbsp; <i>에녹실용음악학원 시흥점</i> &nbsp;—&nbsp; `;
const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>CCTV 촬영 중</title>
<link rel="stylesheet" href="../../templates/card.css"><style>${FONTS}
html,body{margin:0;background:#555}
.pg{position:relative;width:1240px;height:1754px;background:${INK};color:${IV};font-family:var(--ko);word-break:keep-all;overflow:hidden}
.mh{position:absolute;left:110px;right:110px;top:86px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:19px;letter-spacing:2.6px;padding-bottom:16px;border-bottom:1.5px solid ${IV}}
.rec{position:absolute;left:110px;top:196px;display:flex;align-items:center;gap:16px;font-family:var(--mono);font-size:24px;letter-spacing:5px}
.rec b{width:22px;height:22px;border-radius:50%;background:${IV};display:block}
.cam{position:absolute;right:96px;top:170px}
.h{position:absolute;left:96px;top:430px;font-family:var(--en);font-weight:700;font-size:420px;letter-spacing:-22px;line-height:.82}
.cc{position:absolute;left:100px;top:790px;font-family:var(--en);font-weight:700;font-size:250px;letter-spacing:-10px;line-height:.82}
.ko{position:absolute;left:110px;top:1040px;font-size:92px;font-weight:800;letter-spacing:-3px}
.sub{position:absolute;left:110px;top:1176px;font-size:27px;font-weight:300;color:#C9C4BB;line-height:1.6}
.info{position:absolute;left:110px;right:110px;top:1330px;border-top:1.5px solid ${IV}}
.row{display:grid;grid-template-columns:200px 1fr;padding:18px 0;border-bottom:1px solid rgba(241,237,228,.2);font-size:24px}
.row span:first-child{font-family:var(--mono);font-size:18px;letter-spacing:3px;color:#8C877F;padding-top:4px}
.band{position:absolute;left:0;right:0;bottom:0;height:84px;background:${IV};color:${INK};display:flex;align-items:center;white-space:nowrap;overflow:hidden;font-family:var(--mono);font-size:20px;letter-spacing:3px}
.band span{margin-left:-40px}.band i{font-style:normal;font-family:var(--ko);letter-spacing:0;font-size:21px}
</style></head><body><div class="pg">
<div class="mh"><span>ENOCH MUSIC ACADEMY</span><span>NOTICE</span></div>
<div class="rec"><b></b>REC</div>
<div class="cam">${cam}</div>
<div class="h">24H</div>
<div class="cc">CCTV</div>
<div class="ko">촬영 중입니다</div>
<div class="sub">안전한 연습 환경을 위해 24시간 녹화하고 있어요.</div>
<div class="info">
<div class="row"><span>PURPOSE</span><span>시설 안전 · 화재 및 도난 예방</span></div>
<div class="row"><span>HOURS</span><span>24시간 연속 촬영</span></div>
<div class="row"><span>CONTACT</span><span>에녹실용음악학원 시흥점 · 031 315 3666</span></div>
</div>
<div class="band"><span>${REP.repeat(4)}</span></div>
</div></body></html>`;
fs.writeFileSync(path.join(dir, "poster.html"), html);
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1240, height: 1754 }, deviceScaleFactor: 2 });
await p.goto(pathToFileURL(path.join(dir, "poster.html")).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await (await p.$(".pg")).screenshot({ path: path.join(dir, "poster.png") });
await b.close(); console.log("poster.png");
