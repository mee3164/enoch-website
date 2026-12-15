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
(OUT / 'academy_info.html').write_text('\n'.join(h) + '\n')

m = [f'---', '', f'**{B["name"]}** ({B["nameEn"]})', f'{B["signature"]}', '']
m += [f'- {k}: {v}' for k, v in rows]
m += ['', ' · '.join(f'[{k}]({v})' for k, v in links), '']
(OUT / 'academy_info.md').write_text('\n'.join(m))

# 티스토리 블로그 설정 > 블로그 소개 칸용 (홈페이지 설명과 같은 사실만)
intro = (f'{B["name"]}({B["nameEn"]})이 운영하는 음악 교육 블로그. 음악 이론·화성학, 악기 연주, '
         f'실용음악 입시, 녹음·음악 제작을 다룹니다. {B["address"]} · {B["phone"]} · {site}')
(OUT / 'blog_intro.txt').write_text(intro + '\n')
print('ok:', ', '.join(p.name for p in sorted(OUT.iterdir())))
