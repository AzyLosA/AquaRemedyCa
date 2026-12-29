"""Equipment shop: hub (/equipment/), category pages (/equipment/catalog/<cat>), brand pages (/equipment/catalog/brand-<brand>)
and one page per product (/equipment/p/<id>) with a photo gallery and zoom.
Data: tools/catalog/{brio,csi,drop}.json. Only products that have photos are shown. No prices, no cart.
Brio product pages end with a Source block (briowater.com product pages and the check date).
Called from build.py."""
import json, os, re

HERE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://aquaremedyca.com"

CATS = [
 ('ro', 'Reverse osmosis and drinking water', 'Under-sink systems for the kitchen tap: tankless reverse osmosis and point-of-use filters.'),
 ('under-sink-filters', 'Under-sink filters', 'Single-housing filters for one tap, including PFAS-reduction models. No membrane and no drain line.'),
 ('faucets', 'Faucets and instant hot water', 'Faucets for filtered water, smart faucets and instant hot water units.'),
 ('whole-house', 'Whole house filtration', 'Treats the water where it enters the home, so every tap gets it. Sized to your flow and your water.'),
 ('softeners', 'Water softeners', 'Salt-based systems for hard water: less scale on fixtures, glass and appliances, and less soap used.'),
 ('specialty', 'Well water and specialty treatment', 'Iron, sulfur, nitrate, arsenic and microorganisms. Chosen from a lab test of the water.'),
 ('dispensers', 'Water dispensers and coolers', 'Hot, cold and room-temperature water for homes and offices: bottle and bottleless, floor and countertop.'),
 ('ice-machines', 'Ice machines and ice dispensers', 'Commercial ice machines with storage bins, a countertop nugget ice maker and water dispensers with ice.'),
 ('pumps', 'Pumps and pressure', 'Constant-pressure pumps and water storage that keep pressure steady at every tap.'),
 ('leak-protection', 'Leak protection and smart controls', 'Leak sensors, shutoff valves, hubs and pump controllers that watch the water system and alert you.'),
]
CATNOTE = {
 'softeners': 'How a softener works: hard water passes through a tank of resin beads that trade calcium and magnesium for sodium. The valve cleans the resin with salt brine on a schedule set by the meter. Pick the size from your hardness and daily water use.',
 'whole-house': 'How backwashing filters work: water passes through a tank of media that holds back what you want out, and the valve backwashes the media on a schedule. No salt is used. Cartridge filters use replaceable cartridges instead.',
}
CATD = {c[0]: c for c in CATS}
BRANDS = [('Brio', 'brio', 'Authorized dealer. Drinking water, whole house, dispensers and ice.', 'Brio'),
          ('Chandler Systems', 'chandler-systems', 'CSI softeners, filters, UV and well water systems.', 'Chandler Systems (CSI)'),
          ('DROP', 'drop', 'Smart water softeners, filters and leak protection.', 'DROP'),
          ('DAB', 'dab', 'Constant-pressure pumps and storage tanks.', 'DAB'),
          ('StreamLabs', 'streamlabs', 'Whole-home water monitoring and point-of-leak sensors.', 'StreamLabs'),
          ('FLO by Moen', 'flo-by-moen', 'Smart water monitor, shut-off and leak detectors.', 'FLO by Moen')]
BSLUG = {b[0]: b[1] for b in BRANDS}; BCAT = {b[0]: b[3] for b in BRANDS}; BORD = {b[0]: i for i, b in enumerate(BRANDS)}
LABELS = {'flow': 'Flow', 'life': 'Filter life', 'noise': 'Noise', 'ice': 'Ice per day', 'bin': 'Storage', 'size': 'Size', 'lamp': 'Lamp life', 'ports': 'Ports', 'filters': 'Cartridges',
          'adds': 'Adds height', 'fits': 'Fits', 'stand': 'Stand', 'caps': 'Valves included', 'capacity': 'Capacity', 'cap': 'Cap', 'material': 'Material'}
BASE_CSS = open(os.path.join(HERE, 'shop.css')).read()

def mdy(d):
    y, m, dd = d.split('-'); return f'{m}/{dd}/{y}'

