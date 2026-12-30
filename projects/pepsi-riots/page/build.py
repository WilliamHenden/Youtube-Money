"""The owner's one page for the Pepsi video before approval: sample video, thumbnail ideas, script, Shorts.
Words come from ../brief.md, so run this again after any script change and republish to the same link (see brief.md).
  .venv/bin/python projects/pepsi-riots/page/build.py   ->  out/pepsi-riots-page/ (index.html, demo.mp4, pictures)"""
import html, pathlib, re, subprocess
ROOT = pathlib.Path(__file__).resolve().parents[3]; P = ROOT / 'projects/pepsi-riots'; OUT = ROOT / 'out/pepsi-riots-page'
OUT.mkdir(parents=True, exist_ok=True)
brief = (P / 'brief.md').read_text()
def part(a, b): return brief.split(a, 1)[1].split(b, 1)[0]
def inline(t):
    t = html.escape(t.strip(), quote=False)
    t = re.sub(r'\s*`\[beat\]`', ' <i>(pause)</i>', t); t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    return re.sub(r'\*(.+?)\*', r'<i>\1</i>', t)
names = {'Hook': 'The opening', 'Intro sting': None}
script = ''
for sec in part('## 3. Script draft 1', '\n## 4.').split('\n### ')[1:]:
    title, body = sec.split('\n', 1); title = names.get(title.strip(), title.strip())
    if title: script += f'<h3>{inline(title)}</h3>' + ''.join(f'<p>{inline(x)}</p>' for x in body.strip().split('\n\n'))
shorts = ''
for m in re.finditer(r'\*\*Short (\d): "(.+?)"\*\* \((about \d+ s)\)\. Hook words: "(.+?)"\n\n(.+?)\n', part('## 5. Shorts', '\n## 6.') + '\n'):
    n, t, d, hook, body = m.groups()
    shorts += f'<article><div class="hook">{inline(hook)}</div><h3>{inline(t)}</h3><small>{d.replace(" s", " seconds")}</small><p>{inline(body)}</p></article>'
other = ''.join(f'<p>{inline(x)}</p>' for x in brief.split('## 7. Two other openings', 1)[1].strip().split('\n\n'))
assert script.count('<h3>') == 11 and shorts.count('<article>') == 3
page = (pathlib.Path(__file__).parent / 'template.html').read_text().replace('{{script}}', script).replace('{{shorts}}', shorts).replace('{{other}}', other)
(OUT / 'index.html').write_text(page)
# smaller copy, for a phone
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', ROOT / 'out/pepsi-riots-demo.mp4', '-c:v', 'libx264', '-crf', '25', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '128k', '-movflags', '+faststart', OUT / 'demo.mp4'], check=True)
for n in ('idea-A-you-won', 'idea-B-hand', 'idea-C-800000'):
    subprocess.run(['convert', ROOT / f'out/pepsi-riots-thumbnails/{n}.jpg', '-resize', '960x', '-quality', '84', OUT / f'{n}.jpg'], check=True)
for n, t in (('poster', 7), ('caps', 22.6), ('days', 53.4), ('sheet', 57.6)):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', OUT / 'demo.mp4', '-frames:v', '1', '-q:v', '3', OUT / f'{n}.jpg'], check=True)
print(OUT)
