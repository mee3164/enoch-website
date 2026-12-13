# 수강생 후기 페이지 → dist/reviews/index.html + 첫 페이지 · 입시 페이지에 후기 몇 개
# build.py 마지막에서 build_admission.py 다음, build_llms.py 앞에 exec로 실행된다.
# 데이터: data/reviews.json (네이버 플레이스 방문자 리뷰를 옮긴 것, 작성자 아이디 없음)
from collections import Counter as _Counter

REV = json.load(open(os.path.join(HERE, 'data/reviews.json'), encoding='utf-8'))
REVS = REV['items']
TAGS = _Counter(t for r in REVS for t in r['tags']).most_common()
REV_PLACE = C.get('naverMap', '')


def rev_meta(r):
    bits = [b for b in (r['course'] and r['course'] + '반' if r['course'] in ('입시', '취미') else r['course'], r['subject']) if b]
    return ' · '.join(bits + ([r['date']] if r['date'] else []))


def rev_card(r):
    meta = rev_meta(r)
    tags = ''.join(f'<i>{e(t)}</i>' for t in r['tags'][:3])
    return (f'<figure class="rv"><blockquote>{e(r["text"])}</blockquote>'
            f'<figcaption>{(e(r.get("author")) + " · ") if r.get("author") else ""}{(e(meta) + " · ") if meta else ""}{e(REV["source"])}</figcaption>'
            f'{"<p class=rt>" + tags + "</p>" if tags else ""}</figure>')


REV_CSS = """
.rvs{border-top:1px solid var(--bk)}
.rv{padding:20px 0;border-bottom:1px solid var(--ln)}
.rv blockquote{font-size:16px;line-height:1.75;letter-spacing:-.01em}
.rv blockquote:before{content:"“";font-weight:700;margin-right:2px}
.rv blockquote:after{content:"”";font-weight:700;margin-left:2px}
.rv figcaption{margin-top:10px;font-family:var(--mono);font-size:11px;letter-spacing:.08em;color:var(--gy)}
.rt{margin-top:8px;display:flex;flex-wrap:wrap;gap:6px}
.rt i,.tagcloud i{font-style:normal;font-size:12px;border:1px solid var(--ln);padding:3px 8px;color:#333}
.tagcloud{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 6px}
.tagcloud i b{margin-left:6px;font-family:var(--mono);font-weight:400;color:var(--gy)}
@media (min-width:900px){.rvs.two{display:grid;grid-template-columns:1fr 1fr;column-gap:48px}.rv blockquote{font-size:17px}}
"""


def rev_group(title, rows):
    if not rows:
        return ''
    return f'<p class="gt" style="margin-top:26px">{title}<span>{len(rows)}개</span></p><div class="rvs two">{"".join(rev_card(r) for r in rows)}</div>'


rv_exam = [r for r in REVS if r['course'] == '입시']
rv_rest = [r for r in REVS if r['course'] != '입시']
tagcloud = ''.join(f'<i>{e(t)}<b>{n}</b></i>' for t, n in TAGS)
v_url = (SITE_URL + 'reviews/') if SITE_URL else ''
v_title = '수강생 후기 | 에녹실용음악학원 시흥점 · 시흥 실용음악학원 리뷰'
v_desc = (f'에녹실용음악학원 시흥점 수강생 후기 {len(REVS)}개 (네이버 플레이스 방문자 리뷰). '
          + ', '.join(t for t, _ in TAGS[:5]) + '.')
ld_v = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
    {"@type": "ListItem", "position": 2, "name": "수강생 후기", "item": v_url or "./"}]}
