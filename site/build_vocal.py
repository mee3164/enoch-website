# 보컬 전용 랜딩페이지 → dist/vocal/index.html (2026-12-14 원장님 지시서: "/vocal 페이지만 추가, 다른 페이지는 수정하지 않는다")
# build.py 맨 마지막(build_home.py 다음)에 exec로 실행된다. build_subjects.py가 만든 vocal/ 페이지를 이 페이지로 덮어쓴다.
# 다른 페이지 · sitemap · llms.txt는 건드리지 않는다 (vocal/ 주소는 이미 사이트맵과 llms.txt에 있음).
# 사진은 WebP로 dist/img/v-*.webp에 저장. 수강생 얼굴 사진은 동의 확인 전이라 쓰지 않는다.

V_URL = (SITE_URL + 'vocal/') if SITE_URL else ''
VT = [t for t in T if t['subject'].startswith('Vocal')]          # 보컬 강사 (build.py 순서: 서울예대 → 호원대 → 한양대)
V_REVS = [r for r in REVS if '보컬' in r['subject']]               # 보컬 후기
_AR = json.load(open(os.path.join(HERE, 'data/results_archive.json'), encoding='utf-8'))


def wimg(src, name, w, ratio=None, focus=(0.5, 0.5), zoom=1.0):
    """사진을 WebP로 줄여 dist/img/에 저장하고 vocal/ 기준 경로를 돌려준다."""
    im = ImageOps.exif_transpose(Image.open(os.path.join(ROOT, src))).convert('RGB')
    if zoom > 1:
        W, H = im.size; cw, ch = W / zoom, H / zoom
        x0 = min(max(W * focus[0] - cw / 2, 0), W - cw); y0 = min(max(H * focus[1] - ch / 2, 0), H - ch)
        im = im.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch)))
    if ratio:
        im = ImageOps.fit(im, (w, int(w * ratio)), method=Image.LANCZOS, centering=focus)
    else:
        im.thumbnail((w, w * 3), Image.LANCZOS)
    out = f'img/v-{name}.webp'
    im.save(os.path.join(DIST, out), 'WEBP', quality=78, method=6)
    return '../' + out, im.size


# ── 사진 ──
V_HERO, V_HERO_SZ = wimg('images/학생/보컬메인_01.jpg', 'hero', 800)  # 메인 사진: 2026 국제예대 합격생 (2026-12-14 원장님 지정, 사진 속 글귀는 잘라냄)
V_STAGE, V_STAGE_SZ = wimg('images/강사/무대_강사_01.jpg', 'stage-teacher', 1055)  # 무대 위 강사진 (이름 없이, 2026-12-14 원장님)
V_WHY, V_WHY_SZ = wimg('images/공간/보컬부스_03.jpg', 'why', 1000, 1.25, focus=(0.6, 0.35))
V_STORY, V_STORY_SZ = wimg('images/학생/스튜디오보컬_06.jpg', 'story', 900, 1.25, focus=(0.45, 0.5))  # 얼굴 가린 수강생 사진 (2026-12-14 원장님 제공)
V_GROUP = [wimg(f'images/학생/단체수업_0{i}.jpg', f'group{i}', 600, 1.25, focus=(0.5, 0.55))[0] for i in (1, 2)]
V_STUDIO = [wimg(f'images/학생/스튜디오보컬_0{i}.jpg', f'studio{i}', 600, 1.0, focus=(0.4, 0.55))[0] for i in (1, 2, 3, 5)]
V_SPACES = [('images/공간/보컬부스_01.jpg', 'booth', '보컬 레슨실', (0.4, 0.5)),
            ('images/공간/녹음부스_01.jpg', 'recording', '녹음 부스', (0.5, 0.4)),
            ('images/공간/무대_02.jpg', 'stage', '합주 무대', (0.5, 0.5)),
            ('images/공간/메인_기타보컬_01.jpg', 'lesson', '보컬 레슨', (0.5, 0.4)),
            ('images/공간/복도_01.jpg', 'hall', '연습실 복도', (0.5, 0.5))]

# ── 보컬 합격 (results_archive.json에서 '보컬' 전공만) ──
_VKEY = [('서울예술대학교', '서울예술대'), ('동아방송예술대학교', '동아방송예술대'), ('호원대학교', '호원대'), ('서경대학교', '서경대'),
         ('한양대학교', '한양대 · ERICA'), ('경희대학교', '경희대'), ('홍익대학교', '홍익대'), ('백석예술대학교', '백석예술대'), ('여주대학교', '여주대')]
