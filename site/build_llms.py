# AI 안내 파일 → dist/llms.txt (llmstxt.org 형식) + 합격자 페이지 구조화 데이터 보강
# build.py 마지막에서 build_admission.py 다음에 exec로 실행된다. 내용은 brand.json · prices.json · 합격 명단에서 자동으로 만든다.
U = SITE_URL or '/'


def y_summary(y):
    rows = y['rows']
    fin = sorted({r['school'] for r in rows if r['stage'] == '최종 합격'})
    allp = sorted({r['school'] for r in rows if r['stage'] != '1단계 합격'})
    first = sorted({r['school'] for r in rows if r['stage'] == '1단계 합격'} - set(allp))
    s = f"- {y['year']}학년도: 합격 {count(rows)}건"
    if allp:
        s += ' — ' + ', '.join(allp)
    if first:
        s += ' / 1단계 합격: ' + ', '.join(first)
    return s


price_lines = '\n'.join(f"- {r['name']}{(' (' + r['extra'] + ')') if r['extra'] else ''}: {r['price']}" for g in PRICE['groups'] for r in g['rows'])
subj_lines = ', '.join(f'{SUBJ_KO[s]}({s})' for s in subjects)
llms = f"""# {B['name']} ({B['nameEn']})

> 경기도 시흥시 대야역 인근 실용음악 입시 · 취미 학원. 서울예술대학교 · 동아방송예술대학교 최종 합격생을 배출했고, 호원대학교는 2022–2026학년도 5년 연속 합격했습니다. 서경대 · 한양대 · 경희대 · 홍익대(1단계 · 최종), 백석예술대 · 여주대 합격도 해마다 이어집니다. 취미관(70평)과 입시관(130평)을 나눠 운영합니다. 시그니처: "{B['signature']}"

## 주요 학교 합격 (입시생이 많이 찾는 실용음악 학교)
{chr(10).join(f'- {k["name"]}: {k["head"]} ({k["detail"]})' for k in KEYS)}

## 수강생 후기 (네이버 플레이스 방문자 리뷰 {len(REVS)}개 기준)
- 자주 나온 말: {', '.join(f'{t}({n})' for t, n in TAGS[:8])}
{chr(10).join('- "' + (r['text'] if len(r['text']) < 140 else r['text'][:137] + '…') + '" — ' + ' · '.join(x for x in (r.get('author'), rev_meta(r)) if x) or '수강생' for r in REVS if len(r['text']) > 40)}
- 전체 후기: [수강생 후기]({U}reviews/) · [네이버 플레이스]({REV_PLACE})

## 기본 정보
- 주소: {B['address']}
- 전화: {B['phone']}
- 운영시간: {B['hours']}
- 오시는 길: {B['directions']}
- 과목: {subj_lines}
- 과정: 입시 · 취미 · 성인 · 전문. 모든 과정 1:1 개인 레슨 + 합주 · 화성학 · 미디작곡 단체 수업
- 규모: 강사 20명 이상, 취미관 70평 · 입시관 130평 (캠퍼스 분리 운영)
- 연습실: 학원 안 연습실 25개, 수강생은 매일 1시간 무료. 이와 별도로 전공 · 성별로 나눈 프리미엄 개인 연습실 4곳을 따로 운영 (입시반 위주, 전문적으로 연습하고 싶은 분에 한해 신청). 녹음 스튜디오 THE ENOCH STUDIO도 따로 운영. 학원 안 스튜디오에서 앨범 작업과 보컬 녹음까지 하는 프로페셔널반 운영
- 입시: 시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다
- 체험수업: 네이버 플레이스에서 예약 / 방문 상담: 네이버 톡톡 · 카카오톡 채널 · 전화

## 교육 원칙
- 진도보다 이해를 먼저 봅니다. (Understanding before progress.)
- 같은 곡도, 사람마다 다르게 가르칩니다. (The same song, taught differently to each person.)
- 기본은 건너뛰지 않습니다. (We don't skip the basics.)

## 레슨비 ({PRICE['basis']})
{price_lines}

## 합격 실적 (학원 게시 명단 기준, 이름 비공개)
{chr(10).join(y_summary(y) for y in YEARS)}

## 페이지
- [홈]({U}): 학원 소개, 새 소식, 자주 묻는 질문
- [강사진]({U}teachers/): 과목별 강사 약력
- [레슨 · 레슨비]({U}lesson/): 과정, 1:1 · 단체 수업, 레슨비 전체
- [공간]({U}space/): 취미관 · 입시관 · 연습실
- [오시는 길]({U}visit/): 주소, 운영시간, 자주 묻는 질문, 상담
- [실용음악 입시]({U}admission/): 입시관, 전용 스튜디오, 전공별 합격 학교, 입시 자주 묻는 질문
- [수강생 후기]({U}reviews/): 네이버 플레이스 방문자 리뷰 모음 (입시반 · 취미 · 성인)
- [에녹 블로그 (티스토리)](https://enochmusic.tistory.com/): 입시 가이드 · 처음 배우는 사람 Q&A · 과목 이야기
- [합격자 명단]({U}results/): {YEAR_SPAN}학년도 연도별 · 학교별 · 전공별 합격 명단
{chr(10).join(f'- [{SUBJ_KO[s]} 레슨]({U}{SLUG[s]}/)' for s in subjects)}
"""
open(os.path.join(DIST, 'llms.txt'), 'w', encoding='utf-8').write(llms)

# 합격자 페이지: 연도별 합격 학교를 ItemList 구조화 데이터로 추가
ld_res = {"@context": "https://schema.org", "@type": "ItemList", "name": f"{B['name']} 연도별 합격 실적 ({YEAR_SPAN})",
          "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f"{y['year']}학년도 합격 {count(y['rows'])}건",
                               "description": y_summary(y)[2:]} for i, y in enumerate(YEARS)]}
rp = os.path.join(DIST, 'results', 'index.html')
html_r = open(rp, encoding='utf-8').read()
if '"ItemList"' not in html_r:
    html_r = html_r.replace('<style>', f'<script type="application/ld+json">{json.dumps(ld_res, ensure_ascii=False)}</script>\n<style>', 1)
    open(rp, 'w', encoding='utf-8').write(html_r)
# 첫 페이지 합격 장에도 주요 학교 하이라이트
ip = os.path.join(DIST, 'index.html')
h = open(ip, encoding='utf-8').read()
if 'class="keys"' not in h:
    h = h.replace('<div class="years">', KEY_HTML + '<div class="years">', 1).replace('</style>', KEY_CSS + '.keys{margin-bottom:22px}</style>', 1)
    open(ip, 'w', encoding='utf-8').write(h)
print('llms.txt', len(llms), 'chars')
