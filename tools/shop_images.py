"""Download a product photo, flatten on white, pad to a square, save images/opt/<name>-800.webp and -1600.webp."""
import io, os, re, urllib.request
from PIL import Image

def host_url(src, host):
    """Shopify CDN urls are served from the shop's own domain too (https://<host>/cdn/shop/...)."""
    return re.sub(r'^https://cdn\.shopify\.com/s/files/\d+/\d+/\d+/\d+/', f'https://{host}/cdn/shop/', src).split('?')[0]

def save(src, host, name, root):
    d800 = os.path.join(root, 'images/opt', name + '-800.webp'); d1600 = os.path.join(root, 'images/opt', name + '-1600.webp')
    if os.path.exists(d800) and os.path.exists(d1600): return True
    try:
        raw = urllib.request.urlopen(urllib.request.Request(host_url(src, host) + '?width=1600', headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read()
    except Exception as e:
        print('  photo failed', name, e); return False
    im = Image.open(io.BytesIO(raw)).convert('RGBA')
    bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
    n = max(im.size); sq = Image.new('RGB', (n, n), (255, 255, 255)); sq.paste(im, ((n - im.width) // 2, (n - im.height) // 2))
    sq.resize((1600, 1600), Image.LANCZOS).save(d1600, 'WEBP', quality=74, method=6)
    sq.resize((800, 800), Image.LANCZOS).save(d800, 'WEBP', quality=80, method=6)
    return True
