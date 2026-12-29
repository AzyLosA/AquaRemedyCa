import json, html, sys, os
from PIL import Image
ROOT = sys.argv[1]
# --catalog-only: write only the Brio catalog page (live HTML of other pages has diverged from pages.json; do not regenerate them blindly)
CATALOG_ONLY = '--catalog-only' in sys.argv

def tall(f):
    p=os.path.join(ROOT,'images','opt',f+'-800.webp')
    try:
        w,h=Image.open(p).size
        return ' class="tall"' if h>w else ''
    except Exception:
        return ''
BOOK = "https://online-booking.workiz.com/?ac=44762d12f9fe8ab3c8d2fd078a03f3ecd911e3251755bb690c6f842ab5299fee"
SITE = "https://aquaremedyca.com"

HEADER = f'''<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/">AquaRemedy</a>
    <nav class="nav" aria-label="Main">
      <a href="/equipment/softener">Softeners</a>
      <a href="/equipment/whole-house">Whole house</a>
      <a href="/equipment/ro">Drinking water</a>
      <a href="/equipment/smart">Leak protection</a>
      <a href="/equipment/">Equipment</a>
      <a href="/guides/">Guides</a>
    </nav>
    <a class="tel" href="tel:+18186582558">(818) 658-2558</a>
    <a class="btn btn-primary btn-sm" href="{BOOK}">Book a water test</a>
    <details class="menu"><summary aria-label="Open menu"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></summary><nav aria-label="Mobile"><a href="/equipment/softener">Softeners</a><a href="/equipment/whole-house">Whole house</a><a href="/equipment/ro">Drinking water</a><a href="/equipment/smart">Leak protection</a><a href="/equipment/">Equipment</a><a href="/guides/">Guides</a><a href="tel:+18186582558">Call (818) 658-2558</a></nav></details>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <h4>AquaRemedy</h4>
        <p>Water treatment for homes and businesses.<br>15233 Ventura Blvd, Suite 500, Sherman Oaks, CA 91403<br>Every day 9 am – 8 pm · <a href="tel:+18186582558" style="display:inline">(818) 658-2558</a></p>
      </div>
      <div>
        <h4>Systems</h4>
        <a href="/equipment/">All equipment</a>
        <a href="/equipment/softener">Water softeners</a>
        <a href="/equipment/whole-house">Whole house filtration</a>
        <a href="/equipment/ro">Drinking water (RO)</a>
        <a href="/equipment/smart">Smart leak protection</a>
        <a href="/equipment/ro-repair">RO repair and filters</a>
        <a href="/equipment/softener-repair">Softener repair</a>
      </div>
      <div>
        <h4>Problems</h4>
        <a href="/equipment/hard-water-scale">Hard water and scale</a>
        <a href="/equipment/chlorine-smell-bad-taste">Chlorine smell and taste</a>
        <a href="/equipment/skin-hair-issues">Dry skin and hair</a>
        <a href="/guides/">Water guides</a>
        <a href="/guides/service-area">Service area</a>
      </div>
    </div>
    <div class="fine"><span>© 2026 AquaRemedy CA</span><a href="/privacy-policy">Privacy</a><a href="/terms-of-use">Terms</a></div>
  </div>
</footer>
<div class="bar">
  <a class="btn btn-quiet" href="tel:+18186582558">Call</a>
  <a class="btn btn-primary" href="{BOOK}">Book a test</a>
</div>'''

def esc(t): return html.escape(t, quote=True)

