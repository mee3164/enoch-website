# ENOCH 모바일 홈페이지 생성기
# python3 site/build.py → site/dist/ (index.html + img/ + fonts/)
# 학원 정보: templates/brand.json · 강사: site/data/teachers.json · 상담 링크: site/data/contact.json
import json, os, shutil, html
from PIL import Image, ImageOps

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DIST = os.path.join(HERE, 'dist')
B = json.load(open(os.path.join(ROOT, 'templates/brand.json')))
T = json.load(open(os.path.join(HERE, 'data/teachers.json')))
# 강사 순서: 과목별(보컬 · 기타 · 드럼 · 베이스 · 피아노 · 미디 · 작곡)로 묶고, 과목 안에서 서울예대 → 호원대 → 한양대 출신 · 경력이 먼저 (2026-12-13 원장님). 같은 순위 안에서는 teachers.json 순서
import re as _re0
def _trank(t):
    c = ' '.join(t['career'])
    for i, rx in enumerate((r'서울예술대|서울예대', r'호원대', r'한양대(?!.*여자)|한양대학교(?!여자)')):
        if _re0.search(rx, c.replace('한양여자대학교', '')):
            return i
    return 9
_SORDER = ['Vocal', 'Guitar', 'Drum', 'Bass', 'Piano', 'MIDI', '작곡']
def _tsubj(t):
    sj = t['subject']
    for i, k in enumerate(_SORDER):
        if sj.startswith(k) or (k == 'Piano' and sj.startswith('Jazz Piano')):
            return i
    return len(_SORDER)
T = sorted(T, key=lambda t: (_tsubj(t), _trank(t)))  # 과목별로 묶고, 과목 안에서 서울예대 → 호원대 → 한양대
C = json.load(open(os.path.join(HERE, 'data/contact.json')))
RES = json.load(open(os.path.join(HERE, 'data/results.json')))
PRICE = json.load(open(os.path.join(HERE, 'data/prices.json')))
SITE_URL = C.get('siteUrl', '')

e = html.escape
os.makedirs(os.path.join(DIST, 'img'), exist_ok=True)
os.makedirs(os.path.join(DIST, 'fonts'), exist_ok=True)
for w in ('Light', 'Regular', 'Medium', 'SemiBold', 'Bold'):
    shutil.copy(os.path.join(ROOT, f'templates/fonts/Pretendard-{w}.woff2'), os.path.join(DIST, 'fonts'))

def img(src, name, w, ratio=None, gray=False, focus=(0.5, 0.35), zoom=1.0):
    """사진을 웹용으로 줄여 dist/img/에 저장하고 경로를 돌려준다."""
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, src))).convert('RGB')
    if ratio:
        tw, th = w, int(w * ratio)
        if zoom > 1:
            W, H = im.size; cw, ch = W / zoom, H / zoom
            x0 = min(max(W * focus[0] - cw / 2, 0), W - cw); y0 = min(max(H * focus[1] - ch / 2, 0), H - ch)
            im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch)))
        im = ImageOps.fit(im, (tw, th), method=Image.LANCZOS, centering=focus)
    else:
        im.thumbnail((w, w * 3), Image.LANCZOS)
    if gray:
        im = ImageOps.colorize(ImageOps.grayscale(im), black='#141210', white='#F4EFE6', mid='#8C8378')
    out = f'img/{name}.jpg'
    im.save(os.path.join(DIST, out), quality=82, optimize=True, progressive=True)
    return out

HERO = img('images/공간/메인_기타보컬_02.jpg', 'hero', 1080, 0.68, focus=(0.5, 0.5))  # 메인 사진 (2026-12-13 원장님 지정)
ADM_HERO = img('images/공간/드럼스튜디오_01.jpg', 'admission-hero', 1080, 0.9, focus=(0.5, 0.55))
SPACES = [('images/공간/메인_기타보컬_01.jpg', 'space-guitar-vocal', '기타 · 보컬 레슨'),
          ('images/공간/드럼스튜디오_01.jpg', 'space-drum-studio', '드럼 스튜디오'),
          ('images/공간/녹음부스_01.jpg', 'space-recording', '녹음 부스'),
          ('images/공간/복도_02.jpg', 'space-hall', '복도'),
          ('images/공간/피아노룸_01.jpg', 'space-piano', '피아노 레슨실'),
          ('images/공간/드럼룸_02.jpg', 'space-drum', '드럼 레슨실'),
          ('images/공간/보컬부스_03.jpg', 'space-vocal', '보컬 부스'),
          ('images/공간/미디룸_01.jpg', 'space-midi', '미디 작업실'),
          ('images/공간/상담실_01.jpg', 'space-consult', '상담실')]
SUBJ_KO = {'Vocal': '보컬', 'Guitar': '기타', 'Drum': '드럼', 'Bass': '베이스', 'Piano': '피아노', 'MIDI': '미디', 'Composition': '작곡'}

# ── 섹션 ───────────────────────────────
def label(no, en):
    return f'<p class="label"><span>{no}</span>{en}</p>'

