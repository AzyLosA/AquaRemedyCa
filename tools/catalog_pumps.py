"""Pumps and leak-protection families (DAB, StreamLabs, FLO by Moen) -> tools/catalog/more.json.
Specs from the manufacturers' published model data as listed by the supplier; texts are ours.
    python3 tools/catalog_pumps.py "New Site w:o pictures"
"""
import json, os, re, sys, urllib.request
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shop_images
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = sys.argv[1]
CHECKED = '2026-12-21'
U = 'https://goodwaterwarehouse.com/wp-content/uploads/'
def f(id, brand, cat, name, how, variants, photos, note=None, specs=None):
    d = {'id': id, 'brand': brand, 'cat': cat, 'name': name, 'how': how, 'checked': CHECKED,
         'variants': [{'model': m, 'label': l, 'facts': fa} for m, l, fa in variants],
         'photos': [f'prod-{id}' + ('' if i == 0 else f'-{i+1}') for i in range(len(photos))], 'photo_src': [U + p for p in photos]}
    if note: d['note'] = note
    if specs: d['specs'] = specs
    return d
F = []
F.append(f('dab-esybox-mini-3', 'DAB', 'pumps', 'DAB E.sybox Mini 3 constant-pressure pump',
  "Pump, variable-speed drive, sensors and expansion tank in one cabinet. You set the pressure (50 or 55 PSI) and the pump runs only as fast as needed to hold it, so taps keep steady pressure while several are open.",
  [('60212610', 'NPT', {'Max flow': '22 gpm', 'Max pressure': '80 psi', 'Voltage': '115 V or 230 V (auto-sensing)', 'Noise': 'Under 50 dB', 'Size': 'about 17.4 x 10.7 x 9.5 in'})],
  ['2026/12/dab-esybox-mini-3.jpg', '2026/12/dab-esytank.jpg'.replace('esytank', 'esybox-mini-3')][:1],
  note='Suited to homes up to 3 floors and 2 bathrooms, per the manufacturer. Mounts vertical, horizontal or on the wall. Two 1 in connections.'))
F.append(f('dab-esybox', 'DAB', 'pumps', 'DAB E.sybox constant-pressure pump',
  "The larger E.sybox keeps pressure steady in bigger homes and light commercial buildings. Pump, drive, sensors and expansion tank are built into one cabinet.",
  [('60212311', 'NPT, 230 V', {'Max flow': '32 gpm', 'Voltage': '230 V', 'Noise': 'Under 50 dB', 'Size': 'about 22.4 x 10.6 x 13.8 in'})],
  ['2026/12/dab-esybox.jpg'],
  note='Suited to homes up to 6 floors or 9 apartments, per the manufacturer. Mounts vertical, horizontal or on the wall. Two 1 in connections.'))
F.append(f('dab-esytank', 'DAB', 'pumps', 'DAB E.sytank water storage tank',
  "A storage tank built around the pump, a natural pairing with whole-home reverse osmosis. A mechanical float valve is already fitted and the tank is slim enough to pass through a doorway. Tanks can be linked for more storage.",
  [('60219002', 'E.sytank 500 for E.sybox Mini 3', {'Capacity': 'about 500 L (130 US gal)'}),
   ('60166063', 'E.sytank auxiliary tank', {}), ('60166008', 'E.sytank linking kit', {}),
   ('60161442', 'E.sywall wall mounting kit', {}), ('60218780', 'E.sytwin Mini dock (two Mini 3 pumps)', {}), ('60162081', 'E.sytwin dock (two E.sybox pumps)', {})],
  ['2026/12/dab-esytank.jpg'], note='The pump is a separate product.'))