_vrows = [(y['year'], i) for y in _AR['years'] for i in y['items'] if '보컬' in i['major']]


def _vstage(st):
    return '1단계 합격' if st == '1단계 합격' else ('최종 합격' if st == '최종 합격' else '합격')


v_key, _used = [], set()
for full, short in _VKEY:
    hits = [(yr, i) for yr, i in _vrows if i['school'].startswith(full)]
    if not hits:
        continue
    _used.update(i['school'] for _, i in hits)
    by = {}
    for yr, i in hits:
        by.setdefault(_vstage(i['stage']), set()).add(yr)
    order = ['최종 합격', '합격', '1단계 합격']
    v_key.append((short, ' · '.join(f"{st} {', '.join(sorted(by[st]))}" for st in order if st in by)))
_others = []
for _, i in _vrows:
    s = i['school'][:-2] if i['school'].endswith('대학교') else i['school']
    if i['school'] not in _used and s not in _others:
        _others.append(s)
v_years = sorted({yr for yr, _ in _vrows})

# ── 문구 ──
V_TITLE = '시흥 보컬학원 | 성인 취미·실용음악 입시 1:1 보컬레슨 - ENOCH'
V_DESC = '시흥 은행동 ENOCH MUSIC ACADEMY. 성인 취미 보컬부터 실용음악과 입시까지 개인별 맞춤 1:1 보컬레슨을 진행합니다. 보컬 수업 및 체험수업 상담.'
PROGRAMS = [
    ('01', 'ADULT HOBBY VOCAL', '성인 취미 보컬 레슨', '이런 분께',
     ['노래를 처음 배우는 입문자', '음정과 박자를 개선하고 싶은 분', '좋아하는 노래를 더 자연스럽게 부르고 싶은 분', '자신만의 음색과 표현을 찾고 싶은 분'],
     '지금의 실력과 목표를 확인하고, 기초 발성부터 곡 표현까지 단계적으로 이어 갑니다.', ''),
    ('02', 'VOCAL ENTRANCE EXAM', '실용음악과 보컬 입시', '수업 내용',
     ['실용음악과 보컬 전공 준비', '대학별 입시 방향 분석', '발성 및 음역 개발', '자유곡과 지정곡 준비', '주기적인 모의고사와 피드백'],
     '학생의 강점과 보완할 점을 살펴 목표 대학에 맞춰 준비해요. 시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.',
     '<p class="v-more"><a href="../admission/">입시 과정 보기 →</a><a href="../results/">합격자 명단 →</a></p>'),
    ('03', 'PROFESSIONAL VOCAL', '전문 보컬 트레이닝', '수업 내용',
     ['보컬 테크닉 향상', '장르별 보컬 표현', '녹음 및 모니터링', '무대 표현과 음악적 해석'],
     '자신의 음악적 방향에 맞춰, 더 깊이 있는 보컬 역량을 쌓는 과정.', ''),
]
WHY = [('1:1 PERSONAL LESSON', '모든 수업은 한 사람의 목표와 실력에 맞춰 1:1로 진행합니다.'),
       ('PROFESSIONAL TEACHERS', '방송 · 앨범 · 공연 현장에서 활동해 온 보컬 강사진이 가르쳐요.'),
       ('PRACTICE ENVIRONMENT', '학원 안 연습실 25개, 수강생은 매일 1시간 무료. 입시반은 전공별 전용 스튜디오를 따로 씁니다.'),
       ('MUSIC EDUCATION SYSTEM', '1:1 레슨과 함께 합주 · 화성학 · 미디작곡 단체 수업을 이어서 들을 수 있어요.')]
STEPS = [('CONSULTATION', '상담', '배우려는 이유와 목표를 확인합니다. 체험수업은 네이버 플레이스에서 예약할 수 있어요.'),
         ('VOICE ANALYSIS', '목소리 파악', '지금의 발성, 음역, 음정, 리듬을 살펴봐요.'),
         ('PERSONAL LESSON', '1:1 레슨', '수준과 목표에 맞춘 1:1 수업.'),
         ('FEEDBACK', '피드백', '수업 결과와 개선 방향을 함께 확인하고, 다음 목표를 정합니다.')]


def v_teacher(t):
    src, _ = wimg(t['photo'], 't-' + t['id'], 640, 1.25, focus=tuple(t.get('focus', (0.5, 0.35))), zoom=t.get('zoom', 1.0))
    return f'''<article class="v-t">
<img src="{src}" alt="{e(t['nameKo'])} 보컬 강사 · 에녹실용음악학원 시흥점" loading="lazy" width="640" height="800">
<p class="v-subj"><i></i>{e(t['subject'])}</p>
<h3><span class="en">{e(t['nameEn'])}</span><span class="ko">{e(t['nameKo'])}</span></h3>
<ul>{''.join(f'<li>{e(c)}</li>' for c in t['career'])}</ul>
</article>'''


