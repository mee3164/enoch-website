# 에녹실용음악학원 안산점 홈페이지 생성기 (2026-12-26). 기준: site_ansan/CLAUDE.md
# python3 site_ansan/build.py → site_ansan/dist/ (index.html · img/ · fonts/)
# 학원 정보: site_ansan/data/brand.json 한 곳. 사진: images/안산/ (원장님이 보내 준 실제 사진)
# 다른 지점 파일(site/ · templates/brand.json)과 섞지 않고 따로 빌드 · 배포한다.
import json, os, shutil, html
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DIST = os.path.join(HERE, 'dist')
e = html.escape

A = json.load(open(os.path.join(HERE, 'data/brand.json'), encoding='utf-8'))  # 안산점 정보는 이 파일 한 곳에서만 고친다
YEARS = 2026 - A['since']

os.makedirs(os.path.join(DIST, 'img'), exist_ok=True)
os.makedirs(os.path.join(DIST, 'fonts'), exist_ok=True)
for w in ('Light', 'Regular', 'SemiBold', 'Bold'):
    shutil.copy(os.path.join(ROOT, f'templates/fonts/Pretendard-{w}.woff2'), os.path.join(DIST, 'fonts'))
shutil.copy(os.path.join(ROOT, 'images/로고/ENOCH_로고_흰색.png'), os.path.join(DIST, 'img/logo-white.png'))


def img(src, name, w, ratio=None, focus=(0.5, 0.5)):
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, src))).convert('RGB')
    if ratio:
        im = ImageOps.fit(im, (w, int(w * ratio)), method=Image.LANCZOS, centering=focus)
    else:
        im.thumbnail((w, w * 3), Image.LANCZOS)
    out = f'img/{name}.jpg'
    im.save(os.path.join(DIST, out), quality=84, optimize=True, progressive=True)
    return out


HOME_BG = img('images/안산/컨트롤룸.jpg', 'home-bg', 1600, focus=(0.4, 0.5))
STUDENT = img('images/안산/수강생_기타보컬.jpg', 'student', 900, 1.25, focus=(0.5, 0.62))
SPACES = [('합주실.jpg', 'stage', '합주 · 공연 연습실', 'ENSEMBLE ROOM'),
          ('작업실.jpg', 'studio', '녹음 · 작업실', 'RECORDING ROOM'),
          ('컨트롤룸.jpg', 'control', '컨트롤룸', 'CONTROL ROOM'),
          ('피아노실.jpg', 'piano', '피아노 연습실', 'PIANO ROOM'),
          ('복도.jpg', 'hall', '개인연습실 복도', 'PRACTICE ROOMS'),
          ('라운지.jpg', 'lounge', '휴게 라운지', 'LOUNGE'),
          ('입구.jpg', 'entry', '8층 입구', 'ENTRANCE')]
SPACES = [(img('images/안산/' + f, 'space-' + n, 900, 1.0), ko, en) for f, n, ko, en in SPACES]

COURSES = ' · '.join(A['courses'])
SUBJECTS = ' · '.join(A['subjectsConfirmed'])
SUBJ_EN = dict(zip(A['subjectsConfirmed'], (x.upper() for x in A['subjectsEn'])))
N_SUBJ = len(A['subjectsConfirmed'])
TITLE_SUBJ = ' · '.join(s for s in A['subjectsConfirmed'] if s in ('보컬', '기타', '드럼', '피아노', '색소폰'))  # 제목에는 대표 과목만
INTL_TEL = '+82-' + A['phone'][1:]  # 031-401-3444 → +82-31-401-3444
WEEKEND = next(h for h in A['hours'] if '토' in h[0])
AMEN_SPACE = [a for a in A['amenities'] if a in ('무선 인터넷', '남/녀 화장실 구분')]  # 05 SPACE 아래 작은 줄
DESC = (f"안산 실용음악학원 {A['name']}. {A['since']}년 개원, 입시 합격생 {A['passed']}. "
        f"안산 {SUBJECTS} {N_SUBJ}과목 레슨, {COURSES}. 개인연습실 {A['rooms']}개 수강생 무료. "
        f"고잔역 2번 출구, {A['address']} · 대표전화 {A['phone']} · 휴대폰 {A['mobile']}")
