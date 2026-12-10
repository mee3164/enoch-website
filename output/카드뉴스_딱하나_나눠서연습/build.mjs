// 카드뉴스 "딱 하나만 바꿨을 뿐인데 No.01 — 한 시간을 20분씩 세 번으로" (2026-12-10 원장님, brief.md 고친 구성안)
// 장치: 집중력 배터리. node output/카드뉴스_딱하나_나눠서연습/build.mjs → cards.html → 01.png ~ 06.png (1080×1350)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
import { doodle } from "../../scripts/doodles.mjs";
const dir = path.dirname(fileURLToPath(import.meta.url));
const P = { sage: "#DCE2D3", blush: "#EEDFD8", mist: "#D9E1E8", butter: "#F1E8CB", lilac: "#E3DDE9" };

// 배터리: level 0–1, 색은 파스텔(가득 sage / 절반 butter / 바닥 blush)
function battery(level, w = 260, stroke = "#111", label = "") {
  const h = w * 0.5, pad = w * 0.045, iw = w - pad * 2 - w * 0.06, ih = h - pad * 2;
  const col = level > 0.66 ? P.sage : level > 0.33 ? P.butter : P.blush;
  return `<svg width="${w * 1.08}" height="${h + (label ? 56 : 0)}" viewBox="0 0 ${w * 1.08} ${h + (label ? 56 : 0)}" fill="none">
    <rect x="2" y="2" width="${w - 4}" height="${h - 4}" rx="${h * 0.16}" stroke="${stroke}" stroke-width="5"/>
    <rect x="${w}" y="${h * 0.32}" width="${w * 0.07}" height="${h * 0.36}" rx="4" fill="${stroke}"/>
    <rect x="${pad + 2}" y="${pad + 2}" width="${Math.max(iw * level, 6)}" height="${ih - 4}" rx="${h * 0.08}" fill="${col}" stroke="${stroke}" stroke-width="2"/>
    ${label ? `<text x="${w / 2}" y="${h + 42}" text-anchor="middle" font-family="IBM Plex Mono,DejaVu Sans Mono,monospace" font-size="24" letter-spacing="2" fill="${stroke}">${label}</text>` : ""}
  </svg>`;
}
const bolt = (s = 70, c = "#111") => `<svg width="${s}" height="${s}" viewBox="0 0 100 100"><path d="M58 6 L22 56 L48 56 L40 94 L78 40 L52 40 Z" fill="${P.butter}" stroke="${c}" stroke-width="5" stroke-linejoin="round"/></svg>`;

const FONTS = [["Light", 300], ["Regular", 400], ["Medium", 500], ["SemiBold", 600], ["Bold", 700], ["Bold", 800]]
  .map(([w, n]) => `@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-${w}.woff2);font-weight:${n}}`).join("\n");
const N = 6;
const pg = (i) => `${String(i).padStart(2, "0")} / ${String(N).padStart(2, "0")}`;
const mh = `<div class="mh"><span>ENOCH MUSIC ACADEMY</span><span>ONE SMALL CHANGE No.01</span></div>`;
const ft = (i, t = "딱 하나만 바꿨을 뿐인데") => `<div class="ft"><span>${t}</span><span>${pg(i)}</span></div>`;

