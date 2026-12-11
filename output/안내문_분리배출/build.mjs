// 분리배출 안내 (A4 세로, 인쇄용) — 그림은 원래 포스터에서 잘라 씀 (crop.py → icons/)
// node output/안내문_분리배출/build.mjs → poster.html → poster.png (2480×3508)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const IV = "#F1EDE4", INK = "#111", PEACH = "#F3CDBD", LIME = "#DDE37C";
const FONTS = [["Light", 300], ["Regular", 400], ["SemiBold", 600], ["Bold", 700], ["Bold", 800]]
  .map(([w, n]) => `@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-${w}.woff2);font-weight:${n}}`).join("\n");
const img = (k, h) => `<img src="icons/${k}.png" style="height:${h}px">`;
const GEN = [["bag", "종량제 봉투"], ["tissue", "휴지 · 물티슈"], ["diaper", "기저귀"], ["vinyl", "오염된 비닐 · 용기"], ["receipt", "영수증"], ["ceramic", "깨진 도자기 · 거울"]];
const REC = [
  ["pet", "페트병", "PET", ["내용물 비우기", "라벨 떼어내기", "압착 후 뚜껑 닫기"], "투명 페트병은 전용 수거함에"],
  ["glass", "유리병", "GLASS", ["내용물 비우고 헹구기", "뚜껑 · 이물질 분리"], "깨진 유리 · 도자기는 일반쓰레기로"],
  ["plastic", "플라스틱", "PLASTIC", ["내용물 깨끗이 세척", "부착물 · 라벨 제거", "재질별로 나눠 배출"], "이물질 묻은 용기는 일반쓰레기로"],
];
const RULE = [["p_empty", "비운다", "EMPTY"], ["p_rinse", "헹군다", "RINSE"], ["p_sort", "분리한다", "SORT"], ["p_mix", "섞지 않는다", "DON'T MIX"]];
const REP = `EMPTY &nbsp;●&nbsp; RINSE &nbsp;●&nbsp; SORT &nbsp;●&nbsp; DON'T MIX &nbsp;●&nbsp; <i>에녹실용음악학원 시흥점</i> &nbsp;●&nbsp; `;
const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>올바른 분리배출 안내</title>
<link rel="stylesheet" href="../../templates/card.css"><style>${FONTS}
html,body{margin:0;background:#555}
.pg{position:relative;width:1240px;height:1754px;background:${IV};color:${INK};font-family:var(--ko);word-break:keep-all;overflow:hidden}
.mh{position:absolute;left:80px;right:80px;top:64px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:19px;letter-spacing:2.6px;padding-bottom:14px;border-bottom:1.5px solid ${INK}}
.en{position:absolute;left:74px;top:126px;font-family:var(--en);font-weight:700;font-size:200px;letter-spacing:-9px;line-height:.86;white-space:nowrap}
.en em{font-style:normal;color:transparent;-webkit-text-stroke:4px ${INK}}
h1{position:absolute;left:80px;top:318px;margin:0;font-size:60px;font-weight:800;letter-spacing:-2px}
.sub{position:absolute;right:80px;top:330px;text-align:right;font-size:23px;line-height:1.55;color:#4A4842}
.col{position:absolute;top:440px;height:880px;padding:34px 34px 0}
.L{left:80px;width:530px;background:${PEACH}}.R{left:630px;width:530px;background:${LIME}}
.ch{display:flex;justify-content:space-between;align-items:flex-end;border-bottom:2.5px solid ${INK};padding-bottom:14px}
.ch b{font-size:46px;font-weight:800;letter-spacing:-1.6px}
.ch span{font-family:var(--en);font-weight:700;font-size:34px;letter-spacing:-1px}
.pill{display:inline-block;margin-top:18px;background:${INK};color:${PEACH};font-size:20px;font-weight:700;padding:6px 14px}
.gg{display:grid;grid-template-columns:1fr 1fr;margin-top:12px}
.gi{height:150px;display:flex;flex-direction:column;align-items:center;justify-content:flex-end;border-bottom:1px solid rgba(17,17,17,.2);padding-bottom:12px}
.gi img,.rs img,.pr img,.bone img{mix-blend-mode:multiply}
.gi p{margin:8px 0 0;font-size:20px;font-weight:600}
.bone{height:140px;display:flex;align-items:center;justify-content:center;gap:28px;border-bottom:1px solid rgba(17,17,17,.2)}
.bone p{margin:0;font-size:20px;font-weight:600}
.note{margin-top:22px;font-size:19px;font-weight:600;line-height:1.5;border-left:5px solid ${INK};padding-left:14px}
.rs{display:grid;grid-template-columns:200px 1fr;gap:16px;padding:34px 0 32px;border-bottom:1px solid rgba(17,17,17,.25)}
.rs .im{display:flex;align-items:center;justify-content:center}
.rs h3{margin:0;display:flex;align-items:baseline;gap:10px;font-size:30px;font-weight:800;letter-spacing:-1px}
.rs h3 i{font-style:normal;font-family:var(--mono);font-weight:400;font-size:15px;letter-spacing:3px}
.rs ul{margin:8px 0 0;padding:0;list-style:none;font-size:20px;line-height:1.6}
.rs li:before{content:"— "}
.rs .tip{margin-top:8px;display:inline-block;background:${INK};color:${LIME};font-size:16px;font-weight:600;padding:4px 10px}
.pt{position:absolute;left:80px;right:80px;top:1356px;display:flex;justify-content:space-between;align-items:baseline;border-bottom:1.5px solid ${INK};padding-bottom:10px}
.pt b{font-size:34px;font-weight:800;letter-spacing:-1px}.pt span{font-family:var(--mono);font-size:18px;letter-spacing:3px}
.pr{position:absolute;left:80px;right:80px;top:1430px;display:grid;grid-template-columns:repeat(4,1fr)}
.pr div{display:flex;align-items:center;gap:16px;padding:6px 0}
.pr div+div{border-left:1px solid rgba(17,17,17,.25);padding-left:18px}
.pr p{margin:0;font-size:25px;font-weight:800;letter-spacing:-.8px;line-height:1.2}
.pr p i{display:block;font-style:normal;font-family:var(--mono);font-weight:400;font-size:14px;letter-spacing:2.5px;color:#6E6A64}
.end{position:absolute;left:80px;right:80px;top:1580px;font-size:26px;font-weight:700;letter-spacing:-.6px}
.band{position:absolute;left:0;right:0;bottom:0;height:80px;background:${INK};color:${IV};display:flex;align-items:center;white-space:nowrap;overflow:hidden;font-family:var(--mono);font-size:20px;letter-spacing:3px}
.band span{margin-left:-30px}.band i{font-style:normal;font-family:var(--ko);letter-spacing:0;font-size:21px}
</style></head><body><div class="pg">
<div class="mh"><span>ENOCH MUSIC ACADEMY</span><span>RECYCLING GUIDE</span></div>
<div class="en">SORT IT <em>OUT</em></div>
<h1>올바른 분리배출 안내</h1>
<div class="sub">자원을 살리는 작은 습관,<br>함께 지켜 주세요.</div>
<div class="col L"><div class="ch"><b>일반쓰레기</b><span>GENERAL</span></div>
<div class="pill">종량제 봉투 배출</div>
<div class="gg">${GEN.map(([k, t]) => `<div class="gi">${img(k, 92)}<p>${t}</p></div>`).join("")}</div>
<div class="bone">${img("bone", 74)}<p>동물 뼈 · 조개껍데기</p></div>
<div class="note">재활용이 안 되는 쓰레기는<br>꼭 종량제 봉투에 넣어 주세요.</div></div>
<div class="col R"><div class="ch"><b>재활용</b><span>RECYCLE</span></div>
${REC.map(([k, t, e, li, tip]) => `<div class="rs"><div class="im">${img(k, 120)}</div><div><h3>${t}<i>${e}</i></h3><ul>${li.map(x => `<li>${x}</li>`).join("")}</ul><span class="tip">${tip}</span></div></div>`).join("")}
</div>
<div class="pt"><b>분리배출 4대 원칙</b><span>4 RULES</span></div>
<div class="pr">${RULE.map(([k, t, e]) => `<div>${img(k, 72)}<p><i>${e}</i>${t}</p></div>`).join("")}</div>
<div class="end">깨끗한 분리배출, 우리 모두의 실천으로 만들어 가요.</div>
<div class="band"><span>${REP.repeat(4)}</span></div>
</div></body></html>`;
fs.writeFileSync(path.join(dir, "poster.html"), html);
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1240, height: 1754 }, deviceScaleFactor: 2 });
await p.goto(pathToFileURL(path.join(dir, "poster.html")).href); await p.evaluate(() => document.fonts.ready); await p.evaluate(() => { const e = document.querySelector('.en'); e.style.fontSize = (200 * Math.min(1, 1086 / e.scrollWidth)) + 'px'; }); await p.waitForTimeout(300);
await (await p.$(".pg")).screenshot({ path: path.join(dir, "poster.png") });
await b.close(); console.log("poster.png");
