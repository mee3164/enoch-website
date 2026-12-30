# 3장 툰 조각 (figure src) — 에녹이 크레용 손그림. python3 output/방학_한곡완성/toon.py → fig_toon.html
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '디어에녹_01_무대떨림'))
from mascot import mascot
import base64 as _b64
_CH = _b64.b64encode(open(os.path.join(HERE,'../../images/캐릭터/캐릭터_기본_01.png'),'rb').read()).decode()
def char(x, y, h=300, flip=False):
    w = h*439/1200
    t = f' transform="translate({2*x+w},0) scale(-1,1)"' if flip else ''
    return f'<image href="data:image/png;base64,{_CH}" x="{x}" y="{y}" width="{w:.0f}" height="{h}"{t}/>'


INK = '#2A2623'
def guitar(x, y, s=1, rot=0, case=False):
    body = ('<path d="M0 0 C -46 0 -58 40 -40 62 C -62 84 -56 140 0 140 C 56 140 62 84 40 62 C 58 40 46 0 0 0 Z" fill="#FFFDF7"/>'
            '<circle cx="0" cy="78" r="15"/><path d="M0 0 V -150"/><path d="M-10 -150 h 20 v -34 h -20 z" fill="#FFFDF7"/>'
            '<path d="M-22 112 h 44"/>')
    if case:
        body = '<path d="M-62 -196 Q 0 -214 62 -196 L 70 150 Q 0 168 -70 150 Z" fill="#E7E2D8"/>'
    return f'<g transform="translate({x},{y}) rotate({rot}) scale({s})" stroke="{INK}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" fill="none">{body}</g>'
def snow(x, y, r=14):
    return f'<g stroke="{INK}" stroke-width="3.5" stroke-linecap="round" opacity=".55"><path d="M{x-r} {y} h{2*r} M{x} {y-r} v{2*r} M{x-r*.7} {y-r*.7} l{1.4*r} {1.4*r} M{x+r*.7} {y-r*.7} l{-1.4*r} {1.4*r}"/></g>'
def flower(x, y):
    p = ''.join(f'<ellipse cx="{x}" cy="{y-16}" rx="9" ry="16" transform="rotate({a} {x} {y})" fill="#FFFDF7"/>' for a in range(0, 360, 72))
    return f'<g stroke="{INK}" stroke-width="3.5" stroke-linecap="round"><path d="M{x} {y} q -6 40 0 70" fill="none"/>{p}<circle cx="{x}" cy="{y}" r="7" fill="{INK}"/></g>'
def note(x, y, s=1):
    return f'<g transform="translate({x},{y}) scale({s})" fill="{INK}" stroke="{INK}" stroke-width="4" stroke-linecap="round"><ellipse cx="0" cy="0" rx="13" ry="10" transform="rotate(-20)"/><path d="M11 -4 V -52 q 16 8 18 26" fill="none"/></g>'
def dust(x, y):
    return f'<g stroke="{INK}" stroke-width="3" stroke-linecap="round" opacity=".5" fill="none"><path d="M{x} {y} q 8 -8 16 0 M{x+30} {y-14} q 8 -8 16 0 M{x+8} {y-30} q 8 -8 16 0"/></g>'
def bubble(x, y, w, text, tail='left'):
    tx = x + (40 if tail == 'left' else w - 40)
    return (f'<g stroke="{INK}" stroke-width="4" stroke-linejoin="round"><rect x="{x}" y="{y}" width="{w}" height="64" rx="32" fill="#FFFDF7"/>'
            f'<path d="M{tx-10} {y+62} l 6 26 l 16 -26" fill="#FFFDF7"/><path d="M{tx-12} {y+60} h 24" stroke="#FFFDF7" stroke-width="6"/></g>'
            f'<text x="{x+w/2}" y="{y+43}" text-anchor="middle" class="hw" font-size="46">{text}</text>')