FAQ = [
    ('어떤 과정이 있나요?', f"{A['name']}은 {COURSES}, 세 과정을 운영합니다. 어떤 과정이 맞을지는 상담 때 안내해 드려요."),
    ('전문반은 어떤 과정인가요?', '입시가 아니어도, 음악을 전문적으로 이어 가려는 분을 위한 과정입니다. 자세한 내용은 상담 때 안내해 드려요.'),
    ('처음 배우는데 괜찮을까요?', '괜찮습니다. 취미반은 처음 시작하는 분도 배울 수 있는 과정이에요. 자세한 내용은 상담 때 안내합니다.'),
    ('어떤 과목이 있나요?', f"안산점에서는 {SUBJECTS}, {N_SUBJ}과목 레슨을 받을 수 있어요. 과목별 수업은 상담 때 안내해 드립니다."),
    ('연습실은 따로 돈을 내야 하나요?', f"아니요. 수강생은 개인연습실 {A['rooms']}개를 무료로 이용할 수 있습니다. 이용 방법은 상담 때 물어보세요."),
    ('운영시간이 어떻게 되나요?', f"{', '.join(f'{d} {t}' for d, t in A['hours'])}입니다."),
    ('주말에도 운영하나요?', f"네. {WEEKEND[0]} 모두 {WEEKEND[1]} 운영해요. 주말 레슨 일정은 전화로 확인해 주세요."),
    ('학원에 와이파이 · 화장실이 있나요?', '네. 무선 인터넷을 쓸 수 있고, 화장실은 남/녀가 구분되어 있어요.'),
    ('예약하고 방문할 수 있나요?', f"네, 예약 후 방문할 수 있습니다. 상담과 예약은 대표전화 {A['phone']} 또는 휴대폰 {A['mobile']}로 문의해 주세요."),
    ('어떻게 찾아가나요?', f"{A['address']}입니다. {A['subway']} 거리예요."),
]
ld = {"@context": "https://schema.org", "@type": "MusicSchool", "name": A['name'], "alternateName": "ENOCH MUSIC ACADEMY 안산",
      "description": DESC, "telephone": INTL_TEL, "foundingDate": str(A['since']),
      "address": {"@type": "PostalAddress", "streetAddress": "광덕대로 193 신양타운 8층", "addressLocality": "안산시 단원구",
                  "addressRegion": "경기도", "addressCountry": "KR"},
      "openingHoursSpecification": [
          {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "13:00", "closes": "22:00"},
          {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "10:00", "closes": "19:00"}],
      "knowsAbout": A['subjectsConfirmed'],
      "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": a, "value": True} for a in AMEN_SPACE],
      "sameAs": [A['instagram']]}
if A['siteUrl']:
    ld['url'] = A['siteUrl']
ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