principles = [('진도보다 이해를 먼저 봅니다.', 'Understanding before progress.'),
              ('같은 곡도, 사람마다 다르게 가르칩니다.', 'The same song, taught differently to each person.'),
              ('기본은 건너뛰지 않습니다.', "We don't skip the basics.")]
sec_principle = f'''<section id="about" class="sec">
{label('01', 'THE ENOCH WAY')}
<h2>음악을 배우는 방식이<br>사람마다 다르다는 것.</h2>
<ol class="principles">{''.join(f'<li><span class="no">0{i+1}</span><p class="ko">{k}</p><p class="en">{en}</p></li>' for i, (k, en) in enumerate(principles))}</ol>
</section>'''

subjects = ['Vocal', 'Guitar', 'Drum', 'Bass', 'Piano', 'MIDI', 'Composition']
SLUG = {x: x.lower() for x in subjects}
sec_lesson = f'''<section id="lesson" class="sec">
{label('02', 'LESSON')}
<h2>1:1 레슨과<br>단체 수업.</h2>
<p class="lead">모든 과정에 1:1 개인 레슨이 있고, 합주 · 화성학 · 미디작곡은 단체 수업으로도 배웁니다.</p>
<ul class="subjects">{''.join(f'<li><a href="{SLUG[s]}/"><span class="en">{s}</span><span class="ko">{SUBJ_KO[s]} →</span></a></li>' for s in subjects)}</ul>
<div class="courses">
  <div><h3>입시</h3><p>시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다. <a href="admission/">입시 과정 보기 →</a></p></div>
  <div><h3>취미</h3><p>처음 악기를 잡는 날부터, 좋아하는 곡을 내 소리로 연주하는 날까지.</p></div>
  <div><h3>성인</h3><p>퇴근 후, 주말에도. 각자의 시간과 속도에 맞춰 수업합니다.</p></div>
  <div><h3>전문</h3><p>무대와 작업을 준비하는 사람을 위한 과정입니다.</p></div>
</div>
</section>'''

FILTERS = [('ALL', '전체'), ('Vocal', '보컬'), ('Guitar', '기타'), ('Drum', '드럼'), ('Bass', '베이스'), ('Piano', '피아노'), ('MIDI', '미디'), ('작곡', '작곡')]
def teacher(t):
    p = img(t['photo'], 't-' + t['id'], 720, 1.25, focus=tuple(t.get('focus', (0.5, 0.35))), zoom=t.get('zoom', 1.0))
    car = ''.join(f'<li>{e(c)}</li>' for c in t['career'])
    return f'''<article class="teacher" id="t-{t['id']}" data-s="{e(t['subject'])}">
  <img src="{p}" alt="{e(t['nameKo'])} {SUBJ_KO.get(t['subject'], t['subject'])} 강사" loading="lazy" width="720" height="900">
  <p class="subj"><i></i>{t['subject']}</p>
  <h3 class="en">{e(t['nameEn'])}</h3>
  <p class="ko">{e(t['nameKo'])}</p>
  <p class="career-h">CAREER</p>
  <ul class="career">{car}</ul>
</article>'''

sec_teachers = f'''<section id="teachers" class="sec">
{label('04', 'TEACHERS')}
<h2>함께 가르치는 사람들</h2>
<p class="lead">지금도 무대와 작업 현장에서 활동하는 현역 아티스트이자, 오랜 시간 학생을 가르쳐 온 강사진. 앨범 · 방송 · 공연 세션부터 대학 출강까지, 20명이 넘는 파트별 강사가 함께합니다.</p>
<div class="filter" role="tablist">{''.join(f'<button data-f="{f}"{" class=on" if f=="ALL" else ""}>{l}</button>' for f, l in FILTERS)}</div>
<div class="rail tgrid">{''.join(teacher(t) for t in T)}</div>
</section>'''

