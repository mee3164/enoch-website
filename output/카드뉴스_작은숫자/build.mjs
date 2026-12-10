// 카드뉴스 "작은 숫자" — 일주일 30분 레슨을 숫자로 쪼개 보기 (2026-12-10 원장님)
// node output/카드뉴스_작은숫자/build.mjs → cards.html → 01.png ~ 07.png (1080×1350)
// 사실: 주 1회 30분 · 월 4회 · 1:1 · 월 9만 원 (output/포스터_레슨비). 결과를 약속하는 문장은 쓰지 않는다.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
import { doodle } from "../../scripts/doodles.mjs";
const dir = path.dirname(fileURLToPath(import.meta.url));
const P = { sage: "#DCE2D3", blush: "#EEDFD8", mist: "#D9E1E8", butter: "#F1E8CB", lilac: "#E3DDE9" };

const CARDS = [
  { pastel: "butter", kick: "LET'S DO THE MATH", num: "4", unit: "분", eq: "",
    title: "음악, 생각보다<br>작게 시작해도 됩니다.", body: "일주일 30분 취미 레슨을<br>숫자로 쪼개 봤어요.",
    dd: [{ name: "notes", x: 760, y: 250, size: 220, rotate: 8 }, { name: "spiral", x: 840, y: 1040, size: 130, rotate: -10 }] },
  { pastel: "sage", kick: "PER WEEK", num: "30", unit: "분", eq: "일주일에 한 번",
    title: "레슨은 일주일에<br>딱 30분.", body: "한 번에 몰아서 오래가 아니라, 매주 조금씩.<br>하루로 나누면 <b>약 4분</b>이에요.",
    dd: [{ name: "headphones", x: 780, y: 300, size: 200, rotate: -6 }] },
  { pastel: "blush", kick: "PER DAY", num: "4", unit: "분", eq: "= 노래 한 곡",
    title: "하루 4분은<br>노래 한 곡 길이.", body: "좋아하는 노래 한 곡 듣는 시간이면 됩니다.<br>출근길 이어폰 속 그 한 곡만큼.",
    dd: [{ name: "note", x: 800, y: 290, size: 190, rotate: 10, fill: "blush" }] },
  { pastel: "mist", kick: "PER MONTH", num: "2", unit: "시간", eq: "= 영화 한 편",
    title: "한 달이면<br>영화 한 편.", body: "주 1회 30분, 한 달 네 번.<br>주말에 영화 한 편 보는 시간이에요.",
    dd: [{ name: "ticket", x: 780, y: 300, size: 210, rotate: -12 }] },
  { pastel: "lilac", kick: "PER YEAR", num: "26", unit: "시간", eq: "= 하루하고 2시간",
    title: "일 년을 모아도<br>하루 조금 넘게.", body: "일 년 중 딱 하루 남짓한 시간.<br>그 시간이 조금씩 쌓여, <b>내 소리</b>가 됩니다.",
    dd: [{ name: "moon", x: 800, y: 280, size: 180, rotate: 0 }, { name: "star", x: 900, y: 500, size: 80, rotate: 12 }] },
  { pastel: "butter", kick: "PER LESSON", num: "22,500", unit: "원", eq: "한 번의 레슨",
    title: "한 달 9만 원,<br>네 번의 30분.", body: "그 30분은 처음부터 끝까지<br><b>내 소리만 듣는 1:1 시간</b>이에요.",
    dd: [{ name: "keys", x: 800, y: 1010, size: 170, rotate: -8 }] },
];