v_body = f"""<div class="wrap">
<header><a href="../">ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<nav class="switch"><a href="#exam">입시 후기</a><a href="#hobby">취미 · 성인 후기</a><a href="../results/">합격자 명단</a><a href="../admission/">입시 과정</a></nav>
<main>
<section class="sub-hero">
<p class="crumb"><a href="../">HOME</a> / REVIEWS</p>
<p class="en">REVIEWS</p>
<h1>수강생이 직접<br>남긴 말.</h1>
<p class="lead">네이버 플레이스 방문자 리뷰에서 옮겼습니다. 작성자 아이디는 네이버에 보이는 그대로 두고, 학원이 고친 문장은 없어요. 일부 긴 문장만 '…'로 줄였습니다.</p>
<p class="gt" style="margin-top:26px">자주 나온 말 · KEYWORDS<span>후기 {len(REVS)}개 기준</span></p>
<div class="tagcloud">{tagcloud}</div>
<div class="hcta"><a class="pri" href="{e(REV_PLACE)}" target="_blank" rel="noopener">네이버 플레이스에서 전체 후기 보기</a><a class="sec2" href="#contact">상담 예약</a></div>
</section>
<section id="exam" class="sec">{label('01', 'ADMISSION')}<h2>입시반 후기</h2>{rev_group('입시 · ADMISSION', rv_exam)}</section>
<section id="hobby" class="sec">{label('02', 'HOBBY · ADULT')}<h2>취미 · 성인 후기</h2>{rev_group('취미 · 성인 · HOBBY', rv_rest)}</section>
{sec_contact.replace(label('09', 'CONTACT'), label('03', 'CONTACT'))}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>"""
os.makedirs(os.path.join(DIST, 'reviews'), exist_ok=True)
v_canon = f'<link rel="canonical" href="{v_url}">' if v_url else ''
open(os.path.join(DIST, 'reviews', 'index.html'), 'w', encoding='utf-8').write(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(v_title)}</title>
<meta name="description" content="{e(v_desc)}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(v_title)}">
<meta property="og:description" content="{e(v_desc)}">
<meta property="og:image" content="{SITE_URL}{HERO}">
<meta property="og:locale" content="ko_KR">
{v_canon}
<script type="application/ld+json">{json.dumps(ld_v, ensure_ascii=False)}</script>
<style>{R_CSS + REV_CSS}</style>
</head>
<body>
{rel(v_body)}
</body>
</html>""")

# 첫 페이지: 합격 장 다음에 후기 3개 + 링크 / 입시 페이지: 입시 후기
PICK = [r for r in REVS if r['course'] == '입시'][:1] + [r for r in REVS if r['course'] == '취미' and len(r['text']) > 60][:2]
home_rev = (f'<section id="reviews" class="sec">{label("", "REVIEWS")}<h2>수강생이 직접<br>남긴 말.</h2>'
            f'<div class="tagcloud">{"".join(f"<i>{e(t)}<b>{n}</b></i>" for t, n in TAGS[:6])}</div>'
            f'<div class="rvs">{"".join(rev_card(r) for r in PICK)}</div>'
            f'<div class="hcta" style="grid-template-columns:1fr"><a class="pri" href="reviews/">수강생 후기 전체 보기 →</a></div></section>')
ip = os.path.join(DIST, 'index.html')
h = open(ip, encoding='utf-8').read()
if 'id="reviews"' not in h:
    h = h.replace('<section id="teachers"', home_rev + '\n<section id="teachers"', 1)
    h = h.replace('</style>', REV_CSS + '</style>', 1)
    h = h.replace('<a href="#result">RESULTS</a>', '<a href="#result">RESULTS</a><a href="reviews/">REVIEWS</a>', 1)
    open(ip, 'w', encoding='utf-8').write(h)
ap = os.path.join(DIST, 'admission', 'index.html')
h = open(ap, encoding='utf-8').read()
if 'class="rvs"' not in h:
    adm_rev = (f'<section id="exam-reviews" class="sec">{label("", "REVIEWS")}<h2>입시반 수강생의 말</h2>'
               f'<div class="rvs">{"".join(rev_card(r).replace("../", "") for r in rv_exam)}</div>'
               f'<div class="hcta" style="grid-template-columns:1fr"><a class="sec2" href="../reviews/">수강생 후기 전체 보기 →</a></div></section>')
    h = h.replace('<section id="faq"', adm_rev + '\n<section id="faq"', 1).replace('</style>', REV_CSS + '</style>', 1)
    open(ap, 'w', encoding='utf-8').write(h)
print('reviews page', len(REVS), 'reviews')