spaces = ''.join(f'<figure><img src="{img(s, n, 900, 1.25)}" alt="{c}" loading="lazy" width="900" height="1125"><figcaption>{c}</figcaption></figure>' for s, n, c in SPACES)
sec_space = f'''<section id="space" class="sec">
{label('06', 'SPACE')}
<h2>처음부터 전공까지,<br>한 곳에서.</h2>
<p class="lead">수강생의 나이와 수준, 목표에 따라 공간을 나눴습니다. 무료 연습실 25개와 별도로 프리미엄 개인 연습실 4곳, 녹음 스튜디오 THE ENOCH STUDIO까지 따로 운영해요.</p>
<div class="courses campus">
  <div><p class="ptag">HOBBY CAMPUS</p><h3>취미관 · 70평</h3><p>누구나 기초부터 시작하는 공간입니다. 처음이어도 편하게 소리 낼 수 있는 분위기에 가장 신경 썼어요.</p></div>
  <div><p class="ptag">ACADEMY CAMPUS</p><h3>입시관 · 130평</h3><p>실용음악 예술고등학교와 예술대학 진학을 준비하는 전공 입시 공간. 1:1 개인 레슨과 함께 합주, 화성학, 미디작곡 단체 수업을 운영합니다.</p></div>
  <div><p class="ptag">PRACTICE ROOMS</p><h3>연습실 25개 · 매일 1시간 무료</h3><p>수강생은 학원 안 연습실 25개를 매일 1시간 무료로 이용할 수 있습니다. 레슨이 없는 날에도 연습을 이어 갈 수 있어요.</p></div>
  <div><p class="ptag">PREMIUM PRIVATE ROOMS</p><h3>프리미엄 개인 연습실 4곳</h3><p>무료 연습실 25개와 별도로, 연습에 더 깊이 집중할 수 있는 프리미엄 개인 연습실 4곳을 따로 운영합니다. 전공과 성별에 따라 나눠 쓰며, 입시반 위주로 운영하고, 전문적으로 연습하고 싶은 분에 한해 신청을 받아요.</p></div>
  <div><p class="ptag">RECORDING STUDIO</p><h3>녹음 스튜디오 THE ENOCH STUDIO</h3><p>자작곡 음원 녹음 · 발매를 위한 전문 레코딩 스튜디오를 따로 운영합니다. SM엔터테인먼트 · 하이브 · 크래프톤의 건축 시공팀과 함께 기획한 공간이에요. 학원 안에 스튜디오가 있어서, 레슨을 받던 곳에서 앨범 작업과 보컬 녹음까지 이어 가는 프로페셔널반도 운영합니다. <a href="studio/">스튜디오 자세히 보기 →</a></p></div>
</div>
<div class="rail">{spaces}</div>
</section>'''

def res_year(y):
    rows = ''.join(f'<li><span class="st{" fin" if i["stage"] in ("최종 합격", "합격") else ""}">{e(i["stage"])}</span><b>{e(i["school"])}</b><span class="dp">{e(i["dept"])}{(" · " + e(i["note"])) if i["note"] else ""}</span></li>' for i in y['items'])
    return f'<div class="yr"><p class="y">{y["year"]}</p><ul>{rows}</ul></div>'
sec_result = f'''<section id="result" class="sec">
{label('03', 'RESULTS')}
<h2>합격은,<br>준비한 만큼 나옵니다.</h2>
<p class="lead">합격 통지서에 적힌 그대로 옮깁니다. 1단계 합격과 최종 합격은 나눠 적어요.</p>
<div class="years">{''.join(res_year(y) for y in RES['years'])}</div>
<p class="note">시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.</p>
<div class="hcta" style="grid-template-columns:1fr"><a class="pri" href="results/">연도별 합격자 명단 전체 보기 →</a></div>
</section>'''

def prow(r):
    ex = f'<small>{e(r["extra"])}</small>' if r['extra'] else ''
    return f'<div class="pr"><span class="n">{e(r["name"])}{ex}</span><span class="p">{e(r["price"])}</span></div>'
sec_price = f'''<section id="price" class="sec">
{label('05', 'TUITION')}
<h2>레슨비를<br>숨기지 않습니다.</h2>
<p class="lead">{e(PRICE['basis'])}. 상담 전에 먼저 확인해 보세요.</p>
{''.join(f'<p class="ptag">{e(g["label"])} · {e(g["title"])}</p><div class="ptable">' + ''.join(prow(r) for r in g['rows']) + '</div>' for g in PRICE['groups'])}
<p class="note">연습실 25개는 수강생 매일 1시간 무료. 프리미엄 개인 연습실 4곳은 입시반 위주로 따로 운영하고, 전문적으로 연습하고 싶은 분에 한해 신청을 받습니다.</p>
</section>'''

FAQ = [
    ('처음 배우는데 괜찮을까요?', '누구나 기초부터 시작하는 취미관이 따로 있어요. 1:1 레슨은 한 사람의 속도에 맞춰 시작합니다. 같은 곡도 사람마다 다르게 가르치고, 기본은 건너뛰지 않아요.'),
    ('체험수업은 어떻게 예약하나요?', '네이버 플레이스에서 체험수업을 예약할 수 있습니다.'),
    ('상담은 어떻게 하나요?', '방문 상담은 네이버 톡톡 · 카카오톡 채널 · 전화(' + B['phone'] + ')로 예약할 수 있어요.'),
    ('30분 수업, 너무 짧지 않나요?', '30분 수업은 취미반 과정이에요. 1:1 레슨의 30분은 처음부터 끝까지 내 소리만 듣는 시간입니다. 무엇을 어떻게 연습할지, 다음 일주일의 방향이 정해져요.'),
    ('연습실을 쓸 수 있나요?', '수강생은 학원 안 연습실 25개를 매일 1시간 무료로 이용할 수 있습니다. 이와 별도로 전공과 성별에 따라 나눈 프리미엄 개인 연습실 4곳을 따로 운영합니다. 입시반 위주로 운영하고, 전문적으로 연습하고 싶은 분에 한해 신청을 받아요.'),
    ('앨범 작업이나 보컬 녹음도 할 수 있나요?', '네. 학원 안의 녹음 스튜디오 THE ENOCH STUDIO에서 앨범 작업과 보컬 녹음까지 하는 프로페셔널반을 운영합니다. 레슨을 받던 곳에서 녹음과 음원 발매까지 이어 갈 수 있어요. 자세한 내용은 방문 상담에서 안내해 드려요.'),
    ('입시도 준비할 수 있나요?', '130평 규모의 입시관에서 1:1 개인 레슨과 합주 · 화성학 · 미디작곡 단체 수업을 함께 진행합니다. 시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.'),
    ('어디에 있나요?', B['address'] + '. ' + B['directions'] + '.'),
    ('운영시간은요?', '평일 13:00–22:00, 토요일 10:00–18:00, 일요일 휴무입니다.'),
]
sec_faq = f'''<section id="faq" class="sec">
{label('07', 'FAQ')}
<h2>자주 묻는 질문</h2>
<div class="faq">{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in FAQ)}</div>
</section>'''

