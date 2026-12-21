"""Equipment catalog page (/equipment/): sidebar menu + product grid. Brio data from tools/brio_catalog.json. Called from build.py."""
import json, os

CSS = """.shop{max-width:var(--max);margin:0 auto;padding:40px var(--gutter) 64px}.shop .crumbs{font-size:14px;color:var(--slate);margin:0 0 12px}.shop h1{font-size:clamp(30px,3.6vw,42px);margin-bottom:12px}.shop .lead{max-width:44em}
.shopgrid{display:grid;grid-template-columns:240px 1fr;gap:48px;margin-top:36px;align-items:start}
.side{position:sticky;top:76px}.side h2{font:600 13px/1.2 var(--display);letter-spacing:.06em;text-transform:uppercase;color:var(--slate);margin:0 0 10px}.side ul{list-style:none;margin:0 0 28px;padding:0}.side li a{display:flex;justify-content:space-between;align-items:baseline;gap:8px;padding:9px 12px;margin:0 -12px;border-radius:10px;color:var(--ink);text-decoration:none;font-size:16px}.side li a:hover,.side li a:focus-visible{background:var(--mist);color:var(--water)}.side .cnt{color:var(--slate);font-size:14px}.side .note{font-size:13px;line-height:1.5;color:var(--slate);margin:0}
.cat{padding:0;scroll-margin-top:76px;margin:0 0 56px}.cat>h2{font-size:26px;line-height:1.25;margin:0 0 6px}.cat>.sintro{color:var(--slate);margin:0 0 20px;font-size:16px}.cat .mfr{font-size:13px;line-height:1.5;color:var(--slate);margin:20px 0 0}
.pgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,1fr);gap:20px}.pgrid.g2{grid-template-columns:repeat(2,1fr)}
.pcard{display:flex;flex-direction:column;height:100%;border:1px solid var(--line);border-radius:var(--r-md);background:#fff;overflow:hidden}.pcard:hover,.pcard:focus-within{border-color:var(--water);box-shadow:0 8px 24px rgba(22,32,42,.08)}
.pimg{display:block;aspect-ratio:1/1;background:#fff;border-bottom:1px solid var(--line)}.pimg img{width:100%;height:100%;object-fit:contain;display:block}.pimg.cover img{object-fit:cover}
.pbody{display:flex;flex-direction:column;gap:6px;padding:16px 16px 18px;flex:1}.pbrand{font:600 12px/1 var(--display);letter-spacing:.06em;text-transform:uppercase;color:var(--water-dark)}.pcard h3{font-size:17px;line-height:1.3;margin:0}.pcard h3 a{color:var(--ink);text-decoration:none}.pcard h3 a:hover{color:var(--water)}.pmod{font-size:13px;line-height:1.45;color:var(--slate);margin:0}
.pfacts{list-style:none;margin:6px 0 0;padding:0;font-size:14px;line-height:1.45;color:var(--ink)}.pfacts li{padding:5px 0;border-top:1px solid var(--line)}.pfacts b{display:block;font-weight:600;font-size:12px;color:var(--slate)}
.pgo{margin-top:auto;padding-top:10px;font-size:15px;font-weight:500;color:var(--water);text-decoration:none}.pgo:hover{text-decoration:underline}
.legal{margin:8px 0 0;padding-top:20px;border-top:1px solid var(--line);font-size:14px;color:var(--slate)}
@media (max-width:1000px){.pgrid,.pgrid.g2{grid-template-columns:repeat(2,1fr)}}
@media (max-width:820px){.shopgrid{grid-template-columns:1fr;gap:24px}.side{position:static}.side ul{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:16px}.side li a{margin:0;padding:8px 14px;border:1px solid var(--line);border-radius:999px;font-size:15px}.side .cnt{display:none}.side .note{display:none}}
@media (max-width:520px){.pgrid,.pgrid.g2{grid-template-columns:1fr 1fr;gap:12px}.pbody{padding:12px}.pcard h3{font-size:15px}.pfacts{display:none}}"""

TITLE = "Water Treatment Equipment Catalog | AquaRemedy"
DESC = "Browse water treatment equipment by category: Brio drinking water systems, smart faucets, instant hot water, replacement filters, water softeners, whole house filtration and leak protection. Ask us which system fits your water."

# non-Brio categories: link to the existing system pages
OTHER = [
    ("softeners", "Water softeners", "Salt-based systems for hard water: less scale on fixtures, glass and appliances, and less soap used.", "/equipment/softener", "/images/opt/softener3-800.webp", "Water softener and brine tank on a concrete pad", "Chandler Systems"),
    ("whole-house", "Whole house filtration", "Treats the water where it enters the home, so every tap gets it. Sized to your flow and your water.", "/equipment/whole-house", "/images/opt/wholehouse1-800.webp", "Two whole house filtration tanks outside a home", "Chandler Systems"),
    ("leak-protection", "Leak protection", "A sensor and automatic shutoff valve that can stop water when a leak is detected.", "/equipment/smart", "/images/opt/smart3-800.webp", "DROP leak detectors", "DROP"),
]


