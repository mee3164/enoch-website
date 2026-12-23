# 입시 페이지 → dist/admission/index.html ("시흥 실용음악 입시학원" 질문에 답하는 페이지)
# build.py 마지막에서 build_results.py 다음에 exec로 실행된다 (ARC · YEARS · is_high 등을 그대로 씀).
# 문구는 CLAUDE.md 1번에서 확인된 사실만. 전공별 합격 학교는 data/results_archive.json에서 자동으로 뽑는다.
import re as _re

MAJOR_GROUPS = [
    ('보컬', 'VOCAL', r'보컬|성악|K-POP'),
    ('피아노 · 건반', 'PIANO', r'피아노|건반|기악'),
    ('기타', 'GUITAR', r'기타'),
    ('드럼', 'DRUM', r'드럼|타악기'),
    ('베이스', 'BASS', r'베이스'),
    ('싱어송라이터', 'SINGER-SONGWRITER', r'싱어송라이터|싱송'),
    ('작곡', 'COMPOSITION', r'작곡|탑라이너'),
    ('미디 · 컴퓨터음악', 'MIDI', r'미디|컴퓨터음악|뮤직테크놀로지'),
    ('프로페셔널뮤직', 'PROFESSIONAL', r'프로페셔널'),
]


def short_school(s):
    return s.replace('대학교', '대').replace('고등학교', '고').replace('전문대학', '전문대')


def major_schools(rx):
    """전공 그룹별 합격 학교. 최종/합격이 하나라도 있으면 합격, 1단계만 있으면 (1단계)."""
    best = {}
    for y in YEARS:
        for r in y['rows']:
            if not _re.search(rx, r['major'] or ''):
                continue
            s = r['school']
            st = 'pass' if r['stage'] != '1단계 합격' else 'first'
            if best.get(s) != 'pass':
                best[s] = st
    uni = [s for s in best if not is_high(s)]
    high = [s for s in best if is_high(s)]
    fmt = lambda s: e(short_school(s)) + ('<small>1단계</small>' if best[s] == 'first' else '')
    return uni, high, fmt


major_rows = ''
for ko, en, rx in MAJOR_GROUPS:
    uni, high, fmt = major_schools(rx)
    if not uni and not high:
        continue
    names = ' · '.join(fmt(s) for s in uni + high)
    major_rows += (f'<div class="mrow"><p class="mk"><b>{ko}</b><span>{en}</span></p>'
                   f'<p class="ms">{names}</p><p class="mn">{len(uni) + len(high)}곳</p></div>')

UNI_ALL = sorted({r['school'] for y in YEARS for r in y['rows'] if not is_high(r['school'])})
HIGH_ALL = sorted({r['school'] for y in YEARS for r in y['rows'] if is_high(r['school'])})
YEAR_SPAN = f"{YEARS[-1]['year']}–{YEARS[0]['year']}"

A_FAQ = [
    ('시흥에서 실용음악 입시를 준비할 수 있나요?',
     f'에녹실용음악학원 시흥점은 취미관과 입시관을 나눠 운영합니다. 130평 규모의 입시관에서 실용음악 예술고등학교와 예술대학 진학을 준비해요. {YEAR_SPAN}학년도 합격 명단에 대학교 {len(UNI_ALL)}곳, 예술고등학교 {len(HIGH_ALL)}곳이 있습니다.'),
    ('예술고등학교 입시도 하나요?',
     '네. 서울공연예술고, 서울실용음악고, 한림연예예술고, 인천대중예술고 등 실용음악과 합격생이 있습니다. 연도별 명단은 합격자 페이지에 모두 옮겨 두었어요.'),
    ('입시 수업은 어떻게 진행되나요?',
     '전공 1:1 개인 레슨을 중심으로, 합주 · 화성학 · 미디작곡은 단체 수업으로도 배웁니다. 시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.'),
    ('연습은 어디서 하나요?',
     '학원 안 연습실 25개를 매일 1시간 무료로 쓸 수 있고, 이와 별도로 전공과 성별에 따라 나눈 프리미엄 개인 연습실 4곳을 따로 운영합니다. 입시반 위주로 쓰고, 전문적으로 연습하고 싶은 분에 한해 신청을 받아요.'),
    ('어떤 전공을 준비할 수 있나요?',
     '보컬 · 피아노 · 기타 · 드럼 · 베이스 · 싱어송라이터 · 작곡 · 미디 전공의 합격생이 있습니다. 전공별 합격 학교는 이 페이지 위쪽에 정리했습니다.'),
    ('입시 상담은 어떻게 받나요?',
     '네이버 톡톡 · 카카오톡 채널 · 전화(031 315 3666)로 방문 상담을 예약할 수 있습니다. 체험수업은 네이버 플레이스에서 예약해요.'),
]