sec_visit = f'''<section id="visit" class="sec">
{label('08', 'VISIT')}
<h2>오시는 길</h2>
<dl class="info">
  <dt>주소</dt><dd>{e(B['address'])}</dd>
  <dt>찾아오기</dt><dd>{e(B['directions'])}</dd>
  <dt>운영시간</dt><dd>평일 13:00–22:00<br>토요일 10:00–18:00<br>일요일 휴무</dd>
  <dt>전화</dt><dd><a href="tel:{B['phone'].replace(' ', '')}">{e(B['phone'])}</a></dd>
</dl>
<div class="maps">
  <a href="{e(C['naverMap'])}" target="_blank" rel="noopener">네이버 지도</a>
  <a href="{e(C['kakaoMap'])}" target="_blank" rel="noopener">카카오맵</a>
  <a href="{e(C['googleMap'])}" target="_blank" rel="noopener">구글 지도</a>
</div>
</section>'''

def cta(href, text, cls):
    if href:
        ext = '' if href.startswith('tel:') else ' target="_blank" rel="noopener"'
        return f'<a class="{cls}" href="{e(href)}"{ext}>{text}</a>'
    return f'<a class="{cls} todo" href="#contact" aria-disabled="true">{text}<small>준비 중</small></a>'
TEL = 'tel:' + B['phone'].replace(' ', '')
ctas = cta(C['kakao'], '카카오톡', 'kakao') + cta(C['naverTalk'], '네이버 톡톡', 'naver') + cta(TEL, '전화 상담', 'tel')

sec_contact = f'''<section id="contact" class="sec dark">
{label('09', 'CONTACT')}
<h2>상담은<br>편한 방법으로.</h2>
<p class="lead">원하는 과목과 목표, 가능한 시간만 알려 주세요.</p>
<a class="trial" href="{e(C.get('naverPlace') or C['naverMap'])}" target="_blank" rel="noopener">체험수업 예약하기 <small>네이버 예약</small></a>
<div class="ctas big">{ctas}</div>
</section>'''

footer = f'''<footer>
<p class="ghost">ENOCH</p>
<p class="sig">{e(B['signature'])}<br><span>{e(B['signatureEn'])}</span></p>
<p class="small">{e(B['name'])} · {e(B['nameEn'])}<br>{e(B['address'])} · {e(B['phone'])}<br>{e(B['subjects'])}</p>
{('<p class="small" style="border-top:0;padding-top:6px">BLOG · <a href="' + e(C['tistory']) + '" target="_blank" rel="noopener" style="color:inherit">enochmusic.tistory.com</a></p>') if C.get('tistory') else ''}
</footer>'''