F.append(f('streamlabs-control', 'StreamLabs', 'leak-protection', 'StreamLabs Control whole-home monitor and shut-off',
  "Fits at the water entry point after the main valve. An ultrasonic sensor watches flow around the clock, learns normal use and closes the valve on a failure event. It keeps monitoring even if the Wi-Fi drops.",
  [('UFCV-1000', 'Control (fittings separate)', {'Smallest flow detected': '0.1 gpm', 'Body': '1 in lead-free brass, stainless ball valve', 'Certifications': 'NSF 61, NSF 372, CSA, UL'}),
   ('UFAC-2001', 'Fittings kit 3/4 in SharkBite', {}), ('UFAC-2002', 'Fittings kit 1 in SharkBite', {}), ('UFAC-2011', 'Fittings kit 3/4 in FNPT', {}),
   ('UFAC-2012', 'Fittings kit 1 in FNPT', {}), ('UFAC-2013', 'Fittings kit 1-1/4 in FNPT', {})],
  ['2026/09/streamlabs-control-UFCV-1000.jpg', '2026/09/streamlabs-control-sharkbite-fittings.jpg'],
  note='Daily Drip Detect check finds pinhole leaks, with inline pressure, temperature and humidity sensors. A 9V battery gives manual valve control during a power outage. For indoor or weather-protected placement.'))
F.append(f('streamlabs-scout', 'StreamLabs', 'leak-protection', 'StreamLabs Scout point-of-leak sensor',
  "A small Wi-Fi sensor for places a main-line monitor cannot see: under sinks, behind toilets, beside the water heater. It sounds an alarm and sends an alert the moment water touches it, and can tell a StreamLabs Control to close the water.",
  [('SLFP-10000-B', 'Black', {'Size': '2.76 x 2.95 x 0.95 in', 'Battery': 'CR123A, 15 to 18 months', 'Wi-Fi': '2.4 GHz b/g/n', 'Warranty': '1 year'}),
   ('SLFP-10000-W', 'White', {}), ('FPAC-2001', 'Point-of-leak cable, 3 ft', {}), ('FPAC-4001', 'Wall mount sleeve', {})],
  ['2026/09/streamlabs-scout-point-of-leak-sensor.jpg', '2026/09/streamlabs-scout-3-pack.jpg', '2026/09/streamlabs-scout-installed-under-sink.png'],
  note='Also senses temperature and humidity (freeze and mold-risk warnings). Reusable after a leak. Multi-packs are available.'))
F.append(f('flo-moen-shutoff', 'FLO by Moen', 'leak-protection', 'FLO by Moen Smart Water Monitor and Shut-off',
  "Monitors pressure, temperature and flow across the home 24/7 and learns how the property uses water. On a detected leak it texts, emails or calls, and can shut the water off automatically.",
  [('900-001', '3/4 in', {}), ('900-006', '1 in', {}), ('900-002', '1-1/4 in', {})],
  ['2026/09/flo-by-moen-smart-water-shutoff-900-001.jpg'],
  note='MicroLeak daily testing of household plumbing, usage analysis and goal setting, configurable alerts, remote shut-off from the app.'))
F.append(f('flo-moen-detector', 'FLO by Moen', 'leak-protection', 'FLO by Moen Smart Water Detector',
  "A low-profile spot sensor for under a refrigerator, dishwasher, water heater or filter system. It sounds an alert on water, high humidity or freezing temperatures.",
  [('920-004', '1 pack', {}), ('920-005', '3 pack', {})],
  ['2026/09/flo-by-moen-smart-water-detector-3pack-920-005.png'],
  note='Works with a FLO by Moen whole-house unit for automatic shut-off.'))

def full(src):
    return re.sub(r'-\d+x\d+(\.\w+)$', r'\1', src)
for fm in F:
    ok = []
    for p, s in zip(fm['photos'], fm['photo_src']):
        if shop_images.save(s, 'goodwaterwarehouse.com', p, ROOT): ok.append(p)
    fm['photos'] = ok
json.dump({'checked': CHECKED, 'families': F}, open(os.path.join(HERE, 'catalog/more.json'), 'w'), indent=1, ensure_ascii=False)
print(len(F), 'families', [(x['id'], len(x['photos'])) for x in F])