def hub_page(HEADER, FOOTER, esc, BOOK, SITE):
    C = json.load(open(os.path.join(os.path.dirname(__file__), 'brio_catalog.json')))
    url = f"{SITE}/equipment/"
    brio = f"/equipment/brio-drinking-water"
    nav, secs, items = [], '', []

    def pcard(c):
        facts = ''.join(f'<li><b>{esc(c["specs"][i][0])}</b>{esc(c["specs"][i][1])}</li>' for i in c['card_rows'])
        f = c['photo']
        items.append((c['name'], f"{brio}#{c['id']}"))
        return (f'<li><article class="pcard"><a class="pimg" href="{brio}#{c["id"]}" tabindex="-1" aria-hidden="true"><img loading="lazy" src="/images/opt/{f}-800.webp" width="800" height="800" alt=""></a>'
                f'<div class="pbody"><span class="pbrand">Brio</span><h3><a href="{brio}#{c["id"]}">{esc(c["name"])}</a></h3><p class="pmod">{esc(c["variants"])}</p>'
                f'<ul class="pfacts">{facts}</ul><a class="pgo" href="{brio}#{c["id"]}">See specifications<span class="sr"> for {esc(c["name"])}</span> &rarr;</a></div></article></li>')

    for s in C['sections']:
        nav.append((s['id'], s['h2'].replace(' (tankless)', ''), len(s['cards'])))
        cards = ''.join(pcard(c) for c in s['cards'])
        secs += (f'<section class="cat" id="{s["id"]}" aria-labelledby="h-{s["id"]}"><h2 id="h-{s["id"]}">{esc(s["h2"])}</h2><p class="sintro">{esc(s["intro"])}</p>'
                 f'<ul class="pgrid{" g2" if len(s["cards"]) in (2, 4) else ""}">{cards}</ul>'
                 f'<p class="mfr">Specifications from the manufacturer, Brio. The source and date checked are on each product\'s specification page. Check briowater.com for current data.</p></section>')
    # replacement filters
    F = C['filters']
    nav.append(('filters', F['h2'], len(F['rows'])))
    items.append((F['h2'], f"{brio}#h-filters"))
    secs += (f'<section class="cat" id="filters" aria-labelledby="h-filters"><h2 id="h-filters">{esc(F["h2"])}</h2><p class="sintro">{esc(F["intro"])}</p>'
             f'<ul class="pgrid g2"><li><article class="pcard"><div class="pbody"><span class="pbrand">Brio</span><h3><a href="{brio}#h-filters">Cartridge models and intervals by series</a></h3>'
             f'<p class="pmod">{", ".join(esc(r["series"].split(" (")[0]) for r in F["rows"])}</p><a class="pgo" href="{brio}#h-filters">See the filter table &rarr;</a></div></article></li></ul></section>')
    # other systems
    nav.append(('systems', 'Softeners, whole house, leak protection', None))
    other = ''
    for oid, name, text, href, img, alt, brand in OTHER:
        items.append((name, href))
        other += (f'<li><article class="pcard"><a class="pimg cover" href="{href}" tabindex="-1" aria-hidden="true"><img loading="lazy" src="{img}" width="800" height="500" alt=""></a>'
                  f'<div class="pbody"><span class="pbrand">{esc(brand)}</span><h3><a href="{href}">{esc(name)}</a></h3><p class="pmod">{esc(text)}</p>'
                  f'<a class="pgo" href="{href}">Read more<span class="sr"> about {esc(name)}</span> &rarr;</a></div></article></li>')
    secs += (f'<section class="cat" id="systems" aria-labelledby="h-systems"><h2 id="h-systems">Softeners, whole house and leak protection</h2>'
             f'<p class="sintro">Whole home systems. We size them to your water after a test.</p><ul class="pgrid">{other}</ul></section>')

    side_cats = ''.join(f'<li><a href="#{i}">{esc(t)}' + (f'<span class="cnt">{n}</span>' if n else '') + '</a></li>' for i, t, n in nav)
    side = (f'<aside class="side" aria-label="Catalog menu"><nav aria-label="Categories"><h2>Categories</h2><ul>{side_cats}</ul></nav>'
            f'<nav aria-label="Brands"><h2>Brands</h2><ul><li><a href="{brio}">Brio</a></li><li><a href="/equipment/softener">Chandler Systems</a></li><li><a href="/equipment/smart">DROP</a></li></ul></nav>'
            f'<p class="note">Not sure what fits? Ask us which system fits your water.</p></aside>')
    list_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Water treatment equipment catalog", "url": url, "description": DESC,
               "mainEntity": {"@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "url": SITE + h} for i, (n, h) in enumerate(items)]}}
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Equipment", "item": url}]}
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(TITLE)}</title>
<meta name="description" content="{esc(DESC)}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="website">
<meta property="og:title" content="{esc(TITLE)}">
<meta property="og:description" content="{esc(DESC)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/opt/{C['sections'][0]['cards'][0]['photo']}-1600.webp">
<link rel="stylesheet" href="/assets/site.css?v=8">
<style>{CSS}.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}</style>
<script type="application/ld+json">{json.dumps(list_ld)}</script>
<script type="application/ld+json">{json.dumps(crumbs_ld)}</script>
</head>
<body>
{HEADER}
<main id="main">
<div class="shop">
  <p class="crumbs"><a href="/">Home</a> / Equipment</p>
  <h1>Equipment catalog</h1>
  <p class="lead">Water treatment equipment by category. We are an authorized Brio dealer and we help you choose. Ask us which system fits your water.</p>
  <p style="margin-top:24px"><a class="btn btn-primary" href="{BOOK}">Book a water test</a></p>
  <div class="shopgrid">
    {side}
    <div>
      {secs}
      <p class="legal">Brio is a trademark of its owner. AquaRemedy is an authorized Brio dealer.</p>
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
</body>
</html>
'''
