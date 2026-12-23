# 과목별 페이지 (검색용: "시흥 보컬학원" 등) → dist/<slug>/index.html
# build.py 마지막에서 exec로 실행된다 (build.py의 변수 · 함수를 그대로 씀).
# 문구는 확인된 사실 + 누구나 납득할 상식 선만 (CLAUDE.md 3번). 과목별 커리큘럼은 학원 확인 후 추가.
SUBJ_PAGE = {
    'Vocal': ('내 목소리로,<br>좋아하는 노래를.', '같은 노래도 목소리마다 맞는 길이 다릅니다. 한 사람의 목소리에 맞춰 1:1로 시작해요.', ['Vocal']),
    'Guitar': ('코드 하나에서,<br>한 곡까지.', '어쿠스틱이든 일렉이든, 지금 내 손이 있는 자리에서 시작합니다.', ['Guitar']),
    'Drum': ('곡 전체를<br>움직이는 박.', '드럼은 혼자 치는 악기가 아니라 곡을 이끄는 악기입니다. 그 박을 1:1로 만듭니다.', ['Drum']),
    'Bass': ('곡을 아래에서<br>받치는 소리.', '크게 드러나지 않아도, 빠지면 바로 티가 나는 악기. 베이스를 1:1로 배웁니다.', ['Bass']),
    'Piano': ('멜로디와 화성을,<br>두 손으로.', '반주부터 연주까지. 한 사람의 속도와 목표에 맞춰 1:1로 수업합니다.', ['Piano']),
    'MIDI': ('한 곡을<br>끝까지 만드는 법.', '소리를 고르고, 쌓고, 다듬어 한 곡으로. 미디 작업을 1:1로 배웁니다.', ['MIDI']),
    'Composition': ('머릿속 멜로디를,<br>한 곡으로.', '써 둔 멜로디 한 줄, 가사 몇 줄만 있어도 괜찮습니다. 작곡을 1:1로 배웁니다.', ['작곡', 'Composition']),
}


def rel(h):
    return h.replace('src="img/', 'src="../img/')


SUB_CSS = CSS.replace('url(fonts/', 'url(../fonts/') + """
.sub-hero{padding:28px 20px 44px;border-bottom:1px solid var(--ln)}
.sub-hero .crumb{font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--gy)}
.sub-hero .crumb a{text-decoration:none}
.sub-hero .en{font-weight:700;font-size:min(20vw,140px);letter-spacing:-.04em;line-height:.9;margin:22px 0 14px}
.sub-hero h1{font-size:30px;line-height:1.3;letter-spacing:-.02em}
.sub-hero .lead{margin:14px 0 0}
.switch{display:flex;gap:6px;overflow-x:auto;padding:12px 20px;border-bottom:1px solid var(--ln);scrollbar-width:none}
.switch a{flex:0 0 auto;border:1px solid var(--bk);padding:6px 12px;font-size:13px;text-decoration:none}
.switch a.on{background:var(--bk);color:var(--iv)}
@media (min-width:900px){
 .sub-hero{padding:56px 40px 80px}.sub-hero h1{font-size:48px}
 .switch{padding:14px 40px;justify-content:center}
 #why,#teach{display:grid;grid-template-columns:1fr 1.3fr;column-gap:64px;align-items:start}
 #why>.label,#teach>.label{grid-column:1/-1}#why>h2,#teach>h2{grid-column:1}#why>*:not(.label):not(h2){grid-column:2}
 #teach>.tgrid{grid-column:1/-1}
}
"""
SUB_FAQ = [FAQ[0], FAQ[1], FAQ[3], FAQ[4], FAQ[5]]
COURSES = ('<div class="courses">'
           '<div><h3>입시</h3><p>시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.</p></div>'
           '<div><h3>취미</h3><p>처음 악기를 잡는 날부터, 좋아하는 곡을 내 소리로 연주하는 날까지.</p></div>'
           '<div><h3>성인</h3><p>퇴근 후, 주말에도. 각자의 시간과 속도에 맞춰 수업합니다.</p></div>'
           '<div><h3>전문</h3><p>무대와 작업을 준비하는 사람을 위한 과정입니다.</p></div></div>')