CSS = ''.join(f'@font-face{{font-family:P;src:url(fonts/Pretendard-{w}.woff2) format("woff2");font-weight:{n};font-display:swap}}'
              for w, n in (('Light', 300), ('Regular', 400), ('SemiBold', 600), ('Bold', 700))) + """
:root{--iv:#F1EDE4;--bk:#0E0E0E;--gy:#8A8A8A;--ln:#cfc8bb;--mist:#D9E1E8;--lime:#DDE37C;--mono:"IBM Plex Mono","SF Mono",Menlo,Consolas,monospace;--en:"Helvetica Neue",Helvetica,Arial,P,sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--iv);color:var(--bk);font-family:P,-apple-system,"Apple SD Gothic Neo",sans-serif;word-break:keep-all;line-height:1.6;-webkit-font-smoothing:antialiased;overflow-x:hidden;padding-bottom:76px}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
/* 첫 화면 */
.home{position:relative;height:100svh;min-height:620px;overflow:hidden;background:var(--bk);color:var(--iv)}
.home .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:40% 50%;opacity:0;transform:scale(1.12);filter:brightness(.55) contrast(1.05);animation:light 2.4s .4s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes light{to{opacity:1;transform:scale(1)}}
.home:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0) 26%,rgba(0,0,0,.1) 46%,rgba(0,0,0,.92) 84%)}
.top{position:absolute;inset:0 0 auto;z-index:5;display:flex;justify-content:space-between;align-items:center;padding:20px;font-family:var(--mono);font-size:11px;letter-spacing:.2em}
.mb{font-family:var(--mono);font-size:11px;letter-spacing:.2em;padding:9px 14px;border:1px solid rgba(241,237,228,.6);background:none;color:var(--iv);cursor:pointer}
.mid{position:absolute;left:20px;right:20px;bottom:120px;z-index:3}
.tag{display:inline-flex;align-items:center;gap:8px;font-family:var(--mono);font-size:10px;letter-spacing:.16em;border:1px solid rgba(241,237,228,.35);padding:6px 11px;background:rgba(0,0,0,.35)}
.tag:before{content:"";width:6px;height:6px;border-radius:50%;background:var(--lime)}
.mid .logo{margin:18px 0 6px}.mid .logo img{width:min(78vw,520px);height:auto}
.mid .branch{font-family:var(--mono);font-size:12px;letter-spacing:.4em;color:#d8d2c7;margin-bottom:18px}
.mid h1{font-size:26px;line-height:1.35;font-weight:600;letter-spacing:-.02em}
.mid .proof{margin-top:10px;font-size:13px;color:#d8d2c7}.mid .proof b{color:var(--lime);font-weight:600}
.tick{position:absolute;left:0;right:0;bottom:60px;z-index:3;border-top:1px solid rgba(241,237,228,.25);border-bottom:1px solid rgba(241,237,228,.25);padding:10px 0;white-space:nowrap;overflow:hidden;font-family:var(--mono);font-size:11px;letter-spacing:.18em;color:#cfc9be}
.tick span{display:inline-block;animation:flow 36s linear infinite}@keyframes flow{to{transform:translateX(-50%)}}
.fade{opacity:0;transform:translateY(18px);animation:up 1s forwards}@keyframes up{to{opacity:1;transform:none}}
.f1{animation-delay:1.2s}.f2{animation-delay:1.5s}.f3{animation-delay:1.8s}.f4{animation-delay:2.1s}
/* 메뉴 */
.menu{position:fixed;inset:0;z-index:40;background:var(--bk);color:var(--iv);padding:20px;display:flex;flex-direction:column;overflow-y:auto;clip-path:circle(0 at calc(100% - 44px) 32px);transition:clip-path .7s cubic-bezier(.7,0,.2,1);visibility:hidden}
.menu.on{clip-path:circle(150% at calc(100% - 44px) 32px);visibility:visible}
.menu .top{position:static;padding:0 0 18px;border-bottom:1px solid #2a2a2a}
.menu ol{list-style:none;flex:1;padding:10px 0 20px}
.menu li a{display:grid;grid-template-columns:40px 1fr auto;align-items:baseline;padding:18px 0;border-bottom:1px solid #222}
.menu li span{font-family:var(--mono);font-size:11px;color:#777}.menu li b{font-size:28px;letter-spacing:-.03em}
.menu li i{font-style:normal;font-family:var(--mono);font-size:10px;letter-spacing:.16em;color:#777}
.menu li a:hover b{color:var(--lime)}
.menu .foot{font-size:12px;color:#888;line-height:1.7;padding-top:14px;border-top:1px solid #2a2a2a}
/* 본문 */
.wrap{max-width:960px;margin:0 auto}
.sec{padding:60px 20px;border-bottom:1px solid var(--ln)}
.label{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--gy);margin-bottom:14px}.label span{color:var(--bk);margin-right:10px}
h2{font-size:30px;line-height:1.3;font-weight:700;letter-spacing:-.02em;margin-bottom:18px}
.lead{color:#555;font-weight:300;margin:-4px 0 24px}
.nums{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--bk)}
.nums li{padding:18px 0;border-bottom:1px solid var(--ln)}.nums li+li{padding-left:12px;border-left:1px solid var(--ln)}
.nums b{display:block;font-family:var(--en);font-size:clamp(24px,7.4vw,52px);font-weight:700;letter-spacing:-.04em;line-height:1;white-space:nowrap}
.nums span{display:block;margin-top:8px;font-size:13px;color:#555}
.note{margin-top:14px;font-family:var(--mono);font-size:11px;letter-spacing:.06em;color:var(--gy)}
.course{display:grid;gap:10px}
.course div{background:var(--mist);padding:20px}
.course .en{font-family:var(--mono);font-size:10px;letter-spacing:.2em;color:#556270}
.course h3{font-size:20px;margin:4px 0 6px}.course p{font-size:14px;color:#3d4450}
.subj{margin-top:22px;border-top:1px solid var(--bk)}
.subj h3{font-size:inherit;font-weight:inherit;display:flex;justify-content:space-between;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--ln)}
.subj b{font-family:var(--en);font-size:22px;letter-spacing:-.01em}.subj span{font-size:13px;color:var(--gy)}
.two{display:grid;gap:26px}
.two img{width:100%;aspect-ratio:4/5;object-fit:cover}
.two p{color:#444;font-weight:300}
.rail{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;margin:0 -20px;padding:0 20px 8px;scrollbar-width:none}
.rail::-webkit-scrollbar{display:none}
figure{flex:0 0 78%;scroll-snap-align:start}
figure img{width:100%;aspect-ratio:1/1;object-fit:cover}
figcaption{display:flex;flex-direction:column;margin-top:9px;font-size:15px;font-weight:600}
figcaption small{font-family:var(--mono);font-size:10px;letter-spacing:.14em;color:var(--gy);font-weight:400}
.hint{font-family:var(--mono);font-size:10px;letter-spacing:.16em;color:var(--gy);margin-top:10px}
dl.info{display:grid;grid-template-columns:84px 1fr;border-top:1px solid var(--bk)}
.info dt,.info dd{padding:15px 0;border-bottom:1px solid var(--ln)}
.info dt{font-family:var(--mono);font-size:11px;letter-spacing:.1em;color:var(--gy);padding-top:18px}
.info dd{font-size:15px}.info dd small.old{font-size:12px;color:var(--gy)}
.btns{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:22px}
.btns a{text-align:center;padding:15px 8px;font-size:14px;font-weight:700;border:1px solid var(--bk)}
.btns a:first-child{background:var(--bk);color:var(--iv)}
.faq{border-top:1px solid var(--bk)}
.faq details{border-bottom:1px solid var(--ln);padding:16px 0}.faq summary{font-weight:600;cursor:pointer}
.faq details p{margin-top:8px;font-size:14px;color:#444;font-weight:300}
footer{background:var(--bk);color:var(--iv);padding:48px 20px 64px}
footer .ghost{font-family:var(--en);font-weight:700;font-size:min(27vw,210px);letter-spacing:-.05em;color:#1f1f1f;line-height:.9}
footer h2{margin:22px 0 10px}footer .sub{color:#aaa;font-weight:300;margin-bottom:24px}
footer .btns a{border-color:var(--iv)}footer .btns a:first-child{background:var(--lime);color:#111;border-color:var(--lime)}
footer .small{margin-top:30px;font-size:12px;color:#999;line-height:1.8;border-top:1px solid #333;padding-top:16px}
.nw{white-space:nowrap}
.dock{position:fixed;left:0;right:0;bottom:0;z-index:30;background:var(--bk);padding:10px 12px calc(10px + env(safe-area-inset-bottom))}
.dock div{max-width:560px;margin:0 auto;display:grid;grid-template-columns:1.3fr 1fr 1fr;gap:8px}
.dock a{display:flex;align-items:center;justify-content:center;height:50px;font-weight:600;font-size:14px;background:var(--iv);color:#111}
.dock a:first-child{background:var(--lime)}
@media (min-width:900px){
 .top{padding:26px 48px}.mid{left:48px;right:48px;bottom:140px}.mid h1{font-size:40px}
 .menu{padding:26px 48px}.menu ol{max-width:900px;width:100%;margin:0 auto}.menu li b{font-size:44px}
 .sec{padding:96px 48px}h2{font-size:42px}
 .course{grid-template-columns:repeat(3,1fr)}.two{grid-template-columns:1fr 1.1fr;align-items:center;gap:56px}
 .rail{margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);overflow:visible}.hint{display:none}
 footer{padding:80px 48px}footer .wrap{padding:0 48px}
}
@media (prefers-reduced-motion:reduce){.home .bg,.fade,.tick span{animation:none;opacity:1;transform:none}}
"""

