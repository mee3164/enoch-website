# 합격자 페이지 → dist/results/index.html
# build.py 마지막에서 exec로 실행된다 (build.py · build_subjects.py의 변수 · 함수를 그대로 씀).
# 데이터: data/results_archive.json(연도별 명단, 이름 가운데 글자 ○). 첫 페이지 요약은 data/results.json
ARC = json.load(open(os.path.join(HERE, 'data/results_archive.json'), encoding='utf-8'))


def is_high(school):
    return '고등학교' in school


def stage_tag(st):
    if st in ('최종 합격', '1단계 합격'):
        return f'<i class="stg{" fin" if st == "최종 합격" else ""}">{e(st)}</i>'
    return ''


YEARS = sorted(({'year': y['year'], 'rows': y['items'], 'proofs': y.get('proofs')} for y in ARC['years']), key=lambda y: y['year'], reverse=True)


def count(rows):
    return sum(max(1, len(r['names'])) for r in rows)


ALL_ROWS = [r for y in YEARS for r in y['rows']]
N_TOTAL = count(ALL_ROWS)
N_SCHOOL = len({r['school'] for r in ALL_ROWS})
N_UNIV = len({r['school'] for r in ALL_ROWS if not is_high(r['school'])})
N_HIGH = len({r['school'] for r in ALL_ROWS if is_high(r['school'])})


def school_block(school, rows):
    lines = ''
    for r in rows:
        who = ' · '.join(e(n) for n in r['names'])
        note = f'<small>{e(r["note"])}</small>' if r['note'] else ''
        lines += (f'<li><span class="mj">{e(r["major"]) or "&nbsp;"}</span>'
                  f'<span class="nm">{who}{note}</span>{stage_tag(r["stage"])}</li>')
    return f'<div class="sch"><h4>{e(school)}</h4><ul>{lines}</ul></div>'


def group_html(title, rows):
    if not rows:
        return ''
    order, by = [], {}
    for r in rows:
        if r['school'] not in by:
            order.append(r['school'])
            by[r['school']] = []
        by[r['school']].append(r)
    return (f'<div class="grp"><p class="gt">{title}<span>{count(rows)}건 · {len(order)}곳</span></p>'
            f'<div class="schs">{"".join(school_block(s, by[s]) for s in order)}</div></div>')


from PIL import Image as _PI
os.makedirs(os.path.join(DIST, 'img'), exist_ok=True)


def proof_img(src):
    name = 'proof-' + __import__('hashlib').md5(src.encode()).hexdigest()[:10] + '.jpg'
    im = _PI.open(os.path.join(ROOT, src)).convert('RGB')
    im.thumbnail((720, 1000))
    im.save(os.path.join(DIST, 'img', name), quality=82)
    return 'img/' + name, im.size


def proofs_html(y):
    ps = y.get('proofs') or []
    if not ps:
        return ''
    figs = ''
    for p in ps:
        u, (w, h) = proof_img(p['file'])
        figs += f'<figure><img src="{u}" alt="{e(p["caption"])} 합격 통지서" loading="lazy" width="{w}" height="{h}"><figcaption>{e(p["caption"])}</figcaption></figure>'
    return f'<div class="proofs"><p class="gt">통지서 · PROOF<span>이름 · 수험번호 가림</span></p><div class="pf">{figs}</div></div>'


def year_html(y):
    uni = [r for r in y['rows'] if not is_high(r['school'])]
    high = [r for r in y['rows'] if is_high(r['school'])]
    return (f'<section class="sec yr" id="y{y["year"]}"><div class="yh"><p class="yy">{y["year"]}</p>'
            f'<p class="ys">{y["year"]}학년도 · 합격 {count(y["rows"])}건</p></div>'
            f'{proofs_html(y)}{group_html("대학교 · UNIVERSITY", uni)}{group_html("예술고등학교 · HIGH SCHOOL", high)}</section>')