TRIAL_URL = e(C.get('naverPlace') or C['naverMap'])
FACTS = ('<ul class="facts"><li><b>200평</b><span>취미관 · 입시관</span></li><li><b>20+</b><span>파트별 강사</span></li>'
         '<li><b>25</b><span>연습실 (매일 1시간 무료)</span></li><li><b>10분</b><span>대야역 도보 10–15분</span></li></ul>')
PRINC = ''.join(f'<li><span class="no">0{i+1}</span><p class="ko">{k}</p><p class="en">{en}</p></li>' for i, (k, en) in enumerate(principles))

for subj in subjects:
    head_ko, lead, keys = SUBJ_PAGE[subj]
    ko = SUBJ_KO[subj] if subj != 'Composition' else '작곡'
    slug = SLUG[subj]
    os.makedirs(os.path.join(DIST, slug), exist_ok=True)
    ts = [t for t in T if any(k in t['subject'] for k in keys)]
    switch = ''.join(f'<a href="../{SLUG[x]}/"' + (' class="on"' if x == subj else '') + f'>{SUBJ_KO[x]}</a>' for x in subjects)
    title = f'시흥 {ko}학원 · 대야역 {ko} 레슨 | 에녹실용음악학원 시흥점 1:1'
    desc = f'경기 시흥시 은행로 157 호정빌딩 2층, 대야역 인근 에녹실용음악학원 {ko} 1:1 레슨. 취미관 · 입시관 분리 운영, 연습실 25개 매일 1시간 무료 · 프리미엄 개인 연습실 4곳 · 녹음 스튜디오, 레슨비 공개.'
    url = f'{SITE_URL}{slug}/' if SITE_URL else ''
    ld_s = {"@context": "https://schema.org", "@type": "Service", "name": f"{ko} 1:1 레슨", "serviceType": f"{ko} 레슨",
            "provider": {"@type": "MusicSchool", "name": B['name'], "telephone": "+82-31-315-3666",
                         "address": {"@type": "PostalAddress", "streetAddress": "은행로 157 호정빌딩 2층", "addressLocality": "시흥시",
                                     "addressRegion": "경기", "addressCountry": "KR"}},
            "areaServed": ["시흥시", "대야동", "은행동"]}
    if url:
        ld_s["url"] = url
    ld_b = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
        {"@type": "ListItem", "position": 2, "name": f"{ko} 레슨", "item": url or "./"}]}
    ld_f = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in SUB_FAQ]}
    teach_sec = ''
    if ts:
        teach_sec = (f'<section id="teach" class="sec">{label("02", "TEACHERS")}<h2>{ko} 선생님</h2>'
                     f'<div class="rail tgrid">{rel("".join(teacher(t) for t in ts))}</div></section>')
    faq_html = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in SUB_FAQ)
    body = f"""<div class="wrap">
<header><a href="../">ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<nav class="switch">{switch}</nav>
<main>
<section class="sub-hero">
<p class="crumb"><a href="../">HOME</a> / {subj.upper()}</p>
<p class="en">{subj.upper()}</p>
<h1>{head_ko}</h1>
<p class="lead">{e(lead)}</p>
<div class="hcta"><a class="pri" href="{TRIAL_URL}" target="_blank" rel="noopener">체험수업 예약</a><a class="sec2" href="#price">레슨비 보기</a></div>
{FACTS}
</section>
<section id="why" class="sec">{label('01', 'COURSES')}<h2>{ko}, 지금 내 자리에서<br>시작합니다.</h2>
<ol class="principles">{PRINC}</ol>
<div style="margin-top:24px">{COURSES}</div></section>
{teach_sec}
{sec_price.replace(label('05', 'TUITION'), label('03', 'TUITION'))}
<section id="faq" class="sec">{label('04', 'FAQ')}<h2>자주 묻는 질문</h2><div class="faq">{faq_html}</div></section>
{sec_visit.replace(label('08', 'VISIT'), label('05', 'VISIT'))}
{sec_contact.replace(label('09', 'CONTACT'), label('06', 'CONTACT'))}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>"""
    canon = f'<link rel="canonical" href="{url}">' if url else ''
    sub = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE_URL}{HERO}">
<meta property="og:locale" content="ko_KR">
{canon}
<script type="application/ld+json">{json.dumps(ld_s, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ld_b, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ld_f, ensure_ascii=False)}</script>
<style>{SUB_CSS}</style>
</head>
<body>
{body}
</body>
</html>"""
    open(os.path.join(DIST, slug, 'index.html'), 'w').write(sub)
print('subject pages', len(subjects))