MENU = [('about', '학원 소개', 'ABOUT'), ('course', '과정', 'COURSE'), ('subject', '과목', 'SUBJECT'), ('space', '시설', 'SPACE'), ('faq', '자주 묻는 질문', 'FAQ'), ('visit', '오시는 길', 'VISIT')]
menu_html = ''.join(f'<li><a href="#{k}" class="mi"><span>0{i + 1}</span><b>{ko}</b><i>{en}</i></a></li>' for i, (k, ko, en) in enumerate(MENU))
hours = ' / '.join(f'{d} {t}' for d, t in A['hours'])
tick = f"ENOCH MUSIC ACADEMY · ANSAN · SINCE {A['since']} · 고잔역 · {COURSES} · {' · '.join(SUBJ_EN.values())} · "
figs = ''.join(f'<figure><img src="{s}" alt="{e(A["name"])} {e(ko)}" loading="lazy"><figcaption>{e(ko)}<small>{en}</small></figcaption></figure>' for s, ko, en in SPACES)

page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>안산 실용음악학원 에녹 안산점 · 고잔역 | {TITLE_SUBJ} 등 {N_SUBJ}과목 입시 · 전문 · 취미</title>
<meta name="description" content="{e(DESC)}">
<meta name="theme-color" content="#0E0E0E">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(A['name'])} · 안산 고잔역 실용음악학원">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="{A['siteUrl']}{HOME_BG}">
<meta property="og:locale" content="ko_KR">
{f'<link rel="canonical" href="{A["siteUrl"]}">' if A['siteUrl'] else ''}
{f'<meta name="naver-site-verification" content="{e(A["naverVerify"])}">' if A.get('naverVerify') else ''}
{f'<meta name="google-site-verification" content="{e(A["googleVerify"])}">' if A.get('googleVerify') else ''}
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<main>
<section class="home">
 <img class="bg" src="{HOME_BG}" alt="안산 실용음악학원 {e(A['name'])} 녹음 컨트롤룸">
 <div class="top"><span>ENOCH MUSIC ACADEMY</span><button class="mb" id="mo" aria-label="메뉴 열기">MENU ＋</button></div>
 <div class="mid">
  <span class="tag fade f1">SINCE {A['since']} · 고잔역 2번 출구</span>
  <p class="logo fade f2"><img src="img/logo-white.png" alt="ENOCH 에녹실용음악학원" width="1564" height="528"></p>
  <p class="branch fade f2">ANSAN · 안산점</p>
  <h1 class="fade f3">{A['since']}년부터,<br>안산의 음악이 자라는 곳.</h1>
  <p class="proof fade f4"><b>입시 합격생 {A['passed']}</b> · 개인연습실 {A['rooms']}개 수강생 무료</p>
 </div>
 <div class="tick fade f4"><span>{tick * 4}</span></div>