def v_label(no, en):
    return f'<p class="v-k"><span>{no}</span>{en}</p>'


BOOK = C.get('naverPlace') or C['naverMap']
sec01 = f'''<section class="v-hero">
<img class="bg" src="{V_HERO}" alt="에녹실용음악학원 시흥점 보컬 수강생이 기타를 치며 노래하는 모습" width="{V_HERO_SZ[0]}" height="{V_HERO_SZ[1]}" fetchpriority="high">
<div class="in">
<p class="kick">SIHEUNG VOCAL ACADEMY</p>
<h1>시흥 보컬학원, ENOCH 1:1 보컬레슨</h1>
<p class="disp">나만의 진짜<br>목소리를 찾는 곳.</p>
<p class="sub">취미부터 입시까지,<br>나에게 맞는 방식으로 배우는 1:1 보컬 레슨.</p>
<div class="btns"><a class="pri" href="{e(BOOK)}" target="_blank" rel="noopener">체험수업 예약</a><a href="{e(C['kakao'])}" target="_blank" rel="noopener">보컬 상담</a></div>
<p class="foot"><b>ENOCH MUSIC ACADEMY</b><span>SIHEUNG · EUNHAENG-DONG</span></p>
</div>
</section>'''

sec02 = f'''<section class="v-sec" id="intro">
{v_label('01', 'INTRODUCTION')}
<p class="v-eye">시흥 은행동 보컬학원 ENOCH</p>
<h2>노래를 배우는 이유는<br>모두 다릅니다.</h2>
<p class="v-body">누군가는 노래를 더 잘 부르고 싶어서, 누군가는 오랫동안 꿈꿔 온 음악을 시작하기 위해, 누군가는 실용음악과 입시라는 목표를 향해 이곳을 찾습니다.</p>
<p class="v-body">ENOCH은 정해진 방식에 사람을 맞추기보다, 각자의 목소리와 목표에 맞춰 수업을 설계해요.</p>
<div class="v-state"><p class="en">ONE-ON-ONE<br>VOCAL LESSON</p><p class="ko">같은 곡도, 사람마다 다르게 가르칩니다.<span>The same song, taught differently to each person.</span></p></div>
</section>'''

sec03 = f'''<section class="v-sec" id="program">
{v_label('02', 'VOCAL PROGRAM')}
<p class="v-disp">A LESSON<br>FOR YOUR VOICE</p>
<h2>목소리와 목표에 맞춘<br>세 가지 과정.</h2>
<div class="v-prog">{''.join(f"""<article><p class="no">{no}</p><div><p class="en">{en}</p><h3>{ko}</h3><p class="d">{d}</p><p class="lh">{lh}</p><ul>{''.join(f'<li>{e(x)}</li>' for x in li)}</ul>{more}</div></article>""" for no, en, ko, lh, li, d, more in PROGRAMS)}</div>
</section>'''

sec04 = f'''<section class="v-sec" id="why">
{v_label('03', 'WHY ENOCH')}
<h2>좋은 수업은<br>디테일에서 시작됩니다.</h2>
<p class="v-eye2">ENOCH 1:1 보컬 수업 방식</p>
<div class="v-why"><figure><img src="{V_WHY}" alt="에녹실용음악학원 보컬 부스 콘덴서 마이크" loading="lazy" width="{V_WHY_SZ[0]}" height="{V_WHY_SZ[1]}"></figure>
<ol>{''.join(f'<li><span>0{i + 1}</span><h3>{en}</h3><p>{ko}</p></li>' for i, (en, ko) in enumerate(WHY))}</ol></div>
<div class="v-grp">{''.join(f'<figure><img src="{s}" alt="에녹실용음악학원 단체 수업 장면" loading="lazy" width="600" height="750"></figure>' for s in V_GROUP)}<p>단체 수업</p></div>
</section>'''

sec05 = f'''<section class="v-sec dark" id="process">
{v_label('04', 'VOCAL LESSON PROCESS')}
<h2>나의 목소리를<br>알아가는 과정.</h2>
<ol class="v-steps">{''.join(f'<li><span>0{i + 1}</span><p class="en">{en}</p><h3>{ko}</h3><p>{d}</p></li>' for i, (en, ko, d) in enumerate(STEPS))}</ol>
</section>'''

