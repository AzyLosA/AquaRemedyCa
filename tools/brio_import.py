"""Import Brio products from briowater.com/products.json into tools/catalog/brio.json (one card per product family).
Facts only (model codes, numbers, sizes). Descriptions are written by us (CATS below), never copied.
    python3 tools/brio_import.py "New Site w:o pictures"          # data + photos
Needs network (briowater.com). The JSON it writes is committed, so build.py works offline.
"""
import json, re, sys, os, io, urllib.request
from collections import OrderedDict
from PIL import Image
H = 'https://briowater.com'
CHECKED = '2026-12-21'
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = sys.argv[1] if len(sys.argv) > 1 else None

def get(u):
    return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'Mozilla/5.0'}), timeout=90).read()

def txt(p):
    t = p.get('body_html') or ''
    t = re.sub(r'<(/tr|/li|/p|br)[^>]*>', '\n', t); t = re.sub(r'<[^>]+>', ' ', t)
    for a, b in (('&amp;', '&'), ('&quot;', '"'), ('&nbsp;', ' '), ('”', '"'), ('“', '"'), ('’', "'"), ('&#39;', "'")): t = t.replace(a, b)
    return re.sub(r'[ \t]+', ' ', t)

def facts(p):
    t = txt(p); f = {}
    m = re.search(r'(\d[\d,\.]*)\s?(GPH|GPM)\b', t)
    if m: f['flow'] = f'{m.group(1)} {m.group(2)}'
    m = re.search(r'up to (\d+) months? or ([\d,]+) gallons', t, re.I)
    if m: f['life'] = f'{m.group(1)} mo or {m.group(2)} gal'
    m = re.search(r'(\d+)\s?dB', t)
    if m: f['noise'] = f'{m.group(1)} dB or less'
    m = re.search(r'(\d+)\s?lb\.?\s+of ice per day', t, re.I) or re.search(r'produces up to (\d+) lb', t, re.I)
    if m: f['ice'] = f'{m.group(1)} lb per day'
    m = re.search(r'(\d+)\s?lb\.? (?:of )?(?:ice )?storage', t, re.I)
    if m: f['bin'] = f'{m.group(1)} lb'
    m = re.search(r'Specifications?:\s*([^\n]*)', t)
    if m and 'x' in m.group(1): f['size'] = m.group(1).strip()[:90]
    m = re.search(r'life expectancy:\s*([^,\n]+)', t, re.I)
    if m: f['lamp'] = m.group(1).strip()
    m = re.search(r'(\d/\d")\s*(?:MNPT|FNPT|NPT)', t)
    if m: f['ports'] = m.group(0)
    m = re.search(r'Compatible Filters?:\s*([A-Z0-9, ]+)', t)
    if m: f['filters'] = re.sub(r'\s*,\s*', ', ', m.group(1).strip())
    return f

def sku(p): return p['variants'][0].get('sku') or ''
def title(p): return re.sub(r'\s+', ' ', p['title'].replace('&amp;', '&')).strip()

# ---------- families ----------
def fam_key(p):
    ty, t = p['product_type'], title(p)
    if ty == 'Whole Home Filtration Systems':
        n = 1 if t.lower().startswith(('single', 'one')) else int(t[0])
        return ('whole-house', f'wh{n}')
    if ty == 'Undersink Filter Systems':
        if 'Instant Hot' in t: return None
        return ('under-sink-filters', 'pfas' if 'PFAS' in t else 'allinone')
    if ty == 'Faucets':
        return ('faucets', 'curvy' if t.startswith('Curvy') else 'classic' if t.startswith('Classic') else 'modern')
    if ty in ('Bottom Load', 'Top Load', 'Standup POU', 'Countertop POU', 'Icemaker Cooler'):
        m = re.search(r'\b(\d{3})i?\b|Moderna|Q\d\d|SIMPL', t)
        series = m.group(0) if m else 'x'
        if 'Moderna' in t and not re.search(r'\d{3}', t.replace('Moderna', '')): series = 'Moderna'
        if 'Moderna' in t and re.search(r'7[23]0', t): series = 'M' + re.search(r'7[23]0', t).group(0)
        if 'SIMPL' in t: series = 'SIMPL'
        cat = 'ice-machines' if ty == 'Icemaker Cooler' else 'dispensers'
        kind = {'Bottom Load': 'bottom', 'Top Load': 'top', 'Standup POU': 'stand', 'Countertop POU': 'counter', 'Icemaker Cooler': 'ice'}[ty]
        return (cat, f'{kind}-{series}')
    if ty in ('Ice Machine',): return ('ice-machines', 'monarch')
    if ty == 'Countertop Ice Machine': return ('ice-machines', 'nugget')
    if ty == 'UV-C Ultraviolet Light': return ('specialty', 'uv')
    return None

NAMES = {
 'wh1': 'Brio single-stage whole house filtration', 'wh2': 'Brio 2-stage whole house filtration', 'wh3': 'Brio 3-stage whole house filtration',
 'pfas': 'Brio premium under-sink filter, PFAS reduction', 'allinone': 'Brio high-capacity all-in-one under-sink filter',
 'modern': 'Brio Modern series faucet', 'classic': 'Brio Classic series faucet', 'curvy': 'Brio Curvy Classic series faucet',
 'monarch': 'Brio Monarch commercial ice machines', 'nugget': 'Brio 740i countertop nugget ice maker', 'uv': 'Brio UV-C ultraviolet lights',
}
KIND = {'bottom': 'bottom-load water dispenser', 'top': 'top-load water cooler', 'stand': 'bottleless floor-standing dispenser', 'counter': 'bottleless countertop dispenser', 'ice': 'ice and water dispenser'}