def load(root):
    fams = []
    for b in ('brio', 'csi', 'drop', 'more'):
        d = json.load(open(os.path.join(HERE, 'catalog', b + '.json')))
        for f in d['families']:
            f['photos'] = [p for p in f.get('photos', []) if os.path.exists(os.path.join(root, 'images/opt', p + '-800.webp')) and os.path.exists(os.path.join(root, 'images/opt', p + '-1600.webp'))]
            if f['photos']:
                f.setdefault('checked', d['checked']); fams.append(f)
    # best product cards first: more photos, then brand order
    fams.sort(key=lambda f: (f.get('ord', 9) if f['cat'] == 'whole-house' else 0, -len(f['photos']), BORD[f['brand']], f['name']))
    return fams

# ------------------------------------------------------------------ pieces
def side(esc, counts, active=None, brand=None):
    cats = ''.join(f'<li><a href="/equipment/catalog/{c[0]}"' + (' aria-current="page"' if active == c[0] else '') + f'>{esc(c[1])}<span class="cnt">{counts.get(c[0], 0)}</span></a></li>' for c in CATS)
    brs = ''.join(f'<li><a href="/equipment/catalog/brand-{b[1]}"' + (' aria-current="page"' if brand == b[1] else '') + f'>{esc(b[0])}</a></li>' for b in BRANDS)
    return (f'<aside class="side" aria-label="Catalog menu"><nav aria-label="Categories"><h2>Categories</h2><ul>{cats}</ul></nav>'
            f'<nav aria-label="Brands"><h2>Brands</h2><ul>{brs}</ul></nav>'
            f'<p class="note">Not sure what fits? Ask us which system fits your water.</p></aside>')

def card(f, esc):
    n = len(f['variants'])
    meta = f'{n} models' if n > 1 else (f['variants'][0]['model'] if n == 1 and f['variants'][0]['model'] else 'Product details')
    hay = ' '.join([f['name'], f['brand']] + [v['model'] + ' ' + v.get('label', '') for v in f['variants']]).lower()
    return (f'<li data-b="{esc(f["brand"])}" data-s="{esc(hay)}"><a class="gcard" href="/equipment/p/{f["id"]}"><span class="gph">'
            f'<img loading="lazy" src="/images/opt/{f["photos"][0]}-800.webp" width="800" height="800" alt="{esc(f["name"])}"></span>'
            f'<span class="gb"><span class="pbrand">{esc(f["brand"])}</span><b>{esc(f["name"])}</b><span class="gm">{esc(meta)}</span></span></a></li>')

JS = """(function(){var q=document.getElementById('q');if(q){var items=[].slice.call(document.querySelectorAll('[data-s]')),chips=[].slice.call(document.querySelectorAll('.chip')),brand='',n=document.getElementById('shown');
function run(){var t=q.value.toLowerCase().trim(),c=0;items.forEach(function(r){var ok=(!brand||r.getAttribute('data-b')===brand)&&(!t||r.getAttribute('data-s').indexOf(t)>-1);r.hidden=!ok;if(ok)c++});
if(n)n.textContent=c+' shown';document.querySelectorAll('.catblock').forEach(function(b){b.hidden=!b.querySelector('[data-s]:not([hidden])')})}
q.addEventListener('input',run);chips.forEach(function(b){b.addEventListener('click',function(){brand=b.getAttribute('data-b');chips.forEach(function(x){x.setAttribute('aria-pressed',x===b?'true':'false')});run()})});}
var g=document.getElementById('gal'),lb=document.getElementById('lb');if(!g||!lb)return;
var main=document.getElementById('gmain'),th=[].slice.call(g.querySelectorAll('.gth')),cur=0,limg=lb.querySelector('img'),cap=lb.querySelector('.lcap');
function show(i){cur=(i+th.length)%th.length;var t=th[cur];main.src=t.getAttribute('data-m');main.alt=t.getAttribute('data-alt');th.forEach(function(x,j){x.setAttribute('aria-current',j===cur?'true':'false')})}
function big(){limg.src=th[cur].getAttribute('data-f');limg.alt=th[cur].getAttribute('data-alt');cap.textContent=(cur+1)+' / '+th.length;if(!lb.open)lb.showModal()}
th.forEach(function(t,i){t.addEventListener('click',function(){show(i)})});
document.getElementById('gzoom').addEventListener('click',big);
lb.querySelector('.lx').addEventListener('click',function(){lb.close()});
lb.addEventListener('click',function(e){if(e.target===lb)lb.close()});
[].forEach.call(lb.querySelectorAll('.lnav'),function(b){b.hidden=th.length<2;b.addEventListener('click',function(){show(cur+parseInt(b.getAttribute('data-d'),10));big()})});
document.addEventListener('keydown',function(e){if(!lb.open||th.length<2)return;if(e.key==='ArrowRight'){show(cur+1);big()}if(e.key==='ArrowLeft'){show(cur-1);big()}});
function sw(el,f){var x=0,y=0;el.addEventListener('touchstart',function(e){x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});el.addEventListener('touchend',function(e){var dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;if(th.length>1&&Math.abs(dx)>45&&Math.abs(dx)>Math.abs(dy)*1.3){f(dx<0?1:-1);el._sw=Date.now()}},{passive:true})}
sw(lb,function(d){show(cur+d);big()});sw(document.getElementById('gzoom'),function(d){show(cur+d)});
document.getElementById('gzoom').addEventListener('click',function(e){if(Date.now()-(this._sw||0)<400){e.stopImmediatePropagation()}},true);})();"""

