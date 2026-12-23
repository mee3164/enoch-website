# 클릭형 첫 화면 + 메뉴별 실제 페이지 (2026-12-14 원장님 결정: 샘플 v3 방식, 검색 · AI용 페이지는 그대로 유지)
# build.py 맨 마지막에 exec로 실행된다. 앞에서 만든 index.html의 <head>(제목 · 설명 · 구조화 데이터)는 그대로 쓰고 <body>만 바꾼다.
# - 메뉴는 진짜 주소로 이동: admission/ · results/ · teachers/ · lesson/ · space/ · reviews/ · visit/
# - 페이지 사이 이동은 브라우저 화면 전환(View Transitions)으로 "열리는" 느낌만 준다. 지원하지 않는 브라우저는 그냥 이동.

# ── 1. 메뉴별 새 페이지: 강사진 · 레슨(원칙 · 과정 · 레슨비) · 공간 · 오시는 길(FAQ · 지도 · 상담) ──
FILTER_JS = page[page.index("<script>document.querySelectorAll('.filter button')"):page.index('</body>')]


def fix_links(h):
    return (rel(h).replace('href="admission/"', 'href="../admission/"').replace('href="results/"', 'href="../results/"')
            .replace('href="reviews/"', 'href="../reviews/"').replace('href="#price"', 'href="../lesson/#price"')
            .replace('href="vocal/"', 'href="../vocal/"').replace('href="guitar/"', 'href="../guitar/"').replace('href="drum/"', 'href="../drum/"')
            .replace('href="bass/"', 'href="../bass/"').replace('href="piano/"', 'href="../piano/"').replace('href="midi/"', 'href="../midi/"')
            .replace('href="composition/"', 'href="../composition/"'))  # 과목 링크 (2026-12-14 수정: 레슨 페이지에서 깨져 있었음)


def sub_page(slug, en, title, desc, inner, extra_head='', extra_body='', hide_first=False):
    url = (SITE_URL + slug + '/') if SITE_URL else ''
    ld_b = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
        {"@type": "ListItem", "position": 2, "name": title, "item": url or "./"}]}
    body_ = f"""<div class="wrap">
<header><a href="../">← ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<nav class="switch">{''.join(f'<a href="../{k}/"' + (' class="on"' if k == slug else '') + f'>{ko}</a>' for k, ko, _ in MENU)}</nav>
<main>
<section class="sub-hero"><p class="crumb"><a href="../">HOME</a> / {en}</p><p class="en">{en}</p><h1>{title}</h1><p class="lead">{e(desc)}</p></section>
{fix_links(inner)}
{fix_links(sec_contact)}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>{extra_body}"""
    os.makedirs(os.path.join(DIST, slug), exist_ok=True)
    canon = f'<link rel="canonical" href="{url}">' if url else ''
    open(os.path.join(DIST, slug, 'index.html'), 'w', encoding='utf-8').write(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title.replace('<br>', ' '))} | 에녹실용음악학원 시흥점 · 시흥 대야역 실용음악학원</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title.replace('<br>', ' '))} | 에녹실용음악학원 시흥점">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}{HERO}">
