import json, html, sys, os
ROOT = sys.argv[1]
BOOK = "https://online-booking.workiz.com/?ac=44762d12f9fe8ab3c8d2fd078a03f3ecd911e3251755bb690c6f842ab5299fee"
SITE = "https://aquaremedyca.com"

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chrome import header, FOOTER, HEAD_EXTRA
HEADER = header()

def esc(t): return html.escape(t, quote=True)

def page(p):
    d = p.get('dir','equipment')
    url = f"{SITE}/{d}/{p['slug']}"
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]}
    svc_ld = {"@context":"https://schema.org","@type":"Article","headline":p['h1'],"description":p['desc'],"author":{"@type":"Organization","name":"AquaRemedy","url":SITE+"/"},"publisher":{"@id":f"{SITE}/#business"},"dateModified":"2026-12-15","url":url} if d=='guides' else {"@context":"https://schema.org","@type":"Service","name":p['service'],"serviceType":p['service'],"areaServed":["Los Angeles County, CA","Ventura County, CA","Orange County, CA"],"provider":{"@id":f"{SITE}/#business","@type":"LocalBusiness","name":"AquaRemedy","telephone":"+1-818-658-2558","url":SITE+"/"},"url":url}
    crumbs_ld = {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":SITE+"/"},{"@type":"ListItem","position":2,"name":p['h1'],"item":url}]}
    body = []
    for kind, val in p['body']:
        if kind=='h2': body.append(f'<h2>{esc(val)}</h2>')
        elif kind=='p': body.append(f'<p>{esc(val)}</p>')
        elif kind=='ul': body.append('<ul>'+''.join(f'<li>{esc(x)}</li>' for x in val)+'</ul>')
        elif kind=='img':
            f,alt = val
            body.append(f'<img loading="lazy" src="/images/opt/{f}-1600.webp" srcset="/images/opt/{f}-800.webp 800w, /images/opt/{f}-1600.webp 1600w" sizes="(max-width:800px) 100vw, 760px" alt="{esc(alt)}">')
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
<meta property="og:image" content="{SITE}/images/opt/{hero_f}-1600.webp">
<link rel="stylesheet" href="/assets/site.css?v=5">
{HEAD_EXTRA}
<script type="application/ld+json">{json.dumps(svc_ld)}</script>
<script type="application/ld+json">{json.dumps(crumbs_ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
{header('/'+d+'/'+p['slug'] if d!='guides' else '/guides/')}
<main id="main">
<article class="article">
  <p class="crumbs"><a href="/">Home</a> / {'<a href="/guides/">Guides</a> / ' if d=='guides' else ''}{esc(p['h1'])}</p>
  <h1>{esc(p['h1'])}</h1>
  <p class="lead">{esc(p['lead'])}</p>
  <p style="margin-top:28px"><a class="btn btn-primary" href="{BOOK}">Book a water test</a></p>
  <img src="/images/opt/{hero_f}-1600.webp" srcset="/images/opt/{hero_f}-800.webp 800w, /images/opt/{hero_f}-1600.webp 1600w" sizes="(max-width:800px) 100vw, 760px" alt="{esc(hero_alt)}" fetchpriority="high">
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

PAGES = json.load(open(os.path.join(os.path.dirname(__file__),'pages.json'))) + json.load(open(os.path.join(os.path.dirname(__file__),'guides.json')))
for p in PAGES:
    os.makedirs(os.path.join(ROOT,p.get('dir','equipment')),exist_ok=True); open(os.path.join(ROOT,p.get('dir','equipment'),p['slug']+'.html'),'w').write(page(p))
    print('wrote', p['slug'])

# guides index
G=[p for p in PAGES if p.get('dir')=='guides']
items=''.join(f'<li><a href="/guides/{p["slug"]}"><h3>{esc(p["h1"])}</h3><p>{esc(p["desc"])}</p></a></li>' for p in G)
idx=f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Water Guides for Los Angeles Homes | AquaRemedy</title>
<meta name="description" content="Plain guides to Los Angeles tap water, chloramine, hard water, softeners, reverse osmosis and water pressure, with sources you can check.">
<link rel="canonical" href="{SITE}/guides/">
<link rel="stylesheet" href="/assets/site.css?v=5">
{HEAD_EXTRA}
<style>.article .glist{{list-style:none;margin:32px 0 0;padding:0}}.glist li{{border-top:1px solid var(--line)}}.glist li:last-child{{border-bottom:1px solid var(--line)}}.glist a{{display:block;padding:24px 0;color:inherit;text-decoration:none}}.glist h3{{margin-bottom:6px}}.glist p{{margin:0;color:var(--slate);font-size:16px}}.glist a:hover h3{{color:var(--water)}}</style>
</head><body>
{header('/guides/')}
<main id="main"><div class="article"><p class="crumbs"><a href="/">Home</a> / Guides</p><h1>Water guides</h1><p class="lead">Short, plain guides for homeowners in Los Angeles. Every fact links to a source you can check.</p><ul class="glist">{items}</ul></div></main>
{FOOTER}
</body></html>
'''
os.makedirs(os.path.join(ROOT,'guides'),exist_ok=True)
open(os.path.join(ROOT,'guides','index.html'),'w').write(idx)
print('wrote guides index')