CLOSING = '''<section class="closing tint">
  <div class="wrap">
    <div><h2>Start with a water test.</h2><p class="lead">We measure your water at home and help you choose what the numbers call for.</p></div>
    <div class="ctas"><a class="btn btn-primary" href="__BOOK__">Book a water test</a><a class="btn btn-quiet" href="tel:+18186582558">Call (818) 658-2558</a></div>
  </div>
</section>'''

def pdesc(f):
    first = f['how'].split('. ')[0].rstrip('.')
    d = f"{f['name']}: models, photos and manufacturer specifications. {first}."
    return d if len(d) <= 165 else f"{f['name']}: models, photos and manufacturer specifications, with help choosing for Los Angeles homes."

def shell(HEADER, FOOTER, esc, BOOK, *, title, desc, url, crumbs, h1, lead, body, sidebar, ld, og_img=None, bare=False):
    crumb_html = ' / '.join(f'<a href="{u}">{esc(t)}</a>' if u else esc(t) for t, u in crumbs)
    bc = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": t, "item": (SITE + u) if u else url} for i, (t, u) in enumerate(crumbs)]}
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(x)}</script>\n' for x in ld + [bc])
    img = f'<meta property="og:image" content="{SITE}/images/opt/{og_img}-1600.webp">\n' if og_img else ''
    head = '' if bare else f'<h1>{esc(h1)}</h1>\n  <p class="lead">{esc(lead)}</p>\n  '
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
  {head}<div class="shopgrid{" pp" if bare else ""}">
    {sidebar}
    <div class="shopmain">
      {body}
      <p class="legal">Brio is a trademark of its owner. AquaRemedy is an authorized Brio dealer. Chandler Systems, CSI and DROP are trademarks of their owners.</p>
    </div>
  </div>