HOW = {
 'whole-house': "Water passes through the filters in the housings before it reaches your pipes. Each stage holds back a different kind of particle or taste, so the stages you pick depend on what is in your water. Cartridges are replaced on a schedule that depends on use.",
 'under-sink-filters': "A filter housing sits under the sink and treats the cold water going to one tap. It has no tank and no membrane, so it does not waste water the way reverse osmosis does.",
 'faucets': "A separate faucet on the sink dispenses the filtered water from your under-sink system. Pick the style and finish that matches your kitchen.",
 'dispensers': "A self-contained unit that gives hot, cold or room-temperature water at the push of a button. Bottle models use 5-gallon bottles. Bottleless models filter water from a line.",
 'ice-machines': "Makes ice from filtered water and holds it in a bin until you need it. Commercial machines are rated by pounds of ice per day and bin size.",
 'specialty': "Ultraviolet light inactivates microorganisms in water without chemicals. It is used after the filters, as a final step.",
}

def clean_label(t, kind):
    t = re.sub(r'^(Single Stage|2-Stage|3-Stage) Whole House Filtration System( With)?\s*[-–]?\s*', '', t)
    t = re.sub(r'^(Modern|Classic|Curvy Classic) Series Water Faucet\s*[-–]?\s*', '', t)
    return t.strip(' -') or t

def build():
    A = json.loads(get(f'{H}/products.json?limit=250&page=1')) ['products'] + json.loads(get(f'{H}/products.json?limit=250&page=2'))['products']
    ex = json.load(open(os.path.join(HERE, 'brio_catalog.json')))
    skip = set()
    for s in ex['sections']:
        for c in s['cards']:
            for u in (c.get('model_pages') or []) + [c['source_url']]: skip.add(u.rsplit('/', 1)[-1])
    fam = OrderedDict()
    for p in A:
        if p['handle'] in skip: continue
        k = fam_key(p)
        if k: fam.setdefault(k, []).append(p)
    out = []
    for (cat, key), ps in fam.items():
        kind, _, series = key.partition('-')
        if cat in ('dispensers', 'ice-machines') and kind in KIND:
            sl = {'M730': 'Moderna 730', 'M720': 'Moderna 720'}.get(series, series)
            name = f'Brio {sl} series {KIND[kind]}' if series[0].isdigit() or series.startswith('M') else f'Brio {series} {KIND[kind]}'
            if kind == 'counter' and series == 'x': name = 'Brio countertop dispenser'
        else:
            name = NAMES.get(key, key)
        ps.sort(key=lambda p: title(p))
        vs = []
        for p in ps:
            f = facts(p)
            vs.append({'model': sku(p), 'label': clean_label(title(p), key), 'facts': f, 'url': f'{H}/products/{p["handle"]}'})
        img = next((p['images'][0]['src'] for p in ps if p.get('images')), None)
        fid = re.sub(r'[^a-z0-9]+', '-', (cat + '-' + key).lower()).strip('-')
        out.append({'ord': {'wh1': 1, 'wh2': 2, 'wh3': 3}.get(key, 9), 'id': fid, 'brand': 'Brio', 'cat': cat, 'name': name, 'photo': 'prod-brio-' + fid, 'photo_src': img,
                    'how': HOW[cat], 'variants': vs, 'checked': CHECKED})
    # replacement filters: compact table
    flt = []
    for p in A:
        if p['product_type'] == 'Filters':
            flt.append({'model': sku(p), 'label': re.sub(r'quick connect', 'quick-fit', title(p), flags=re.I), 'url': f'{H}/products/{p["handle"]}'})
    flt.sort(key=lambda r: r['label'])
    return out, flt

if __name__ == '__main__':
    out, flt = build()
    json.dump({'checked': CHECKED, 'families': out, 'filters': flt}, open(os.path.join(HERE, 'catalog', 'brio.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(out), 'families', sum(len(f['variants']) for f in out), 'variants', len(flt), 'filters')
    for f in out: print(f['cat'], '|', f['name'], '|', len(f['variants']))
    if ROOT:
        for f in out:
            if not f['photo_src']: print('NO PHOTO', f['id']); continue
            dst = os.path.join(ROOT, 'images/opt', f['photo'] + '-800.webp')
            if os.path.exists(dst): continue
            im = Image.open(io.BytesIO(get(re.sub(r'^https://cdn\.shopify\.com/s/files/\d+/\d+/\d+/\d+/','https://briowater.com/cdn/shop/',f['photo_src']).split('?')[0] + '?width=1000'))).convert('RGBA')
            bg = Image.new('RGBA', im.size, (255, 255, 255, 255)); bg.alpha_composite(im); im = bg.convert('RGB')
            s = max(im.size); sq = Image.new('RGB', (s, s), (255, 255, 255)); sq.paste(im, ((s - im.width) // 2, (s - im.height) // 2))
            sq.resize((800, 800), Image.LANCZOS).save(dst, 'WEBP', quality=80, method=6)
        print('photos done')
