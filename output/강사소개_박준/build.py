# 강사 소개 박준 (Vocal / Singer-Songwriter): 한상희 feed.html/story.html 스타일 → feed.html(4장), story.html(3장)
# python3 output/강사소개_박준/build.py && CHROMIUM_PATH=... node output/강사소개_박준/render.mjs
# 약력: 원장님이 보낸 목록 그대로 (2026-12-27). 문구는 바꾸지 않고 묶음만 나눔.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(HERE, '..', '강사소개_한상희')

EDU = ['호원대학교 실용음악과 <i>보컬 전공 졸업</i>', '<i>(현)</i> HISPLAN(히스플랜) 보컬 및 음악 활동']
ALBUM = ['싱글 앨범 「내게 남아있던」 발매', '싱글 앨범 「Rainy Day」 발매', '싱글 앨범 「낙엽」 발매', '워십메이커스 2집 「사랑한다 말하시네」 <i>참여</i>']
HIS = ['「나의 기도」 <i>작사 · 작곡 · 가창 · 보컬 디렉팅</i>', '「교회를 사랑하는 건」 <i>작사 · 작곡 · 가창 · 보컬 디렉팅</i>',
       '「The Wedding Plan 2026」 <i>작사 · 작곡 · 가창 · 보컬 디렉팅</i>', '「시편23편」 <i>작곡 · 가창 · 보컬 디렉팅</i>',
       '「The Summer Plan 2025」 <i>작사 · 작곡 참여</i>']
SESSION = ['현기대리부업활동 앨범 <i>피처링 · 편곡 · 기타 세션</i>', '가수 이용 「미안해 당신」 · 「영원히 사랑해요」 <i>편곡 · 기타 세션</i>',
           '가수 최성우 「보인다」 · 「하늘보다 먼」 <i>편곡 · 기타 세션 · 코러스</i>', '작사가 지예 리메이크 앨범 「She And Me」 <i>전곡 편곡 · 기타 세션</i>']
STAGE = ["'한밤의 프레이즈 X HISPLAN Campus Tour 2025' <i>참여</i>", '어반자카파 「Just A Feeling」 <i>뮤직비디오 참여</i>',
         '포스트맨 콘서트 <i>코러스 세션</i>', '제이투엠 콘서트 <i>코러스 세션</i>']


def sec(k, items, cls='k'):
    return f'<div class="sec"><span class="{cls}">{k}</span><ul>' + ''.join(f'<li>{x}</li>' for x in items) + '</ul></div>'


SIG = '나만의 진짜 소리를 찾는 곳'
# ---------- feed (블로그 이미지용) ----------
f = open(os.path.join(BASE, 'feed.html'), encoding='utf-8').read()
head = f[:f.index('</style>')]
head = head.replace('강사 소개 한상희 피드', '강사 소개 박준 피드').replace('한상희_01.jpg) 50% 28%', '박준_01.jpg) 40% 18%')
head += '\n#f2 .sec,#f3 .sec{padding:24px 0}\n#f2 .sec li,#f3 .sec li{font-size:24px;line-height:1.55}\n#f2 .sec,#f3 .sec{grid-template-columns:170px 1fr}\n'
info = ('<div class="info"><span>에녹실용음악학원 시흥점<br><span style="color:#9A958C">경기도 시흥시 은행로 157 2층</span></span>'
        '<span style="text-align:right;font-family:var(--mono)">031 315 3666<br><span style="color:#9A958C;font-family:P,sans-serif;font-size:19px">'
        'Vocal · Guitar · Drum · Bass · Piano · MIDI · 작곡</span></span></div>')
