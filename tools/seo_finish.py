"""Finish pass over every published page. Safe to run many times. Run after any build:
   python3 tools/seo_finish.py
Adds: favicon links, twitter card, missing og tags, image width/height, title without the brand suffix when it is too long."""
import glob, html, os, re
from PIL import Image
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'New Site w:o pictures')
SITE = 'https://aquaremedyca.com'
ICONS = '<link rel="icon" href="/favicon.ico" sizes="48x48"><link rel="icon" href="/assets/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">'
dims = {}
def size(src):
    if src not in dims:
        p = os.path.join(R, src.split('?')[0].lstrip('/'))
        dims[src] = Image.open(p).size if os.path.exists(p) and not p.endswith('.svg') else None
    return dims[src]
def img(m):
    t = m[0]
    s = re.search(r'\ssrc="(/[^"]+)"', t)
    if not s or re.search(r'\swidth="', t) or not size(s[1]): return t
    w, h = size(s[1])
    return t.replace('<img', f'<img width="{w}" height="{h}"', 1)
def main():
    n = 0
    for f in glob.glob(R + '/**/*.html', recursive=True):
        a = h = open(f, encoding='utf-8').read()
        t = re.search(r'<title>(.*?)</title>', h, re.S)
        title = html.unescape(t[1])
        if len(title) > 65 and title.endswith(' | AquaRemedy'):
            h = h.replace(t[0], '<title>' + html.escape(title[:-13], quote=False) + '</title>', 1)
        add = ''
        if 'rel="icon"' not in h: add += ICONS + '\n'
        if 'noindex' not in h:
            if 'og:image' not in h: add += f'<meta property="og:image" content="{SITE}/images/opt/p-stainless-front-1600.webp">\n'
            if 'og:title' not in h: add += re.sub(r'</?title>', '', f'<meta property="og:title" content="{html.escape(title)}">') + '\n'
            if 'og:site_name' not in h: add += '<meta property="og:site_name" content="AquaRemedy">\n'
            if 'twitter:card' not in h: add += '<meta name="twitter:card" content="summary_large_image">\n'
        if add: h = h.replace('</head>', add + '</head>', 1)
        h = re.sub(r'<img\b[^>]*>', img, h)
        if h != a: open(f, 'w', encoding='utf-8').write(h); n += 1
    print('finished', n, 'pages')
if __name__ == '__main__': main()
