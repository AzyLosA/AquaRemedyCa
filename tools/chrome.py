BOOK = "https://online-booking.workiz.com/?ac=44762d12f9fe8ab3c8d2fd078a03f3ecd911e3251755bb690c6f842ab5299fee"
SPRITE = '''<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<linearGradient id="lg-drop" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8cc3d2"/><stop offset="1" stop-color="#1d5f80"/></linearGradient>
<symbol id="i-phone" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-check" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><path d="m8 12.3 2.7 2.7L16 9.7"/></symbol>
<symbol id="i-clock" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round"><circle cx="12" cy="12" r="9.5"/><path d="M12 7v5l3 2"/></symbol>
<symbol id="i-flask" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M9 3h6M10 3v6L4.6 18.4A1.7 1.7 0 0 0 6 21h12a1.7 1.7 0 0 0 1.4-2.6L14 9V3"/><path d="M7.5 15h9"/></symbol>
<symbol id="i-wrench" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a4 4 0 0 0 5 5L21 13a7 7 0 0 1-8.4 1.6l-6.3 6.3a2.1 2.1 0 0 1-3-3l6.3-6.3A7 7 0 0 1 11 3.3z"/></symbol>
<symbol id="i-doc" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></symbol>
<symbol id="i-spots" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3c3 4 6 7 6 10.5a6 6 0 0 1-12 0C6 10 9 7 12 3z"/><circle cx="10" cy="14" r="1"/><circle cx="13.5" cy="11.5" r=".8"/><circle cx="13" cy="16" r=".8"/></symbol>
<symbol id="i-nose" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 14c2-2 4-2 6 0s4 2 6 0 3-2 4-1"/><path d="M4 9c2-2 4-2 6 0s4 2 6 0 3-2 4-1"/><path d="M4 19c2-2 4-2 6 0s4 2 6 0 3-2 4-1"/></symbol>
<symbol id="i-hair" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20c0-6 2-12 8-15 6 3 8 9 8 15"/><path d="M8 20c0-4 1-8 4-10 3 2 4 6 4 10"/><path d="M12 10v10"/></symbol>
<symbol id="i-leak" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M3 7h9a3 3 0 0 1 3 3v1"/><path d="M3 4v6"/><path d="M15 15c1.4 1.8 2.5 3 2.5 4.2a2.5 2.5 0 0 1-5 0c0-1.2 1.1-2.4 2.5-4.2z"/><path d="M19 9l2-2M19 13h2"/></symbol>
</defs></svg>'''
LOGO = '<a class="brand" href="/" aria-label="AquaRemedy home"><svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><path d="M16 2.5c5.2 6.6 10.5 11.9 10.5 17.5a10.5 10.5 0 0 1-21 0C5.5 14.4 10.8 9.1 16 2.5z" fill="url(#lg-drop)"/><path d="M10.8 20.5a5.2 5.2 0 0 0 5.2 5.2" stroke="#fff" stroke-width="2.2" stroke-linecap="round" fill="none" opacity=".9"/></svg><span>Aqua<b>Remedy</b></span></a>'
NAV = [("/equipment/softener","Softeners"),("/equipment/whole-house","Whole house filters"),("/equipment/ro","Drinking water"),("/equipment/smart","Leak protection"),("/guides/","Guides")]
def header(current=None):
    cur = ' aria-current="page"'
    links = ''.join(f'<a href="{h}"{cur if h==current else ""}>{t}</a>' for h,t in NAV)
    return f'''{SPRITE}
<a class="skip" href="#main">Skip to content</a>
<header class="top">
  <div class="wrap">
    {LOGO}
    <nav class="nav" aria-label="Main">{links}</nav>
    <a class="tel" href="tel:+18186582558"><svg aria-hidden="true"><use href="#i-phone"/></svg>(818) 658-2558</a>
    <a class="btn btn-primary btn-sm" href="{BOOK}">Book a water test</a>
    <details class="menu"><summary aria-label="Open menu"><svg aria-hidden="true"><use href="#i-menu"/></svg></summary><nav aria-label="Mobile">{links}<a href="tel:+18186582558">Call (818) 658-2558</a><a class="btn btn-primary" href="{BOOK}">Book a water test</a></nav></details>
  </div>
</header>'''
FOOTER = f'''<footer>
  <div class="wrap">
    <div class="cols">
      <div>
        <h4>AquaRemedy</h4>
        <p>Water treatment for homes and businesses.<br>15233 Ventura Blvd, Suite 500, Sherman Oaks, CA 91403<br>Every day 9 am – 8 pm · <a href="tel:+18186582558" style="display:inline">(818) 658-2558</a></p>
        <p style="margin-top:12px">Brands we install and service: Chandler Systems, US Water Systems, Brio, DROP and most others.</p>
      </div>
      <div>
        <h4>Systems</h4>
        <a href="/equipment/softener">Water softeners</a>
        <a href="/equipment/whole-house">Whole house filters</a>
        <a href="/equipment/ro">Drinking water (RO)</a>
        <a href="/equipment/smart">Leak protection</a>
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
    <div class="fine"><span>© 2026 AquaRemedy CA</span><a href="https://maps.app.goo.gl/63tp7vv8SpdgB3py7">Google</a><a href="https://www.yelp.com/biz/aqua-remedy-los-angeles-3">Yelp</a><a href="https://www.thumbtack.com/ca/sherman-oaks/water-softening/aquaremedy-smart-water-filters/service/545327910515572748">Thumbtack</a><a href="https://www.instagram.com/aquaremedysolutions/">Instagram</a><a href="/privacy-policy">Privacy</a><a href="/terms-of-use">Terms</a></div>
  </div>
</footer>
<div class="bar">
  <a class="btn btn-quiet" href="tel:+18186582558">Call</a>
  <a class="btn btn-primary" href="{BOOK}">Book a test</a>
</div>'''
HEAD_EXTRA = '<link rel="preload" href="/assets/fonts/fraunces-latin.woff2" as="font" type="font/woff2" crossorigin>\n<link rel="preload" href="/assets/fonts/inter-latin.woff2" as="font" type="font/woff2" crossorigin>\n<meta name="theme-color" content="#fbfaf7">\n<link rel="icon" href="/favicon.svg" type="image/svg+xml">'
