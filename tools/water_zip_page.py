"""ZIP water lookup: /guides/water-by-zip + /assets/water-zip.json.

tools/water_zip.json      utilities and their published numbers (edit by hand, every figure from the linked report)
tools/water_zip_map.json  ZIP -> place, neighborhoods, water systems (made by water_zip_map.py from EPA data)
No EWG figures are stored or shown: EWG allows links, not commercial reuse of its data.
"""
import json, os

SLUG = 'water-by-zip'
CSS = '<link rel="stylesheet" href="/assets/zip.css?v=1">'
PLACE_GUIDES = {'Sherman Oaks': 'sherman-oaks-water', 'Encino': 'encino-water', 'Studio City': 'studio-city-water', 'Beverly Hills': 'beverly-hills-water', 'West Hollywood': 'west-hollywood-water'}
VALLEY = ('913', '914', '916', '91040', '91042')

def form(form_id=''):
    fid = f' id="{form_id}"' if form_id else ''
    return (f'<form class="zipf"{fid} action="/guides/{SLUG}" method="get"><label for="zip">What’s in your water? Enter your ZIP code</label>'
            '<input id="zip" name="zip" type="text" inputmode="numeric" autocomplete="postal-code" pattern="[0-9]{5}" maxlength="5" placeholder="91403" required>'
            '<button class="btn btn-primary" type="submit">Show my water</button>'
            + ('<p class="err" role="alert"></p>' if form_id else '') + '</form>')

def guide_for(zip_code, z, utilities):
    for name in [z['place']] + z['hoods'][:1]:
        if name in PLACE_GUIDES: return PLACE_GUIDES[name]
    main = z['systems'][0]
    if main == 'CA1910067' and zip_code.startswith(VALLEY): return 'san-fernando-valley-water'
    return utilities[main].get('guide')

def grains(h):
    v = [x[1] / 17.12 for x in h]
    lo, hi = round(min(v)), round(max(v))
    return str(lo) if lo == hi else f'{lo} to {hi}'

