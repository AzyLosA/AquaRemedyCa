"""Extra Brio families (accessories, bottles, stands, crocks, cooler bases, resin, RO wrench) for tools/catalog/brio.json.
Called from brio_import.build(). Facts come from the product text on briowater.com (products.json body_html); descriptions are ours.
Only products that are in stock on briowater.com are used. Names that mark a product as discontinued (handle contains "nla") are skipped.
No price fields are read or stored."""
import re

H = 'https://briowater.com'


def _text(p):
    t = p.get('body_html') or ''
    t = re.sub(r'<(/tr|/li|/p|br)[^>]*>', '\n', t); t = re.sub(r'<[^>]+>', ' ', t)
    for a, b in (('&amp;', '&'), ('&quot;', '"'), ('&nbsp;', ' '), ('&;', '&'), ('&#39;', "'"), ('&lt;', '<')): t = t.replace(a, b)
    return re.sub(r'[ \t]+', ' ', t)


def _sku(p): return p['variants'][0].get('sku') or ''


def _ok(p): return any(v.get('available') for v in p['variants']) and 'nla' not in p['handle']


# (family id, category, name, how, [skus], [(sku, image index)], specs, note, per-variant label/facts function)
def build_extra(A, checked):
    by = {_sku(p): p for p in A if _ok(p)}

    def fam(fid, cat, name, how, skus, photos, label, facts=None, specs=None, note=None, see=None, see_links=None, ord_=9):
        ps = [by[s] for s in skus if s in by]
        if not ps: return None
        vs = []
        for p in ps:
            f = facts(p) if facts else {}
            vs.append({'model': _sku(p), 'label': label(p), 'facts': f, 'url': f'{H}/products/{p["handle"]}'})
        srcs = []
        for sku, i in photos:
            p = by.get(sku)
            if p and len(p['images']) > i: srcs.append(p['images'][i]['src'])
        out = {'ord': ord_, 'id': fid, 'brand': 'Brio', 'cat': cat, 'name': name,
               'photos': ['prod-brio-' + fid] + [f'prod-brio-{fid}-{i}' for i in range(2, len(srcs) + 1)], 'photo_src': srcs,
               'how': how, 'variants': vs, 'checked': checked}
        if specs: out['specs'] = specs
        if note: out['note'] = note
        if see: out['see'] = see
        if see_links: out['see_links'] = see_links
        return out

    out = []
    lab_title = lambda p: re.sub(r'\s+', ' ', p['title']).strip()

    # ---- cooler bases (risers)
    base_label = {'ACWC745': '745 series', 'ACWC740': '740 series', 'ACWC320ICE': '320 series with ice', 'ACWC45ICE': '420 and 520 series with ice',
                  'ACWC720ICE': 'Moderna 720 series with ice', 'ACWC730': '730 series', 'ACWC3457': 'Selected 300, 400, 500 and 700 series',
                  'ACWC430': '430 series', 'ACWC530': '530 series'}
    def base_facts(p):
        t = _text(p); f = {}
        m = re.search(r'adds ([\d.]+)"', t, re.I)
        if m: f['adds'] = m.group(1) + ' in'
        m = re.search(r'Compatibility:\s*fits\s*([^\n]+)', t)
        if m: f['fits'] = re.sub(r'\s*,\s*', ', ', re.sub(r'\s+,', ',', m.group(1).strip()))
        return f
    out.append(fam('accessories-cooler-bases', 'accessories', 'Brio cooler bases for floor-standing dispensers',
        'A base that lifts a floor-standing dispenser so you do not have to bend to fill a glass or a bottle. Each base is made for certain dispenser series, so check the models it fits before you choose one. Bracket hardware, no-slip feet and an anti-tip shape are part of the design.',
        list(base_label), [('ACWC745', 0), ('ACWC320ICE', 0), ('ACWC720ICE', 0), ('ACWC3457', 0)], lambda p: base_label[_sku(p)], base_facts,
        see_links=[['Brio bottom-load dispensers', '/equipment/catalog/dispensers'], ['Brio ice and water dispensers', '/equipment/catalog/ice-machines']]))

    # ---- crocks
    def crock_label(p):
        t = lab_title(p).replace('GEO Porcelain Ceramic Crock Water Dispenser', '').strip(' -')
        return t.replace('w/ Stand - ', '').replace('w/ Stand', '').strip(' -') or 'Standard'
    def crock_facts(p):
        return {'stand': '8 in wood stand included' if re.search(r'w/ Stand', p['title']) else 'No stand'}
    crocks = [s for s in by if s.startswith('CKOVI')]
    order = ['CKOVISWHT', 'CKOVISBLU', 'CKOVISBLK', 'CKOVISPGRN', 'CKOVISHSPBLKOR', 'CKOVIGRNS', 'CKOVIBLUS', 'CKOVIBLKS', 'CKOVIWSSWHT', 'CKOVIWSSBLU', 'CKOVIWSSBLK', 'CKOVIWSSBLUS']
    out.append(fam('accessories-crocks', 'accessories', 'Brio GEO porcelain crock water dispensers',
        'A ceramic crock that sits on a counter and holds a 3- or 5-gallon water bottle upside down. You pour from the faucet on the front. It needs no power. The lid and the faucet come with each crock, and some versions come with a wood stand.',
        [s for s in order if s in crocks], [('CKOVIWSSWHT', 0), ('CKOVIWSSBLU', 0), ('CKOVIWSSBLK', 0), ('CKOVISPGRN', 0)], crock_label, crock_facts,
        specs=[['Holds', '3- and 5-gallon plastic water bottles'], ['Size', '9 1/2 in high x 9 3/4 in wide'], ['Included', 'Lid and non-spill faucet'],
               ['Material', 'Ceramic crock and food-grade parts, BPA-free'], ['Cleaning', 'Dishwasher safe']],
        see=['accessories-crock-stand', 'accessories-bottles']))

    out.append(fam('accessories-crock-stand', 'accessories', 'Brio 30-inch wood stand for crock dispensers',
        'A floor stand for the GEO porcelain crocks. It is 30 inches tall and fits into a corner or a narrow space. The crock and the bottle are sold separately.',
        ['STW30N'], [('STW30N', 0), ('STW30N', 1), ('STW30N', 2), ('STW30N', 4)], lambda p: 'Assorted colors',
        specs=[['Height', '30 in'], ['Fits', 'All GEO porcelain crocks'], ['Not included', 'Crock and bottle']], see=['accessories-crocks']))

    # ---- bottle stands
    stand_label = {'STMB4855A': 'Stainless steel, black', 'STM4855A': 'Stainless steel, white', 'STM4855W': 'Metal-plated', 'STMB4855W': 'Metal-plated, black', 'STM4855B': 'Foldable, black'}
    def stand_facts(p):
        f = {'caps': '48 mm and 55 mm screw cap valves'}
        m = re.search(r'Measurements:\s*([^\n]+)', _text(p))
        if m: f['size'] = m.group(1).strip()
        return f
    out.append(fam('accessories-bottle-stands', 'accessories', 'Brio countertop stands for 3- and 5-gallon bottles',
        'A metal cradle that holds a 3- or 5-gallon bottle on its side on a counter or table. You tilt the bottle in and dispense from the valve. No assembly and no power are needed. Valves for 48 mm and 55 mm bottle necks come with it.',
        list(stand_label), [('STMB4855A', 0), ('STM4855A', 0), ('STM4855W', 0), ('STM4855B', 0)], lambda p: stand_label[_sku(p)], stand_facts,
        see=['accessories-bottles', 'accessories-caps']))

    # ---- bottles
    def bottle_facts(p):
        t = _text(p); f = {}
        m = re.search(r'(\d)-gallon capacity', t) or re.search(r'capacity of (\d) gallons', t) or re.search(r'(\d)-Gallon', p['title'], re.I) or re.search(r'(\d) Gallon', p['title'])
        if m: f['capacity'] = m.group(1) + ' gal'
        m = re.search(r'([\d.]+)"\s*diameter and ([\d.]+)\s*inches in height', t) or re.search(r'([\d.]+)" diameter, ([\d.]+)" height', t) or re.search(r'sized at ([\d.]+) inches in diameter and ([\d.]+) inches in height', t)
        if m: f['size'] = f'{m.group(1)} in diameter, {m.group(2)} in high'
        m = re.search(r'(\d+) ?mm (?:screw cap|screw)', t) or re.search(r'(\d+)-millimeter screw cap', t)
        if m: f['cap'] = m.group(1) + ' mm screw cap'
        if 'BPA' in t and 'free of BPA' in t: f['material'] = 'BPA-free plastic'
        elif 'olycarbonate' in p['title']: f['material'] = 'Polycarbonate'
        elif 'lass' in p['title']: f['material'] = 'Glass'
        return f
    def bottle_label(p):
        t = lab_title(p)
        for a in ('Two Gallon Polycarbonate Plastic Reusable Water Bottle with Screw Cap', ): t = t.replace(a, '2-Gallon Polycarbonate Water Bottle w/ Screw Cap')
        t = re.sub(r' - SKU: \w+', '', t)
        return t.replace('Water Bottle w/ ', 'bottle, ').replace('Water Bottle', 'bottle')
    out.append(fam('accessories-bottles', 'accessories', 'Brio reusable 2- to 5-gallon water bottles',
        'Refillable bottles for top-load coolers, stands and crocks. They come in plastic (BPA-free or polycarbonate) and in glass, in 2-, 3- and 5-gallon sizes. The cap type and the neck size differ by bottle, so match the cap to the bottle.',
        ['BT506ET', 'BT210PC', 'BT310PC', 'BT320PC', 'BT305ET', 'BT555PC', 'BT3GG015511', 'BT5GG015517'], [('BT506ET', 0), ('BT210PC', 0), ('BT555PC', 0), ('BT5GG015517', 0)],
        bottle_label, bottle_facts, see=['accessories-caps', 'accessories-bottle-stands', 'accessories-crocks']))

    def small_facts(p):
        t = _text(p); f = {}
        m = re.search(r'([\d.]+)-liter \((\d)-gallon\) capacity', t)
        if m: f['capacity'] = '1 gal'
        m = re.search(r'([\d.]+)-liter \((\d+)-ounce\) capacity', t)
        if m: f['capacity'] = '1/2 gal (64 oz)'
        m = re.search(r'([\d.]+)" in diameter and ([\d.]+)" in height', t)
        if m: f['size'] = f'{m.group(1)} in diameter, {m.group(2)} in high'
        f['material'] = 'BPA-free plastic'
        return f
    def small_label(p):
        return re.sub(r'\s+', ' ', re.sub(r' - SKU: \w+', '', p['title'])).strip().rstrip('.').title().replace('Bpa', 'BPA').replace('Geo', 'GEO')
    out.append(fam('accessories-small-bottles', 'accessories', 'Brio 1-gallon and 1/2-gallon reusable bottles',
        'Small wide-mouth bottles for the fridge, the car or the gym. A 48 mm cap comes with each bottle. You can fill them with ice cubes through the wide neck.',
        ['BT110JBAPK', 'BT110JBADB', 'BT050BADB'], [('BT110JBAPK', 0), ('BT110JBADB', 0), ('BT050BADB', 0), ('BT110JBAPK', 1)], small_label, small_facts))

    # ---- caps and valve
    cap_label = {'CA48': '48 mm screw cap', 'CA53': '53 mm screw cap', 'ZTCA53': '5-gallon screw cap, 5.5 cm', 'CA55PHB': '55 mm push cap for crown top bottles',
                 'CA55DBDP48': 'Snap-on crown top caps, 48 pack', 'FTCA55BLK': '55 mm crown cap dispensing valve, black'}
    cap_fits = {'CA48': '1-, 2-, 3- and 5-gallon bottles', 'CA53': '5-gallon PET bottles', 'ZTCA53': '5-gallon bottles', 'CA55PHB': '3- and 5-gallon crown top bottles',
                'CA55DBDP48': 'All 55 mm crown top bottles', 'FTCA55BLK': 'Bottle stands'}
    out.append(fam('accessories-caps', 'accessories', 'Brio bottle caps and dispensing valve',
        'Replacement caps for 1- to 5-gallon water bottles, and a valve for bottle stands. Check the neck size of your bottle (48, 53 or 55 mm) before you pick a cap.',
        list(cap_label), [('CA48', 0), ('CA53', 0), ('CA55PHB', 0), ('FTCA55BLK', 0)], lambda p: cap_label[_sku(p)], lambda p: {'fits': cap_fits[_sku(p)]},
        see=['accessories-bottles', 'accessories-bottle-stands']))

    # ---- pump
    pump_label = {'PU100BLK': 'Grey and black', 'PU100LG': 'Green and white', 'PU100OR': 'Orange and white', 'PU100RBLK': 'Red and black', 'PU100': 'Grey and blue'}
    out.append(fam('accessories-bottle-pump', 'accessories', 'Brio manual water bottle pump',
        'A hand pump for 3- and 5-gallon bottles. You press the top to pour and let go to stop. It needs no tools, no batteries and no power. It is made of BPA-free, food-safe plastic.',
        [s for s in ('PU100BLK', 'PU100LG', 'PU100OR', 'PU100RBLK', 'PU100') if s in by], [('PU100BLK', 0), ('PU100LG', 0), ('PU100OR', 0), ('PU100RBLK', 0)], lambda p: pump_label[_sku(p)],
        specs=[['Fits', '3- and 5-gallon bottles, with an adapter for 53 mm screw-top bottles'], ['Power', 'None, manual'], ['Included', 'Cleaning brush']],
        see=['accessories-bottles']))

    out.append(fam('accessories-cup-dispenser', 'accessories', 'Brio cup dispenser for water coolers',
        'A tube that holds disposable cups next to your cooler. It has a lid for filling and mounts with a magnet or with screws.',
        ['CD200'], [('CD200', 0)], lambda p: 'Black',
        specs=[['Cup sizes', '5 to 7 oz flat-bottom cups, 3 to 4 oz cone cups'], ['Mounting', 'Magnetic or screw mount, hardware included'], ['Material', 'Durable plastic']]))

    # ---- RO wrench (cat ro)
    out.append(fam('ro-filter-housing-wrench', 'ro', 'Brio filter housing wrench for tankless RO systems',
        'A plastic wrench for opening the filter housings of the tankless RO systems when you change the cartridges.',
        ['ACFS2009'], [('ACFS2009', 0)], lambda p: '',
        specs=[['Fits RO models', 'TROE600COL, TROE800COL, TROE1000COL, TROE1200COL, ROSL500, ROSL500WHT, ROSL700, ROSL700BLK, ROSL700WHT']],
        see=['brio-aquus', 'brio-simpl', 'brio-g10u', 'brio-g20u'], see_links=[['Replacement filters', '/equipment/brio-drinking-water#filters']]))

    # ---- resin (cat softeners)
    out.append(fam('softeners-brio-resin', 'softeners', 'Brio cation exchange resin, 8% cross-linked',
        'Resin beads for water softeners. They swap the calcium and magnesium in hard water for sodium. It can be used in refillable softeners and in cartridge softeners.',
        ['FLRZ3396'], [('FLRZ3396', 0)], lambda p: '',
        specs=[['Type', 'Gel cation resin, 8% cross-linked DVB, food-grade polystyrene'], ['Exchange capacity', '43,000 grains per cubic foot (as CaCO3)'],
               ['Water supply', 'Municipal water with chlorine below 1.0 ppm'], ['Certification', 'NSF/ANSI 44, material requirements only (as stated by Brio)']]))
    return [o for o in out if o]
