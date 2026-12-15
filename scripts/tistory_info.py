"""티스토리 글 아래에 붙이는 학원 정보 블록을 홈페이지와 같은 데이터에서 만든다.

    python3 scripts/tistory_info.py   → templates/tistory/academy_info.html · .md

원본: templates/brand.json (주소·전화·시간 등, 홈페이지·카드뉴스와 같은 파일)
      site/data/contact.json (홈페이지·상담·지도 링크)
학원 정보가 바뀌면 이 두 파일만 고치고 홈페이지 빌드와 이 스크립트를 다시 돌린다.
"""
import json, html, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent
B = json.loads((ROOT / 'templates/brand.json').read_text())
C = json.loads((ROOT / 'site/data/contact.json').read_text())
OUT = ROOT / 'templates/tistory'
OUT.mkdir(parents=True, exist_ok=True)

import ast
_LAND = ast.parse((ROOT / 'site/build_landing.py').read_text())
_V = {t.id: n.value for n in _LAND.body if isinstance(n, ast.Assign) for t in n.targets if isinstance(t, ast.Name)}
FAQ_COMMON = dict(ast.literal_eval(_V['FAQ_COMMON']))   # 홈페이지 FAQ 원문 그대로
FAQ_LATE = ast.literal_eval(_V['FAQ_LATE'])

# 왜 직접 와서 1:1로 배우는가 — ENOCH의 원칙(CLAUDE.md 2번) + 확인된 사실만. 새 문구는 원장님 확인 후 확정.
WHY_TITLE = '직접 만나서, 1:1로 배운다는 것'
WHY = [
    ('내 소리를 바깥에서 들어 주는 사람', '혼자 연습할 때 가장 어려운 건 내 소리를 객관적으로 듣는 일입니다. 같은 공간에서 선생님이 소리와 자세를 함께 듣고 보면, 지금 고칠 것 하나가 분명해져요.'),
    ('진도보다 이해를 먼저', '1:1 수업은 정해진 진도표보다 한 사람의 이해를 기준으로 움직입니다. 같은 곡도 사람마다 다르게 가르칠 수 있는 이유.'),
    ('기본은 건너뛰지 않습니다', '빨리 가고 싶은 마음이 들 때일수록, 다음 단계를 받쳐 줄 기본을 함께 다져 둡니다.'),
    ('레슨 밖의 시간까지', '수강생은 학원 연습실(25개)을 매일 1시간 무료로 쓸 수 있고, 악기가 없어도 학원 악기로 시작할 수 있어요.'),
]
QA = [
    ('학원에서 직접 1:1로 배우면 혼자 영상으로 배우는 것과 무엇이 다른가요?',
     '영상은 정해진 설명을 모두에게 똑같이 보여 줍니다. 1:1 레슨은 선생님이 지금 내 소리와 연주를 직접 듣고, 그 자리에서 다음 한 걸음을 정해요. 에녹실용음악학원은 입시 · 취미 · 성인 · 전문 모든 과정을 1:1로 진행합니다.'),
    ('성인도 배울 수 있나요? 나이 제한이 있나요?', FAQ_COMMON['성인도 배울 수 있나요? 나이 제한이 있나요?']),
    ('처음 배우는데 괜찮을까요?', '괜찮습니다. 누구나 기초부터 시작하는 취미관이 따로 있고, 1:1 레슨이라 지금 내 실력에서 내 속도로 시작해요.'),
    ('악기가 없어도 시작할 수 있나요?', '네, 악기가 없어도 시작할 수 있습니다. 수업에 필요한 악기는 학원에서 대여해 드려요.'),
    ('레슨은 한 번에 몇 분인가요?', FAQ_COMMON['레슨은 한 번에 몇 분인가요?']),
    FAQ_LATE,
    ('체험수업은 어떻게 예약하나요?', FAQ_COMMON['체험수업은 어떻게 예약하나요?']),
    ('상담은 어떻게 받나요?', FAQ_COMMON['상담은 어떻게 받나요?']),
]

KO = {'Vocal': '보컬', 'Guitar': '기타', 'Drum': '드럼', 'Bass': '베이스',
      'Piano': '피아노', 'MIDI': '미디', 'Composition': '작곡'}
subjects = ' · '.join(KO.get(s.strip(), s.strip()) for s in B['subjects'].split('·'))
site = C['siteUrl'].rstrip('/')