const head = `<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>작은 숫자</title>
<link rel="stylesheet" href="../../templates/card.css">
<style>
@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-Light.woff2);font-weight:300}
@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-Regular.woff2);font-weight:400}
@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-Medium.woff2);font-weight:500}
@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-SemiBold.woff2);font-weight:600}
@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-Bold.woff2);font-weight:700}
@font-face{font-family:Pretendard;src:url(../../templates/fonts/Pretendard-Bold.woff2);font-weight:800}

html,body{background:#555}
.c{position:relative;width:1080px;height:1350px;overflow:hidden;background:#F1EDE4;color:#111;font-family:var(--ko);word-break:keep-all;margin-bottom:20px}
.c>*{position:absolute}
.mh{left:96px;right:96px;top:70px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:20px;letter-spacing:2.4px;padding-bottom:14px;border-bottom:1.5px solid #111}
.kick{left:96px;top:160px;font-family:var(--mono);font-size:22px;letter-spacing:4px;color:#6E6A64}
.blob{left:40px;top:200px;width:700px;height:640px;border-radius:48% 52% 46% 54% / 55% 45% 55% 45%}
.num{left:80px;top:230px;font-family:var(--en);font-weight:700;line-height:.82;letter-spacing:-.05em;display:flex;align-items:flex-end;gap:14px}
.num b{font-size:440px}
.num.long b{font-size:196px}
.num span{font-family:var(--ko);font-size:96px;font-weight:800;letter-spacing:-3px;padding-bottom:30px}
.eq{left:100px;top:700px;font-size:40px;font-weight:700;letter-spacing:-1px;background:#111;color:#F1EDE4;padding:8px 18px}
.title{left:96px;right:96px;top:840px;font-size:64px;font-weight:800;line-height:1.3;letter-spacing:-2px}
.body{left:96px;right:96px;top:1040px;font-size:30px;font-weight:300;line-height:1.75;color:#55524D;letter-spacing:-.4px}
.body b{font-weight:700;color:#111}
.ft{left:96px;right:96px;top:1230px;display:flex;justify-content:space-between;font-family:var(--mono);font-size:20px;letter-spacing:2px;padding-top:14px;border-top:1.5px solid #111}
.ft span:first-child{font-family:var(--ko);letter-spacing:0;font-size:21px}
/* 표지 */
.cover .num{top:250px}.cover .num b{font-size:560px}
.cover .title{top:860px;font-size:76px}
.cover .body{top:1070px;font-size:32px}
/* 마무리 */
.end{background:#111;color:#F1EDE4}
.end .mh,.end .ft{border-color:rgba(241,237,228,.75)}
.end .ghost{left:84px;top:200px;font-family:var(--en);font-size:236px;font-weight:700;letter-spacing:-6px;color:#2A2825}
.end .title{top:520px;font-size:72px}
.end .body{top:760px;color:#C9C4BB;font-size:32px}
.end .info{left:96px;right:96px;top:930px;border-top:1.5px solid rgba(241,237,228,.4)}
.end .info div{display:flex;justify-content:space-between;padding:18px 0;border-bottom:1px solid rgba(241,237,228,.18);font-size:27px}
.end .info span:first-child{font-family:var(--mono);font-size:19px;letter-spacing:2px;color:#9A958C;padding-top:5px}
</style></head><body>`;

const N = CARDS.length + 1;
const pg = (i) => `${String(i).padStart(2, "0")} / ${String(N).padStart(2, "0")}`;
let html = head;
CARDS.forEach((c, i) => {
  const long = c.num.length > 3 ? " long" : "";
  html += `<section class="c${i === 0 ? " cover" : ""}" data-name="${String(i + 1).padStart(2, "0")}">
  <div class="mh"><span>ENOCH MUSIC ACADEMY</span><span>SMALL NUMBERS</span></div>
  <div class="blob" style="background:${P[c.pastel]}"></div>
  <div class="kick">${c.kick}</div>
  <div class="num${long}"><b>${c.num}</b><span>${c.unit}</span></div>
  ${c.eq ? `<div class="eq">${c.eq}</div>` : ""}
  <div class="title">${c.title}</div>
  <div class="body">${c.body}</div>
  ${c.dd.map((d) => doodle({ ...d, color: "#111" })).join("")}
  <div class="ft"><span>작은 숫자</span><span>${pg(i + 1)}</span></div>
</section>`;
});
html += `<section class="c end" data-name="${String(N).padStart(2, "0")}">
  <div class="mh"><span>ENOCH MUSIC ACADEMY</span><span>SMALL NUMBERS</span></div>
  <div class="ghost">ENOCH</div>
  <div class="title">크게 마음먹지<br>않아도 됩니다.</div>
  <div class="body">일주일에 30분이면, 시작하기엔 충분해요.</div>
  <div class="info">
    <div><span>LESSON</span><b>취미반 · 주 1회 30분 · 월 4회 · 1:1</b></div>
    <div><span>TUITION</span><b>월 90,000원</b></div>
    <div><span>TRIAL</span><b>체험수업 · 네이버 플레이스</b></div>
    <div><span>CALL</span><b>031 315 3666</b></div>
  </div>
  ${doodle({ name: "star", x: 820, y: 560, size: 120, rotate: 10, color: "#F1EDE4" })}
  <div class="ft"><span>에녹실용음악학원 시흥점</span><span>${pg(N)}</span></div>
</section></body></html>`;
fs.writeFileSync(path.join(dir, "cards.html"), html);

const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1350 } });
await p.goto(pathToFileURL(path.join(dir, "cards.html")).href);
await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
for (const s of await p.$$("section[data-name]")) await s.screenshot({ path: path.join(dir, (await s.getAttribute("data-name")) + ".png") });
await b.close();
console.log(N, "cards");