# ── 구조화 데이터 (검색엔진·AI가 읽는 학원 정보) ─────────
ld = {
    "@context": "https://schema.org",
    "@type": "MusicSchool",
    "name": B['name'], "alternateName": [B['nameEn'], "에녹실용음악학원", "에녹 실용음악학원", "애녹실용음악학원", "ENOCH 실용음악학원"],
    "description": "경기도 시흥시 대야역 인근 실용음악학원. 보컬·기타·드럼·베이스·피아노·미디·작곡, 입시·취미·성인·전문 과정, 1:1 레슨과 단체 수업. 취미관 70평 · 입시관 130평, 연습실 25개(매일 1시간 무료), 프리미엄 개인 연습실 4곳, 녹음 스튜디오 THE ENOCH STUDIO.",
    "slogan": B['signature'],
    "telephone": "+82-31-315-3666",
    "address": {"@type": "PostalAddress", "streetAddress": "은행로 157 호정빌딩 2층", "addressLocality": "시흥시",
                "addressRegion": "경기", "addressCountry": "KR"},
    "openingHoursSpecification": [
        {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "13:00", "closes": "22:00"},
        {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"}],
    "areaServed": ["시흥시", "대야동", "은행동"],
    "hasOfferCatalog": {"@type": "OfferCatalog", "name": "1:1 레슨 · 단체 수업",
        "itemListElement": [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": f"{SUBJ_KO[s]} 1:1 레슨"}} for s in subjects]
        + [{"@type": "Offer", "itemOffered": {"@type": "Service", "name": f"실용음악 {c} 과정"}} for c in ('입시', '취미', '성인', '전문')]},
    "employee": [{"@type": "Person", "name": t['nameKo'], "alternateName": t['nameEn'].title(),
                  "jobTitle": f"{SUBJ_KO.get(t['subject'], t['subject'])} 강사"} for t in T],
}
if SITE_URL: ld["url"] = SITE_URL
same = [u for u in (C.get('instagram'), C.get('naverMap'), C.get('tistory')) if u]  # 공식 채널 (티스토리 2026-12-15)
if same: ld["sameAs"] = same

ld_faq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}

TITLE = '에녹실용음악학원 시흥점 | 시흥 대야역 실용음악학원 · 보컬 기타 드럼 베이스 피아노 미디 작곡 · 취미관 입시관'
DESC = '경기 시흥시 은행로 157 호정빌딩 2층, 대야역 · 은계지구 인근 실용음악학원. 보컬·기타·드럼·베이스·피아노·미디·작곡, 취미관 70평 · 입시관 130평, 1:1 레슨과 단체 수업, 연습실 25개 · 프리미엄 개인 연습실 4곳 · 녹음 스튜디오. 나만의 진짜 소리를 찾는 곳.'

CSS = '''
@font-face{font-family:P;src:url(fonts/Pretendard-Light.woff2) format("woff2");font-weight:300;font-display:swap}
@font-face{font-family:P;src:url(fonts/Pretendard-Regular.woff2) format("woff2");font-weight:400;font-display:swap}
@font-face{font-family:P;src:url(fonts/Pretendard-Medium.woff2) format("woff2");font-weight:500;font-display:swap}
@font-face{font-family:P;src:url(fonts/Pretendard-SemiBold.woff2) format("woff2");font-weight:600;font-display:swap}
@font-face{font-family:P;src:url(fonts/Pretendard-Bold.woff2) format("woff2");font-weight:700;font-display:swap}
:root{--iv:#F1EDE4;--bk:#111;--gy:#8A8A8A;--ln:#cfc8bb;--sage:#DCE2D3;--lime:#DDE37C;
--mono:"IBM Plex Mono","SF Mono",Menlo,Consolas,monospace}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{background:var(--iv);color:var(--bk);font-family:P,-apple-system,"Apple SD Gothic Neo",sans-serif;word-break:keep-all;line-height:1.6;padding-bottom:84px}
a{color:inherit}
img{max-width:100%;height:auto}
.wrap{max-width:560px;margin:0 auto;background:var(--iv)}
header{position:sticky;top:0;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:16px 20px;background:rgba(241,237,228,.92);backdrop-filter:blur(8px);border-bottom:1px solid var(--bk);font-family:var(--mono);font-size:11px;letter-spacing:.18em}
header a{text-decoration:none}
nav.toc{display:flex;gap:16px;overflow-x:auto;padding:10px 20px;font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:var(--gy);border-bottom:1px solid var(--ln);scrollbar-width:none}
nav.toc a{text-decoration:none;white-space:nowrap}
.hero{padding:20px 20px 40px}
.hero img{width:100%;aspect-ratio:5/6;object-fit:cover;display:block}
.hero .big{font-weight:700;font-size:min(27vw,150px);letter-spacing:-.04em;line-height:.9;margin:22px 0 14px}
.hero .sig{font-size:24px;font-weight:600;line-height:1.35}
.hero .sig-en{color:var(--gy);font-weight:300;margin-top:4px}
.hero .name{margin-top:22px;padding-top:14px;border-top:1px solid var(--bk);display:flex;justify-content:space-between;font-size:13px}
.ticker{overflow:hidden;white-space:nowrap;border-top:1px solid var(--bk);border-bottom:1px solid var(--bk);font-family:var(--mono);font-size:12px;letter-spacing:.2em;padding:9px 0}
.ticker span{display:inline-block;animation:tk 30s linear infinite}
@keyframes tk{to{transform:translateX(-50%)}}
.sec{padding:56px 20px;border-bottom:1px solid var(--ln)}
.label{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--gy);margin-bottom:14px}
.label span{color:var(--bk);margin-right:10px}
h2{font-size:30px;line-height:1.3;font-weight:700;letter-spacing:-.02em;margin-bottom:20px}
.lead{color:#555;font-weight:300;margin:-6px 0 22px}
.principles{list-style:none;border-top:1px solid var(--bk)}
.principles li{padding:18px 0;border-bottom:1px solid var(--ln);display:grid;grid-template-columns:44px 1fr}
.principles .no{font-family:var(--mono);font-size:12px;padding-top:4px;grid-row:span 2}
.principles .ko{font-size:19px;font-weight:600}
.principles .en{font-size:13px;color:var(--gy);font-weight:300}
.subjects{list-style:none;display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--bk);margin-bottom:28px}
.subjects li{padding:14px 0;border-bottom:1px solid var(--ln)}
.subjects li a{display:flex;align-items:baseline;gap:8px;text-decoration:none}
.subjects li:nth-child(odd){padding-right:10px}
.subjects .en{font-weight:700;font-size:20px;letter-spacing:-.01em}
.subjects .ko{font-size:13px;color:var(--gy)}
.courses{display:grid;gap:10px}
.courses div{background:var(--sage);padding:18px}
.courses h3{font-size:17px;margin-bottom:4px}
.courses p{font-size:14px;color:#3d4238;font-weight:400}
.campus{margin:18px 0 24px}.campus div{background:var(--iv2,#E9E4D9)}.campus .ptag{margin:0 0 8px;font-size:11px}
.rail{display:flex;gap:14px;overflow-x:auto;scroll-snap-type:x mandatory;scroll-padding:0 20px;margin:0 -20px;padding:0 20px 6px;scrollbar-width:none}
.rail::-webkit-scrollbar{display:none}
.teacher{flex:0 0 82%;scroll-snap-align:start;border-top:1px solid var(--bk);padding-top:14px}
.teacher img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block;filter:grayscale(.15)}
.teacher .subj{font-family:var(--mono);font-size:11px;letter-spacing:.2em;margin-top:14px;display:flex;align-items:center;gap:8px;text-transform:uppercase}
.teacher .subj i{width:7px;height:7px;border-radius:50%;background:var(--bk)}
.teacher .en{font-size:30px;font-weight:700;letter-spacing:-.02em;line-height:1.05;margin-top:6px}
.teacher .ko{letter-spacing:.4em;font-size:14px;margin-top:4px}
.teacher .career-h{font-family:var(--mono);font-size:10px;letter-spacing:.2em;color:var(--gy);margin-top:16px;padding-top:10px;border-top:1px solid var(--ln)}
.teacher .career{list-style:none;font-size:13px;color:#444;font-weight:300;margin-top:6px}
.teacher .career li{padding:3px 0}
figure{flex:0 0 78%;scroll-snap-align:start}
figure img{width:100%;aspect-ratio:4/5;object-fit:cover;display:block}
figcaption{font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:var(--gy);margin-top:8px}
.info{display:grid;grid-template-columns:80px 1fr;border-top:1px solid var(--bk)}
.info dt,.info dd{padding:14px 0;border-bottom:1px solid var(--ln)}
.info dt{font-family:var(--mono);font-size:11px;letter-spacing:.1em;color:var(--gy);padding-top:17px}
.info dd{font-size:15px}
.maps{display:grid;grid-template-columns:repeat(3,1fr);gap:8px;margin-top:22px}
.maps a{border:1px solid var(--bk);text-align:center;padding:12px 4px;font-size:13px;text-decoration:none}
.dark{background:var(--bk);color:var(--iv);border:0}
.dark .label span{color:var(--iv)}
.dark .lead{color:#aaa}
.ctas{display:grid;grid-template-columns:repeat(3,1fr);gap:8px}
.ctas a{display:flex;flex-direction:column;align-items:center;justify-content:center;text-decoration:none;font-weight:600;font-size:14px;height:52px;line-height:1.2}
.ctas .kakao{background:#F1E8CB;color:#111}
.ctas .naver{background:var(--sage);color:#111}
.ctas .tel{background:var(--iv);color:#111}
.ctas.big a{height:64px;font-size:15px}
.ctas small{font-size:10px;font-weight:400;opacity:.6}
.trial{display:flex;justify-content:center;align-items:center;gap:10px;height:64px;margin-bottom:8px;background:var(--lime);color:#111;text-decoration:none;font-weight:700;font-size:16px;max-width:640px}
.trial small{font-weight:400;font-size:12px;opacity:.7}
.dock{position:fixed;left:0;right:0;bottom:0;z-index:30;background:var(--bk);padding:10px 12px calc(10px + env(safe-area-inset-bottom))}
.dock .ctas{max-width:536px;margin:0 auto}
footer{background:var(--bk);color:var(--iv);padding:40px 20px 60px;border-top:1px solid #333}
footer .ghost{font-weight:700;font-size:min(27vw,150px);letter-spacing:-.04em;color:#222;line-height:1}
footer .sig{font-size:22px;font-weight:600;margin:20px 0 26px;line-height:1.4}
footer .sig span{font-size:14px;color:#999;font-weight:300}
footer .small{font-size:12px;color:#999;line-height:1.8;border-top:1px solid #333;padding-top:16px}
.hcta{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:20px}
.hcta a{display:flex;align-items:center;justify-content:center;height:54px;text-decoration:none;font-weight:600;font-size:15px}
.hcta .pri{background:var(--bk);color:var(--iv)}
.hcta .sec2{border:1px solid var(--bk)}
.facts{list-style:none;display:grid;grid-template-columns:repeat(4,1fr);margin-top:22px;border-top:1px solid var(--bk)}
.facts li{padding:12px 4px 0;display:flex;flex-direction:column}
.facts b{font-size:22px;font-weight:700;letter-spacing:-.02em}
.facts span{font-size:11px;color:var(--gy);line-height:1.35}
.years{display:grid;gap:26px}
.yr .y{font-family:var(--mono);font-size:13px;letter-spacing:.2em;border-bottom:1px solid var(--bk);padding-bottom:8px}
.yr ul{list-style:none}
.yr li{display:grid;grid-template-columns:86px 1fr;padding:12px 0;border-bottom:1px solid var(--ln);column-gap:10px}
.yr .st{font-size:11px;font-family:var(--mono);color:var(--gy);padding-top:4px;grid-row:span 2}
.yr .st.fin{color:var(--bk);font-weight:600}
.yr b{font-size:16px}
.yr .dp{font-size:13px;color:#555;font-weight:300}
.note{margin-top:20px;font-size:14px;color:#555;background:var(--sage);padding:14px 16px}
.ptag{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--gy);margin:22px 0 8px}
.ptable{border-top:1px solid var(--bk)}
.pr{display:flex;justify-content:space-between;align-items:baseline;padding:13px 0;border-bottom:1px solid var(--ln);gap:12px}
.pr .n{font-size:15px;font-weight:600}
.pr .n small{display:block;font-size:12px;font-weight:300;color:var(--gy)}
.pr .p{font-size:17px;font-weight:700;white-space:nowrap}
.filter{display:flex;gap:6px;overflow-x:auto;margin:-6px -20px 16px;padding:0 20px;scrollbar-width:none}
.filter button{flex:0 0 auto;border:1px solid var(--bk);background:none;font:inherit;font-size:13px;padding:7px 14px;border-radius:0;cursor:pointer;color:var(--bk)}
.filter button.on{background:var(--bk);color:var(--iv)}
.faq details{border-bottom:1px solid var(--ln)}
.faq details:first-child{border-top:1px solid var(--bk)}
.faq summary{list-style:none;cursor:pointer;padding:16px 28px 16px 0;font-weight:600;font-size:16px;position:relative}
.faq summary::-webkit-details-marker{display:none}
.faq summary::after{content:"+";position:absolute;right:2px;top:13px;font-weight:300;font-size:22px}
.faq details[open] summary::after{content:"–"}
.faq details p{padding:0 0 16px;color:#555;font-size:14px}
@media (min-width:900px){
 body{padding-bottom:0}
 .wrap{max-width:1120px}
 header{padding:18px 40px;font-size:12px}
 nav.toc{padding:12px 40px;justify-content:center;gap:28px}
 .sec{padding:96px 40px}
 h2{font-size:44px}
 .hero{display:grid;grid-template-columns:1.05fr 1fr;gap:48px;padding:40px;align-items:end}
 .hero img{grid-row:span 6}
 .hero .big{font-size:150px;margin-top:0}
 #about,#lesson,#price,#faq,#visit{display:grid;grid-template-columns:1fr 1.3fr;column-gap:64px;align-items:start}
 #about>.label,#lesson>.label,#price>.label,#faq>.label,#visit>.label{grid-column:1/-1}
 #about>h2,#lesson>h2,#price>h2,#faq>h2,#visit>h2{grid-column:1}
 #about>*:not(.label):not(h2),#lesson>*:not(.label):not(h2),#faq>*:not(.label):not(h2),#visit>*:not(.label):not(h2){grid-column:2}
 #price>*:not(.label):not(h2):not(.lead){grid-column:2}
 #price>.lead{grid-column:1}
 .subjects{grid-template-columns:repeat(4,1fr)}
 .courses{grid-template-columns:1fr 1fr}
 .years{grid-template-columns:1fr 1fr;gap:48px}
 .tgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:28px 20px;overflow:visible;margin:0;padding:0}
 .teacher{flex:none}
 .teacher[hidden]{display:none}
 #space .rail{display:grid;grid-template-columns:repeat(3,1fr);gap:20px;overflow:visible;margin:0;padding:0}
 #space figure{flex:none}
 .filter{margin:0 0 24px;padding:0;flex-wrap:wrap}
 .ctas.big{max-width:640px}
 .dock{display:none}
 footer{padding:64px 40px 80px}
}
'''

TICK = ' — '.join(['ENOCH MUSIC ACADEMY', 'FIND YOUR OWN TRUE SOUND', '나만의 진짜 소리를 찾는 곳'] * 4)
VERIFY = ''.join(f'<meta name="{n}" content="{e(C[k])}">\n' for k, n in (('googleVerify', 'google-site-verification'), ('naverVerify', 'naver-site-verification')) if C.get(k))
page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(TITLE)}</title>
<meta name="description" content="{e(DESC)}">
{VERIFY}<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(B['name'])}">
<meta property="og:description" content="{e(DESC)}">
<meta property="og:image" content="{SITE_URL}{HERO}">
{f'<link rel="canonical" href="{SITE_URL}">' if SITE_URL else ''}
<meta property="og:locale" content="ko_KR">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<script type="application/ld+json">{json.dumps(ld_faq, ensure_ascii=False)}</script>
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<header><a href="#top">ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<nav class="toc"><a href="#about">ABOUT</a><a href="#lesson">LESSON</a><a href="admission/">ADMISSION</a><a href="#result">RESULTS</a><a href="#teachers">TEACHERS</a><a href="#price">TUITION</a><a href="#space">SPACE</a><a href="#faq">FAQ</a><a href="#visit">VISIT</a><a href="#contact">CONTACT</a></nav>
<main id="top">
<section class="hero">
<img src="{HERO}" alt="에녹실용음악학원 시흥점 ENOCH 로고 월" width="1080" height="1296">
<h1 class="big">ENOCH</h1>
<p class="sig">{e(B['signature'])}</p>
<p class="sig-en">{e(B['signatureEn'])}</p>
<p class="name"><span>{e(B['name'])}</span><span>시흥 · 대야역</span></p>
<div class="hcta"><a class="pri" href="{e(C.get('naverPlace') or C['naverMap'])}" target="_blank" rel="noopener">체험수업 예약</a><a class="sec2" href="#price">레슨비 보기</a></div>
<ul class="facts"><li><b>200평</b><span>취미관 · 입시관</span></li><li><b>20+</b><span>파트별 강사</span></li><li><b>25</b><span>연습실 (매일 1시간 무료)</span></li><li><b>10분</b><span>대야역 도보 10–15분</span></li></ul>
</section>
<div class="ticker"><span>{TICK} — {TICK} — </span></div>
{sec_principle}
{sec_lesson}
{sec_result}
{sec_teachers}
{sec_price}
{sec_space}
{sec_faq}
{sec_visit}
{sec_contact}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>
<script>document.querySelectorAll('.filter button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.filter button').forEach(x=>x.classList.toggle('on',x===b));const f=b.dataset.f;document.querySelectorAll('.teacher').forEach(t=>{{t.hidden=f!=='ALL'&&!t.dataset.s.includes(f)}})}})</script>
</body>
</html>'''
open(os.path.join(DIST, 'index.html'), 'w').write(page)
SUBURLS = ''.join('<url><loc>' + SITE_URL + SLUG[x] + '/</loc></url>' for x in subjects) + '<url><loc>' + SITE_URL + 'results/</loc></url>' + '<url><loc>' + SITE_URL + 'admission/</loc></url>' + '<url><loc>' + SITE_URL + 'reviews/</loc></url>'
if SITE_URL:
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}sitemap.xml\n\n# AI 안내: {SITE_URL}llms.txt\n')
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>{SITE_URL}</loc></url>{SUBURLS}</urlset>\n')
if C.get('naverVerify'):  # 네이버 서치어드바이저 'HTML 파일' 확인 방식용 파일
    fn = f"naver{C['naverVerify']}.html"
    open(os.path.join(DIST, fn), 'w').write(f'naver-site-verification: {fn}')
print('site/dist/index.html', f'teachers {len(T)}')

# ── 미리보기용 (claude.ai 링크): 문서 껍데기를 뺀 같은 페이지 → dist/artifact.html ──
import re
head = page[page.index('<head>') + 6:page.index('</head>')]
body = page[page.index('<body>') + 6:page.index('</body>')]
head = re.sub(r'<meta charset[^>]*>\s*|<meta name="viewport"[^>]*>\s*', '', head)
head = re.sub(r'<title>.*?</title>', '<title>에녹실용음악학원 홈페이지</title>', head, count=1, flags=re.S)
head = head.replace('header{position:sticky;top:0;', 'header{position:sticky;top:env(safe-area-inset-top,0px);')
head = head.replace('body{background:var(--iv);', 'body::before{content:"";position:fixed;inset:0 0 auto;height:env(safe-area-inset-top,0px);z-index:25;background:#F1EDE4}\nbody{background:var(--iv);')
open(os.path.join(DIST, 'artifact.html'), 'w').write(head + body)

# 과목별 페이지
exec(open(os.path.join(HERE, 'build_subjects.py'), encoding='utf-8').read())

# 합격자 페이지
exec(open(os.path.join(HERE, 'build_results.py'), encoding='utf-8').read())

# 입시 페이지
exec(open(os.path.join(HERE, 'build_admission.py'), encoding='utf-8').read())

# 수강생 후기 페이지
exec(open(os.path.join(HERE, 'build_reviews.py'), encoding='utf-8').read())

# AI 안내 파일 (llms.txt)
exec(open(os.path.join(HERE, 'build_llms.py'), encoding='utf-8').read())

# 클릭형 첫 화면 + 메뉴별 페이지 (맨 마지막)
exec(open(os.path.join(HERE, 'build_home.py'), encoding='utf-8').read())

# 과목 전용 랜딩페이지: 보컬 · 기타 (같은 주소의 과목 페이지 덮어쓰기, 2026-12-14)
exec(open(os.path.join(HERE, 'build_landing.py'), encoding='utf-8').read())