</div>
{'' if bare else CLOSING.replace('__BOOK__', BOOK)}
</main>
{FOOTER}
<script>{JS}</script>
</body>
</html>
'''

def toolbar(brands, total):
    chips = '<button type="button" class="chip" data-b="" aria-pressed="true">All</button>' + ''.join(f'<button type="button" class="chip" data-b="{b}" aria-pressed="false">{b}</button>' for b in brands)
    return (f'<div class="tools"><label class="sr" for="q">Search this page</label><input id="q" type="search" placeholder="Search by name or model" autocomplete="off">'
            f'<div class="chips" role="group" aria-label="Filter by brand">{chips}</div><span id="shown" class="shown" aria-live="polite">{total} shown</span></div>')

# ------------------------------------------------------------------ product page
def table_models(f, esc):
    vs = f['variants']
    keys = []
    for v in vs:
        for k in v['facts']:
            if k not in keys: keys.append(k)
    has_label = any(v['label'] for v in vs)
    if len(vs) == 1 and not keys and not has_label:
        return f'<p class="onemodel"><b>Model</b> {esc(vs[0]["model"])}</p>' if vs[0]['model'] else ''
    if not keys and not has_label:
        return '<ul class="mchips">' + ''.join(f'<li>{esc(v["model"])}</li>' for v in vs if v['model']) + '</ul>'
    cols = ['Model'] + (['Option'] if has_label else []) + [LABELS.get(k, k) for k in keys]
    head = ''.join(f'<th scope="col">{esc(c)}</th>' for c in cols)
    rows = ''
    for v in vs:
        tds = f'<th scope="row">{esc(v["model"]) or "&mdash;"}</th>'
        if has_label: tds += f'<td data-l="Option">{esc(v["label"])}</td>'
        for k in keys: tds += f'<td data-l="{esc(LABELS.get(k, k))}">{esc(v["facts"].get(k, "")) or "&mdash;"}</td>'
        rows += f'<tr>{tds}</tr>'
    return f'<div class="tw"><table class="spec flt vt"><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'

def product_page(f, fams, esc, HEADER, FOOTER, BOOK):
    alt0 = f.get('photo_alt') or f['name']
    gal_alt = lambda i: alt0 if i == 0 else f'{f["name"]}, photo {i + 1}'
    thumbs = ''.join(f'<button type="button" class="gth" data-m="/images/opt/{p}-800.webp" data-f="/images/opt/{p}-1600.webp" data-alt="{esc(gal_alt(i))}" aria-label="Photo {i + 1} of {len(f["photos"])}" aria-current="{"true" if i == 0 else "false"}">'
                     f'<img src="/images/opt/{p}-800.webp" width="800" height="800" alt="" loading="lazy"></button>' for i, p in enumerate(f['photos']))
    gal = (f'<div class="gal" id="gal"><button type="button" class="gbig" id="gzoom" aria-label="Enlarge photo"><img id="gmain" src="/images/opt/{f["photos"][0]}-800.webp" width="800" height="800" alt="{esc(alt0)}" fetchpriority="high">'
           f'<span class="zoomhint" aria-hidden="true">Click to enlarge</span></button>' + (f'<div class="gths">{thumbs}</div>' if len(f['photos']) > 1 else f'<div hidden>{thumbs}</div>') + '</div>')
    lb = ('<dialog id="lb" class="lb" aria-label="Photo viewer"><button type="button" class="lx" aria-label="Close">&times;</button>'
          '<button type="button" class="lnav lprev" data-d="-1" aria-label="Previous photo">&lsaquo;</button><img alt=""><button type="button" class="lnav lnext" data-d="1" aria-label="Next photo">&rsaquo;</button><p class="lcap"></p></dialog>')
    specs = ''
    if f.get('specs'):
        rows = ''.join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in f['specs'])
        specs = f'<h2>Specifications</h2><table class="spec"><tbody>{rows}</tbody></table>'
    models = table_models(f, esc)
    models = f'<h2>Models</h2>{models}' if models else ''
    note = f'<p class="note2">{esc(f["note"])}</p>' if f.get('note') else ''
    related = [g for g in fams if g['cat'] == f['cat'] and g['id'] != f['id']]
    related = sorted(related, key=lambda g: (g['brand'] != f['brand'], 0))[:4]
    rel = (f'<h2>More in {esc(CATD[f["cat"]][1])}</h2><ul class="gcards">{"".join(card(g, esc) for g in related)}</ul>') if related else ''
    byid = {g['id']: g for g in fams}
    see = [byid[i] for i in f.get('see', []) if i in byid][:6]
    seel = ''.join(f'<li><a href="{esc(u)}">{esc(t)}</a></li>' for t, u in f.get('see_links', []))
    seeh = ''
    if see or seel:
        seeh = '<h2>Related products</h2>' + (f'<ul class="gcards">{"".join(card(g, esc) for g in see)}</ul>' if see else '') + (f'<ul class="mchips rel">{seel}</ul>' if seel else '')
    srch = ''
    if f['brand'] == 'Brio':
        links = []
        if f.get('source_url'): links.append(f'<li><a href="{esc(f["source_url"])}" rel="noopener">Brio product page</a></li>')
        if f.get('spec_sheet_url'): links.append(f'<li><a href="{esc(f["spec_sheet_url"])}" rel="noopener">Manual / spec sheet (PDF)</a></li>')
        if not f.get('source_url'):
            links += [f'<li><a href="{esc(v["url"])}" rel="noopener">{esc(v["model"])}</a></li>' for v in f['variants'] if v.get('url')]
        if links:
            srch = (f'<h2>Source</h2><p class="src2">Facts on this page come from the manufacturer, Brio Water Technology (briowater.com). Checked {mdy(f["checked"])}. '
                    f'AquaRemedy is an authorized Brio dealer.</p><ul class="mchips rel">{"".join(links)}</ul>')
    cn = CATD[f['cat']][1]
    url = f'{SITE}/equipment/p/{f["id"]}'
    facts = ''
    if f.get('specs'): facts = ''.join(f'<li><b>{esc(k)}</b>{esc(v)}</li>' for k, v in f['specs'][:4])
    elif f['variants'] and f['variants'][0]['facts']:
        v0 = f['variants'][0]; facts = ''.join(f'<li><b>{esc(LABELS.get(k, k))}</b>{esc(val)}</li>' for k, val in list(v0['facts'].items())[:4])
    facts = f'<ul class="pfacts">{facts}</ul>' if facts else ''
    body = (f'<div class="pdp"><div class="pdp-g">{gal}</div><div class="pdp-i"><span class="pbrand">{esc(f["brand"])}</span><h1>{esc(f["name"])}</h1>'
            f'<p class="how">{esc(f["how"])}</p>{facts}'
            f'<p class="src">Ask us which model fits your water: we choose from a test of your water. Specifications and performance figures are the manufacturer\'s.</p></div></div>'
            f'{models}{specs}{note}{seeh}{srch}'
            f'<p class="fromcat">From the {esc(BCAT[f["brand"]])} catalog. <a href="/equipment/catalog/brand-{BSLUG[f["brand"]]}">All {esc(f["brand"])} products &rarr;</a></p>{rel}{lb}')
    ld = [{"@context": "https://schema.org", "@type": "Product", "name": f['name'], "brand": {"@type": "Brand", "name": f['brand']}, "description": f['how'], "url": url,
           "image": [f"{SITE}/images/opt/{p}-1600.webp" for p in f['photos']], "category": cn,
           **({"sku": f['variants'][0]['model']} if f['variants'] and f['variants'][0]['model'] else {})}]
    counts = {}
    for g in fams: counts[g['cat']] = counts.get(g['cat'], 0) + 1
    return shell(HEADER, FOOTER, esc, BOOK, title=f'{f["name"]} | AquaRemedy', desc=pdesc(f), url=url,
                 crumbs=[('Home', '/'), ('Equipment', '/equipment/'), (cn, f'/equipment/catalog/{f["cat"]}'), (f['name'], None)], h1=f['name'], lead='', body=body,
                 sidebar=side(esc, counts, active=f['cat']), ld=ld, og_img=f['photos'][0], bare=True)

# ------------------------------------------------------------------ all pages
def build_all(HEADER, FOOTER, esc, BOOK, ROOT):
    fams = load(ROOT)
    counts = {c[0]: 0 for c in CATS}
    for f in fams: counts[f['cat']] += 1
    out = {}
    def cat_fams(cid): return [f for f in fams if f['cat'] == cid]

    # products
    for f in fams: out[f'equipment/p/{f["id"]}.html'] = product_page(f, fams, esc, HEADER, FOOTER, BOOK)

    # categories
    for cid, name, intro in CATS:
        L = cat_fams(cid)
        brands = [b[0] for b in BRANDS if any(f['brand'] == b[0] for f in L)]
        note = f'<p class="catnote">{esc(CATNOTE[cid])}</p>' if cid in CATNOTE else ''
        body = note + (toolbar(brands, len(L)) if len(brands) > 1 or len(L) > 8 else '') + f'<ul class="gcards big">{"".join(card(f, esc) for f in L)}</ul>'
        url = f'{SITE}/equipment/catalog/{cid}'
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": name, "url": url, "description": intro,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f['name'], "url": f"{SITE}/equipment/p/{f['id']}"} for i, f in enumerate(L)]}}]
        out[f'equipment/catalog/{cid}.html'] = shell(HEADER, FOOTER, esc, BOOK, title=f'{name}: Models and Specifications | AquaRemedy',
            desc=f'{intro} {len(L)} products with photos and manufacturer specifications. Ask us which fits your water.'[:300], url=url,
            crumbs=[('Home', '/'), ('Equipment', '/equipment/'), (name, None)], h1=name, lead=intro, body=body, sidebar=side(esc, counts, active=cid), ld=ld, og_img=L[0]['photos'][0] if L else None)

    # brands
    for bname, bslug, bdesc, bcat in BRANDS:
        L = [f for f in fams if f['brand'] == bname]
        blocks, jump = '', ''
        for cid, cname, _ in CATS:
            Lc = [f for f in L if f['cat'] == cid]
            if not Lc: continue
            jump += f'<li><a href="#c-{cid}">{esc(cname)}</a></li>'
            blocks += f'<section class="catblock" id="c-{cid}"><h2>{esc(cname)}</h2><ul class="gcards big">{"".join(card(f, esc) for f in Lc)}</ul></section>'
        body = toolbar([bname], len(L)) + f'<ul class="jump">{jump}</ul>' + blocks + f'<p class="fromcat">All products on this page are from the {esc(bcat)} catalog.</p>'
        url = f'{SITE}/equipment/catalog/brand-{bslug}'
        ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": f"{bname} equipment", "url": url, "description": bdesc,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": f['name'], "url": f"{SITE}/equipment/p/{f['id']}"} for i, f in enumerate(L)]}}]
        out[f'equipment/catalog/brand-{bslug}.html'] = shell(HEADER, FOOTER, esc, BOOK, title=f'{bname} Equipment: Models and Specifications | AquaRemedy',
            desc=f'{bname} equipment with photos and manufacturer specifications. {bdesc}', url=url, crumbs=[('Home', '/'), ('Equipment', '/equipment/'), (bname, None)],
            h1=f'{bname} equipment', lead=bdesc + (' We are an authorized Brio dealer.' if bname == 'Brio' else ''), body=body, sidebar=side(esc, counts, brand=bslug), ld=ld, og_img=L[0]['photos'][0])

    # hub: store front
    body = ''
    for cid, name, intro in CATS:
        L = cat_fams(cid)[:4]
        body += (f'<section class="catblock hubcat"><div class="hubhead"><h2>{esc(name)}</h2><a href="/equipment/catalog/{cid}">See all {counts[cid]} &rarr;</a></div>'
                 f'<ul class="gcards">{"".join(card(f, esc) for f in L)}</ul></section>')
    url = f'{SITE}/equipment/'
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": "Water treatment equipment catalog", "url": url,
           "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": c[1], "url": f"{SITE}/equipment/catalog/{c[0]}"} for i, c in enumerate(CATS)]}}]
    out['equipment/index.html'] = shell(HEADER, FOOTER, esc, BOOK, title='Water Treatment Equipment Catalog | AquaRemedy',
        desc='Browse water treatment equipment by category and brand: softeners, whole house filtration, reverse osmosis, dispensers, ice machines and leak protection, with photos and manufacturer specifications.',
        url=url, crumbs=[('Home', '/'), ('Equipment', None)], h1='Equipment catalog',
        lead='Water treatment equipment from Brio, Chandler Systems and DROP. We are an authorized Brio dealer and we help you choose.',
        body=body, sidebar=side(esc, counts), ld=ld, og_img=fams[0]['photos'][0])
    import shutil
    shutil.rmtree(os.path.join(ROOT, 'equipment/p'), ignore_errors=True); shutil.rmtree(os.path.join(ROOT, 'equipment/catalog'), ignore_errors=True)
    for k, v in out.items():
        os.makedirs(os.path.dirname(os.path.join(ROOT, k)), exist_ok=True)
        open(os.path.join(ROOT, k), 'w').write(v)
    print('wrote', len(out), 'pages:', len(fams), 'products')
    return list(out)
