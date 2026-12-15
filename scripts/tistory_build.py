"""티스토리에 통째로 붙여 넣는 파일을 만든다.

    python3 scripts/tistory_build.py output/티스토리_01_다이아토닉코드

post.md의 "## 4. 티스토리 본문" ~ "## (본문 끝)" 부분을 HTML로 바꾸고
[이미지 n: 파일.png] 자리에 그림을, {학원 정보 블록...} 자리에 templates/tistory/academy_info.html을 넣는다.
맨 위에는 00_대표이미지.png를 넣는다 (티스토리는 본문 첫 이미지를 대표 이미지로 쓴다).

결과
- 붙여넣기.html : 브라우저로 열고 [본문 복사] → 티스토리 기본 모드에 붙여넣기 (그림 포함, base64)
- html모드.html  : 티스토리 HTML 모드용 소스 (그림은 base64)
"""
import sys, re, base64, html, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
D = (ROOT / sys.argv[1]).resolve()
subprocess.run([sys.executable, str(ROOT / 'scripts/tistory_info.py')], check=True, capture_output=True)
src = (D / 'post.md').read_text()
body = src.split('## 4. 티스토리 본문', 1)[1].split('\n', 1)[1].split('## (본문 끝)', 1)[0]
meta = {}
m = re.search(r'추천: \*\*(.+?)\*\*', src); meta['title'] = m.group(1) if m else ''
m = re.search(r'## 3\. 검색 설명문\n(.+?)\n', src); meta['desc'] = m.group(1).strip() if m else ''
m = re.search(r'- 태그: (.+)', src); meta['tags'] = m.group(1).strip() if m else ''
m = re.search(r'- 카테고리: (.+)', src); meta['cat'] = m.group(1).strip() if m else ''
alts = dict(re.findall(r'\[이미지 (\d)\][^\n]*?ALT: "([^"]+)"', src))
m = re.search(r'대표 이미지: `00_대표이미지\.png`.*?ALT: "([^"]+)"', src); thumb_alt = m.group(1) if m else meta['title']

def img(name, alt):
    b = base64.b64encode((D / name).read_bytes()).decode()
    return (f'<p style="text-align:center"><img src="data:image/png;base64,{b}" alt="{html.escape(alt)}" '
            f'style="max-width:100%;height:auto" /></p>')

def inline(t):
    t = html.escape(t, quote=False)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'\[([^\]]+)\]\((https?://[^)]+)\)', r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)
    return t

TD = 'border:1px solid #ccc;padding:8px 10px;text-align:center'
out, lines, i = [], body.strip('\n-').split('\n'), 0
out.append(img('00_대표이미지.png', thumb_alt))
while i < len(lines):
    ln = lines[i].rstrip()
    if not ln or ln.strip() == '---':
        i += 1; continue
    if ln.startswith('### '):
        out.append(f'<h3>{inline(ln[4:])}</h3>')
    elif ln.startswith('## '):
        out.append(f'<h2>{inline(ln[3:])}</h2>')
    elif ln.startswith('[이미지'):
        n, name = re.match(r'\[이미지 (\d): (.+?)\]', ln).groups()
        out.append(img(name, alts.get(n, meta['title'])))
    elif ln.startswith('{학원 정보 블록'):
        out.append((ROOT / 'templates/tistory/academy_info.html').read_text())
    elif ln.startswith('|'):
        rows = []
        while i < len(lines) and lines[i].startswith('|'):
            rows.append([c.strip() for c in lines[i].strip().strip('|').split('|')]); i += 1
        rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r)]
        t = ['<table style="border-collapse:collapse;width:100%;margin:16px 0">']
        for k, r in enumerate(rows):
            tag = 'th' if k == 0 else 'td'
            bg = 'background:#F1EDE4;' if k == 0 else ''
            t.append('<tr>' + ''.join(f'<{tag} style="{bg}{TD}">{inline(c)}</{tag}>' for c in r) + '</tr>')
        out.append('\n'.join(t) + '</table>'); continue
    elif ln.startswith('>'):
        q = []
        while i < len(lines) and lines[i].startswith('>'):
            q.append(inline(lines[i][1:].strip())); i += 1
        out.append('<blockquote style="border-left:3px solid #111;margin:16px 0;padding:6px 16px;color:#333">' + '<br>'.join(q) + '</blockquote>'); continue
    elif re.match(r'\d+\. ', ln):
        it = []
        while i < len(lines) and re.match(r'\d+\. ', lines[i]):
            it.append('<li>' + inline(re.sub(r'^\d+\. ', '', lines[i])) + '</li>'); i += 1
        out.append('<ol>' + ''.join(it) + '</ol>'); continue
    elif ln.startswith('- '):
        it = []
        while i < len(lines) and lines[i].startswith('- '):
            it.append('<li>' + inline(lines[i][2:]) + '</li>'); i += 1
        out.append('<ul>' + ''.join(it) + '</ul>'); continue
    else:
        out.append(f'<p>{inline(ln)}</p>')
    i += 1

