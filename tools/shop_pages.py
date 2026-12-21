"""Equipment shop pages: hub (/equipment/), category pages (/equipment/catalog/<cat>) and brand pages (/equipment/catalog/brand-<brand>).
Data: tools/catalog/{brio,csi,drop}.json (families) + tools/brio_catalog.json (the 8 detailed Brio cards on /equipment/brio-drinking-water).
Called from build.py. No prices, no cart: the site is a catalog; AquaRemedy helps choose after a water test."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://aquaremedyca.com"

CATS = [
 ('softeners', 'Water softeners', 'Salt-based systems for hard water: less scale on fixtures, glass and appliances, and less soap used.'),
 ('whole-house', 'Whole house filtration', 'Treats the water where it enters the home, so every tap gets it. Sized to your flow and your water.'),
 ('specialty', 'Well water and specialty treatment', 'Iron, sulfur, nitrate, arsenic, radon and microorganisms. Chosen from a lab test of the water.'),
 ('ro', 'Reverse osmosis and drinking water', 'Under-sink systems for the kitchen tap: tankless and tank-style reverse osmosis, and point-of-use filters.'),
 ('under-sink-filters', 'Under-sink filters', 'Single-housing filters for one tap, including PFAS-reduction models. No membrane and no drain line.'),
 ('faucets', 'Faucets and instant hot water', 'Faucets for filtered water, smart faucets and instant hot water units.'),
 ('dispensers', 'Water dispensers and coolers', 'Hot, cold and room-temperature water for homes and offices: bottle and bottleless, floor and countertop.'),
 ('ice-machines', 'Ice machines and ice dispensers', 'Commercial ice machines with storage bins, a countertop nugget ice maker and water dispensers with ice.'),
 ('leak-protection', 'Leak protection and smart controls', 'Leak sensors, shutoff valves, hubs and pump controllers that watch the water system and alert you.'),
 ('filters', 'Replacement filters', 'Brio replacement cartridges and membranes by model. Check the model of your unit first.'),
]
CAT = {c[0]: c for c in CATS}
CATNOTE = {
 'softeners': 'How a softener works: hard water passes through a tank of resin beads that trade calcium and magnesium for sodium. The valve cleans the resin with salt brine on a schedule set by the meter. Pick the size from your hardness and daily water use.',
 'whole-house': 'How backwashing filters work: water passes through a tank of media that holds back what you want out, and the valve backwashes the media on a schedule. No salt is used. Cartridge filters use replaceable cartridges instead.',
}
BRANDS = [('Brio', 'brio', 'Authorized dealer. Drinking water, whole house, dispensers and ice.'), ('Chandler Systems', 'chandler-systems', 'CSI softeners, filters, UV and well water systems.'), ('DROP', 'drop', 'Smart water softeners, filters and leak protection.')]
LABELS = {'flow': 'Flow', 'life': 'Filter life', 'noise': 'Noise', 'ice': 'Ice per day', 'bin': 'Storage', 'size': 'Size', 'lamp': 'Lamp life', 'ports': 'Ports', 'filters': 'Cartridges'}
PHOTO_ICONS = {
 'softener': '<rect x="38" y="14" width="44" height="78" rx="12"/><path d="M38 40h44"/><rect x="20" y="76" width="30" height="22" rx="4" transform="translate(52 0)"/><rect x="14" y="70" width="26" height="28" rx="4"/>',
 'filter': '<rect x="40" y="16" width="40" height="82" rx="12"/><path d="M40 38h40M52 16v-6h16v6"/><path d="M52 62h16M52 74h16"/>',
 'uv': '<rect x="54" y="8" width="12" height="104" rx="6"/><path d="M36 30l-10-6M36 60H22M36 90l-10 6M84 30l10-6M84 60h14M84 90l10 6"/>',
 'ro': '<rect x="34" y="30" width="52" height="68" rx="8"/><path d="M44 20h32M60 20v10M48 50h24M48 64h24M48 78h24"/>',
 'valve': '<rect x="20" y="52" width="80" height="18" rx="6"/><rect x="48" y="26" width="24" height="26" rx="6"/><path d="M60 26v-10M48 16h24"/>',
 'drop': '<path d="M60 14C44 40 34 54 34 72a26 26 0 0 0 52 0C86 54 76 40 60 14z"/>',
 'hub': '<rect x="26" y="40" width="68" height="40" rx="10"/><circle cx="60" cy="60" r="8"/><path d="M40 30c12-12 28-12 40 0M30 20c18-18 42-18 60 0"/>',
 'pump': '<rect x="26" y="44" width="50" height="34" rx="8"/><path d="M76 61h20M96 52v18M36 44V30h30v14"/><circle cx="51" cy="61" r="8"/>',
}

def icon(name):
    return (f'<svg viewBox="0 0 120 120" width="120" height="120" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
            f'{PHOTO_ICONS.get(name, PHOTO_ICONS["filter"])}</svg>')

def load():
    fams = []
    for b in ('brio', 'csi', 'drop'):
        d = json.load(open(os.path.join(HERE, 'catalog', b + '.json')))
        for f in d['families']:
            f.setdefault('checked', d['checked'])
        fams += d['families']
        if b == 'brio': filters = d['filters']; fchecked = d['checked']
    ex = json.load(open(os.path.join(HERE, 'brio_catalog.json')))
    detail = {}
    for s in ex['sections']:
        for c in s['cards']: detail[c['id']] = c
    # the 8 detailed Brio cards (full specifications on /equipment/brio-drinking-water)
    link = {'aquus': 'ro', 'simpl': 'ro', 'g10u': 'ro', 'g20u': 'ro', 'alkafuse': 'under-sink-filters', 'smart-faucet': 'faucets', 'hot-dial': 'faucets', 'hot-digital': 'faucets'}
    for cid, cat in link.items():
        c = detail[cid]
        fams.append({'id': 'detail-' + cid, 'brand': 'Brio', 'cat': cat, 'name': c['name'], 'photo': c['photo'], 'photo_alt': c['photo_alt'], 'how': c['how'],
                     'models': c['variants'], 'href': '/equipment/brio-drinking-water#' + cid, 'facts': [c['specs'][i] for i in c['card_rows']], 'checked': ex['checked']})
    return fams, filters, fchecked, ex['checked']

def mdy(d):
    y, m, dd = d.split('-'); return f'{m}/{dd}/{y}'

# ------------------------------------------------------------------ CSS
BASE_CSS = open(os.path.join(HERE, 'shop.css')).read()

def side(esc, counts, active=None, brand=None):
    cats = ''.join(f'<li><a href="/equipment/catalog/{c[0]}"' + (' aria-current="page"' if active == c[0] else '') + f'>{esc(c[1])}<span class="cnt">{counts.get(c[0], 0)}</span></a></li>' for c in CATS)
    brs = ''.join(f'<li><a href="/equipment/catalog/brand-{s}"' + (' aria-current="page"' if brand == s else '') + f'>{esc(n)}</a></li>' for n, s, _ in BRANDS)
    return (f'<aside class="side" aria-label="Catalog menu"><nav aria-label="Categories"><h2>Categories</h2><ul>{cats}</ul></nav>'
            f'<nav aria-label="Brands"><h2>Brands</h2><ul>{brs}</ul></nav>'
            f'<p class="note">Not sure what fits? Ask us which system fits your water.</p></aside>')

def shell(HEADER, FOOTER, esc, BOOK, *, title, desc, url, crumbs, h1, lead, body, sidebar, ld, og_img=None):
    crumb_html = ' / '.join(f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in crumbs)
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": (SITE + u) if u else url} for i, (t, u) in enumerate(crumbs)]}
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in ld + [bc])
    img = f'<meta property="og:image" content="{SITE}/images/opt/{og_img}-800.webp">\n' if og_img else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
{img}<link rel="stylesheet" href="/assets/site.css?v=8">
<style>{BASE_CSS}</style>
{ldh}</head>
<body>
{HEADER}
<main id="main">
<div class="shop">
  <p class="crumbs">{crumb_html}</p>
  <h1>{esc(h1)}</h1>
  <p class="lead">{esc(lead)}</p>
  <p style="margin-top:24px"><a class="btn btn-primary" href="{BOOK}">Book a water test</a></p>
  <div class="shopgrid">
    {sidebar}
    <div class="shopmain">
      {body}
      <p class="legal">Brio is a trademark of its owner. AquaRemedy is an authorized Brio dealer. Chandler Systems, CSI and DROP are trademarks of their owners.</p>
    </div>
  </div>
</div>
<section class="closing tint">
  <div class="wrap">
    <div><h2>Start with a water test.</h2><p class="lead">We measure your water at home and help you choose what the numbers call for.</p></div>
    <div class="ctas"><a class="btn btn-primary" href="{BOOK}">Book a water test</a><a class="btn btn-quiet" href="tel:+18186582558">Call (818) 658-2558</a></div>
  </div>
</section>
</main>
{FOOTER}
<script>{JS}</script>
</body>
</html>
'''

JS = """(function(){var q=document.getElementById('q');if(!q)return;var rows=[].slice.call(document.querySelectorAll('[data-s]')),chips=[].slice.call(document.querySelectorAll('.chip')),brand='',n=document.getElementById('shown');
function run(){var t=q.value.toLowerCase().trim(),c=0;rows.forEach(function(r){var ok=(!brand||r.getAttribute('data-b')===brand)&&(!t||r.getAttribute('data-s').indexOf(t)>-1);r.hidden=!ok;if(ok)c++});
if(n)n.textContent=c+' shown';document.querySelectorAll('.catblock').forEach(function(b){b.hidden=!b.querySelector('[data-s]:not([hidden])')})}
q.addEventListener('input',run);chips.forEach(function(b){b.addEventListener('click',function(){brand=b.getAttribute('data-b');chips.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});run()})});})();"""

# ------------------------------------------------------------------ rows
def img_tag(f, esc, alt='', lazy=True):
    l = ' loading="lazy"' if lazy else ''
    return f'<img src="/images/opt/{f["photo"]}-800.webp" width="800" height="800" alt="{esc(alt)}"{l}>'

def photo_block(f, esc, lazy=True):
    if f.get('photo'):
        return f'<div class="pph">{img_tag(f, esc, f.get("photo_alt") or f["name"], lazy)}</div>'
    return f'<div class="pph ic" aria-hidden="true">{icon(f.get("icon"))}</div>'

def variants_table(f, esc):
    vs = f['variants']
    keys = []
    for v in vs:
        for k in v['facts']:
            if k not in keys: keys.append(k)
    has_label = any(v['label'] for v in vs)
    has_url = any(v.get('url') for v in vs)
    cols = ['Model'] + (['Product'] if has_label else []) + [LABELS.get(k, k) for k in keys] + (['Source'] if has_url else [])
    head = ''.join(f'<th scope="col">{esc(c)}</th>' for c in cols)
    rows = ''
    for v in vs:
        tds = f'<th scope="row">{esc(v["model"]) or "&mdash;"}</th>'
        if has_label: tds += f'<td data-l="Product">{esc(v["label"])}</td>'
        for k in keys: tds += f'<td data-l="{esc(LABELS.get(k, k))}">{esc(v["facts"].get(k, "")) or "&mdash;"}</td>'
        if has_url: tds += f'<td data-l="Source"><a href="{esc(v["url"])}" rel="noopener">Page<span class="sr"> for {esc(v["model"])}</span></a></td>'
        rows += f'<tr>{tds}</tr>'
    return f'<div class="tw"><table class="spec flt vt"><caption class="sr">Models of {esc(f["name"])}</caption><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'

def row(f, esc, lazy=True):
    brand = f['brand']
    hay = ' '.join([f['name'], brand] + [v['model'] + ' ' + v.get('label', '') for v in f.get('variants', [])] + [f.get('models', '')]).lower()
    ck = mdy(f['checked'])
    if f.get('href'):
        facts = ''.join(f'<li><b>{esc(k)}</b>{esc(v)}</li>' for k, v in f['facts'])
        body = (f'<p class="how">{esc(f["how"])}</p><p class="models">{esc(f["models"])}</p><ul class="pfacts inl">{facts}</ul>'
                f'<p><a class="btn btn-quiet btn-sm" href="{f["href"]}">Full specifications &rarr;</a></p>'
                f'<p class="src">Specifications from the manufacturer, {esc(brand)}. Source and date checked are on the specification page.</p>')
    else:
        src = f'<a href="{esc(f["source_url"])}" rel="noopener">{esc(f.get("source_label") or "manufacturer page")}</a>' if f.get('source_url') else 'the manufacturer\'s product pages (linked in the table)'
        note = f'<p class="note2">{esc(f["note"])}</p>' if f.get('note') else ''
        body = (f'<p class="how">{esc(f["how"])}</p>{variants_table(f, esc) if f["variants"] and (f["variants"][0]["facts"] or any(v["label"] for v in f["variants"]) or len(f["variants"]) > 1 or f["variants"][0]["model"]) else ""}{note}'
                f'<p class="src">Specifications and performance figures are the manufacturer\'s ({esc(brand)}). Source: {src}. Date checked: {ck}.</p>')
    return (f'<article class="prow" id="{f["id"]}" data-b="{esc(brand)}" data-s="{esc(hay)}">{photo_block(f, esc, lazy)}'
            f'<div class="pmain"><span class="pbrand">{esc(brand)}</span><h3>{esc(f["name"])}</h3>{body}</div></article>')

# ------------------------------------------------------------------ pages
def build_all(HEADER, FOOTER, esc, BOOK, ROOT):
    fams, filters, fchecked, _ = load()
    counts = {c[0]: 0 for c in CATS}
    for f in fams: counts[f['cat']] += 1
    counts['filters'] = len(filters)
    out = {}

    def cat_fams(cid): return [f for f in fams if f['cat'] == cid]
    def sort_fams(L):
        order = {'Brio': 0, 'Chandler Systems': 1, 'DROP': 2}
        return sorted(L, key=lambda f: (order[f['brand']], 'href' not in f, f.get('ord', 9), f['name']))

    # filters table (replacement filters)
    def filters_html():
        groups = [('Under-sink and inline filters', r'under sink|inline|all-in-one|stage \d.*(under sink|amphora)|3-in-1|alkafuse|amphora|5-in-1'),
                  ('Reverse osmosis membranes and kits', r'membrane|RO |kit|PCB|PAC'),
                  ('Whole house filters', r'whole house'),
                  ('Dispenser filters', r'dispenser|stage \d|legacy|CLPOU')]
        buckets = {g[0]: [] for g in groups}; buckets['Other filters'] = []
        for r in filters:
            for g, rx in groups:
                if re.search(rx, r['label'], re.I): buckets[g].append(r); break
            else: buckets['Other filters'].append(r)
        h = ''
        for g, L in buckets.items():
            if not L: continue
            trs = ''.join(f'<tr data-b="Brio" data-s="{esc((r["label"] + " " + r["model"]).lower())}"><th scope="row">{esc(r["model"]) or "&mdash;"}</th><td data-l="Filter">{esc(r["label"])}</td><td data-l="Source"><a href="{esc(r["url"])}" rel="noopener">Page<span class="sr"> for {esc(r["label"])}</span></a></td></tr>' for r in L)
            h += (f'<div class="catblock"><h3 class="grp">{esc(g)}</h3><div class="tw"><table class="spec flt vt"><thead><tr><th scope="col">Model</th><th scope="col">Filter</th><th scope="col">Source</th></tr></thead><tbody>{trs}</tbody></table></div></div>')
        return h + f'<p class="src">Model codes and names from the manufacturer, Brio. Each line links to its source. Check briowater.com for current data. Date checked: {mdy(fchecked)}.</p>'

    def toolbar(brands, total):
        chips = '<button type="button" class="chip" data-b="" aria-pressed="true">All</button>' + ''.join(f'<button type="button" class="chip" data-b="{esc(b)}" aria-pressed="false">{esc(b)}</button>' for b in brands)
        return (f'<div class="tools"><label class="sr" for="q">Search this page</label><input id="q" type="search" placeholder="Search by name or model" autocomplete="off">'
                f'<div class="chips" role="group" aria-label="Filter by brand">{chips}</div><span id="shown" class="shown" aria-live="polite">{total} shown</span></div>')

    # category pages
    for cid, name, intro in CATS:
        L = sort_fams(cat_fams(cid))
        if cid == 'filters':
            body = toolbar(['Brio'], len(filters)) + filters_html()
            brands = ['Brio']; og = None
            ld_items = [(r['label'], r['url']) for r in filters[:50]]
        else:
            brands = [b for b, _, _ in BRANDS if any(f['brand'] == b for f in L)]
            body = (f'<p class="catnote">{esc(CATNOTE[cid])}</p>' if cid in CATNOTE else '') + (toolbar(brands, len(L)) if len(brands) > 1 or len(L) > 6 else '') + '<div class="plist">' + ''.join(row(f, esc, lazy=(i > 1)) for i, f in enumerate(L)) + '</div>'
            og = next((f['photo'] for f in L if f.get('photo')), None)
            ld_items = [(f['name'], f"{SITE}/equipment/catalog/{cid}#{f['id']}") for f in L]
        url = f'{SITE}/equipment/catalog/{cid}'
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "url": url, "description": intro,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": u if u.startswith('http') else SITE + u} for i, (n, u) in enumerate(ld_items)]}}]
        n_txt = f'{len(filters)} filters' if cid == 'filters' else f'{len(L)} product lines'
        page = shell(HEADER, FOOTER, esc, BOOK, title=f'{name}: Models and Specifications | AquaRemedy', desc=f'{intro} {n_txt} with manufacturer specifications and a source link on every product. Ask us which fits your water.'[:300],
                     url=url, crumbs=[('Home', '/'), ('Equipment', '/equipment/'), (name, None)], h1=name, lead=intro + ' Specifications are the manufacturer\'s, with a source link and the date we checked.',
                     body=body, sidebar=side(esc, counts, active=cid), ld=ld, og_img=og)
        out[f'equipment/catalog/{cid}.html'] = page

    # brand pages
    for bname, bslug, bdesc in BRANDS:
        L = [f for f in fams if f['brand'] == bname]
        blocks = ''
        for cid, cname, _ in CATS:
            Lc = [f for f in L if f['cat'] == cid]
            if cid == 'filters' and bname == 'Brio':
                blocks += (f'<section class="catblock" id="c-{cid}"><h2>{esc(cname)}</h2><p class="sintro"><a href="/equipment/catalog/filters">{len(filters)} replacement filters by model &rarr;</a></p></section>')
            elif Lc:
                blocks += (f'<section class="catblock" id="c-{cid}"><h2>{esc(cname)}</h2><div class="plist">' + ''.join(row(f, esc, lazy=True) for f in sort_fams(Lc)) + '</div></section>')
        jump = ''.join(f'<li><a href="#c-{cid}">{esc(cname)}</a></li>' for cid, cname, _ in CATS if any(f['cat'] == cid for f in L) or (cid == 'filters' and bname == 'Brio'))
        body = toolbar([bname], len(L)) + f'<ul class="jump">{jump}</ul>' + blocks
        url = f'{SITE}/equipment/catalog/brand-{bslug}'
        og = next((f['photo'] for f in L if f.get('photo')), None)
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{bname} equipment", "url": url, "description": bdesc,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f['name'], "url": f"{SITE}/equipment/catalog/brand-{bslug}#{f['id']}"} for i, f in enumerate(L)]}}]
        lead = bdesc + (' We are an authorized Brio dealer.' if bname == 'Brio' else '')
        out[f'equipment/catalog/brand-{bslug}.html'] = shell(HEADER, FOOTER, esc, BOOK, title=f'{bname} Equipment: Models and Specifications | AquaRemedy',
            desc=f'{bname} equipment with manufacturer specifications and a source link on every product. {bdesc}', url=url, crumbs=[('Home', '/'), ('Equipment', '/equipment/'), (bname, None)],
            h1=f'{bname} equipment', lead=lead, body=body, sidebar=side(esc, counts, brand=bslug), ld=ld, og_img=og)

    # hub
    tiles = ''
    for cid, name, intro in CATS:
        L = cat_fams(cid)
        ph = next((f for f in L if f.get('photo')), None)
        brands = ', '.join(sorted({f['brand'] for f in L}, key={'Brio': 0, 'Chandler Systems': 1, 'DROP': 2}.get)) if L else 'Brio'
        n = len(filters) if cid == 'filters' else len(L)
        unit = 'filters' if cid == 'filters' else 'product lines'
        pic = (f'<img loading="lazy" src="/images/opt/{ph["photo"]}-800.webp" width="800" height="800" alt="">' if ph else f'<span class="ic" aria-hidden="true">{icon("filter")}</span>')
        tiles += (f'<li><a class="tile" href="/equipment/catalog/{cid}"><span class="tph">{pic}</span><span class="tbody"><b>{esc(name)}</b><span class="tin">{esc(intro)}</span>'
                  f'<span class="tmeta">{n} {unit} · {esc(brands)}</span></span></a></li>')
    brand_cards = ''.join(f'<li><a class="bcl" href="/equipment/catalog/brand-{s}"><b>{esc(n)}</b><span>{esc(d)}</span><span class="go">All {esc(n)} equipment &rarr;</span></a></li>' for n, s, d in BRANDS)
    body = (f'<h2 class="hh">Shop by category</h2><ul class="tiles">{tiles}</ul>'
            f'<h2 class="hh">Shop by brand</h2><ul class="bcls c3">{brand_cards}</ul>'
            f'<h2 class="hh">Guides to systems</h2><ul class="bcls"><li><a class="bcl" href="/equipment/softener"><b>Softeners</b><span>How salt-based softening works and what size fits.</span><span class="go">Read &rarr;</span></a></li>'
            f'<li><a class="bcl" href="/equipment/whole-house"><b>Whole house filtration</b><span>What goes where the water enters your home.</span><span class="go">Read &rarr;</span></a></li>'
            f'<li><a class="bcl" href="/equipment/ro"><b>Drinking water</b><span>Reverse osmosis under the kitchen sink.</span><span class="go">Read &rarr;</span></a></li>'
            f'<li><a class="bcl" href="/equipment/smart"><b>Leak protection</b><span>Sensors and automatic shutoff.</span><span class="go">Read &rarr;</span></a></li></ul>')
    total = sum(counts[c[0]] for c in CATS if c[0] != 'filters')
    url = f'{SITE}/equipment/'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Water treatment equipment catalog", "url": url,
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c[1], "url": f"{SITE}/equipment/catalog/{c[0]}"} for i, c in enumerate(CATS)]}}]
    out['equipment/index.html'] = shell(HEADER, FOOTER, esc, BOOK, title='Water Treatment Equipment Catalog | AquaRemedy',
        desc='Browse water treatment equipment by category and brand: softeners, whole house filtration, reverse osmosis, dispensers, ice machines, leak protection and replacement filters, with manufacturer specifications.',
        url=url, crumbs=[('Home', '/'), ('Equipment', None)], h1='Equipment catalog',
        lead=f'{total} product lines from Brio, Chandler Systems and DROP, with the manufacturer\'s specifications. We are an authorized Brio dealer and we help you choose.',
        body=body, sidebar=side(esc, counts), ld=ld, og_img=next(f['photo'] for f in fams if f.get('photo')))
    for k, v in out.items():
        os.makedirs(os.path.dirname(os.path.join(ROOT, k)), exist_ok=True)
        open(os.path.join(ROOT, k), 'w').write(v)
        print('wrote', k)
    return list(out)