W, H = 888, 900
cell_w, cell_h = 430, 360
def cell(cx, cy, content, label, blob, fig=''):
    return (f'<g transform="translate({cx},{cy})">'
            f'<ellipse cx="215" cy="170" rx="170" ry="120" fill="{blob}" filter="url(#blur)" opacity=".85"/>'
            f'<rect x="4" y="4" width="{cell_w-8}" height="{cell_h-8}" fill="none" stroke="{INK}" stroke-width="4" filter="url(#rough)"/>'
            f'<g filter="url(#rough)">{content}</g>{fig}'
            f'<text x="215" y="{cell_h+46}" text-anchor="middle" class="hw" font-size="54">{label}</text></g>')

# 위: 그냥 보낸 겨울
c1 = (guitar(340, 190, .6, 0, case=True) + dust(310, 120)
       + snow(200, 150) + snow(250, 210, 10) + snow(390, 320, 10)
      + bubble(150, 18, 250, '나중에 하지 뭐..'))
c2 = (guitar(340, 190, .6, 0, case=True) + dust(310, 120) + dust(340, 230)
       + flower(210, 260) + flower(400, 250)
      + bubble(150, 18, 190, '또 나중에..'))
# 아래: 한 곡을 시작한 겨울
c3 = (guitar(320, 200, .68, 18) + snow(220, 140) + snow(250, 300, 10)
      + bubble(138, 18, 280, '이번 겨울엔 해 볼래!'))
c4 = (guitar(250, 205, .66, -16) + note(330, 150) + note(372, 118, .8) + note(398, 200, .9) + flower(395, 280)
      + bubble(150, 18, 220, '끝까지 쳤다!'))
MIST, BUT = '#D9E1E8', '#D9E1E8'
svg = f'''<svg viewBox="0 0 {W} {H}" width="{W}" height="{H}" xmlns="http://www.w3.org/2000/svg">
<defs>
<filter id="rough" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency="0.035" numOctaves="2" seed="3" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="5"/>
</filter>
<filter id="blur" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="34"/></filter>
</defs>
<text x="0" y="40" class="hw" font-size="62" fill="{INK}">그냥 보낸 겨울</text>
{cell(0, 64, c1, '겨울, 케이스 속 기타', MIST, char(40, 50))}{cell(458, 64, c2, '봄이 와도, 그대로', MIST, char(40, 50))}
<text x="0" y="548" class="hw" font-size="62" fill="{INK}">한 곡을 시작한 겨울</text>
{cell(0, 572, c3, '겨울, 꺼낸 기타', MIST, char(40, 50))}{cell(458, 572, c4, '봄에는, 끝까지 쳐 본 한 곡', MIST, char(40, 50))}
</svg>'''
# 아래 셀 라벨이 꼬리말에 닿지 않게 viewBox 높이 조정
svg = svg.replace(f'viewBox="0 0 {W} {H}" width="{W}" height="{H}"', f'viewBox="0 0 {W} 996" width="{W}" height="996"')
import re, base64
def _font_css(text):
    src = open(os.path.join(HERE,'../../templates/fonts/nanum-pen-script/400.css')).read()
    out = []
    cps = {ord(c) for c in text}
    for block in re.findall(r'@font-face\s*\{[^}]*\}', src):
        f = re.search(r"url\(\./([^)]+\.woff2)\)", block).group(1)
        rng = re.search(r'unicode-range:\s*([^;]+);', block).group(1)
        hit = False
        for part in rng.split(','):
            part = part.strip()[2:]
            a, _, b = part.partition('-')
            a = int(a, 16); b = int(b, 16) if b else a
            if any(a <= c <= b for c in cps): hit = True; break
        if not hit: continue
        data = base64.b64encode(open(os.path.join(HERE,'../../templates/fonts/nanum-pen-script', f),'rb').read()).decode()
        out.append(re.sub(r"url\(\./[^)]+\)", f"url(data:font/woff2;base64,{data})", block))
    return "\n".join(out)
FONTCSS = _font_css(re.sub(r'<[^>]+>', '', svg))
css = '<style>' + FONTCSS + '''
.toon .hw { font-family: "Nanum Pen Script", cursive; fill: #2A2623; }
.toon svg { display:block; width:94%; height:auto; margin:0 auto; }
</style>'''
open(os.path.join(HERE, 'fig_toon.html'), 'w').write(css + '<div class="toon">' + svg + '</div>')
print('fig_toon.html')