sec06 = f'''<section class="v-sec" id="faculty">
{v_label('05', 'FACULTY')}
<p class="v-disp">MEET YOUR<br>VOCAL TEACHER</p>
<h2>전문 보컬 강사진</h2>
<p class="v-body">방송 · 앨범 · 공연 현장에서 활동하며, 오랜 시간 학생을 가르쳐 온 보컬 강사진입니다.</p>
<figure class="v-stage"><img src="{V_STAGE}" alt="에녹실용음악학원 보컬 강사 무대 공연 모습" loading="lazy" width="{V_STAGE_SZ[0]}" height="{V_STAGE_SZ[1]}"><figcaption>ON STAGE · 무대 위 강사진</figcaption></figure>
<div class="v-ts">{''.join(v_teacher(t) for t in VT)}</div>
<p class="v-more"><a href="../teachers/">전체 강사진 보기 →</a></p>
</section>'''

sec07 = f'''<section class="v-sec" id="story">
{v_label('06', 'STUDENT STORY')}
<p class="v-disp">THEIR MUSIC<br>JOURNEY</p>
<h2>보컬 수강생 후기와 합격</h2>
<div class="v-story">
<div><p class="lh">보컬 전공 합격 · {v_years[0]}–{v_years[-1]}</p>
<ul class="v-res">{''.join(f'<li><b>{e(s)}</b><span>{e(t)}</span></li>' for s, t in v_key)}</ul>
<p class="v-oth">그 밖에 {e(' · '.join(_others))}</p>
<p class="v-note">학원이 게시한 합격자 명단에서 보컬 전공만 옮겼습니다. 1단계 합격과 최종 합격을 나눠 적었어요.</p>
<p class="v-more"><a href="../results/">연도별 합격자 명단 →</a></p></div>
<div><figure class="v-sil"><img src="{V_STORY}" alt="에녹실용음악학원 스튜디오에서 노래하는 수강생" loading="lazy" width="{V_STORY_SZ[0]}" height="{V_STORY_SZ[1]}"></figure></div>
</div>
<div class="v-std">{''.join(f'<figure><img src="{s}" alt="에녹실용음악학원 스튜디오에서 노래하는 수강생" loading="lazy" width="600" height="600"></figure>' for s in V_STUDIO)}</div>
<p class="v-cap">스튜디오에서 노래하는 수강생들</p>
<p class="lh" style="margin-top:44px">보컬 수강생 후기 · 네이버 플레이스</p>
<div class="rvs">{''.join(rev_card(r) for r in V_REVS)}</div>
<p class="v-more"><a href="../reviews/">전체 후기 보기 →</a></p>
</section>'''

sec08 = f'''<section class="v-sec" id="facility">
{v_label('07', 'FACILITY')}
<p class="v-disp">A SPACE TO<br>MAKE MUSIC</p>
<h2>보컬 레슨 공간 및 시설</h2>
<p class="v-eye2">취미관 70평 · 입시관 130평 · 연습실 25개</p>
<div class="v-gal">{''.join(f'<figure><img src="{wimg(s, "s-" + n, 800, 1.25, focus=f)[0]}" alt="에녹실용음악학원 시흥점 {c}" loading="lazy" width="800" height="1000"><figcaption>{c}</figcaption></figure>' for s, n, c, f in V_SPACES)}</div>
</section>'''

sec09 = f'''<section class="v-sec" id="location">
{v_label('08', 'LOCATION & CONTACT')}
<p class="v-disp">YOUR MUSIC<br>STARTS HERE.</p>
<h2>시흥 보컬학원 오시는 길</h2>
<dl class="v-info">
<dt>ADDRESS</dt><dd>{e(B['name'])}<br>{e(B['address'])}<small>{e(B['directions'])}</small></dd>
<dt>HOURS</dt><dd>평일 13:00–22:00<br>토요일 10:00–18:00<br>일요일 휴무</dd>
<dt>CALL</dt><dd><a href="{TEL}">{e(B['phone'].replace(' ', '-'))}</a></dd>
</dl>
<div class="v-go"><a class="pri" href="{e(BOOK)}" target="_blank" rel="noopener">체험수업 예약 <small>네이버 예약</small></a><a href="{e(C['naverMap'])}" target="_blank" rel="noopener">네이버 지도 <small>길 찾기</small></a><a href="{e(C['kakao'])}" target="_blank" rel="noopener">카카오톡 상담</a><a href="{e(C['naverTalk'])}" target="_blank" rel="noopener">네이버 톡톡</a></div>
</section>'''