<meta property="og:locale" content="ko_KR">
{canon}
<script type="application/ld+json">{json.dumps(ld_b, ensure_ascii=False)}</script>{extra_head}
<style>{SUB_CSS + REV_CSS + VT_CSS}.sub-hero .en{{font-size:min(15vw,140px)}}{'.sub-hero+section>.label,.sub-hero+section>h2{display:none}' if hide_first else ''}</style>
</head>
<body>
{body_}
</body>
</html>""")


MENU = [('admission', '입시', 'ADMISSION'), ('results', '합격 실적', 'RESULTS'), ('teachers', '강사진', 'TEACHERS'),
        ('lesson', '레슨 · 레슨비', 'LESSON'), ('vocal', '보컬', 'VOCAL'), ('space', '공간', 'SPACE'), ('reviews', '후기', 'REVIEWS'), ('visit', '오시는 길', 'VISIT')]

# 페이지가 바뀔 때 아래에서 올라오는 화면 전환 (지원 브라우저만)
VT_CSS = """
@view-transition{navigation:auto}
::view-transition-old(root){animation:vt-out .45s ease both}
::view-transition-new(root){animation:vt-in .65s cubic-bezier(.7,0,.2,1) both}
@keyframes vt-out{to{opacity:.4;transform:scale(.97)}}
@keyframes vt-in{from{transform:translateY(100%)}}
@media (prefers-reduced-motion:reduce){::view-transition-old(root),::view-transition-new(root){animation:none}}
"""

sub_page('teachers', 'TEACHERS', '잘하는 사람보다,<br>잘 가르치는 사람.',
         '현역 아티스트로 활동하며, 오랜 시간 가르쳐 온 노하우를 함께 갖춘 강사진. 서울예대 · 호원대 · 한양대 출신, 보컬 · 기타 · 드럼 · 베이스 · 피아노 · 미디 · 작곡 1:1 레슨.',
         sec_teachers, extra_body=FILTER_JS, hide_first=True)
sub_page('lesson', 'LESSON', '1:1 레슨과<br>단체 수업, 레슨비.',
         '에녹실용음악학원 시흥점 레슨 과정과 레슨비. 입시 · 취미 · 성인 · 전문 과정, 1:1 레슨과 합주 · 화성학 · 미디작곡 단체 수업. 레슨비 전체 공개.',
         sec_principle + sec_lesson + sec_price)
sub_page('space', 'SPACE', '처음부터 전공까지,<br>한 곳에서.',
         '에녹실용음악학원 시흥점 공간. 취미관 70평 · 입시관 130평, 연습실 25개(매일 1시간 무료), 프리미엄 개인 연습실 4곳, 녹음 스튜디오 THE ENOCH STUDIO.',
         sec_space, hide_first=True)
sub_page('visit', 'VISIT', '대야역 도보 10분,<br>은행로 157.',
         f"에녹실용음악학원 시흥점 오시는 길 · 자주 묻는 질문. {B['address']} · {B['phone']} · {B['hours']}",
         sec_visit + sec_faq, extra_head=f'\n<script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>')

# ── 2. 첫 화면 ──
HOME_BG = img('images/공간/메인_기타보컬_02.jpg', 'home-bg', 1600)
shutil.copy(os.path.join(ROOT, 'images/로고/ENOCH_로고_흰색.png'), os.path.join(DIST, 'img/logo-white.png'))  # 첫 화면 로고 (흰색, 2026-12-14)
_latest = YEARS[0]
_seen, NEWS = set(), []
for r in _latest['rows']:
    if r['stage'] == '1단계 합격' or r['school'] in _seen:
        continue
    _seen.add(r['school'])
    n = sum(1 for x in _latest['rows'] if x['school'] == r['school'] and x['stage'] == r['stage'])
    NEWS.append(('합격', f"{_latest['year']} {r['school']} {r['stage']}" + (f' {n}명' if n > 1 else ''), r['note'] or f"{_latest['year']}학년도", 'results/'))
NEWS = NEWS[:2]
_newt = json.load(open(os.path.join(HERE, 'data/teachers.json'), encoding='utf-8'))[-1]
NEWS.append(('강사', f"{_newt['nameKo']} 선생님 · {SUBJ_KO.get(_newt['subject'].split(' ')[0], _newt['subject'].split(' ')[0])}", 'NEW TEACHER', 'teachers/'))
NEWS.append(('후기', f'수강생 후기 {len(REVS)}개를 모았습니다', 'REVIEWS', 'reviews/'))
news_html = ''.join(f'<a class="nc" href="{u}"><i{" class=s" if t != "합격" else ""}>{t}</i><b>{e(h)}</b><small>{e(m)}</small></a>' for t, h, m, u in NEWS)
TICKS = ' · '.join(k['name'] for k in KEYS) + ' · 서울실용음악고등학교 · 서울공연예술고등학교 · 한림연예예술고등학교'
# 메뉴: 카테고리를 누르면 펼쳐지는 방식 (2026-12-14 원장님 선택, 샘플 output/홈페이지_샘플/menu_v1.html A안)
_BOOK = C.get('naverPlace') or C['naverMap']
MENU_CATS = [
    ('학원 소개', 'ABOUT', [('ENOCH의 원칙', 'THE ENOCH WAY', 'lesson/#about'), ('시설 · 공간', '', 'space/'), ('수강생 후기', '', 'reviews/')]),
    ('시설 안내', 'FACILITY', [('취미관 · 70평', '', 'space/'), ('입시관 · 130평', '', 'admission/#campus'), ('연습실 25개 · 매일 1시간 무료', '', 'space/'), ('프리미엄 개인 연습실 4곳', '', 'space/'), ('THE ENOCH STUDIO · 녹음 · 음원 제작', '', 'studio/'), ('프로페셔널반 · 앨범 작업 · 보컬 녹음', '', 'studio/#pro')]),
    ('과목 · 강사', 'LESSON', [(SUBJ_KO[x], x.upper(), SLUG[x] + '/') for x in subjects] + [('강사진 전체', '', 'teachers/')]),
    ('입시 · 합격', 'ADMISSION', [('입시 과정', '', 'admission/'), ('주요 학교 합격', 'KEY SCHOOLS', 'admission/#keys'), ('연도별 합격자 명단', 'RESULTS', 'results/'), ('입시 후기', '', 'reviews/#exam')]),
    ('수강 안내', 'COURSE', [('1:1 레슨 · 단체 수업', '', 'lesson/#lesson'), ('레슨비', '', 'lesson/#price'), ('체험수업 예약', 'NAVER', _BOOK)]),
    ('후기', 'REVIEWS', [('입시 후기', '', 'reviews/#exam'), ('취미 · 성인 후기', '', 'reviews/#hobby')]),
    ('오시는 길 · 상담', 'VISIT', [('오시는 길', '', 'visit/#visit'), ('자주 묻는 질문', 'FAQ', 'visit/#faq'), ('상담 예약', '', 'visit/#contact')]),
]


def _mi(t, en, u):
    ext = ' target="_blank" rel="noopener"' if u.startswith('http') else ''
    return f'<li><a href="{e(u)}"{ext}><span>{e(t)}' + (f'<small>{e(en)}</small>' if en else '') + '</span></a></li>'


menu_html = ''.join(f'<details class="mc"><summary><span>0{i + 1}</span><b>{ko}</b><i>{en}</i></summary><ul>{"".join(_mi(*x) for x in items)}</ul></details>'
                    for i, (ko, en, items) in enumerate(MENU_CATS))
proof = '<b>서울예대 · 동아방송예대 최종 합격</b> · 호원대 5년 연속 합격 · 입시관 130평'
NOW_TXT = C.get('now') or '2027 입시반 · 겨울 신규 상담 진행 중'

HOME_CSS = """
:root{--iv:#F1EDE4;--bk:#0E0E0E;--gy:#8A8A8A;--sage:#DCE2D3;--lime:#DDE37C;--mono:"IBM Plex Mono","DejaVu Sans Mono",monospace;--en:"Helvetica Neue",Helvetica,Arial,P,sans-serif}
*{margin:0;padding:0;box-sizing:border-box}
body{background:var(--bk);color:var(--iv);font-family:P,-apple-system,"Apple SD Gothic Neo",sans-serif;word-break:keep-all;-webkit-font-smoothing:antialiased;overflow-x:hidden}
a{color:inherit;text-decoration:none}img{display:block;max-width:100%}
.home{position:relative;height:100svh;min-height:640px;overflow:hidden}
.home .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:52% 32%;opacity:0;transform:scale(1.12);filter:brightness(.62) contrast(1.05);animation:light 2.4s .5s cubic-bezier(.2,.7,.2,1) forwards}
@keyframes light{to{opacity:1;transform:scale(1)}}
.home:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.55),rgba(0,0,0,0) 26%,rgba(0,0,0,.1) 46%,rgba(0,0,0,.92) 82%)}
.top{position:absolute;inset:0 0 auto;z-index:5;display:flex;justify-content:space-between;align-items:center;padding:20px;font-family:var(--mono);font-size:11px;letter-spacing:.2em}
.mb{font-family:var(--mono);font-size:11px;letter-spacing:.2em;padding:9px 14px;border:1px solid rgba(241,237,228,.6);background:none;color:var(--iv);cursor:pointer}
.mid{position:absolute;left:20px;right:20px;bottom:230px;z-index:3}
.now{display:inline-flex;align-items:center;gap:8px;font-family:var(--mono);font-size:10px;letter-spacing:.16em;border:1px solid rgba(241,237,228,.35);padding:6px 11px;background:rgba(0,0,0,.35)}
.now:before{content:"";width:6px;height:6px;border-radius:50%;background:var(--lime);animation:bl 1.4s infinite}@keyframes bl{50%{opacity:.2}}
.mid h1{font-family:var(--en);font-weight:700;font-size:min(25vw,200px);letter-spacing:-.05em;line-height:.84;margin:14px 0 10px}
.mid h1.logo{margin:18px 0 14px}.mid h1.logo img{width:min(80vw,560px);height:auto;filter:drop-shadow(0 2px 18px rgba(0,0,0,.35))}
.mid .s{font-size:19px;font-weight:600;letter-spacing:-.02em}
.mid .proof{margin-top:8px;font-size:12px;line-height:1.6;color:#d8d2c7}.mid .proof b{color:var(--lime);font-weight:600}
.fade{opacity:0;transform:translateY(18px);animation:up 1s forwards}@keyframes up{to{opacity:1;transform:none}}
.f1{animation-delay:1.4s}.f2{animation-delay:1.7s}.f3{animation-delay:2s}.f4{animation-delay:2.3s}.f5{animation-delay:2.6s}
.tick{position:absolute;left:0;right:0;bottom:172px;z-index:3;border-top:1px solid rgba(241,237,228,.25);border-bottom:1px solid rgba(241,237,228,.25);padding:10px 0;white-space:nowrap;overflow:hidden;font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:#cfc9be}
.tick span{display:inline-block;padding-left:100%;animation:flow 42s linear infinite}@keyframes flow{to{transform:translateX(-100%)}}
.news{position:absolute;left:0;right:0;bottom:0;height:172px;z-index:3;padding-top:14px}
.news .h{display:flex;justify-content:space-between;padding:0 20px 10px;font-family:var(--mono);font-size:10px;letter-spacing:.18em;color:#a9a397}
.news .h b{color:var(--iv);font-family:P;font-size:13px;letter-spacing:0}
.nr{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:0 20px 14px;scrollbar-width:none}
.nr:after{content:"";flex:0 0 10px}
.nc{flex:0 0 72%;scroll-snap-align:start;background:rgba(241,237,228,.08);border:1px solid rgba(241,237,228,.22);backdrop-filter:blur(10px);padding:13px 14px}
.nc i{font-style:normal;font-size:10px;font-weight:700;padding:2px 7px;background:var(--lime);color:#111}.nc i.s{background:var(--sage)}
.nc b{display:block;margin-top:9px;font-size:15px;line-height:1.35;letter-spacing:-.02em}
.nc small{display:block;margin-top:6px;font-family:var(--mono);font-size:10px;color:#a9a397;letter-spacing:.1em}
.menu{position:fixed;inset:0;z-index:20;background:var(--bk);padding:20px;display:flex;flex-direction:column;clip-path:circle(0 at calc(100% - 44px) 32px);transition:clip-path .7s cubic-bezier(.7,0,.2,1);visibility:hidden}
.menu.on{clip-path:circle(150% at calc(100% - 44px) 32px);visibility:visible}
.menu .top{position:static;padding:0 0 18px;border-bottom:1px solid #2a2a2a}
.ml{flex:1;padding:6px 0 20px}
.menu{overflow-y:auto}
.mc{border-bottom:1px solid #222;opacity:0;transform:translateX(-14px);transition:.5s}
.menu.on .mc{opacity:1;transform:none}
.mc summary{list-style:none;display:grid;grid-template-columns:34px 1fr auto 20px;align-items:baseline;padding:16px 0;cursor:pointer}
.mc summary::-webkit-details-marker{display:none}
.mc summary span{font-family:var(--mono);font-size:11px;color:#777}
.mc summary b{font-size:26px;letter-spacing:-.03em;font-weight:700}
.mc summary i{font-style:normal;font-family:var(--mono);font-size:10px;letter-spacing:.16em;color:#777;margin-right:10px}
.mc summary:after{content:"+";font-family:var(--mono);font-size:18px;color:#aaa;text-align:right}
.mc[open] summary:after{content:"−";color:var(--lime)}.mc[open] summary b{color:var(--lime)}
.mc ul{list-style:none;padding:0 0 16px 34px}
.mc li a{display:flex;justify-content:space-between;padding:11px 0;border-top:1px solid #1c1c1c;font-size:16px;color:#d8d2c7}
.mc li a:after{content:"→";color:#666}.mc li a:hover{color:var(--lime)}
.mc li small{font-family:var(--mono);font-size:10px;color:#777;letter-spacing:.08em;margin-left:8px}
.menu .foot{font-size:12px;color:#888;line-height:1.7;padding-top:14px;border-top:1px solid #2a2a2a}
.info{background:var(--iv);color:#111;padding:44px 20px 60px}
.info .k{font-family:var(--mono);font-size:11px;letter-spacing:.18em;color:var(--gy)}
.info h2{font-size:24px;letter-spacing:-.02em;margin:10px 0 12px}
.info p.l{font-size:14px;line-height:1.75;color:#3d3a35}
.info .sj{margin-top:14px;font-size:14px;line-height:1.9;color:#3d3a35}.info .sj a{text-decoration:underline;text-underline-offset:3px}
.info .go{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:20px}
.info .go a{text-align:center;padding:14px 8px;font-size:14px;font-weight:700;border:1px solid #111}
.info .go a:first-child{background:#111;color:var(--iv)}
.info .faq{margin-top:28px;border-top:1px solid #111}
.info details{border-bottom:1px solid #cfc8bb;padding:14px 0}.info summary{font-weight:600;font-size:15px;cursor:pointer}.info details p{margin-top:8px;font-size:14px;line-height:1.7;color:#3d3a35}
.info .addr{margin-top:28px;font-size:12px;color:#55524D;line-height:1.8}
@media (min-width:900px){
 .top{padding:26px 48px}.mid{left:48px;right:48px;max-width:960px}.news .h{padding:0 48px 10px}.nr{padding:0 48px 14px}.nc{flex-basis:28%}
 .menu{padding:26px 48px}.ml{max-width:900px;width:100%;margin:0 auto}.mc summary b{font-size:40px}.mc summary{grid-template-columns:56px 1fr auto 24px;padding:20px 0}.mc ul{padding-left:56px;columns:2;column-gap:40px}.mc li{break-inside:avoid}
 .info{padding:72px 48px 90px}.info>div{max-width:900px;margin:0 auto}.info h2{font-size:34px}
}
"""
head = open(os.path.join(DIST, 'index.html'), encoding='utf-8').read()
head = head[:head.index('<style>')]
fonts = ''.join(f'@font-face{{font-family:P;src:url(fonts/Pretendard-{w}.woff2);font-weight:{n}}}' for w, n in (('Light', 300), ('Regular', 400), ('SemiBold', 600), ('Bold', 700)))
home = f"""{head}<style>{fonts}{HOME_CSS}{VT_CSS}</style>
</head>
<body>
<main class="home">
 <img class="bg" src="{HOME_BG}" alt="에녹실용음악학원 시흥점 기타 · 보컬 레슨">
 <div class="top"><span>ENOCH MUSIC ACADEMY</span><button class="mb" id="mo" aria-label="메뉴 열기">MENU ＋</button></div>
 <div class="mid">
  <span class="now fade f1">NOW · {e(NOW_TXT)}</span>
  <h1 class="fade f2 logo"><img src="img/logo-white.png" alt="ENOCH 에녹실용음악학원 시흥점" width="1564" height="528"></h1>
  <p class="s fade f3">{e(B['signature'])}</p>
  <p class="proof fade f4">{proof}</p>
 </div>
 <div class="tick fade f5"><span>{e(TICKS)} · {e(TICKS)}</span></div>
 <div class="news fade f5"><div class="h"><b>에녹 새 소식</b><span>← 넘겨 보기</span></div><div class="nr">{news_html}</div></div>
</main>
<nav class="menu" id="menu" aria-label="전체 메뉴">
 <div class="top"><span>ENOCH MUSIC ACADEMY</span><button class="mb" id="mc" aria-label="메뉴 닫기">CLOSE ×</button></div>
 <div class="ml">{menu_html}</div>
 <p class="foot">{e(B['address'])} · {e(B['phone'])}<br>{e(B['hours'])}</p>
</nav>
<section class="info"><div>
 <p class="k">ABOUT · 에녹실용음악학원 시흥점</p>
 <h2>시흥 · 대야역 · 은계 실용음악학원</h2>
 <p class="l">취미관(70평)과 입시관(130평)을 나눠 운영합니다. 보컬 · 기타 · 드럼 · 베이스 · 피아노 · 미디 · 작곡, 모든 과정 1:1 레슨에 합주 · 화성학 · 미디작곡 단체 수업. 서울예술대 · 동아방송예술대 최종 합격, 호원대 5년 연속 합격. 수강생은 연습실 25개를 매일 1시간 무료로 쓰고, 프리미엄 개인 연습실 4곳과 녹음 스튜디오 THE ENOCH STUDIO를 따로 운영합니다. 학원 안 스튜디오에서 앨범 작업과 보컬 녹음까지 하는 프로페셔널반도 있어요.</p>
 <p class="sj">과목별 레슨 · {' · '.join(f'<a href="{SLUG[x]}/">' + ('시흥 ' + SUBJ_KO[x] + ' 레슨') + '</a>' for x in subjects)}</p>
 <div class="go"><a href="{e(C.get('naverPlace') or C['naverMap'])}" target="_blank" rel="noopener">체험수업 예약</a><a href="{e(C['kakao'])}" target="_blank" rel="noopener">카카오톡 상담</a></div>
 <div class="faq">{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</div>
 <p class="addr">{e(B['name'])} · {e(B['address'])} · {e(B['phone'])}<br>{e(B['hours'])} · {e(B['directions'])}</p>
</div></section>
<script>const m=document.getElementById('menu');document.getElementById('mo').onclick=()=>m.classList.add('on');document.getElementById('mc').onclick=()=>m.classList.remove('on');</script>
</body>
</html>"""
open(os.path.join(DIST, 'index.html'), 'w', encoding='utf-8').write(home)

# ── 3. 모든 페이지에 화면 전환 CSS, 사이트맵에 새 페이지 ──
for root_, _, files in os.walk(DIST):
    for f in files:
        if f == 'index.html' and root_ != DIST:
            p_ = os.path.join(root_, f)
            h = open(p_, encoding='utf-8').read()
            if '@view-transition' not in h:
                open(p_, 'w', encoding='utf-8').write(h.replace('</style>', VT_CSS + '</style>', 1))
if SITE_URL:
    sm = os.path.join(DIST, 'sitemap.xml')
    s_ = open(sm, encoding='utf-8').read()
    add = ''.join(f'<url><loc>{SITE_URL}{k}/</loc></url>' for k in ('teachers', 'lesson', 'space', 'visit') if f'{SITE_URL}{k}/' not in s_)
    open(sm, 'w', encoding='utf-8').write(s_.replace('</urlset>', add + '</urlset>'))
print('home (click) + pages: teachers lesson space visit')
