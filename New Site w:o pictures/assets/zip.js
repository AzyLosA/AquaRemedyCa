/* ZIP water lookup. Data: /assets/water-zip.json (built by tools/water_zip_page.py). The ZIP stays in the browser. */
(function () {
  var form = document.getElementById('zipform'), out = document.getElementById('zipres');
  if (!form || !out) return;
  var input = form.elements.zip, err = form.querySelector('.err'), data;

  function el(tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text) n.textContent = text;
    return n;
  }
  function link(text, href) {
    var a = el('a', '', text);
    a.href = href;
    if (/^https/.test(href)) a.rel = 'noopener';
    return a;
  }
  function grains(mg) { return mg / 17.12; }
  function range(lo, hi) {
    var a = Math.round(grains(lo)), b = Math.round(grains(hi));
    return a === b ? 'About ' + a : a + ' to ' + b;
  }
  /* USGS classes, mg/L as calcium carbonate */
  function level(mg) { return mg <= 60 ? 'soft' : mg <= 120 ? 'moderately hard' : mg <= 180 ? 'hard' : 'very hard'; }
  function meaning(lo, hi, rule) {
    if (lo > 180) return 'Very hard water. Expect white spots on glass and scale in the water heater. ' +
      (rule ? 'A softener would have real work to do, but read the rule below first.' : 'A softener has real work to do here.');
    if (hi > 180) return 'Anywhere from ' + level(lo) + ' to very hard, depending on which source reaches your street. Test before you decide on a softener.';
    if (hi > 120) return (level(lo) === level(hi) ? 'Hard' : 'Between moderately hard and hard') +
      '. You will probably see spots on glass. Whether a softener is worth it depends on the reading at your tap.';
    return 'Moderately hard at most. Many homes do fine without a softener.';
  }
  var RULES = {
    scv: 'The Santa Clarita Valley does not allow softeners that rinse salt into the sewer.',
    irwd: 'Irvine Ranch Water District does not allow softeners that rinse salt into the sewer.',
    lv: 'State orders cite a prohibition on softeners that rinse salt into the Las Virgenes and Triunfo sewer system. Ask the district before you buy one.',
    sewer: 'We found a local rule here against softeners that rinse salt into the sewer.'
  };

  function card(id, zip) {
    var u = data.utilities[id], c = el('section', 'zu'), h = u.hardness, zone;
    c.appendChild(el('h3', '', u.name));
    if (u.zones) { zone = u.zones[data.ladwp_zones[zip] || 'main']; h = zone.hardness; }
    if (h) {
      var v = h.map(function (x) { return x[1]; }), lo = Math.min.apply(0, v), hi = Math.max.apply(0, v);
      var big = el('p', 'big', range(lo, hi) + ' ');
      big.appendChild(el('span', 'unit', 'grains per gallon of hardness'));
      c.appendChild(big);
      var s = el('div', 'scale'), i = el('i'), top = 20;
      s.setAttribute('aria-hidden', 'true');
      var x1 = Math.min(grains(lo), top) / top * 100, x2 = Math.min(grains(hi), top) / top * 100;
      i.style.left = Math.min(x1, 98) + '%';
      i.style.width = Math.max(0, x2 - x1) + '%';
      s.appendChild(i); c.appendChild(s);
      var t = el('div', 'ticks'); t.setAttribute('aria-hidden', 'true');
      ['Soft', 'Moderate', 'Hard', 'Very hard'].forEach(function (x) { t.appendChild(el('span', '', x)); });
      c.appendChild(t);
      c.appendChild(el('p', '', meaning(lo, hi, u.rule)));
      if (h.length > 1) {
        c.appendChild(el('p', '', 'Average by source:'));
        var ul = el('ul');
        h.forEach(function (x) { ul.appendChild(el('li', '', x[0] + ': ' + grains(x[1]).toFixed(1) + ' grains (' + Math.round(x[1]) + ' mg/L)')); });
        c.appendChild(ul);
      }
    } else {
      c.appendChild(el('p', '', "We haven't confirmed this utility's hardness figure, so we won't guess. Its yearly water quality report lists it, and a test at your tap answers it in minutes."));
    }
    var cl = u.kind === 'chloramine' ? 'Disinfected with chloramine' : u.kind === 'both' ? 'Disinfected with chlorine and chloramine' : u.chlorine ? 'Chlorine residual' : '';
    if (u.chlorine) cl += ': ' + u.chlorine + ' mg/L on average. The federal limit is 4.';
    else if (cl) cl += '.';
    if (cl) {
      var p = el('p', '', cl + ' ');
      if (u.kind) { p.appendChild(link('What takes the smell out', '/guides/chloramine-los-angeles')); }
      c.appendChild(p);
    }
    if (u.rule) {
      var r = el('p', '', RULES[u.rule] + ' ');
      r.appendChild(link('See the rules and what you can use instead', '/guides/water-softener-rules'));
      c.appendChild(r);
    }
    var l = el('p', 'links');
    if (u.report) l.appendChild(link(u.supplier ? "Supplier's water report" : 'Official water report', u.report));
    l.appendChild(link('Contaminants on EWG', 'https://www.ewg.org/tapwater/system.php?pws=' + (u.ewg || id)));
    c.appendChild(l);
    var note = [];
    if (u.supplier) note.push('Figures come from the wholesale supplier, ' + u.supplier + '.');
    if (h) note.push(u.year ? 'Utility averages, ' + u.year + ' data.' : 'The city website gives this figure without a date.');
    if (note.length) c.appendChild(el('p', 'fine2', note.join(' ')));
    return c;
  }

  function show(zip) {
    var z = data.zips[zip];
    out.textContent = '';
    if (!z) {
      out.appendChild(el('h2', '', 'We don’t have ' + zip + ' yet'));
      var p = el('p', '', 'This tool covers home ZIP codes in Los Angeles, Ventura and Orange counties. PO box ZIPs are not included. You can ');
      p.appendChild(link('look up ' + zip + ' on EWG', 'https://www.ewg.org/tapwater/search-results.php?zip5=' + zip + '&searchtype=zip'));
      p.appendChild(document.createTextNode(' or call us at '));
      p.appendChild(link('(818) 658-2558', 'tel:+18186582558'));
      p.appendChild(document.createTextNode('.'));
      out.appendChild(p);
      return;
    }
    var h = el('h2', '', 'Water in ' + z.p + ', ' + zip);
    h.tabIndex = -1;
    out.appendChild(h);
    if (z.n) out.appendChild(el('p', 'hoods', 'Includes ' + z.n.join(', ')));
    if (z.u.length > 1) out.appendChild(el('p', 'many', 'More than one company supplies homes in this ZIP. The name on your water bill tells you which one is yours.'));
    /* companies we have nothing to say about yet share one card */
    var bare = z.u.filter(function (id) { var u = data.utilities[id]; return !u.hardness && !u.zones && !u.report && !u.rule; });
    if (bare.length < 2) bare = [];
    z.u.forEach(function (id) { if (bare.indexOf(id) < 0) out.appendChild(card(id, zip)); });
    if (bare.length) {
      var b = el('section', 'zu'), bl = el('ul');
      b.appendChild(el('h3', '', bare.length === z.u.length ? 'Who supplies this ZIP' : 'Also in this ZIP'));
      b.appendChild(el('p', '', "We haven't confirmed hardness figures for these companies, so we won't guess. A test at your tap answers it in minutes. Each name opens its contaminant page on EWG."));
      bare.forEach(function (id) {
        var li = el('li');
        li.appendChild(link(data.utilities[id].name, 'https://www.ewg.org/tapwater/system.php?pws=' + id));
        bl.appendChild(li);
      });
      b.appendChild(bl); out.appendChild(b);
    }
    if (z.g) {
      var g = el('p', '', 'Read more: ');
      g.appendChild(link(data.guides[z.g], '/guides/' + z.g));
      out.appendChild(g);
    }
    out.appendChild(el('p', 'fine2', 'These are averages for the whole utility, not a reading from your tap. EWG is an independent nonprofit; it is not connected with AquaRemedy and does not endorse us.'));
    h.focus({ preventScroll: true });
    h.scrollIntoView({ block: 'start', behavior: 'auto' });
  }

  function run(zip, push) {
    err.textContent = '';
    input.removeAttribute('aria-invalid');
    if (!/^\d{5}$/.test(zip)) {
      err.textContent = 'Enter a 5-digit ZIP code.';
      input.setAttribute('aria-invalid', 'true');
      input.focus();
      return;
    }
    input.value = zip;
    if (push) history.pushState(null, '', '?zip=' + zip);
    if (data) return show(zip);
    fetch('/assets/water-zip.json').then(function (r) {
      if (!r.ok) throw new Error(r.status);
      return r.json();
    }).then(function (d) { data = d; show(zip); }).catch(function () {
      err.textContent = 'The lookup didn’t load. Check your connection and try again.';
    });
  }
  function fromUrl() {
    var q = new URLSearchParams(location.search).get('zip');
    if (q) run(q.trim(), false); else out.textContent = '';
  }
  form.addEventListener('submit', function (e) { e.preventDefault(); run(input.value.trim(), true); });
  window.addEventListener('popstate', fromUrl);
  fromUrl();
})();