sec10 = f'''<section class="v-end">
<p class="t">당신의 목소리에도<br>고유한 가능성이 있습니다.</p>
<p class="n">ENOCH MUSIC ACADEMY</p>
<a class="b" href="{e(C['kakao'])}" target="_blank" rel="noopener">보컬 레슨 상담하기 →</a>
</section>'''

# ── 구조화 데이터: 학원(MusicSchool) + 보컬 과정 3개 + 경로 ──
_school = {"@type": "MusicSchool", "@id": (SITE_URL or '') + '#school', "name": B['name'], "alternateName": [B['nameEn'], "에녹실용음악학원"],
           "url": SITE_URL or None, "telephone": "+82-31-315-3666",
           "address": {"@type": "PostalAddress", "streetAddress": "은행로 157 호정빌딩 2층", "addressLocality": "시흥시", "addressRegion": "경기", "addressCountry": "KR"},
           "openingHoursSpecification": [
               {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "13:00", "closes": "22:00"},
               {"@type": "OpeningHoursSpecification", "dayOfWeek": "Saturday", "opens": "10:00", "closes": "18:00"}]}
_school = {k: v for k, v in _school.items() if v}
V_LD = {"@context": "https://schema.org", "@graph": [
    {"@type": "WebPage", "name": V_TITLE, "description": V_DESC, "url": V_URL or None, "about": {"@id": _school['@id']}},
    _school,
    *[{"@type": "Course", "name": f'{ko} ({en.title()})', "description": d, "provider": {"@id": _school['@id']},
       "hasCourseInstance": {"@type": "CourseInstance", "courseMode": "onsite", "location": B['address']}} for _, en, ko, _, _, d, _ in PROGRAMS],
    {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
        {"@type": "ListItem", "position": 2, "name": "시흥 보컬학원 · 보컬 레슨", "item": V_URL or "./"}]}]}