post_html = '\n'.join(out)
(D / 'html모드.html').write_text(post_html + '\n')

e = html.escape
page = f'''<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{e(meta['title'])} — 티스토리 붙여넣기</title>
<style>body{{font-family:-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;max-width:820px;margin:0 auto;padding:24px;color:#111;line-height:1.8}}
.bar{{position:sticky;top:0;background:#111;color:#fff;padding:14px 18px;margin:0 -24px 24px;font-size:14px;z-index:9}}
.bar button{{font:inherit;font-weight:700;padding:8px 14px;margin:4px 6px 4px 0;border:0;background:#F1EDE4;cursor:pointer}}
.bar input{{width:100%;font:inherit;padding:6px;margin-top:4px;box-sizing:border-box}}
.bar small{{color:#bbb}} #msg{{color:#DCE2D3;font-weight:700}}</style></head><body>
<div class="bar">
 <div><b>1. 제목</b> <button onclick="cp('t')">제목 복사</button><input id="t" value="{e(meta['title'])}" readonly></div>
 <div style="margin-top:8px"><b>2. 본문</b>
  <button onclick="rich()">본문 복사 (기본 모드용, 그림 포함)</button>
  <button onclick="src()">HTML 소스 복사 (HTML 모드용)</button> <span id="msg"></span></div>
 <div style="margin-top:8px"><b>3. 태그</b> <button onclick="cp('g')">태그 복사</button><input id="g" value="{e(meta['tags'])}" readonly></div>
 <small>카테고리: {e(meta['cat'])} · 검색 설명(요약문): {e(meta['desc'])}</small>
</div>
<div id="post">
{post_html}
</div>
<script>
const msg=t=>{{document.getElementById('msg').textContent=t;setTimeout(()=>msg(''),2500)}};
function cp(id){{navigator.clipboard.writeText(document.getElementById(id).value).then(()=>msg('복사됨'))}}
async function rich(){{const h=document.getElementById('post').innerHTML;
 try{{await navigator.clipboard.write([new ClipboardItem({{'text/html':new Blob([h],{{type:'text/html'}}),'text/plain':new Blob([document.getElementById('post').innerText],{{type:'text/plain'}})}})]);msg('본문 복사됨 — 티스토리에 붙여넣기')}}
 catch(e){{const r=document.createRange();r.selectNodeContents(document.getElementById('post'));const s=getSelection();s.removeAllRanges();s.addRange(r);document.execCommand('copy');s.removeAllRanges();msg('본문 복사됨')}}}}
function src(){{navigator.clipboard.writeText(document.getElementById('post').innerHTML.trim()).then(()=>msg('HTML 소스 복사됨 — HTML 모드에 붙여넣기'))}}
</script></body></html>'''
(D / '붙여넣기.html').write_text(page)
(D / '발행정보.txt').write_text(
    f"제목: {meta['title']}\n카테고리: {meta['cat']}\n태그: {meta['tags']}\n"
    f"검색 설명: {meta['desc']}\n본문: 같은 폴더 html모드.html (티스토리 HTML 모드에 통째로)\n")
print('ok', D / '붙여넣기.html', f'{len(page)//1024} KB')