let html = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>딱 하나만 바꿨을 뿐인데 No.01</title>
<link rel="stylesheet" href="../../templates/card.css"><style>${FONTS}
html,body{background:#555}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:#F1EDE4;color:#111;font-family:var(--ko);word-break:keep-all;margin-bottom:20px}
.c>*{position:absolute}
.mh{left:96px;right:96px;top:70px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:20px;letter-spacing:2.4px;padding-bottom:14px;border-bottom:1.5px solid currentColor}
.ft{left:96px;right:96px;top:1230px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:20px;letter-spacing:2px;padding-top:14px;border-top:1.5px solid currentColor}
.ft span:first-child{font-family:var(--ko);letter-spacing:0;font-size:21px}
.kick{left:96px;top:160px;font-family:var(--mono);font-size:22px;letter-spacing:4px;color:#6E6A64}
.title{left:96px;right:96px;font-size:66px;font-weight:800;line-height:1.28;letter-spacing:-2.2px}
.body{left:96px;right:96px;font-size:31px;font-weight:300;line-height:1.75;color:#55524D;letter-spacing:-.4px}
.body b{font-weight:700;color:#111}
.blob{border-radius:48% 52% 46% 54% / 55% 45% 55% 45%}
.lab{font-family:var(--mono);font-size:22px;letter-spacing:3px;color:#6E6A64}
.dark{background:#111;color:#F1EDE4}
.dark .body{color:#C9C4BB}.dark .body b{color:#F1EDE4}
</style></head><body>`;

// 01 표지
html += `<section class="c" data-name="01">${mh}
<div class="blob" style="left:330px;top:250px;width:680px;height:620px;background:${P.blush}"></div>
<div style="left:400px;top:400px;transform:rotate(-12deg)">${battery(0.1, 520)}</div>
<div class="lab" style="left:640px;top:740px;transform:rotate(-12deg);font-size:28px;color:#111">LOW · 60분째</div>
<div class="kick">ONE SMALL CHANGE No.01</div>
<div class="title" style="top:880px;font-size:82px;letter-spacing:-3px">한 시간 연습했는데,<br>왜 남는 게 없을까?</div>
<div class="body" style="top:1110px;font-size:32px">딱 하나만 바꿔 봤어요.</div>
${doodle({ name: "squiggle", x: 110, y: 260, size: 150, rotate: -10, color: "#111" })}
${ft(1)}</section>`;

// 02 그 한 시간 안에서
html += `<section class="c" data-name="02">${mh}
<div class="kick">INSIDE ONE HOUR</div>
<div class="title" style="top:210px">그 한 시간 안에서<br>생기는 일</div>
<div style="left:90px;top:470px;display:flex;gap:26px;align-items:flex-end">
  <div>${battery(1, 270, "#111", "0–20분")}</div><div>${battery(0.55, 270, "#111", "20–40분")}</div><div>${battery(0.12, 270, "#111", "40–60분")}</div></div>
<div class="body" style="top:760px;font-size:34px;color:#111;font-weight:400">처음 20분은 가득.<br>마지막 20분은, <b>손은 움직이는데<br>귀는 쉬고 있던 시간.</b></div>
<div class="body" style="top:1010px">시간은 채웠는데, 뭘 했는지 잘 기억나지 않는 날이 있어요.</div>
${ft(2)}</section>`;

// 03 딱 하나만 바꿨어요
html += `<section class="c" data-name="03">${mh}
<div class="kick">THE CHANGE</div>
<div class="blob" style="left:40px;top:250px;width:700px;height:520px;background:${P.sage}"></div>
<div style="left:84px;top:290px;font-family:var(--en);font-weight:700;font-size:300px;letter-spacing:-14px;line-height:.85">20<span style="font-family:var(--ko);font-size:84px;letter-spacing:-2px;font-weight:800">분 × 3</span></div>
<div style="left:96px;top:600px;display:flex;align-items:center;gap:10px">
  ${battery(1, 168)}${bolt(56)}<span class="lab" style="color:#111">+5분</span>${battery(1, 168)}${bolt(56)}<span class="lab" style="color:#111">+5분</span>${battery(1, 168)}</div>
<div class="title" style="top:840px">딱 하나만 바꿨어요.<br>한 시간을, 20분씩 세 번으로.</div>
<div class="body" style="top:1060px">시간을 늘린 게 아니라 <b>나누기만</b> 했어요. 20분 하고, 5분 쉬고. 그걸 세 번.</div>
${ft(3)}</section>`;

// 04 그랬더니
const it = [["01", "집중", "끝이 보이니까, 20분은 덜 흩어져요."], ["02", "귀", "쉬고 돌아오면, 방금 놓친 소리가 새로 들려요."], ["03", "시작", "\"한 시간\"은 미루게 되는데, \"20분만\"은 바로 앉게 돼요."]];
html += `<section class="c" data-name="04">${mh}
<div class="kick">WHAT CHANGED</div>
<div class="title" style="top:210px">그랬더니,</div>
<div style="left:96px;right:96px;top:380px;border-top:2px solid #111">
${it.map(([n, h, t]) => `<div style="display:grid;grid-template-columns:250px 1fr;align-items:center;padding:34px 0;border-bottom:1.5px solid #111">
<span style="font-family:var(--en);font-weight:800;font-size:150px;letter-spacing:-7px;line-height:.85">${n}</span>
<div><div style="font-size:40px;font-weight:800;letter-spacing:-1px">${h}</div><div style="margin-top:8px;font-size:30px;font-weight:300;color:#55524D;line-height:1.6">${t}</div></div></div>`).join("")}
</div>
${doodle({ name: "headphones", x: 820, y: 170, size: 150, rotate: 8, color: "#111" })}
${ft(4)}</section>`;

// 05 이렇게 나눠 보세요 (검정)
const st = [["첫 20분", "오늘 할 한 마디만."], ["두 번째 20분", "그 마디를 천천히, 다시."], ["세 번째 20분", "처음부터 끝까지 한 번, 녹음하면서."]];
html += `<section class="c dark" data-name="05">${mh}
<div class="kick" style="color:#9A958C">TRY THIS · SAVE</div>
<div class="title" style="top:210px">이렇게<br>나눠 보세요</div>
<div style="left:96px;right:96px;top:470px;border-top:1.5px solid rgba(241,237,228,.35)">
${st.map(([h, t], i) => `<div style="display:grid;grid-template-columns:330px 1fr;align-items:center;padding:36px 0;border-bottom:1px solid rgba(241,237,228,.25)">
<div style="display:flex;align-items:center;gap:18px">${battery(1, 120, "#F1EDE4")}<span style="font-size:30px;font-weight:700">${h}</span></div>
<div style="font-size:32px;font-weight:400;line-height:1.5">${t}</div></div>`).join("")}
</div>
<div class="body" style="top:1080px">정답은 아니에요. <b>나에게 맞는 나누기</b>를 찾는 게 먼저.</div>
${ft(5)}</section>`;

// 06 마무리 (검정)
html += `<section class="c dark" data-name="06">${mh}
<div style="left:84px;top:200px;font-family:var(--en);font-size:236px;font-weight:700;letter-spacing:-6px;color:#2A2825">ENOCH</div>
<div class="title" style="top:500px;font-size:72px">오래 하는 것보다,<br>나눠서 하는 것.</div>
<div class="body" style="top:720px">에녹의 30분 취미 레슨도 같은 생각에서 시작했어요.<br>길게 한 번보다, <b>일주일에 30분씩 꾸준히.</b></div>
<div style="left:96px;right:96px;top:930px;border-top:1.5px solid rgba(241,237,228,.4)">
${[["LESSON", "취미반 · 주 1회 30분 · 월 4회 · 1:1"], ["TUITION", "월 90,000원"], ["TRIAL", "체험수업 · 네이버 플레이스"], ["CALL", "031 315 3666"]].map(([k, v]) => `<div style="display:flex;justify-content:space-between;padding:16px 0;border-bottom:1px solid rgba(241,237,228,.18);font-size:27px"><span style="font-family:var(--mono);font-size:19px;letter-spacing:2px;color:#9A958C;padding-top:5px">${k}</span><b>${v}</b></div>`).join("")}
</div>
<div style="left:820px;top:520px">${bolt(110, "#F1EDE4")}</div>
${ft(6, "에녹실용음악학원 시흥점")}</section></body></html>`;

fs.writeFileSync(path.join(dir, "cards.html"), html);
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await p.goto(pathToFileURL(path.join(dir, "cards.html")).href);
await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
for (const s of await p.$$("section[data-name]")) await s.screenshot({ path: path.join(dir, (await s.getAttribute("data-name")) + ".png") });
await b.close();
console.log(N, "cards");