R_CSS = SUB_CSS + """
.rstats{display:grid;grid-template-columns:repeat(3,1fr);border-top:1px solid var(--bk);margin-top:26px}
.rstats li{list-style:none;padding:14px 0 4px}
.rstats li+li{border-left:1px solid var(--ln);padding-left:12px}
.rstats b{display:block;font-size:34px;font-weight:700;letter-spacing:-.03em;line-height:1}
.rstats span{font-size:12px;color:var(--gy)}
.yh{display:flex;align-items:baseline;justify-content:space-between;border-bottom:2px solid var(--bk);padding-bottom:8px;margin-bottom:6px}
.yy{font-weight:700;font-size:64px;letter-spacing:-.04em;line-height:.9}
.ys{font-family:var(--mono);font-size:11px;letter-spacing:.12em;color:var(--gy)}
.grp{margin-top:22px}
.gt{display:flex;justify-content:space-between;font-family:var(--mono);font-size:11px;letter-spacing:.14em;color:var(--gy);padding:8px 0;border-bottom:1px solid var(--ln)}
.sch{padding:14px 0;border-bottom:1px solid var(--ln)}
.sch h4{font-size:18px;letter-spacing:-.02em;margin-bottom:8px}
.sch ul{list-style:none}
.sch li{display:grid;grid-template-columns:96px 1fr auto;gap:10px;align-items:baseline;padding:3px 0;font-size:14px}
.sch .mj{color:var(--gy);font-size:13px}
.sch .nm small{margin-left:8px;color:var(--gy);font-size:12px}
.stg{font-style:normal;font-size:11px;padding:2px 7px;border:1px solid var(--bk);white-space:nowrap}
.stg.fin{background:var(--bk);color:var(--iv)}
.proofs{margin-top:22px}.pf{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}.pf img{width:100%;height:auto;border:1px solid var(--ln);background:#fff}.pf figcaption{font-size:11px;color:var(--gy);margin-top:6px;line-height:1.5}
.rnote{font-size:12px;color:var(--gy);line-height:1.7;margin-top:18px}
.yr .yh{scroll-margin-top:110px}
@media (min-width:900px){
 .rstats b{font-size:56px}
 .schs{display:grid;grid-template-columns:1fr 1fr;column-gap:48px}
 .yy{font-size:96px}
}
"""


# 주요 학교 하이라이트 (원장님 지정 순서, 2026-12-13). 문구는 명단에서 자동 계산 — 비교 · 최상급 표현은 쓰지 않는다.
KEY_SCHOOLS = [('서울예술대학교', r'^서울예술대학교'), ('동아방송예술대학교', r'^동아방송예술대학교'), ('호원대학교', r'^호원대학교'),
               ('서경대학교', r'^서경대학교'), ('한양대학교', r'^한양대학교'), ('경희대학교', r'^경희대학교'), ('홍익대학교', r'^홍익대학교'),
               ('백석예술대학교', r'^백석예술대학교'), ('여주대학교', r'^여주대학교')]


def _span(ys):
    ys = sorted(int(y) for y in ys)
    out, i = [], 0
    while i < len(ys):
        j = i
        while j + 1 < len(ys) and ys[j + 1] == ys[j] + 1:
            j += 1
        out.append(str(ys[i]) if i == j else f'{ys[i]}–{ys[j]}')
        i = j + 1
    return ' · '.join(out)


def _run(ys):
    ys = sorted(int(y) for y in ys)
    best = cur = 1 if ys else 0
    for a, b in zip(ys, ys[1:]):
        cur = cur + 1 if b == a + 1 else 1
        best = max(best, cur)
    return best


def key_school(name, rx):
    import re as _r
    rows = [(y['year'], r) for y in YEARS for r in y['rows'] if _r.search(rx, r['school'])]
    passy = {y for y, r in rows if r['stage'] != '1단계 합격'}
    firsty = {y for y, r in rows if r['stage'] == '1단계 합격'} - passy
    fin = any(r['stage'] == '최종 합격' for _, r in rows)
    if not rows:
        return None
    if _run(passy) >= 3:
        head = f'{_run(passy)}년 연속 합격'
    elif fin:
        head = '최종 합격'
    elif len(firsty) > len(passy):
        head = f'1단계 합격 {len(firsty)}회' if _run(firsty) < 3 else f'1단계 합격 {_run(firsty)}년 연속'
    else:
        head = '합격'
    det = []
    if passy:
        det.append(f'합격 {_span(passy)}')
    if firsty:
        det.append(f'1단계 {_span(firsty)}')
    return {'name': name, 'head': head, 'detail': ' / '.join(det)}


KEYS = [k for k in (key_school(n, rx) for n, rx in KEY_SCHOOLS) if k]
KEY_HTML = ('<div class="keys">' + ''.join(
    f'<div class="key"><p class="kn">{e(k["name"])}</p><p class="kh">{e(k["head"])}</p><p class="kd">{e(k["detail"])}</p></div>'
    for k in KEYS) + '</div>')