</section>
<div class="wrap">
<section class="sec" id="about">
 <p class="label"><span>01</span>ABOUT</p>
 <h2>숫자로 보는 에녹</h2>
 <p class="lead">안산 단원구 고잔동에서 {A['since']}년부터 이어 온 실용음악학원입니다.</p>
 <ul class="nums"><li><b>{A['since']}</b><span>개원</span></li><li><b>{A['passed']}</b><span>입시 합격생</span></li><li><b>{A['rooms']}</b><span>개인연습실<br>수강생 무료</span></li></ul>
 <p class="note">{e(A['license'])}</p>
</section>
<section class="sec" id="course">
 <p class="label"><span>02</span>COURSE</p>
 <h2>{COURSES}</h2>
 <p class="lead">같은 과목도 목표가 다르면 과정이 달라집니다. 안산 실용음악 입시부터 취미까지, 세 과정으로 나눠 운영해요.</p>
 <div class="course">
  <div><p class="en">ADMISSION</p><h3>입시반</h3><p>실용음악 진학을 준비하는 분을 위한 과정입니다.</p></div>
  <div><p class="en">PROFESSIONAL</p><h3>전문반</h3><p>입시가 아니어도, 음악을 전문적으로 이어 가려는 분을 위한 과정. 자세한 내용은 상담 때 안내합니다.</p></div>
  <div><p class="en">HOBBY</p><h3>취미반</h3><p>처음 시작하는 분도 즐겁게 배울 수 있는 과정이에요.</p></div>
 </div>
 <p class="note">어떤 과정이 맞을지는 상담 때 함께 이야기해 보세요.</p>
</section>
<section class="sec" id="subject">
 <p class="label"><span>03</span>SUBJECT</p>
 <h2>{A['subjectsConfirmed'][0]}부터 {A['subjectsConfirmed'][-1]}까지,<br>{N_SUBJ}과목</h2>
 <p class="lead">안산에서 {SUBJECTS} 레슨을 받을 수 있습니다.</p>
 <div class="subj">{''.join(f'<h3><b>{SUBJ_EN.get(s, s)}</b><span>{e(s)} · 안산 {e(s)} 레슨</span></h3>' for s in A['subjectsConfirmed'])}</div>
