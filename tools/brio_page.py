"""Brio drinking water catalog page. Data: tools/brio_catalog.json. Called from build.py."""
import json, os

CSS = """.catalog{max-width:calc(860px + 2*var(--gutter));margin:0 auto 0 max(0px,calc((100% - var(--max))/2));box-sizing:border-box;padding:48px var(--gutter) 64px}.catalog h1{margin-bottom:16px;font-size:clamp(30px,3.6vw,42px)}.catalog .crumbs{font-size:14px;color:var(--slate);margin:0 0 16px}.catalog section{padding:0}.catalog h2{font-size:28px;line-height:1.25;margin:56px 0 8px}.catalog .sintro{color:var(--slate);margin:0 0 8px}
.jump{list-style:none;display:flex;flex-wrap:wrap;gap:8px;margin:28px 0 0;padding:0}.jump a{display:inline-block;padding:8px 14px;border:1px solid var(--line);border-radius:999px;font-size:15px;text-decoration:none;color:var(--ink)}.jump a:hover{border-color:var(--water);color:var(--water)}
.bcard{border-top:1px solid var(--line);padding:32px 0}.bhead{display:grid;grid-template-columns:260px 1fr;gap:28px;align-items:start}.bph img{width:100%;height:auto;aspect-ratio:1/1;object-fit:contain;background:#fff;border:1px solid var(--line);border-radius:var(--r-md)}.bcard h3{font-size:22px;line-height:1.3;margin:0 0 8px}.models{font-size:15px;font-weight:500;color:var(--water-dark);margin:0 0 12px}.how{font-size:16px;line-height:1.6;margin:0}
table.spec{width:100%;border-collapse:collapse;margin:24px 0 12px;font-size:15px;line-height:1.5}.spec caption{text-align:left;font:600 14px/1.4 var(--display);color:var(--slate);padding-bottom:8px}.spec th,.spec td{text-align:left;vertical-align:top;padding:10px 12px;border-top:1px solid var(--line)}.spec tbody th{width:34%;font-weight:600;color:var(--ink)}.spec thead th{background:var(--mist);font-weight:600}.spec tr:last-child th,.spec tr:last-child td{border-bottom:1px solid var(--line)}.tw{position:relative;overflow-x:auto}.flt tbody th{width:18%}
.src{font-size:13px;line-height:1.5;color:var(--slate);margin:0}.legal{margin:56px 0 0;padding-top:20px;border-top:1px solid var(--line);font-size:14px;color:var(--slate)}
@media (max-width:700px){.bhead{grid-template-columns:1fr;gap:16px}.bph{max-width:320px}.spec tbody th{width:40%}.flt thead{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0)}.flt,.flt tbody,.flt tr,.flt th,.flt td{display:block;width:auto!important}.flt tr{border-top:1px solid var(--line);padding:12px 0}.flt th,.flt td{border:0!important;padding:2px 12px}.flt td::before{content:attr(data-l);display:block;font-weight:600;font-size:13px;color:var(--slate)}.flt tbody th{font-size:16px}}"""

TITLE = "Brio Drinking Water Equipment: Under-Sink RO, Smart Faucet, Instant Hot | AquaRemedy"
DESC = ("Brio under-sink reverse osmosis, smart faucet, mineral filter and instant hot water units, "
        "with the manufacturer's specifications. AquaRemedy is an authorized Brio dealer in Los Angeles.")

FAQ = [
    ("Is AquaRemedy an authorized Brio dealer?",
     "Yes. AquaRemedy is an authorized Brio dealer. We help you choose among Brio systems after a look at your water. Ask us which system fits your water."),
    ("Where do the specifications on this page come from?",
     "From the manufacturer, Brio: its product pages on briowater.com and its PDF manuals. Each card links to its source and shows the date we checked. Check briowater.com for current data."),
    ("How do I know which system fits my water?",
     "Start with a water test. We measure your water at home and help you choose from the numbers, whether that is one of these Brio systems or another option."),
]