V_CSS = """
.wrap{max-width:none}
.v-hero{position:relative;min-height:calc(100svh - 106px);background:#0E0E0E;color:var(--iv);overflow:hidden;display:flex;align-items:flex-end}
.v-hero .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:54% 0;filter:brightness(.8) saturate(.9)}
.v-hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.25),rgba(0,0,0,0) 25%,rgba(0,0,0,.5) 55%,rgba(0,0,0,.92))}
.v-hero .in{position:relative;z-index:2;padding:120px 20px 96px;width:100%}
.v-hero .kick{font-family:var(--mono);font-size:11px;letter-spacing:.24em;color:#d8d2c7}
.v-hero h1{font-size:14px;font-weight:600;letter-spacing:.01em;margin-top:10px;color:#e9e4da}
.v-hero .disp{font-size:clamp(40px,11.5vw,92px);font-weight:700;letter-spacing:-.045em;line-height:1.08;margin:18px 0 16px}
.v-hero .sub{font-size:15px;line-height:1.7;color:#d8d2c7;font-weight:300}
.v-hero .btns{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:26px;max-width:420px}
.v-hero .btns a{display:flex;align-items:center;justify-content:center;height:52px;border:1px solid rgba(241,237,228,.7);text-decoration:none;font-weight:700;font-size:15px;color:var(--iv)}
.v-hero .btns a.pri{background:var(--iv);color:#111;border-color:var(--iv)}
.v-hero .foot{display:flex;justify-content:space-between;gap:12px;margin-top:34px;padding-top:12px;border-top:1px solid rgba(241,237,228,.35);font-family:var(--mono);font-size:10px;letter-spacing:.18em;color:#bdb6aa}
.v-hero .foot b{font-weight:400;color:var(--iv)}
.v-sec{padding:64px 20px;border-bottom:1px solid var(--ln);background:var(--iv)}
.v-sec.dark{background:var(--bk);color:var(--iv);border-color:#222}
.v-k{font-family:var(--mono);font-size:11px;letter-spacing:.2em;color:var(--gy);padding-bottom:12px;border-bottom:1px solid currentColor;margin-bottom:30px}
.v-k span{color:var(--bk);margin-right:10px}.dark .v-k span{color:var(--iv)}
.v-sec h2{font-size:28px;line-height:1.32;letter-spacing:-.03em;font-weight:700}
.v-disp{font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-weight:700;font-size:clamp(40px,12vw,112px);letter-spacing:-.045em;line-height:.9;margin-bottom:22px}
.v-eye{font-size:13px;color:var(--gy);margin-bottom:12px}
.v-eye2{font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--gy);margin-top:12px}
.v-body{font-size:16px;line-height:1.85;color:#3d3a35;font-weight:300;margin-top:18px;max-width:640px}
.v-state{margin-top:44px;padding-top:22px;border-top:1px solid var(--bk)}
.v-state .en{font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-weight:700;font-size:clamp(34px,10vw,84px);letter-spacing:-.04em;line-height:.95}
.v-state .ko{margin-top:16px;font-size:16px;font-weight:600}.v-state .ko span{display:block;margin-top:4px;font-family:var(--mono);font-size:11px;font-weight:400;color:var(--gy);letter-spacing:.06em}
.v-prog{margin-top:34px;border-top:1px solid var(--bk)}
.v-prog article{display:grid;grid-template-columns:46px 1fr;padding:28px 0;border-bottom:1px solid var(--ln)}
.v-prog .no{font-family:var(--mono);font-size:12px;color:var(--gy)}
.v-prog .en{font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--gy)}
.v-prog h3{font-size:22px;letter-spacing:-.02em;margin:6px 0 10px}
.v-prog .d{font-size:15px;line-height:1.75;color:#3d3a35;font-weight:300}
.v-prog .lh,.lh{font-family:var(--mono);font-size:10px;letter-spacing:.18em;color:var(--gy);margin-top:16px}
.v-prog ul{margin-top:8px;list-style:none}
.v-prog li{font-size:14px;padding:7px 0;border-bottom:1px solid #e2dccf}.v-prog li:before{content:"— ";color:var(--gy)}
.v-more{margin-top:18px;display:flex;gap:18px;flex-wrap:wrap;font-size:14px;font-weight:600}.v-more a{text-decoration:none;border-bottom:1px solid currentColor}
.v-why{margin-top:30px}
.v-why figure img{width:100%;height:auto;filter:saturate(.8)}
.v-why ol{list-style:none;margin-top:8px}
.v-why li{display:grid;grid-template-columns:40px 1fr;padding:20px 0;border-bottom:1px solid var(--ln)}
.v-why li span{font-family:var(--mono);font-size:12px;color:var(--gy);grid-row:span 2}
.v-why h3{font-family:var(--mono);font-size:13px;letter-spacing:.12em}
.v-why li p{margin-top:6px;font-size:15px;line-height:1.7;color:#3d3a35;font-weight:300}
.v-steps{list-style:none;margin-top:34px;border-top:1px solid #444}
.v-steps li{display:grid;grid-template-columns:46px 1fr;padding:22px 0;border-bottom:1px solid #2c2c2c}
.v-steps span{font-family:var(--mono);font-size:12px;color:#888;grid-row:span 3}
.v-steps .en{font-family:var(--mono);font-size:11px;letter-spacing:.18em;color:#9a958c}
.v-steps h3{font-size:20px;margin:4px 0 6px;letter-spacing:-.02em}
.v-steps p:last-child{font-size:15px;line-height:1.7;color:#cfc9be;font-weight:300}
.v-stage{margin-top:30px}.v-stage img{width:100%;height:auto;filter:saturate(.85)}.v-stage figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy);padding-top:8px}
.v-ts{display:grid;grid-template-columns:1fr 1fr;gap:28px 14px;margin-top:34px}
.v-t img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.85)}
.v-subj{margin-top:12px;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy);display:flex;align-items:center;gap:6px}
.v-subj i{width:6px;height:6px;border-radius:50%;background:var(--lime);display:inline-block}
.v-t h3 .en{display:block;font-family:"Helvetica Neue",Helvetica,Arial,P,sans-serif;font-size:18px;letter-spacing:-.02em;margin-top:6px}
.v-t h3 .ko{display:block;font-size:13px;font-weight:400;letter-spacing:.3em;color:#55524d;margin-top:2px}
.v-t ul{list-style:none;margin-top:10px;border-top:1px solid var(--ln)}
.v-t li{font-size:12px;line-height:1.55;padding:6px 0;border-bottom:1px solid #e2dccf;color:#3d3a35}
.v-story{display:grid;gap:30px;margin-top:30px}
.v-res{list-style:none;margin-top:10px;border-top:1px solid var(--bk)}
.v-res li{display:flex;justify-content:space-between;gap:12px;padding:14px 0;border-bottom:1px solid var(--ln);align-items:baseline}
.v-res b{font-size:18px;letter-spacing:-.02em}.v-res span{font-family:var(--mono);font-size:11px;color:#55524d;text-align:right;letter-spacing:.04em}
.v-oth{margin-top:14px;font-size:13px;line-height:1.7;color:#55524d}
.v-note{margin-top:8px;font-size:12px;color:var(--gy);line-height:1.6}
.v-sil img{width:100%;height:auto;filter:saturate(.8)}
.v-grp{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:28px}.v-grp img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.8)}.v-grp p{grid-column:1/-1;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy)}
.v-std{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:36px}.v-std img{width:100%;height:auto;aspect-ratio:1;object-fit:cover;filter:saturate(.8)}
.v-cap{margin-top:8px;font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy)}
.v-gal{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:30px}
.v-gal figure:first-child{grid-column:1/-1}
.v-gal img{width:100%;height:auto;aspect-ratio:4/5;object-fit:cover;filter:saturate(.85)}
.v-gal figure:first-child img{aspect-ratio:4/3}
.v-gal figcaption{font-family:var(--mono);font-size:10px;letter-spacing:.12em;color:var(--gy);padding:8px 0 4px}
.v-info{margin-top:30px;border-top:1px solid var(--bk);display:grid;grid-template-columns:90px 1fr}
.v-info dt,.v-info dd{padding:16px 0;border-bottom:1px solid var(--ln)}
.v-info dt{font-family:var(--mono);font-size:11px;letter-spacing:.16em;color:var(--gy)}
.v-info dd{font-size:15px;line-height:1.7}.v-info dd small{display:block;margin-top:6px;font-size:13px;color:#55524d}.v-info dd a{text-decoration:none;font-weight:700}
.v-go{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:24px}
.v-go a{display:flex;flex-direction:column;align-items:center;justify-content:center;height:60px;border:1px solid var(--bk);text-decoration:none;font-weight:700;font-size:15px}
.v-go a small{font-size:10px;font-weight:400;opacity:.6;margin-top:2px}
.v-go a.pri{background:var(--bk);color:var(--iv)}
.v-end{background:var(--bk);color:var(--iv);padding:90px 20px 110px;text-align:left}
.v-end .t{font-size:clamp(30px,8.4vw,64px);font-weight:700;letter-spacing:-.04em;line-height:1.22}
.v-end .n{margin-top:26px;font-family:var(--mono);font-size:11px;letter-spacing:.24em;color:#9a958c}
.v-end .b{display:inline-flex;align-items:center;margin-top:30px;height:58px;padding:0 26px;background:var(--lime);color:#111;font-weight:700;font-size:16px;text-decoration:none}
footer{padding-bottom:110px}
@media (min-width:900px){
 .v-hero .in{padding:0 56px 96px;max-width:1240px;margin:0 auto}
 .v-hero .bg{object-position:50% 20%}
 .v-hero:after{background:linear-gradient(90deg,rgba(0,0,0,.85),rgba(0,0,0,.55) 40%,rgba(0,0,0,0) 70%)}
 .v-sec{padding:120px 56px}.v-sec>*{max-width:1128px;margin-left:auto;margin-right:auto}
 .v-sec h2{font-size:40px}
 .v-prog article{grid-template-columns:120px 1fr}.v-prog article>div{display:grid;grid-template-columns:1fr 1fr;column-gap:56px}
 .v-prog article .en,.v-prog article h3,.v-prog article .d{grid-column:1}.v-prog article .lh,.v-prog article ul,.v-prog article .v-more{grid-column:2}
 .v-prog article .lh{grid-row:1;margin-top:0}.v-prog article ul{grid-row:2/span 3}
 .v-why{display:grid;grid-template-columns:1fr 1fr;gap:56px;align-items:start}
 .v-steps{display:grid;grid-template-columns:repeat(4,1fr);border-top:1px solid #444}
 .v-steps li{grid-template-columns:1fr;padding:26px 24px 26px 0;border-bottom:0;border-right:1px solid #2c2c2c;margin-right:24px}
 .v-steps li:last-child{border-right:0}.v-steps span{grid-row:auto;margin-bottom:28px}
 .v-ts{grid-template-columns:repeat(5,1fr);gap:20px}
 .v-std{grid-template-columns:repeat(4,1fr);gap:12px}.v-grp{grid-column:1/-1;grid-template-columns:1fr 1fr 2fr}.v-grp p{grid-column:auto;align-self:end}
 .v-story{grid-template-columns:1.2fr 1fr;gap:56px}
 .rvs{display:grid;grid-template-columns:repeat(3,1fr);column-gap:40px}
 .v-gal{grid-template-columns:repeat(4,1fr);gap:12px}.v-gal figure:first-child{grid-column:span 2;grid-row:span 2}.v-gal figure:first-child img{aspect-ratio:auto;height:100%}
 .v-info{max-width:760px}.v-go{grid-template-columns:repeat(4,1fr);max-width:1128px}
 .v-end{padding:150px 56px 160px}.v-end>*{max-width:1128px;margin-left:auto;margin-right:auto;display:block}.v-end .b{display:inline-flex;margin-left:calc((100% - 1128px)/2)}
}
@media (min-width:900px) and (max-width:1240px){.v-end .b{margin-left:0}}
"""

