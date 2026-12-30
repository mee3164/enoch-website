# 3장 최종: 원장님 툰(src/03_toon.png) + 칸 아래 라벨만 교체 (2026-12-30)
import os, re, base64, io
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
LABELS = [  # (가운데 x, 위 y, 글자)
    (312, 676, '겨울, 마음만 있던 기타'),
    (768, 676, '봄이 와도, 구경만'),
    (312, 1180, '겨울, 처음 잡은 기타'),
    (768, 1180, '봄에는, 끝까지 쳐 본 한 곡'),
]
def font_css(text):
    d = os.path.join(HERE, '../../templates/fonts/nanum-pen-script')
    src = open(os.path.join(d, '400.css')).read(); cps = {ord(c) for c in text}; out = []
    for block in re.findall(r'@font-face\s*\{[^}]*\}', src):
        f = re.search(r"url\(\./([^)]+\.woff2)\)", block).group(1)
        rng = re.search(r'unicode-range:\s*([^;]+);', block).group(1); hit = False
        for part in rng.split(','):
            a, _, b = part.strip()[2:].partition('-'); a = int(a, 16); b = int(b, 16) if b else a
            if any(a <= c <= b for c in cps): hit = True; break
        if hit:
            data = base64.b64encode(open(os.path.join(d, f), 'rb').read()).decode()
            out.append(re.sub(r"url\(\./[^)]+\)", f"url(data:font/woff2;base64,{data})", block))
    return '\n'.join(out)
im = Image.open(os.path.join(HERE, 'src/03_toon.png')).convert('RGB')
buf = io.BytesIO(); im.save(buf, 'JPEG', quality=93)
b = base64.b64encode(buf.getvalue()).decode()
bg = '#F2EDE5'
html = [f'<style>{font_css("".join(t for _,_,t in LABELS))}</style>',
        '<div style="position:absolute;left:0;top:0;width:1080px;height:1350px;z-index:50">',
        f'<img src="data:image/jpeg;base64,{b}" style="position:absolute;left:0;top:0;width:1080px;height:1350px">',
        f'<div style="position:absolute;left:96px;top:672px;width:888px;height:60px;background:{bg}"></div>',
        f'<div style="position:absolute;left:96px;top:1180px;width:888px;height:58px;background:{bg}"></div>',
        '<div style="position:absolute;left:96px;top:1230px;width:888px;height:1px;background:#111"></div>']
for x, y, t in LABELS:
    html.append(f'<div style="position:absolute;left:{x-230}px;top:{y-6}px;width:460px;text-align:center;font-family:\'Nanum Pen Script\';font-size:50px;line-height:1;color:#1E1B18">{t}</div>')
html.append('</div>')
open(os.path.join(HERE, 'fig_toon_final.html'), 'w').write(''.join(html))
print('fig_toon_final.html')