band = 'VOCAL — 박준 — SINGER-SONGWRITER — ENOCH TEACHERS — ' * 3
HD = '<div class="hd"><span>ENOCH MUSIC ACADEMY</span><span>ENOCH TEACHERS — VOCAL</span></div>'
feed = f'''</style></head><body>
<section class="s" id="f1">
  {HD}
  <div class="ph"></div>
  <div class="col">
    <div class="cell"><div class="k">Subject</div><div class="v">Vocal</div></div>
    <div class="cell"><div class="k">Lesson</div><div class="v">1:1</div></div>
    <div class="cell"><div class="k">Career</div><div class="t">호원대 실용음악과 보컬 전공<br>(현) HISPLAN 보컬<br>싱글 「낙엽」 외 발매</div></div>
  </div>
  <div class="en">PARK JUN</div>
  <div class="ko">박준<span>보컬 · 싱어송라이터</span></div>
  <div class="band"><span>{band}</span></div>
</section>
<section class="s" id="f2">
  {HD}
  <div class="nm">PARK JUN<small>박준</small></div>
  <div class="tbl">{sec("Education", EDU)}{sec("Album", ALBUM)}{sec("HISPLAN", HIS)}</div>
  <div class="ft"><span>강사 소개 — 박준</span><span>02 / 04</span></div>
</section>
<section class="s" id="f3">
  {HD}
  <div class="nm">PARK JUN<small>박준</small></div>
  <div class="tbl">{sec("Session", SESSION)}{sec("Stage", STAGE)}</div>
  <div class="ft"><span>강사 소개 — 박준</span><span>03 / 04</span></div>
</section>
<section class="s dark" id="f4">
  <div class="hd"><span>ENOCH MUSIC ACADEMY</span><span>THE ENOCH WAY</span></div>
  <div class="ghost">ENOCH</div>
  <div class="h">곡을 쓰고 부르는 사람에게,<br><em>1:1로.</em></div>
  <div class="p">같은 곡도, 사람마다 다르게 가르칩니다.<br>ENOCH 보컬 레슨은 입시 · 취미 · 성인 · 전문,<br>모든 과정이 <b>1:1</b>입니다.</div>
  {info}
  <div class="ft"><span>강사 소개 — 박준</span><span>04 / 04</span></div>
</section>
</body></html>
'''
open(os.path.join(HERE, 'feed.html'), 'w', encoding='utf-8').write(head + feed)

# ---------- story (1080×1920, 시안 R) ----------
s = open(os.path.join(BASE, 'story.html'), encoding='utf-8').read()
sh = s[:s.index('</style>')]
sh = sh.replace('강사 소개 한상희', '강사 소개 박준').replace('한상희_01.jpg', '박준_01.jpg').replace('background-position:55% 30%', 'background-position:38% 14%')
sh += '\n.dt .body{top:470px}\n.dt .sec{padding:34px 0;grid-template-columns:200px 1fr}\n.dt .sec li,#D2 .sec li{font-size:28px;line-height:1.62}\n.dt .sec{grid-template-columns:180px 1fr}\n'
TOP = '<div class="top"><span class="lab g">ENOCH TEACHERS — VOCAL</span><span class="lab g">CAREER</span></div>'
NM = '<div class="nm">PARK JUN<small>박준</small></div>'
BT = f'<div class="bt"><span><span class="lime">●</span>&nbsp; Vocal</span><span class="g">{SIG}</span></div>'
story = f'''</style></head><body>
<section class="s" id="R">
  <div class="top"><span class="lab g">ENOCH TEACHERS</span><span class="lab">VOCAL</span></div>
  <div class="side"><span></span><span class="lab g" style="writing-mode:vertical-rl;transform:rotate(180deg)">ENOCH MUSIC ACADEMY</span></div>
  <div class="ph"></div>
  <div class="en">PARK<br>JUN</div>
  <div class="ko g">박준</div>
  <div class="cv"><span class="lab g">CAREER</span>어반자카파 「Just A Feeling」 MV 참여<br>가수 이용 · 최성우 편곡 · 기타 세션<br>포스트맨 콘서트 코러스 세션<br>(현) HISPLAN 보컬 · 싱어송라이터<br>호원대 실용음악과 (보컬 전공)</div>
  <div class="bt"><span><span class="lime">●</span>&nbsp; Vocal</span><span class="g">1:1 Lesson</span><span class="g">{SIG}</span></div>
</section>
<section class="s dt" id="D">
  {TOP}{NM}
  <div class="body">{sec("EDUCATION", EDU, "lab g")}{sec("ALBUM", ALBUM, "lab g")}{sec("HISPLAN", HIS, "lab g")}</div>
  {BT}
</section>
<section class="s dt" id="D2">
  {TOP}{NM}
  <div class="body">{sec("SESSION", SESSION, "lab g")}{sec("STAGE", STAGE, "lab g")}</div>
  {BT}
</section>
</body></html>
'''
open(os.path.join(HERE, 'story.html'), 'w', encoding='utf-8').write(sh + story)
print('feed.html, story.html')