v_html = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(V_TITLE)}</title>
<meta name="description" content="{e(V_DESC)}">
<meta name="keywords" content="시흥 보컬학원, 은행동 보컬학원, 시흥 보컬레슨, 시흥 성인 보컬학원, 실용음악 보컬 입시, 대야역 보컬">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(V_TITLE)}">
<meta property="og:description" content="{e(V_DESC)}">
<meta property="og:image" content="{SITE_URL}{V_HERO.replace('../', '')}">
<meta property="og:url" content="{V_URL}">
<meta property="og:locale" content="ko_KR">
{f'<link rel="canonical" href="{V_URL}">' if V_URL else ''}
<link rel="preload" as="image" href="{V_HERO}" fetchpriority="high">
<script type="application/ld+json">{json.dumps(V_LD, ensure_ascii=False)}</script>
<style>{SUB_CSS + REV_CSS + V_CSS + VT_CSS}</style>
</head>
<body>
<div class="wrap">
<header><a href="../">← ENOCH MUSIC ACADEMY</a><a href="#location">상담 →</a></header>
<nav class="switch"><a href="#program">과정</a><a href="#why">수업 방식</a><a href="#faculty">강사진</a><a href="#story">후기 · 합격</a><a href="#facility">공간</a><a href="#location">오시는 길</a></nav>
<main>
{sec01}{sec02}{sec03}{sec04}{sec05}{sec06}{sec07}{sec08}{sec09}{sec10}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>
</body>
</html>"""
os.makedirs(os.path.join(DIST, 'vocal'), exist_ok=True)
open(os.path.join(DIST, 'vocal', 'index.html'), 'w', encoding='utf-8').write(v_html)
print('vocal landing:', len(VT), 'teachers ·', len(V_REVS), 'reviews ·', len(v_key), 'key schools')

# ── AI 안내 파일(llms.txt)에 보컬 요약 추가 (2026-12-14) ──
_lp = os.path.join(DIST, 'llms.txt')
_l = open(_lp, encoding='utf-8').read()
if '## 보컬 레슨' not in _l:
    _vt = '\n'.join(f"- {t['nameKo']}({t['nameEn']}, {t['subject']}): " + ' / '.join(t['career'][:4]) for t in VT)
    _vp = '\n'.join(f"- {ko} ({en.title()}): {d} 내용: {', '.join(li)}" for _, en, ko, _, li, d, _ in PROGRAMS)
    _vr = '\n'.join(f'- {s}: {t}' for s, t in v_key)
    _vrv = '\n'.join('- "' + (r['text'] if len(r['text']) < 160 else r['text'][:157] + '…') + '" — ' + ' · '.join(x for x in (r.get('author'), rev_meta(r)) if x) for r in V_REVS)
    _sec = f"""## 보컬 레슨 (시흥 보컬학원 · 은행동 · 대야역)