def build(HEADER, FOOTER, esc, BOOK, SITE, ROOT, guides):
    here = os.path.dirname(os.path.abspath(__file__))
    d = json.load(open(os.path.join(here, 'water_zip.json')))
    m = json.load(open(os.path.join(here, 'water_zip_map.json')))['zips']
    U = d['utilities']; titles = {g['slug']: g['h1'] for g in guides}
    zips, used = {}, set()
    for c, z in m.items():
        ids = [i for i in z['systems'] if i in U]
        if not ids: continue
        used.update(ids)
        e = {'p': z['place'], 'u': ids}
        hoods = [n for n in z['hoods'] if n != z['place']]
        if hoods: e['n'] = ([z['place']] if z['place'] in z['hoods'] else []) + hoods
        g = guide_for(c, z, U)
        if g: e['g'] = g
        zips[c] = e
    data = {'ladwp_zones': d['ladwp_zones'], 'utilities': {i: U[i] for i in U if i in used},
            'guides': {g: titles[g] for g in sorted({z['g'] for z in zips.values() if 'g' in z})}, 'zips': zips}
    with open(os.path.join(ROOT, 'assets', 'water-zip.json'), 'w') as f:
        json.dump(data, f, ensure_ascii=False, separators=(',', ':'))

    rows = []
    for i, u in U.items():
        parts = [(u['name'] + ': ' + z['label'], z['hardness']) for z in u['zones'].values() if z is not u['zones'].get('mixed')] if 'zones' in u else [(u['name'], u.get('hardness'))]
        for name, h in parts:
            if h: rows.append((name, h, u))
    rows.sort(key=lambda r: r[0])
    table = ''.join(f'<tr><td>{esc(n)}</td><td>{grains(h)}</td><td><a href="{esc(u["report"])}">{str(u["year"]) + " data" if u.get("year") else "City website, undated"}</a></td></tr>' for n, h, u in rows)
    title = 'Water Quality by ZIP Code: Los Angeles, Ventura and Orange County | AquaRemedy'
    desc = 'Enter your ZIP code to see who supplies your water, how hard it is and how it is disinfected, with a link to the official report. Covers Los Angeles, Ventura and Orange counties.'
    url = f'{SITE}/guides/{SLUG}'
    app = {"@context": "https://schema.org", "@type": "WebApplication", "name": "Water quality by ZIP code", "url": url, "description": desc,
           "applicationCategory": "UtilitiesApplication", "operatingSystem": "Any", "isAccessibleForFree": True, "publisher": {"@id": f"{SITE}/#business"}}
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"}, {"@type": "ListItem", "position": 2, "name": "Guides", "item": SITE + "/guides/"},
        {"@type": "ListItem", "position": 3, "name": "Water by ZIP code", "item": url}]}
    page = f'''<!DOCTYPE html>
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
<meta property="og:image" content="{SITE}/images/opt/p-faucet-marble-1600.webp">
<link rel="stylesheet" href="/assets/site.css?v=8">
{CSS}
<script type="application/ld+json">{json.dumps(app)}</script>
<script type="application/ld+json">{json.dumps(crumbs)}</script>
</head>
<body>
{HEADER}
<main id="main">
<article class="article">
  <p class="crumbs"><a href="/">Home</a> / <a href="/guides/">Guides</a> / Water by ZIP code</p>
  <h1>Look up your water by ZIP code</h1>
  <p class="lead">See who supplies your home, how hard the water is and how it is disinfected.</p>
  <div class="zipbox">{form('zipform')}<noscript><p>The lookup needs JavaScript. The table below has the same hardness figures.</p></noscript></div>
  <div class="zipres" id="zipres" aria-live="polite"></div>
  <h2>Hardness by water company</h2>
  <p>Average hardness in grains per gallon, from each company’s own published figures. A range means it draws on sources that differ. On the U.S. Geological Survey scale, water above about 10.5 grains is very hard.</p>
  <div class="ztab"><table><thead><tr><th scope="col">Water company</th><th scope="col">Grains</th><th scope="col">Source</th></tr></thead><tbody>{table}</tbody></table></div>
  <h2>Where this comes from</h2>
  <p>Water companies are matched to ZIP codes with the U.S. EPA’s service area maps. The maps are partly modeled, so near a boundary your bill has the final word. The numbers come from the companies’ yearly reports, checked in December 2026. We leave a figure out when we couldn’t confirm it.</p>
  <p>For contaminants, each result links to that company’s page in the Environmental Working Group’s Tap Water Database. EWG sets its own health guidelines, which are often stricter than the legal limits. It is an independent nonprofit, not connected with AquaRemedy, and does not endorse us.</p>
  <ul><li><a href="https://www.epa.gov/ground-water-and-drinking-water/community-water-system-service-area-boundaries">US EPA: community water system service areas</a></li><li><a href="https://www.ewg.org/tapwater/">EWG Tap Water Database</a></li><li><a href="https://www.usgs.gov/special-topics/water-science-school/science/hardness-water">USGS: hardness of water</a></li><li>ZIP code place names: <a href="https://www.geonames.org/">GeoNames</a>, CC BY 4.0</li></ul>
</article>
<section class="closing tint">
  <div class="wrap">
    <div><h2>Your tap can differ from the average.</h2><p class="lead">We measure your water at home and recommend only what the numbers call for.</p></div>
    <div class="ctas"><a class="btn btn-primary" href="{BOOK}">Book a water test</a><a class="btn btn-quiet" href="tel:+18186582558">Call (818) 658-2558</a></div>
  </div>
</section>
</main>
{FOOTER}
<script src="/assets/zip.js?v=2" defer></script>
</body>
</html>
'''
    with open(os.path.join(ROOT, 'guides', SLUG + '.html'), 'w') as f: f.write(page)
    print('wrote', SLUG, len(zips), 'ZIPs')