A_CSS = R_CSS + """
.ahero{display:block;width:100%;height:auto;margin:18px 0 6px}
@media (min-width:900px){.ahero{max-height:560px;object-fit:cover}}
.sub-hero .en{font-size:min(15vw,140px)}
.hcta.one{grid-template-columns:1fr}
.afacts{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--bk);margin-top:26px}
.afacts li{list-style:none;padding:14px 0 12px;border-bottom:1px solid var(--ln)}
.afacts li:nth-child(even){border-left:1px solid var(--ln);padding-left:12px}
.afacts b{display:block;font-size:30px;font-weight:700;letter-spacing:-.03em;line-height:1.05}
.afacts span{font-size:12px;color:var(--gy)}
.mrow{display:grid;grid-template-columns:1fr auto;gap:4px 12px;padding:16px 0;border-bottom:1px solid var(--ln)}
.mk{grid-column:1}.mk b{font-size:18px;letter-spacing:-.02em}.mk span{margin-left:8px;font-family:var(--mono);font-size:10px;letter-spacing:.14em;color:var(--gy)}
.mn{grid-column:2;grid-row:1;font-family:var(--mono);font-size:12px;color:var(--gy)}
.ms{grid-column:1/-1;font-size:14px;line-height:1.75;color:#333}
.ms small{font-size:10px;border:1px solid var(--gy);color:var(--gy);padding:0 4px;margin-left:3px;vertical-align:1px}
.tlist{font-size:14px;line-height:1.9;color:#333}
@media (min-width:900px){
 .afacts{grid-template-columns:repeat(4,1fr)}.afacts li:nth-child(n){border-left:1px solid var(--ln);padding-left:14px}.afacts li:first-child{border-left:0;padding-left:0}
 .afacts b{font-size:48px}
 #majors .mrow{grid-template-columns:220px 1fr 60px}.mk{grid-column:1}.ms{grid-column:2;grid-row:1}.mn{grid-column:3;text-align:right}
}
"""

