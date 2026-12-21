"""Equipment hub page (/equipment/): a browsable overview of every equipment category. Called from build.py."""
import json

CSS = """.hub{max-width:calc(960px + 2*var(--gutter));margin:0 auto 0 max(0px,calc((100% - var(--max))/2));box-sizing:border-box;padding:48px var(--gutter) 64px}.hub h1{margin-bottom:16px;font-size:clamp(30px,3.6vw,42px)}.hub .crumbs{font-size:14px;color:var(--slate);margin:0 0 16px}.hub section{padding:0}.hub h2{font-size:26px;line-height:1.25;margin:48px 0 16px}
.hgrid{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(2,1fr);gap:20px}.hgrid li{border:1px solid var(--line);border-radius:var(--r-md);background:#fff}.hgrid{align-items:start}.hgrid a.card{display:block;padding:24px;color:inherit;text-decoration:none;height:100%;box-sizing:border-box}.hgrid a.card:hover,.hgrid a.card:focus-visible{border-color:var(--water)}.hgrid li:hover{border-color:var(--water)}.hgrid h3{font-size:20px;line-height:1.3;margin:0 0 8px}.hgrid p{margin:0 0 12px;font-size:16px;line-height:1.55;color:var(--slate)}.hgrid .go{font-size:15px;font-weight:500;color:var(--water)}.hgrid .sub{display:block;margin-top:4px;padding:0 24px 20px;font-size:15px}
@media (max-width:700px){.hgrid{grid-template-columns:1fr}}"""

TITLE = "Water Treatment Equipment: Softeners, Whole House, Drinking Water, Leak Protection | AquaRemedy"
DESC = "Browse the water treatment equipment we work with: water softeners, whole house filtration, drinking water (reverse osmosis) and smart leak protection. Ask us which system fits your water."

SECTIONS = [
    ("Drinking water", [
        ("Drinking water systems (reverse osmosis)", "A dedicated faucet for drinking and cooking water, tank or tankless, with options such as a mineral stage.", "/equipment/ro",
         ("Brio drinking water equipment: models and specifications", "/equipment/brio-drinking-water")),
    ]),
    ("Whole house", [
        ("Whole house filtration", "Treats the water where it enters the home, so every tap gets it. Sized to your flow and your water.", "/equipment/whole-house", None),
        ("Water softeners", "Salt-based systems for hard water: less scale on fixtures, glass and appliances, and less soap used.", "/equipment/softener", None),
    ]),
    ("Protection", [
        ("Smart leak protection", "A sensor and automatic shutoff valve that can stop water when a leak is detected.", "/equipment/smart", None),
    ]),
    ("Start from the problem", [
        ("Hard water and scale", "White spots, crusty fixtures and cloudy glassware: what causes them and what helps.", "/equipment/hard-water-scale", None),
        ("Chlorine smell and bad taste", "Why tap water can smell like a pool, and which systems address it.", "/equipment/chlorine-smell-bad-taste", None),
        ("Dry skin and hair", "How water quality can show up in the shower, and what to look at first.", "/equipment/skin-hair-issues", None),
        ("Water guides", "Plain guides to Los Angeles tap water with sources you can check.", "/guides/", None),
    ]),
]


def hub_page(HEADER, FOOTER, esc, BOOK, SITE):
    url = f"{SITE}/equipment/"
    secs = ''
    items = []
    for si, (h2, cards) in enumerate(SECTIONS):
        lis = ''
        for name, text, href, sub in cards:
            items.append((name, href))
            extra = f'<a class="sub" href="{sub[1]}">{esc(sub[0])} &rarr;</a>' if sub else ''
            if sub: items.append((sub[0], sub[1]))
            lis += (f'<li><a class="card" href="{href}"><h3>{esc(name)}</h3><p>{esc(text)}</p><span class="go">See details &rarr;</span></a>{extra}</li>')
        secs += f'<section aria-labelledby="s-{si}"><h2 id="s-{si}">{esc(h2)}</h2><ul class="hgrid">{lis}</ul></section>'
    list_ld = {"@context": "https://schema.org", "@type": "CollectionPage", "name": "Water treatment equipment", "url": url, "description": DESC,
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
<link rel="stylesheet" href="/assets/site.css?v=8">
<style>{CSS}</style>
<script type="application/ld+json">{json.dumps(list_ld)}</script>
<script type="application/ld+json">{json.dumps(crumbs_ld)}</script>
</head>
<body>
{HEADER}
<main id="main">
<div class="hub">
  <p class="crumbs"><a href="/">Home</a> / Equipment</p>
  <h1>Water treatment equipment</h1>
  <p class="lead">A quick look at the systems we work with. Open any section to read how it works. Not sure what fits? Ask us which system fits your water.</p>
  <p style="margin-top:28px"><a class="btn btn-primary" href="{BOOK}">Book a water test</a></p>
  {secs}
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