def brio_page(HEADER, FOOTER, esc, BOOK, SITE):
    C = json.load(open(os.path.join(os.path.dirname(__file__), 'brio_catalog.json')))
    y, m, d = C['checked'].split('-')
    checked = f'{m}/{d}/{y}'  # people read MM/DD/YYYY
    url = f"{SITE}/equipment/brio-drinking-water"

    def src_line(c):
        links = f'<a href="{esc(c["source_url"])}" rel="noopener">product page</a>'
        if c.get('spec_sheet_url'):
            links += f', <a href="{esc(c["spec_sheet_url"])}" rel="noopener">spec sheet (PDF)</a>'
        return (f'<p class="src">Specifications from the manufacturer, Brio. Source: {links}. '
                f'Check briowater.com for current data. Date checked: {checked}.</p>')

    def card(c, first=False):
        rows = ''.join(f'<tr><th scope="row">{esc(k)}</th><td>{esc(v)}</td></tr>' for k, v in c['specs'])
        f = c['photo']
        lazy = '' if first else ' loading="lazy"'
        img = (f'<img src="/images/opt/{f}-800.webp" srcset="/images/opt/{f}-800.webp 800w, /images/opt/{f}-1600.webp 1600w" '
               f'sizes="(max-width:700px) 100vw, 260px" width="800" height="800" alt="{esc(c["photo_alt"])}"{lazy}>')
        return (f'<article class="bcard" id="{c["id"]}"><div class="bhead"><div class="bph">{img}</div>'
                f'<div><h3>{esc(c["name"])}</h3><p class="models">{esc(c["variants"])}</p>'
                f'<p class="how"><strong>How it works.</strong> {esc(c["how"])}</p></div></div>'
                f'<table class="spec"><caption>Specifications, {esc(c["name"])}</caption><tbody>{rows}</tbody></table>'
                f'{src_line(c)}</article>')

    secs, nav, n = '', [], 0
    for s in C['sections']:
        nav.append((s['id'], s['h2']))
        cards = ''.join(card(c, first=(n == 0 and i == 0)) for i, c in enumerate(s['cards']))
        n += 1
        secs += (f'<section aria-labelledby="h-{s["id"]}"><h2 id="h-{s["id"]}">{esc(s["h2"])}</h2>'
                 f'<p class="sintro">{esc(s["intro"])}</p>{cards}</section>')

    F = C['filters']
    nav.append((F['id'], F['h2']))
    frows = ''.join(
        f'<tr><th scope="row">{esc(r["series"])}</th><td data-l="Cartridge models">{esc(r["cartridges"])}</td><td data-l="Interval per manufacturer">{esc(r["interval"])}</td>'
        f'<td data-l="Source"><a href="{esc(r["source_url"])}" rel="noopener">Source<span class="sr"> for {esc(r["series"])}</span></a></td></tr>'
        for r in F['rows'])
    secs += (f'<section aria-labelledby="h-{F["id"]}"><h2 id="h-{F["id"]}">{esc(F["h2"])}</h2><p class="sintro">{esc(F["intro"])}</p>'
             f'<div class="tw"><table class="spec flt"><caption>Replacement cartridges by series</caption>'
             f'<thead><tr><th scope="col">Series</th><th scope="col">Cartridge models</th><th scope="col">Interval per manufacturer</th><th scope="col">Source</th></tr></thead>'
             f'<tbody>{frows}</tbody></table></div>'
             f'<p class="src">Specifications from the manufacturer, Brio. Source: the product page linked on each line. '
             f'Check briowater.com for current data. Date checked: {checked}.</p></section>')

    jump = ''.join(f'<li><a href="#h-{i}">{esc(t)}</a></li>' for i, t in nav)
    cards_all = [c for s in C['sections'] for c in s['cards']]
    first_photo = cards_all[0]['photo']

    faq_ld = {"@context": "https://schema.org", "@type": "FAQPage",
              "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    list_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Brio drinking water equipment",
               "url": url, "description": DESC,
               "mainEntity": {"@type": "ItemList", "itemListElement": [
                   {"@type": "ListItem", "position": i + 1, "name": c['name'], "url": f"{url}#{c['id']}"}
                   for i, c in enumerate(cards_all)]}}
    crumbs_ld = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Drinking water systems", "item": SITE + "/equipment/ro"},
        {"@type": "ListItem", "position": 3, "name": "Brio drinking water equipment", "item": url}]}
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)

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
<meta property="og:image" content="{SITE}/images/opt/{first_photo}-1600.webp">
<link rel="stylesheet" href="/assets/site.css?v=8">
<style>{CSS}.sr{{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}}</style>
<script type="application/ld+json">{json.dumps(list_ld)}</script>
<script type="application/ld+json">{json.dumps(crumbs_ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
{HEADER}
<main id="main">
<div class="catalog">
  <p class="crumbs"><a href="/">Home</a> / <a href="/equipment/ro">Drinking water systems</a> / Brio equipment</p>
  <h1>Brio drinking water equipment</h1>
  <p class="lead">We are an authorized Brio dealer. Below is the Brio under-sink lineup with the manufacturer's published specifications. We help you choose: ask us which system fits your water.</p>
  <p style="margin-top:28px"><a class="btn btn-primary" href="{BOOK}">Book a water test</a></p>
  <nav aria-label="On this page"><ul class="jump">{jump}</ul></nav>
  {secs}
  <h2>Questions</h2>
  <div class="faq">{faq_html}</div>
  <p class="legal">Brio is a trademark of its owner. AquaRemedy is an authorized Brio dealer.</p>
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
