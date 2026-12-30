// 스토리 2장 버전 (한상희 story2와 같은 방식): story.html의 #R 메인 + 약력 한 장 #D → story2_01.png, story2_02.png
// CHROMIUM_PATH=... node output/강사소개_박준/story2.mjs
import path from "node:path";
import { readFileSync, writeFileSync } from "node:fs";
import { fileURLToPath, pathToFileURL } from "node:url";
import { createRequire } from "node:module";
const dir = path.dirname(fileURLToPath(import.meta.url));
const { chromium } = createRequire(path.join(dir, "../../package.json"))("playwright");

const src = readFileSync(path.join(dir, "story.html"), "utf8");
const head = src.slice(0, src.indexOf("</style>"));
const rStart = src.indexOf('<section class="s" id="R">');
const main = src.slice(rStart, src.indexOf("</section>", rStart) + "</section>".length);

const css = `
#D .body{top:420px}
#D .sec{grid-template-columns:200px 1fr;padding:28px 0}
#D .sec .lab{font-size:16px;padding-top:6px}
#D .sec li{font-size:27px;line-height:1.6}
#D .bt{top:1680px}
`;
const sec = (lab, items) => `<div class="sec"><span class="lab g">${lab}</span><ul>${items.map((x) => `<li>${x}</li>`).join("")}</ul></div>`;
const career = `<section class="s dt" id="D">
  <div class="top"><span class="lab g">ENOCH TEACHERS — VOCAL</span><span class="lab g">CAREER</span></div>
  <div class="nm">PARK JUN<small>박준</small></div>
  <div class="body">
  ${sec("EDUCATION", ["호원대학교 실용음악과 <i>보컬 전공 졸업</i>"])}
  ${sec("STAGE", ["어반자카파 「Just A Feeling」 <i>뮤직비디오 참여</i>", "포스트맨 · 제이투엠 콘서트 <i>코러스 세션</i>", "'한밤의 프레이즈 X HISPLAN Campus Tour 2025' <i>참여</i>"])}
  ${sec("SESSION", ["가수 이용 「미안해 당신」 · 「영원히 사랑해요」 <i>편곡 · 기타 세션</i>", "가수 최성우 「보인다」 · 「하늘보다 먼」 <i>편곡 · 기타 세션 · 코러스</i>", "작사가 지예 리메이크 앨범 「She And Me」 <i>전곡 편곡 · 기타 세션</i>", "현기대리부업활동 앨범 <i>피처링 · 편곡 · 기타 세션</i>"])}
  ${sec("HISPLAN", ["<i>(현)</i> HISPLAN(히스플랜) 보컬 및 음악 활동", "「나의 기도」 · 「교회를 사랑하는 건」 <i>작사 · 작곡 · 가창 · 보컬 디렉팅</i>", "「The Wedding Plan 2026」 <i>작사 · 작곡 · 가창 · 보컬 디렉팅</i>", "「시편23편」 <i>작곡 · 가창 · 보컬 디렉팅</i>", "「The Summer Plan 2025」 <i>작사 · 작곡 참여</i>"])}
  ${sec("ALBUM", ["싱글 「내게 남아있던」 · 「Rainy Day」 · 「낙엽」 <i>발매</i>", "워십메이커스 2집 「사랑한다 말하시네」 <i>참여</i>"])}
  </div>
  <div class="bt"><span><span class="lime">●</span>&nbsp; Vocal</span><span class="g">나만의 진짜 소리를 찾는 곳</span></div>
</section>`;

const out = path.join(dir, "story2.html");
writeFileSync(out, `${head}${css}</style></head><body>\n${main}\n${career}\n</body></html>\n`);
const b = await chromium.launch(process.env.CHROMIUM_PATH ? { executablePath: process.env.CHROMIUM_PATH } : {});
const p = await b.newPage({ viewport: { width: 1080, height: 1920 } });
await p.goto(pathToFileURL(out).href);
await p.evaluate(() => document.fonts.ready);
await p.waitForTimeout(400);
let n = 0;
for (const id of ["R", "D"]) { n++; await p.locator(`#${id}`).screenshot({ path: path.join(dir, `story2_0${n}.png`) }); }
await b.close();
console.log(n, "장");