rows = [
    ('주소', B['address']),
    ('오시는 길', B['directions']),
    ('전화', B['phone']),
    ('운영시간', B['hours']),
    ('과목', subjects),
    ('수업', B['lessons']),
    ('예약', B['booking']['trial'] + ' / ' + B['booking']['visit']),
]
links = [('홈페이지', C['siteUrl']), ('네이버 플레이스 예약', C['naverPlace']),
         ('카카오톡 상담', C['kakao']), ('네이버 톡톡 상담', C['naverTalk']),
         ('네이버 지도', C['naverMap'])]
links = [(k, v) for k, v in links if v]

e = html.escape
T = 'style="margin:0 0 4px;font-size:12px;letter-spacing:.12em;color:#8a8a8a"'
why = ['<div style="border-top:1px solid #111;margin-top:48px;padding-top:20px;font-size:15px;line-height:1.8;color:#333">',
       f'<p {T}>WHY 1:1 LESSON</p>', f'<h3 style="margin:0 0 12px;font-size:20px;color:#111">{e(WHY_TITLE)}</h3>']
for k, v in WHY:
    why.append(f'<p style="margin:0 0 10px"><b style="color:#111">{e(k)}</b><br>{e(v)}</p>')
why += ['</div>', '<div style="margin-top:32px;font-size:15px;line-height:1.8;color:#333">',
        f'<p {T}>Q&amp;A</p>', '<h3 style="margin:0 0 12px;font-size:20px;color:#111">에녹실용음악학원 자주 묻는 질문</h3>']
for q, a_ in QA:
    why.append(f'<p style="margin:0 0 12px"><b style="color:#111">Q. {e(q)}</b><br>A. {e(a_)}</p>')
why.append('</div>')
ld = {"@context": "https://schema.org", "@type": "FAQPage",
      "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a_}} for q, a_ in QA]}
why.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')

h = ['<!-- 홈페이지와 같은 학원 정보. 직접 고치지 말고 scripts/tistory_info.py로 다시 만든다 -->',
     '<div style="border-top:1px solid #111;margin-top:48px;padding-top:20px;font-size:15px;line-height:1.8;color:#333">',
     f'<p style="margin:0 0 4px;font-size:12px;letter-spacing:.12em;color:#8a8a8a">{e(B["nameEn"])}</p>',
     f'<p style="margin:0 0 4px;font-size:18px;font-weight:700;color:#111">{e(B["name"])}</p>',
     f'<p style="margin:0 0 16px;color:#8a8a8a">{e(B["signature"])}</p>',
     '<table style="border-collapse:collapse;width:100%">']
for k, v in rows:
    val = f'<a href="tel:{B["phone"].replace(" ", "")}">{e(v)}</a>' if k == '전화' else e(v)
    h.append(f'<tr><th style="text-align:left;font-weight:600;padding:4px 16px 4px 0;white-space:nowrap;vertical-align:top;color:#111">{k}</th><td style="padding:4px 0">{val}</td></tr>')
h.append('</table>')
h.append('<p style="margin:16px 0 0">' + ' · '.join(f'<a href="{e(v)}" target="_blank" rel="noopener">{k}</a>' for k, v in links) + '</p>')
h.append('</div>')
(OUT / 'academy_info.html').write_text('\n'.join(why + h) + '\n')

m = ['---', '', f'### {WHY_TITLE}', ''] + [f'- **{k}** {v}' for k, v in WHY] + ['', '### 에녹실용음악학원 자주 묻는 질문', ''] + [f'**Q. {q}**  \nA. {a_}\n' for q, a_ in QA] + [f'---', '', f'**{B["name"]}** ({B["nameEn"]})', f'{B["signature"]}', '']
m += [f'- {k}: {v}' for k, v in rows]
m += ['', ' · '.join(f'[{k}]({v})' for k, v in links), '']
(OUT / 'academy_info.md').write_text('\n'.join(m))

# 티스토리 블로그 설정 > 블로그 소개 칸용 (홈페이지 설명과 같은 사실만)
intro = (f'{B["name"]}({B["nameEn"]})이 운영하는 음악 교육 블로그. 음악 이론·화성학, 악기 연주, '
         f'실용음악 입시, 녹음·음악 제작을 다룹니다. {B["address"]} · {B["phone"]} · {site}')
(OUT / 'blog_intro.txt').write_text(intro + '\n')
print('ok:', ', '.join(p.name for p in sorted(OUT.iterdir())))
