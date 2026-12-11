// 연습실 이용 안내 (A4 세로, 인쇄용) — node output/안내문_연습실이용/build.mjs → poster.html → poster.png (2480×3508, 300dpi A4)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const SAGE = "#DCE2D3", INK = "#111";
const FONTS = [["Light", 300], ["Regular", 400], ["Medium", 500], ["SemiBold", 600], ["Bold", 700], ["Bold", 800]]
  .map(([w, n]) => `@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-${w}.woff2);font-weight:${n}}`).join("\n");

// 손그림 결의 선 아이콘 (사물만). 뒤에 세이지 원 하나.
const S = `fill="none" stroke="${INK}" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"`;
const no = `<circle cx="60" cy="60" r="44" ${S}/><path d="M29 91 L91 29" ${S}/>`;
const ICON = {
  door: `<path d="M38 100 V22 Q38 18 42 18 H78 Q82 18 82 22 V100" ${S}/><path d="M28 100 H92" ${S}/><circle cx="72" cy="62" r="3" fill="${INK}"/>`,
  broom: `<path d="M78 16 L56 62" ${S}/><path d="M42 58 Q56 52 70 66 L60 98 Q44 100 30 90 Z" ${S}/><path d="M42 72 L38 92 M52 72 L50 96 M62 76 L60 96" ${S}/>`,
  cup: `<path d="M44 40 H76 L72 86 Q71 90 67 90 H53 Q49 90 48 86 Z" ${S}/><path d="M42 40 H78 M62 40 L68 22" ${S}/>${no}`,
  guitar: `<path d="M74 20 L84 30 M79 25 L56 48" ${S}/><path d="M56 48 Q64 58 56 64 Q66 76 54 88 Q40 100 28 88 Q18 76 30 64 Q34 54 46 56 Q48 46 56 48 Z" ${S}/><circle cx="44" cy="72" r="5" ${S}/>`,
  bulb: `<path d="M60 18 Q84 18 84 44 Q84 58 72 68 V80 H48 V68 Q36 58 36 44 Q36 18 60 18 Z" ${S}/><path d="M50 90 H70 M53 99 H67" ${S}/><path d="M54 56 L60 46 L66 56" ${S}/>`,
  smoke: `<rect x="26" y="56" width="60" height="12" rx="2" ${S}/><path d="M76 56 V68" ${S}/><path d="M92 50 Q86 42 92 34 Q98 26 92 18" ${S}/>${no}`,
};
const icon = (k) => `<div class="ic"><svg viewBox="0 0 120 120" width="136" height="136"><circle cx="64" cy="64" r="40" fill="${SAGE}" stroke="none"/>${ICON[k]}</svg></div>`;

const RULES = [
  ["door", "외부인 출입 제한", "사전 연락 없는 외부인 출입은 받지 않습니다.<br>방문이 필요하면 사무실에 먼저 연락해 주세요."],
  ["broom", "공용 공간은 깨끗하게", "복도 · 화장실 · 분리수거장은 함께 쓰는 곳이에요.<br>쓰레기는 분리해서 버려 주세요."],
  ["cup", "음식물 반입 금지", "뚜껑 있는 생수만 가져올 수 있습니다.<br>그 밖의 음료와 간식은 반입할 수 없어요."],
  ["guitar", "장비와 악기는 소중히", "기자재와 악기는 옮기지 말아 주세요.<br>고장이나 파손은 바로 관리자에게 알려 주세요."],
  ["bulb", "나갈 때 정리와 소등", "냉난방기 · 전자기기 · 조명 전원은 끄고,<br>개인 쓰레기는 챙겨 가 주세요."],
  ["smoke", "실내 금연 · 화기 금지", "연습실 전 구역이 금연입니다.<br>인화 물질과 화기는 사용할 수 없어요."],
];

const html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>연습실 이용 안내</title>
<link rel="stylesheet" href="../../templates/card.css"><style>${FONTS}
html,body{margin:0;background:#555}
.pg{position:relative;width:1240px;height:1754px;background:#F1EDE4;color:${INK};font-family:var(--ko);word-break:keep-all;overflow:hidden}
.mh,.ft{position:absolute;left:110px;right:110px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:19px;letter-spacing:2.6px}
.mh{top:86px;padding-bottom:16px;border-bottom:1.5px solid ${INK}}
.ft{bottom:86px;padding-top:16px;border-top:1.5px solid ${INK}}
.ft span:first-child{font-family:var(--ko);letter-spacing:0;font-size:20px}
.kick{position:absolute;left:110px;top:196px;font-family:var(--mono);font-size:22px;letter-spacing:5px;color:#6E6A64}
h1{position:absolute;left:104px;top:236px;margin:0;font-size:124px;font-weight:800;letter-spacing:-5px;line-height:1.1}
.lead{position:absolute;left:110px;top:410px;font-size:27px;font-weight:300;color:#55524D}
.grid{position:absolute;left:110px;right:110px;top:500px;display:grid;grid-template-columns:1fr 1fr;border-top:1.5px solid ${INK}}
.r{position:relative;height:300px;padding:38px 0 0;border-bottom:1px solid #BDB7AC}
.r:nth-child(odd){padding-right:44px;border-right:1px solid #BDB7AC}
.r:nth-child(even){padding-left:44px}
.rn{font-family:var(--mono);font-size:20px;letter-spacing:3px;color:#8A8A8A}
.ic{position:absolute;top:26px;right:30px}
.r:nth-child(odd) .ic{right:60px}
.rt{margin-top:64px;font-size:40px;font-weight:700;letter-spacing:-1.2px}
.rd{margin-top:18px;font-size:23px;line-height:1.62;font-weight:400;color:#5E5A54}
.end{position:absolute;left:110px;right:110px;top:1452px;display:flex;justify-content:space-between;align-items:flex-end}
.end p{margin:0;font-size:30px;font-weight:600;letter-spacing:-.8px;line-height:1.45}
.end .c{text-align:right;font-size:20px;color:#5E5A54;line-height:1.7}
.end .c b{font-family:var(--mono);font-weight:400;letter-spacing:3px;font-size:17px;color:#8A8A8A;display:block}
</style></head><body><div class="pg">
<div class="mh"><span>ENOCH MUSIC ACADEMY</span><span>PRACTICE ROOM GUIDE</span></div>
<div class="kick">HOUSE RULES</div>
<h1>연습실 이용 안내</h1>
<div class="lead">편하게 연습할 수 있도록, 아래 여섯 가지를 함께 지켜 주세요.</div>
<div class="grid">${RULES.map(([k, t, d], i) => `<div class="r"><div class="rn">${String(i + 1).padStart(2, "0")}</div>${icon(k)}<div class="rt">${t}</div><div class="rd">${d}</div></div>`).join("")}</div>
<div class="end"><p>모두가 함께 쓰는 공간입니다.<br>배려와 협조 부탁드려요.</p><div class="c"><b>CONTACT</b>문의 · 긴급 안내: 관리실</div></div>
<div class="ft"><span>에녹실용음악학원 시흥점</span><span style="font-family:var(--ko);letter-spacing:0;font-size:20px">나만의 진짜 소리를 찾는 곳.</span></div>
</div></body></html>`;
fs.writeFileSync(path.join(dir, "poster.html"), html);
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1240, height: 1754 }, deviceScaleFactor: 2 });
await p.goto(pathToFileURL(path.join(dir, "poster.html")).href); await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(300);
await (await p.$(".pg")).screenshot({ path: path.join(dir, "poster.png") });
await b.close(); console.log("poster.png");