- 페이지: [시흥 보컬학원 · 1:1 보컬레슨]({U}vocal/)
- 대상: 노래를 처음 배우는 성인 · 취미생부터 실용음악과 보컬 입시생, 전문 보컬 트레이닝까지. 모든 보컬 수업은 1:1 개인 레슨
- 수업 과정: 상담(목적 · 목표 확인, 체험수업은 네이버 플레이스 예약) → 목소리 파악(발성 · 음역 · 음정 · 리듬) → 1:1 레슨 → 피드백과 다음 목표 설정
- 함께 들을 수 있는 수업: 합주 · 화성학 · 미디작곡 단체 수업. 연습실 25개 매일 1시간 무료

### 보컬 과정
{_vp}

### 보컬 강사진
{_vt}

### 보컬 전공 합격 ({v_years[0]}–{v_years[-1]}학년도, 학원 게시 명단 기준)
{_vr}
- 그 밖에: {', '.join(_others)}

### 보컬 수강생 후기 (네이버 플레이스)
{_vrv}

"""
    _l = _l.replace('## 기본 정보', _sec + '## 기본 정보', 1)
    _l = _l.replace(f'- [보컬 레슨]({U}vocal/)', f'- [보컬 레슨]({U}vocal/): 시흥 보컬학원 페이지. 성인 취미 · 실용음악과 보컬 입시 · 전문 보컬 1:1 레슨, 보컬 강사진, 보컬 합격, 후기', 1)
    open(_lp, 'w', encoding='utf-8').write(_l)