def page(p):
    d = p.get('dir','equipment')
    url = f"{SITE}/{d}/{p['slug']}"
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]}
    svc_ld = {"@context":"https://schema.org","@type":"Article","headline":p['h1'],"description":p['desc'],"author":{"@type":"Organization","name":"AquaRemedy","url":SITE+"/"},"publisher":{"@id":f"{SITE}/#business"},"dateModified":p.get("modified","2026-12-15"),"url":url} if d=='guides' else {"@context":"https://schema.org","@type":"Service","name":p['service'],"serviceType":p['service'],"areaServed":["Los Angeles County, CA","Ventura County, CA","Orange County, CA"],"provider":{"@id":f"{SITE}/#business","@type":"LocalBusiness","name":"AquaRemedy","telephone":"+1-818-658-2558","url":SITE+"/"},"url":url}
    crumbs_ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":p.get("crumb",p["h1"]),"item":url}]}
    body = []
    for kind, val in p['body']:
        if kind=='h2': body.append(f'<h2>{esc(val)}</h2>')
        elif kind=='p': body.append(f'<p>{esc(val)}</p>')
        elif kind=='ul': body.append('<ul>'+''.join(f'<li>{esc(x)}</li>' for x in val)+'</ul>')
        elif kind=='img':
            f,alt = val
            body.append(f'<img loading="lazy" src="/images/opt/{f}-1600.webp" srcset="/images/opt/{f}-800.webp 800w, /images/opt/{f}-1600.webp 1600w" sizes="(max-width:800px) 100vw, 760px" alt="{esc(alt)}"{tall(f)}>')
    faq_html = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q,a in p['faq'])
    hero_f, hero_alt = p['hero']
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['title'])}</title>
<meta name="description" content="{esc(p['desc'])}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article">
<meta property="og:title" content="{esc(p['title'])}">
<meta property="og:description" content="{esc(p['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE}/images/opt/{p.get('og',hero_f)}-1600.webp">
<link rel="stylesheet" href="/assets/site.css?v=8">
<script type="application/ld+json">{json.dumps(svc_ld)}</script>
<script type="application/ld+json">{json.dumps(crumbs_ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
{HEADER}
<main id="main">
<article class="article">
  <p class="crumbs"><a href="/">Home</a> / {'<a href="/guides/">Guides</a> / ' if d=='guides' else ''}{esc(p.get("crumb",p["h1"]))}</p>
  <h1>{esc(p['h1'])}</h1>
  <p class="lead">{esc(p['lead'])}</p>
  <img src="/images/opt/{hero_f}-1600.webp" srcset="/images/opt/{hero_f}-800.webp 800w, /images/opt/{hero_f}-1600.webp 1600w" sizes="(max-width:800px) 100vw, 760px" alt="{esc(hero_alt)}"{tall(hero_f)} fetchpriority="high">
  {''.join(body)}
  <h2>Questions</h2>
  <div class="faq">{faq_html}</div>
  <h2>Related</h2>
  <ul>{''.join(f'<li><a href="/{s if "/" in s else "equipment/"+s}">{esc(t)}</a></li>' for s,t in p['related'])}</ul>
  {('<h2>Sources</h2><ul>'+''.join(f'<li><a href="{u}">{esc(t)}</a></li>' for t,u in p['sources'])+'</ul>') if p.get('sources') else ''}
</article>
<section class="closing tint">
  <div class="wrap">
    <div><h2>Start with a water test.</h2><p class="lead">We measure your water at home and recommend only what the numbers call for.</p></div>
    <div class="ctas"><a class="btn btn-primary" href="{BOOK}">Book a water test</a><a class="btn btn-quiet" href="tel:+18186582558">Call (818) 658-2558</a></div>
  </div>
</section>
</main>
{FOOTER}
</body>
</html>
'''

PAGES = [] if CATALOG_ONLY else json.load(open(os.path.join(os.path.dirname(__file__),'pages.json'))) + json.load(open(os.path.join(os.path.dirname(__file__),'guides.json')))
for p in PAGES:
    os.makedirs(os.path.join(ROOT,p.get('dir','equipment')),exist_ok=True); open(os.path.join(ROOT,p.get('dir','equipment'),p['slug']+'.html'),'w').write(page(p))
    print('wrote', p['slug'])

# ZIP water lookup (tools/water_zip.json, tools/water_zip_map.json)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import water_zip_page

# guides index
G=[p for p in PAGES if p.get('dir')=='guides']
items=''.join(f'<li><a href="/guides/{p["slug"]}"><h3>{esc(p["h1"])}</h3><p>{esc(p["desc"])}</p></a></li>' for p in G)
idx=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Water Guides for Los Angeles Homes | AquaRemedy</title>
<meta name="description" content="Plain guides to Los Angeles tap water, chloramine, hard water, softeners, reverse osmosis and water pressure, with sources you can check.">
<link rel="canonical" href="{SITE}/guides/">
<link rel="stylesheet" href="/assets/site.css?v=8">
{water_zip_page.CSS}
<style>.article h1{{font-size:clamp(30px,3.2vw,38px)}}.article .glist{{list-style:none;margin:32px 0 0;padding:0}}.glist li{{border-top:1px solid var(--line)}}.glist li:last-child{{border-bottom:1px solid var(--line)}}.glist a{{display:block;padding:24px 0;color:inherit;text-decoration:none}}.glist h3{{margin-bottom:6px}}.glist p{{margin:0;color:var(--slate);font-size:16px}}.glist a:hover h3{{color:var(--water)}}</style>
</head><body>
{HEADER}
<main id="main"><div class="article"><p class="crumbs"><a href="/">Home</a> / Guides</p><h1>Water guides</h1><p class="lead">Short, plain guides for homeowners in Los Angeles. Every fact links to a source you can check.</p><div class="zipbox">{water_zip_page.form()}</div><ul class="glist">{items}</ul></div></main>
{FOOTER}
</body></html>
'''
if not CATALOG_ONLY:
    os.makedirs(os.path.join(ROOT,'guides'),exist_ok=True)
    open(os.path.join(ROOT,'guides','index.html'),'w').write(idx)
    print('wrote guides index')
    water_zip_page.build(HEADER, FOOTER, esc, BOOK, SITE, ROOT, G)

# Brio drinking water catalog (tools/brio_catalog.json)
sys.path.insert(0, os.path.dirname(__file__))
from brio_page import brio_page
os.makedirs(os.path.join(ROOT,'equipment'),exist_ok=True)
open(os.path.join(ROOT,'equipment','brio-drinking-water.html'),'w').write(brio_page(HEADER, FOOTER, esc, BOOK, SITE))
print('wrote brio-drinking-water')
import shop_pages
for k in shop_pages.build_all(HEADER, FOOTER, esc, BOOK, ROOT): pass

import seo_finish
seo_finish.main()