KEY_CSS = """
.keys{display:grid;grid-template-columns:1fr 1fr;border-top:1px solid var(--bk);margin-top:22px}
.key{padding:14px 10px 14px 0;border-bottom:1px solid var(--ln)}
.key:nth-child(even){border-left:1px solid var(--ln);padding-left:12px}
.kn{font-size:16px;font-weight:700;letter-spacing:-.02em}
.kh{display:inline-block;margin-top:6px;background:var(--bk);color:var(--iv);font-size:12px;font-weight:600;padding:2px 8px}
.kd{margin-top:6px;font-family:var(--mono);font-size:11px;letter-spacing:.04em;color:var(--gy);line-height:1.5}
@media (min-width:900px){.keys{grid-template-columns:repeat(4,1fr)}.key:nth-child(n){border-left:1px solid var(--ln);padding-left:14px}.key:nth-child(4n+1){border-left:0;padding-left:0}.kn{font-size:19px}}
"""
R_CSS += KEY_CSS

yswitch = ''.join(f'<a href="#y{y["year"]}">{y["year"]}</a>' for y in YEARS)
r_url = (SITE_URL + 'results/') if SITE_URL else ''
r_title = '합격자 명단 | 에녹실용음악학원 시흥점 · 시흥 대야역 실용음악 입시'
r_desc = ('에녹실용음악학원 시흥점 연도별 합격자 명단. 서울예술대 · 동아방송예술대 · 호원대 · 서경대 · 한양대 · 경희대 · 홍익대 · 백석예술대 · 여주대 합격. '
          '1단계 합격과 최종 합격을 나눠 적습니다.')
ld_r = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
    {"@type": "ListItem", "position": 1, "name": "에녹실용음악학원", "item": SITE_URL or "../"},
    {"@type": "ListItem", "position": 2, "name": "합격자 명단", "item": r_url or "./"}]}
r_body = f"""<div class="wrap">
<header><a href="../">ENOCH MUSIC ACADEMY</a><a href="#contact">상담 →</a></header>
<nav class="switch">{yswitch}</nav>
<main>
<section class="sub-hero">
<p class="crumb"><a href="../">HOME</a> / RESULTS</p>
<p class="en">RESULTS</p>
<h1>합격은,<br>준비한 만큼 나옵니다.</h1>
<p class="lead">예술고등학교부터 실용음악 대학까지. 해마다 나온 합격을, 연도별로 모두 옮겨 둡니다.</p>
<ul class="rstats"><li><b>{N_TOTAL}+</b><span>합격 (명단 기준)</span></li><li><b>{N_UNIV}</b><span>대학교</span></li><li><b>{N_HIGH}</b><span>예술고등학교</span></li></ul>
<p class="gt" style="margin-top:28px">주요 학교 · KEY SCHOOLS<span>{YEARS[-1]['year']}–{YEARS[0]['year']}</span></p>
{KEY_HTML}
<p class="rnote">1단계 합격과 최종 합격은 나눠 적고, 포스터 · 통지서로 확인된 최종 합격만 검은 표시를 붙였습니다. 이름은 가운데 글자를 가립니다. 한 사람이 여러 학교에 합격하면 학교마다 적어요.</p>
<div class="hcta"><a class="pri" href="{TRIAL_URL}" target="_blank" rel="noopener">입시 상담 예약</a><a class="sec2" href="../admission/">입시 과정 보기</a></div>
</section>
{''.join(year_html(y) for y in YEARS)}
{sec_contact.replace(label('09', 'CONTACT'), label('', 'CONTACT'))}
</main>
{footer}
</div>
<div class="dock"><div class="ctas">{ctas}</div></div>"""
os.makedirs(os.path.join(DIST, 'results'), exist_ok=True)
r_canon = f'<link rel="canonical" href="{r_url}">' if r_url else ''
open(os.path.join(DIST, 'results', 'index.html'), 'w').write(f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(r_title)}</title>
<meta name="description" content="{e(r_desc)}">
<meta name="theme-color" content="#111111">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(r_title)}">
<meta property="og:description" content="{e(r_desc)}">
<meta property="og:image" content="{SITE_URL}{HERO}">
<meta property="og:locale" content="ko_KR">
{r_canon}
<script type="application/ld+json">{json.dumps(ld_r, ensure_ascii=False)}</script>
<style>{R_CSS}</style>
</head>
<body>
{rel(r_body)}
</body>
</html>""")
print('results page', N_TOTAL, 'entries,', N_SCHOOL, 'schools')
