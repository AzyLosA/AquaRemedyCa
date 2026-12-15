import json, html, sys, os
ROOT = sys.argv[1]
BOOK = "https://online-booking.workiz.com/?ac=44762d12f9fe8ab3c8d2fd078a03f3ecd911e3251755bb690c6f842ab5299fee"
SITE = "https://aquaremedyca.com"

HEADER = f'''<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="/">Aqua<span>Remedy</span></a>
    <nav class="nav" aria-label="Main">
      <a href="/equipment/softener.html">Softeners</a>
      <a href="/equipment/whole-house.html">Whole house</a>
      <a href="/equipment/ro.html">Drinking water</a>
      <a href="/equipment/smart.html">Leak protection</a>
      <a href="/#faq">FAQ</a>
    </nav>
    <a class="tel" href="tel:+18186582558">(818) 658-2558</a>
    <a class="btn btn-primary btn-sm" href="{BOOK}">Book a water test</a>
  </div>
</header>'''

FOOTER = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <h4>Aqua Remedy</h4>
        <p>Water treatment for homes and businesses.<br>15233 Ventura Blvd, Suite 500, Sherman Oaks, CA 91403<br>Every day 9 am – 8 pm · <a href="tel:+18186582558" style="display:inline">(818) 658-2558</a></p>
      </div>
      <div>
        <h4>Systems</h4>
        <a href="/equipment/softener.html">Water softeners</a>
        <a href="/equipment/whole-house.html">Whole house filtration</a>
        <a href="/equipment/ro.html">Drinking water (RO)</a>
        <a href="/equipment/smart.html">Smart leak protection</a>
      </div>
      <div>
        <h4>Problems</h4>
        <a href="/equipment/hard-water-scale.html">Hard water and scale</a>
        <a href="/equipment/chlorine-smell-bad-taste.html">Chlorine smell and taste</a>
        <a href="/equipment/skin-hair-issues.html">Dry skin and hair</a>
      </div>
    </div>
    <div class="fine"><span>© 2026 Aqua Remedy CA</span><a href="/privacy-policy.html">Privacy</a><a href="/terms-of-use.html">Terms</a></div>
  </div>
</footer>
<div class="bar">
  <a class="btn btn-quiet" href="tel:+18186582558">Call</a>
  <a class="btn btn-primary" href="{BOOK}">Book a test</a>
</div>'''

def esc(t): return html.escape(t, quote=True)

def page(p):
    url = f"{SITE}/equipment/{p['slug']}.html"
    faq_ld = {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in p['faq']]}
    svc_ld = {"@context":"https://schema.org","@type":"Service","name":p['service'],"serviceType":p['service'],"areaServed":["Los Angeles County, CA","Ventura County, CA","Orange County, CA"],"provider":{"@id":f"{SITE}/#business","@type":"LocalBusiness","name":"Aqua Remedy","telephone":"+1-818-658-2558","url":SITE+"/"},"url":url}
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
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">{json.dumps(svc_ld)}</script>
<script type="application/ld+json">{json.dumps(crumbs_ld)}</script>
<script type="application/ld+json">{json.dumps(faq_ld)}</script>
</head>
<body>
{HEADER}
<main id="main">
<article class="article">
  <p class="crumbs"><a href="/">Home</a> / {esc(p['h1'])}</p>
  <h1>{esc(p['h1'])}</h1>
  <p class="lead">{esc(p['lead'])}</p>
  <p style="margin-top:28px"><a class="btn btn-primary" href="{BOOK}">Book a water test</a></p>
  <img src="/images/opt/{hero_f}-1600.webp" srcset="/images/opt/{hero_f}-800.webp 800w, /images/opt/{hero_f}-1600.webp 1600w" sizes="(max-width:800px) 100vw, 760px" alt="{esc(hero_alt)}" fetchpriority="high">
  {''.join(body)}
  <h2>Questions</h2>
  <div class="faq">{faq_html}</div>
  <h2>Related</h2>
  <ul>{''.join(f'<li><a href="/equipment/{s}.html">{esc(t)}</a></li>' for s,t in p['related'])}</ul>
</article>
<section class="closing tint">
  <div class="wrap">
    <h2>Start with a water test.</h2>
    <p class="lead">We measure your water at home and recommend only what the numbers call for.</p>
    <div class="ctas"><a class="btn btn-primary" href="{BOOK}">Book a water test</a><a class="btn btn-quiet" href="tel:+18186582558">Call (818) 658-2558</a></div>
  </div>
</section>
</main>
{FOOTER}
</body>
</html>
'''

PAGES = json.load(open(os.path.join(os.path.dirname(__file__),'pages.json')))
for p in PAGES:
    open(os.path.join(ROOT,'equipment',p['slug']+'.html'),'w').write(page(p))
    print('wrote', p['slug'])
