# 클릭형 샘플 v3: 첫 화면(웅장한 진입) + 메뉴를 누르면 한 화면씩 열리는 구조 → v3.html
import json, os, html
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.join(H, '../..')
e = html.escape
T = json.load(open(os.path.join(R, 'site/data/teachers.json'), encoding='utf-8'))
order = ['Vocal', 'Guitar', 'Drum', 'Bass', 'Piano', 'Jazz', 'MIDI', '작곡']
T.sort(key=lambda t: next((i for i, k in enumerate(order) if t['subject'].startswith(k)), 9))
teach = ''.join(f'<figure class="tc"><img src="../../site/dist/img/t-{t["id"]}.jpg" alt="{e(t["nameKo"])}"><figcaption><b>{e(t["nameKo"])}</b><span>{e(t["subject"])}</span><i>{e(t["career"][0])}</i></figcaption></figure>' for t in T)
schools = ['서울예술대학교', '동아방송예술대학교', '호원대학교', '경희대학교', '한양대학교', '홍익대학교', '서경대학교', '백석예술대학교', '여주대학교', '서울실용음악고', '서울공연예술고', '한림연예예술고']
tick = ' · '.join(schools)
P = json.load(open(os.path.join(R, 'site/data/prices.json'), encoding='utf-8'))
price = ''.join(f'<p class="pg">{e(g["title"])}</p>' + ''.join(f'<div class="pr"><span>{e(r["name"])}<small>{e(r["extra"])}</small></span><b>{e(r["price"])}</b></div>' for r in g['rows']) for g in P['groups'])
RV = json.load(open(os.path.join(R, 'site/data/reviews.json'), encoding='utf-8'))['items']
revs = ''.join(f'<blockquote class="rq">{e(r["text"][:150] + ("…" if len(r["text"]) > 150 else ""))}<cite>{e(r.get("author") or "수강생")} · {e(r["course"] + "반" if r["course"] else "수강생")}</cite></blockquote>' for r in [x for x in RV if len(x['text']) > 60][:6])

MENU = [('admission', '입시', 'ADMISSION'), ('results', '합격 실적', 'RESULTS'), ('teachers', '강사진', 'TEACHERS'),
        ('price', '레슨비', 'TUITION'), ('space', '공간', 'SPACE'), ('reviews', '후기', 'REVIEWS'), ('visit', '오시는 길', 'VISIT')]
menu_tiles = ''.join(f'<a class="mt" href="#{k}"><span>0{i+1}</span><b>{ko}</b><i>{en}</i></a>' for i, (k, ko, en) in enumerate(MENU))

def panel(k, en, title, body, img=None):
    ph = f'<div class="pimg"><img src="{img}" alt=""></div>' if img else ''
    return f'<section class="panel" id="p-{k}" data-k="{k}"><header class="ph"><a href="#" class="back">← HOME</a><b>{en}</b></header>{ph}<div class="pin"><h2>{title}</h2>{body}</div></section>'

panels = ''.join([
 panel('admission', 'ADMISSION', '입시를 위한 공간을,<br>따로 둡니다.', '''<div class="facts"><div><b>130평</b><span>입시관 · 취미관과 분리</span></div><div><b>4곳</b><span>전공 · 성별 전용 스튜디오</span></div><div><b>1:1</b><span>전공 레슨 + 합주 · 화성학 · 미디</span></div><div><b>모의고사</b><span>주기적으로 진행</span></div></div>
<p class="lead">실용음악 예술고등학교와 예술대학 진학을 준비하는 공간입니다. 시험장에서도 연습한 만큼 연주할 수 있도록, 주기적으로 모의고사를 진행합니다.</p><a class="go" href="#results">합격 실적 보기 →</a>''', '../../images/공간/드럼스튜디오_01.jpg'),
 panel('results', 'RESULTS 2022–2027', '많이 찾는 학교에서,<br>해마다 이름이 나옵니다.', '''<ul class="ks"><li>서울예술대학교<i>최종 합격</i></li><li>동아방송예술대학교<i>최종 합격</i></li><li>호원대학교<i>5년 연속 합격</i></li><li>경희대학교<i>최종 합격</i></li><li>한양대학교<i>1단계 4년 연속</i></li><li>홍익대학교<i>1단계 4년 연속</i></li><li>서경대학교<i>1단계 4년 연속</i></li><li>백석예술대학교<i>4년 연속 합격</i></li><li>여주대학교<i>4년 연속 합격</i></li></ul><a class="go" href="#">연도별 명단 전체 →</a>'''),
 panel('teachers', 'TEACHERS', '20명이 넘는<br>파트별 강사진.', f'<div class="tg">{teach}</div>'),
 panel('price', 'TUITION', '레슨비를<br>숨기지 않습니다.', f'<p class="lead">월 4회 기준.</p><div class="pt">{price}</div>'),
 panel('space', 'SPACE', '처음부터 전공까지,<br>한 곳에서.', '''<div class="sg"><img src="../../images/공간/녹음부스_01.jpg" alt=""><img src="../../images/공간/메인_기타보컬_01.jpg" alt=""><img src="../../images/공간/기타피아노_01.jpg" alt=""><img src="../../images/공간/복도_02.jpg" alt=""></div><p class="lead">취미관 70평 · 입시관 130평. 연습실 25개는 수강생이면 매일 1시간 무료.</p>'''),
 panel('reviews', 'REVIEWS', '수강생이 직접<br>남긴 말.', f'<div class="rvs">{revs}</div>'),
 panel('visit', 'VISIT', '대야역 도보 10분.', '''<div class="pt"><div class="pr"><span>주소</span><b>경기도 시흥시 은행로 157 2층</b></div><div class="pr"><span>전화</span><b>031 315 3666</b></div><div class="pr"><span>운영</span><b>평일 13–22시 · 토 10–18시</b></div><div class="pr"><span>오시는 길</span><b>성원아파트 정류장 앞</b></div></div><a class="go" href="#">체험수업 예약 →</a>'''),
])

out = open(os.path.join(H, 'v3_template.html'), encoding='utf-8').read()
out = out.replace('{{MENU}}', menu_tiles).replace('{{PANELS}}', panels).replace('{{TICK}}', e(tick))
open(os.path.join(H, 'v3.html'), 'w', encoding='utf-8').write(out)
print('v3.html')
