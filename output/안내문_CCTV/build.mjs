// CCTV 안내 (A4 세로, 인쇄용) — node output/안내문_CCTV/build.mjs → poster.html → poster.png (2480×3508)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const IV = "#F1EDE4", INK = "#111", LIME = "#DDE37C";
const FONTS = [["Light", 300], ["Regular", 400], ["SemiBold", 600], ["Bold", 700], ["Bold", 800]]
  .map(([w, n]) => `@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-${w}.woff2);font-weight:${n}}`).join("\n");
// 컨셉: 포스터 전체가 CCTV 화면 — 뷰파인더 모서리, REC, CAM, 타임코드
const S = `fill="none" stroke="${INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"`;
const cam = `<svg viewBox="0 0 300 200" width="250" height="167">
<path d="M40 20 V70 M20 20 H60" ${S}/><path d="M40 70 L70 92" ${S}/>
<path d="M70 70 L230 70 L244 84 L244 124 L230 138 L70 138 Z" ${S}/>
<path d="M244 88 L282 76 L282 132 L244 120" ${S}/><circle cx="262" cy="104" r="7" ${S}/>
<circle cx="208" cy="104" r="9" fill="${INK}"/></svg>`;
const corner = (pos) => `<i class="cn ${pos}"></i>`;
const REP = `24H CCTV &nbsp;●&nbsp; <i>촬영 중</i> &nbsp;●&nbsp; ENOCH MUSIC ACADEMY &nbsp;●&nbsp; <i>에녹실용음악학원 시흥점</i> &nbsp;●&nbsp; `;
const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>CCTV 촬영 중</title>
<link rel="stylesheet" href="../../templates/card.css"><style>${FONTS}
html,body{margin:0;background:#555}
.pg{position:relative;width:1240px;height:1754px;background:${LIME};color:${INK};font-family:var(--ko);word-break:keep-all;overflow:hidden}
.pg:before{content:"";position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(17,17,17,.045) 0 2px,transparent 2px 6px)}
.cn{position:absolute;width:86px;height:86px;border:0 solid ${INK}}
.cn.tl{left:60px;top:60px;border-left-width:6px;border-top-width:6px}
.cn.tr{right:60px;top:60px;border-right-width:6px;border-top-width:6px}
.cn.bl{left:60px;bottom:144px;border-left-width:6px;border-bottom-width:6px}
.cn.br{right:60px;bottom:144px;border-right-width:6px;border-bottom-width:6px}
.osd{position:absolute;font-family:var(--mono);font-size:24px;letter-spacing:4px;display:flex;align-items:center;gap:14px}
.osd b{width:24px;height:24px;border-radius:50%;background:${INK};display:block}
.cross{position:absolute;left:50%;top:50%;width:60px;height:60px;margin:-30px 0 0 -30px;opacity:.5}
.cross:before,.cross:after{content:"";position:absolute;background:${INK}}
.cross:before{left:29px;top:0;width:2px;height:60px}.cross:after{top:29px;left:0;height:2px;width:60px}
.h{position:absolute;left:84px;top:250px;font-family:var(--en);font-weight:700;font-size:500px;letter-spacing:-30px;line-height:.8}
.cc{position:absolute;left:96px;top:690px;font-family:var(--en);font-weight:700;font-size:290px;letter-spacing:-12px;line-height:.8;color:transparent;-webkit-text-stroke:5px ${INK}}
.cam{position:absolute;right:120px;top:744px;transform:rotate(-8deg)}
.tag{position:absolute;left:110px;top:1000px;background:${INK};color:${LIME};font-size:84px;font-weight:800;letter-spacing:-3px;padding:10px 30px 16px;transform:rotate(-2deg)}
.sub{position:absolute;left:112px;top:1170px;font-size:28px;font-weight:600;line-height:1.6}
.info{position:absolute;left:112px;right:112px;top:1280px;border-top:3px solid ${INK}}
.row{display:grid;grid-template-columns:190px 1fr;padding:17px 0;border-bottom:1.5px solid rgba(17,17,17,.35);font-size:25px;font-weight:600}
.row span:first-child{font-family:var(--mono);font-weight:400;font-size:18px;letter-spacing:3px;padding-top:5px}
.band{position:absolute;left:0;right:0;bottom:0;height:84px;background:${INK};color:${LIME};display:flex;align-items:center;white-space:nowrap;overflow:hidden;font-family:var(--mono);font-size:20px;letter-spacing:3px}
.band span{margin-left:-40px}.band i{font-style:normal;font-family:var(--ko);letter-spacing:0;font-size:21px}
</style></head><body><div class="pg">
${corner("tl")}${corner("tr")}${corner("bl")}${corner("br")}
<div class="osd" style="left:110px;top:110px"><b></b>REC</div>
<div class="osd" style="right:110px;top:110px">CAM 01 · ENOCH</div>
<div class="h">24H</div>
<div class="cc">CCTV</div>
<div class="cam">${cam}</div>
<div class="tag">촬영 중입니다</div>
<div class="sub">안전한 연습 환경을 위해 24시간 녹화하고 있어요.</div>
<div class="info">
<div class="row"><span>PURPOSE</span><span>시설 안전 · 화재 및 도난 예방</span></div>
<div class="row"><span>HOURS</span><span>24시간 연속 촬영</span></div>
<div class="row"><span>CONTACT</span><span>에녹실용음악학원 시흥점 · 031 315 3666</span></div>
</div>
<div class="osd" style="left:110px;bottom:180px;font-size:21px">● 00:00:00 — 24:00:00</div>
<div class="osd" style="right:110px;bottom:180px;font-size:21px">ENOCH MUSIC ACADEMY</div>
<div class="band"><span>${REP.repeat(4)}</span></div>
</div></body></html>`;
fs.writeFileSync(path.join(dir, "poster.html"), html);
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1240, height: 1754 }, deviceScaleFactor: 2 });
await p.goto(pathToFileURL(path.join(dir, "poster.html")).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await (await p.$(".pg")).screenshot({ path: path.join(dir, "poster.png") });
await b.close(); console.log("poster.png");