a_url = (SITE_URL + 'admission/') if SITE_URL else ''
a_title = '시흥 실용음악 입시학원 | 에녹실용음악학원 시흥점 입시관 · 예고 · 대학 입시'
a_desc = ('시흥 대야역 실용음악 입시. 서울예술대 · 동아방송예술대 최종 합격, 호원대 5년 연속 합격, 서경대 · 한양대 · 경희대 · 홍익대 · 백석예술대 · 여주대 합격. 130평 입시관, 입시반 전용 스튜디오 4곳, 주기적 모의고사.')
ld_a = [
    {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
        {"@type": "ListItem", "position": 2, "name": "실용음악 입시", "item": a_url or "./"}]},
    {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in A_FAQ]},
    {"@context": "https://schema.org", "@type": "Course", "name": "실용음악 입시 과정 (예술고등학교 · 예술대학)",
     "description": "입시관 130평, 프리미엄 개인 연습실 4곳, 전공 1:1 레슨과 합주 · 화성학 · 미디작곡 단체 수업, 주기적 모의고사.",
     "provider": {"@type": "MusicSchool", "name": B['name'], "url": SITE_URL or None, "telephone": B['phone']}},
]
a_faq_html = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in A_FAQ)
a_body = f"""<div class="wrap">
<header><a href="../">ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<nav class="switch"><a href="#keys">주요 합격</a><a href="#campus">입시관</a><a href="#majors">전공별 합격</a><a href="#schools">합격 학교</a><a href="#faq">자주 묻는 질문</a><a href="../results/">연도별 명단</a></nav>
<main>
<section class="sub-hero">
<p class="crumb"><a href="../">HOME</a> / ADMISSION</p>
<img class="ahero" src="{ADM_HERO}" alt="에녹실용음악학원 시흥점 입시관 드럼 스튜디오" width="1080" height="972">
<p class="en">ADMISSION</p>
<h1>시흥에서 실용음악 입시를,<br>한 곳에서.</h1>
<p class="lead">취미관과 따로 운영하는 130평 입시관. 실용음악 예술고등학교와 예술대학 진학을 준비하는 공간입니다.</p>
<ul class="afacts"><li><b>130평</b><span>입시관</span></li><li><b>4곳</b><span>프리미엄 개인 연습실</span></li><li><b>{len(UNI_ALL)}곳</b><span>합격 대학교 ({YEAR_SPAN})</span></li><li><b>{len(HIGH_ALL)}곳</b><span>합격 예술고등학교</span></li></ul>
<div class="hcta"><a class="pri" href="#contact">입시 상담 예약</a><a class="sec2" href="../results/">합격자 명단 보기</a></div>
</section>
<section id="keys" class="sec">{label('', 'KEY SCHOOLS')}<h2>많이 찾는 학교에서,<br>해마다 이름이 나옵니다.</h2>
<p class="lead">서울예술대 · 동아방송예술대 최종 합격, 호원대 5년 연속 합격(2022–2026). 서경대 · 한양대 · 경희대 · 홍익대에서도 1단계와 최종 합격이 이어졌고, 백석예술대 · 여주대는 해마다 합격생이 나옵니다.</p>
{KEY_HTML}
<div class="hcta one"><a class="sec2" href="../results/">학교별 명단 보기 →</a></div>
</section>
<section id="campus" class="sec">{label('01', 'ACADEMY CAMPUS')}<h2>입시를 위한 공간을,<br>따로 둡니다.</h2>
<div class="courses campus">
  <div><p class="ptag">ACADEMY CAMPUS</p><h3>입시관 · 130평</h3><p>실용음악 예술고등학교와 예술대학 진학을 준비하는 전공 입시 공간입니다. 취미관(70평)과 나눠 운영해요.</p></div>
  <div><p class="ptag">LESSON</p><h3>1:1 레슨 + 단체 수업</h3><p>전공 1:1 개인 레슨을 중심으로, 합주 · 화성학 · 미디작곡은 단체 수업으로도 배웁니다.</p></div>
  <div><p class="ptag">MOCK EXAM</p><h3>주기적 모의고사</h3><p>시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.</p></div>
  <div><p class="ptag">PREMIUM PRIVATE ROOMS</p><h3>프리미엄 개인 연습실 4곳</h3><p>무료 연습실 25개와 별도로, 전공과 성별에 따라 나눈 프리미엄 개인 연습실 4곳을 따로 운영합니다. 입시반 위주로 쓰고, 전문적으로 연습하고 싶은 분에 한해 신청을 받아요.</p></div>
</div>
<ol class="principles">{PRINC}</ol>
</section>
<section id="majors" class="sec">{label('02', 'BY MAJOR')}<h2>전공별 합격 학교</h2>
<p class="lead">{YEAR_SPAN}학년도 합격 명단에서 전공별로 모았습니다. <b>1단계</b> 표시는 1단계 합격만 있는 학교예요.</p>
{major_rows}
<div class="hcta one"><a class="sec2" href="../results/">연도별 합격자 명단 전체 보기 →</a></div>
</section>
<section id="schools" class="sec">{label('03', 'SCHOOLS')}<h2>합격한 학교</h2>
<p class="gt">대학교 · UNIVERSITY<span>{len(UNI_ALL)}곳</span></p>
<p class="tlist">{' · '.join(e(s) for s in UNI_ALL)}</p>
<p class="gt" style="margin-top:22px">예술고등학교 · HIGH SCHOOL<span>{len(HIGH_ALL)}곳</span></p>
<p class="tlist">{' · '.join(e(s) for s in HIGH_ALL)}</p>
</section>
<section id="faq" class="sec">{label('04', 'FAQ')}<h2>입시, 자주 묻는 질문</h2><div class="faq">{a_faq_html}</div></section>
{sec_price.replace(label('05', 'TUITION'), label('05', 'TUITION'))}
{sec_visit.replace(label('08', 'VISIT'), label('06', 'VISIT'))}
{sec_contact.replace(label('09', 'CONTACT'), label('07', 'CONTACT'))}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>"""
os.makedirs(os.path.join(DIST, 'admission'), exist_ok=True)
a_canon = f'<link rel="canonical" href="{a_url}">' if a_url else ''
open(os.path.join(DIST, 'admission', 'index.html'), 'w').write(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(a_title)}</title>
<meta name="description" content="{e(a_desc)}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(a_title)}">
<meta property="og:description" content="{e(a_desc)}">
<meta property="og:image" content="{SITE_URL}{HERO}">
<meta property="og:locale" content="ko_KR">
{a_canon}
{''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld_a)}
<style>{A_CSS}</style>
</head>
<body>
{rel(a_body)}
</body>
</html>""")
print('admission page', len(UNI_ALL), 'univ', len(HIGH_ALL), 'high')