</section>
<section class="sec">
 <div class="two"><img src="{STUDENT}" alt="마이크 앞에서 기타를 치며 노래하는 수강생" loading="lazy">
 <div><p class="label"><span>04</span>PRACTICE</p><h2>배운 것은,<br>직접 불러 보고 연주해 봅니다.</h2>
 <p>수강생은 개인연습실 {A['rooms']}개를 무료로 쓸 수 있어요. 합주실과 녹음 장비도 학원 안에 갖추고 있습니다.</p></div></div>
</section>
<section class="sec" id="space">
 <p class="label"><span>05</span>SPACE</p>
 <h2>연습에 집중할 수 있는 공간</h2>
 <p class="lead">신양타운 8층, 합주실 · 녹음 작업실 · 피아노 연습실 · 개인연습실 {A['rooms']}개.</p>
 <div class="rail">{figs}</div>
 <p class="hint">← 넘겨 보기</p>
 <p class="note">{' · '.join(AMEN_SPACE)}</p>
</section>
<section class="sec" id="faq">
 <p class="label"><span>06</span>FAQ</p>
 <h2>자주 묻는 질문</h2>
 <div class="faq">{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</div>
</section>
<section class="sec" id="visit">
 <p class="label"><span>07</span>VISIT</p>
 <h2>고잔역 2번 출구,<br>신양타운 8층.</h2>
 <dl class="info"><dt>ADDRESS</dt><dd>{e(A['address'])}<br><small class="old">지번 {e(A['addressOld'])}</small></dd><dt>SUBWAY</dt><dd>{e(A['subway'])}</dd>
 <dt>HOURS</dt><dd>{'<br>'.join(f'{d} {t}' for d, t in A['hours'])}</dd><dt>TEL</dt><dd><a href="tel:{A['tel']}">{A['phone']}</a> <small class="old">대표</small></dd>
 <dt>MOBILE</dt><dd><a href="tel:{A['mobileTel']}">{A['mobile']}</a></dd>
 <dt>AMENITIES</dt><dd>{e(' · '.join(A['amenities']))}</dd></dl>
 <div class="btns"><a href="{A['naverMap']}" target="_blank" rel="noopener">네이버 지도 보기</a><a href="tel:{A['tel']}">전화 상담</a></div>
</section>
</div>
</main>
<footer><div class="wrap">
 <p class="ghost">ENOCH</p>
 <h2>상담부터 편하게<br>시작하세요.</h2>
 <p class="sub">대표전화 {A['phone']}<br>휴대폰 {A['mobile']}</p>
 <div class="btns"><a href="tel:{A['tel']}">전화하기</a><a href="{A['instagram']}" target="_blank" rel="noopener">인스타그램</a></div>
 <p class="small">{e(A['name'])} · {e(A['address'])}<br>대표전화 {A['phone']} · 휴대폰 {A['mobile']}<br>{hours} · <span class="nw">{e(A['license'])}</span></p>
</div></footer>
<nav class="menu" id="menu" aria-label="전체 메뉴">
 <div class="top"><span>ENOCH MUSIC ACADEMY · ANSAN</span><button class="mb" id="mc" aria-label="메뉴 닫기">CLOSE ×</button></div>
 <ol>{menu_html}</ol>
 <p class="foot">{e(A['address'])}<br>대표 {A['phone']} · 휴대폰 {A['mobile']}<br>{hours}</p>
</nav>
<div class="dock"><div><a href="tel:{A['tel']}">전화 상담</a><a href="{A['naverMap']}" target="_blank" rel="noopener">지도</a><a href="{A['instagram']}" target="_blank" rel="noopener">인스타</a></div></div>
<script>const m=document.getElementById('menu');document.getElementById('mo').onclick=()=>m.classList.add('on');document.getElementById('mc').onclick=()=>m.classList.remove('on');document.querySelectorAll('.mi').forEach(a=>a.onclick=()=>m.classList.remove('on'));</script>
</body>
</html>"""
open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8').write(page)
open(os.path.join(DIST, 'robots.txt'), 'w').write('User-agent: *\nAllow: /\n' + (f"Sitemap: {A['siteUrl']}sitemap.xml\n" if A['siteUrl'] else ''))
open(os.path.join(DIST, 'CNAME'), 'w').write('enoch-ansan.kr\n')  # GitHub Pages 사용자 도메인
if A['siteUrl']:
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{A["siteUrl"]}</loc></url></urlset>\n')
print('ansan site →', DIST)
