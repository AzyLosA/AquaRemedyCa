"""Chandler Systems (CSI) and DROP catalog data -> tools/catalog/csi.json, tools/catalog/drop.json.
CSI numbers: CSI Water Treatment Systems, Residential Product Catalog, 2026 edition (manufacturer PDF, page numbers per family).
DROP: dropconnect.com/products.json (model codes, variants). Texts are ours.
    python3 tools/catalog_other.py "New Site w:o pictures"
"""
import json, os, re, sys, io, urllib.request
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = sys.argv[1] if len(sys.argv) > 1 else None
CHECKED = '2026-12-21'
CSI_PDF = 'https://cdn.shopify.com/s/files/1/0765/7596/5253/files/CSI_Residential_Product_Catalog_2026_2.pdf?v=1793287522'
CSI_SITE = 'https://csiwater.com'

def fam(id, cat, name, how, rows, page, icon, note=None, **kw):
    """rows: list of (model, {label: value})"""
    d = {'id': id, 'brand': 'Chandler Systems', 'cat': cat, 'name': name, 'icon': icon, 'how': how, 'checked': CHECKED,
         'source_url': CSI_PDF, 'source_label': f'CSI Residential Product Catalog 2026, page {page}',
         'variants': [{'model': m, 'label': '', 'facts': f} for m, f in rows]}
    if note: d['note'] = note
    d.update(kw); return d

def table(models, **cols):
    """models: list of model codes; cols: label -> list of values (same length)"""
    return [(m, {k.replace('_', ' '): v[i] for k, v in cols.items()}) for i, m in enumerate(models)]

SOFT = "Hard water passes through a tank of resin beads that trade calcium and magnesium for sodium. The valve cleans the resin with salt brine on a schedule set by the meter. Pick the size from your hardness and daily water use."
CSI = []
CSI.append(fam('csi-cabinet', 'softeners', 'Cabinet water softener (CM series)', "Tank and brine compartment share one compact cabinet.",
  table(['CM24-S4', 'CM32-S4', 'CM48-S4'], Capacity=['20,000 grains', '27,000 grains', '40,000 grains'], Salt_per_regeneration=['7.5 lb', '9 lb', '15 lb'],
        Max_hardness=['50 gpg', '75 gpg', '100 gpg'], Resin=['0.75 cu ft', '1.0 cu ft', '1.5 cu ft'], Service_flow=['8 gpm', '10 gpm', '11 gpm'], Footprint_and_height=['23 x 14 x 45 in'] * 3), 4, 'softener'))
CSI.append(fam('csi-two-tank', 'softeners', 'Two-tank softener (MS series)', "A separate brine tank holds the salt. A Vortech option (V) improves capacity and efficiency.",
  table(['MS24-S4', 'MS32-S4', 'MS48-S4', 'MS64-S4', 'MS96V-S4'], Capacity=['20,000 grains', '27,000 grains', '40,000 grains', '54,000 grains', '81,000 grains'],
        Salt_per_regeneration=['7.5 lb', '9 lb', '15 lb', '18 lb', '27 lb'], Max_hardness=['50 gpg', '75 gpg', '100 gpg', '100 gpg', '100 gpg'],
        Resin=['0.75 cu ft', '1.0 cu ft', '1.5 cu ft', '2.0 cu ft', '3.0 cu ft'], Mineral_tank=['8 x 44 in', '9 x 48 in', '10 x 54 in', '12 x 52 in', '13 x 65 in']), 5, 'softener',
  note='Vortech versions carry a V in the model code (for example MS32V-S4). The 96 size is made only as a Vortech unit.'))
CSI.append(fam('csi-terminatr', 'softeners', 'TerminatR softener (MSI series)', "Fine-mesh resin is chosen for homes where the water also carries iron or manganese.",
  table(['MSI32-S4', 'MSI48-S4', 'MSI64-S4', 'MSI96-S4'], Capacity=['35,000 grains', '52,000 grains', '70,000 grains', '105,000 grains'], Salt_per_regeneration=['15 lb', '24 lb', '30 lb', '45 lb'],
        Max_hardness=['75 gpg', '100 gpg', '100 gpg', '100 gpg'], Max_iron_manganese=['5 ppm', '10 ppm', '10 ppm', '10 ppm'], Resin=['1.0 cu ft', '1.5 cu ft', '2.0 cu ft', '3.0 cu ft'],
        Mineral_tank=['9 x 48 in', '10 x 54 in', '12 x 52 in', '13 x 65 in']), 6, 'softener'))
CSI.append(fam('csi-city', 'softeners', 'City water softener with chlorine and chloramine reduction (MSC series)', "One system softens the water and holds catalytic carbon for chlorine and chloramine taste and odor, which is common in municipal water. The carbon media can be replaced.",
  table(['MSC32-S4', 'MSC48-S4'], Capacity=['27,000 grains', '40,000 grains'], Salt_per_regeneration=['9 lb', '15 lb'], Resin=['1.0 cu ft', '1.5 cu ft'], Catalytic_carbon=['0.5 cu ft', '1 cu ft'],
        Max_hardness=['75 gpg', '100 gpg'], Service_flow=['5 gpm', '8 gpm'], Mineral_tank=['10 x 54 in', '13 x 54 in'], Brine_tank=['16 x 33 in', '16 x 33 in'], Shipping_weight=['130 lb', '240 lb']), 7, 'softener',
  note='A TC series (MSC32TC-S4, MSC48TC-S4) keeps resin and carbon in two separate tanks for easy media change.'))
CSI.append(fam('csi-twin', 'softeners', 'Twin softener, soft water 24 hours a day (SD-TW series)', "Two resin tanks work in turns, so one is always ready while the other is cleaning. Soft water never stops, which suits large homes and heavy use.",
  table(['SD48-TW', 'SD64-TW', 'SD96-TW', 'SD128-TW'], Capacity=['20,000 grains', '27,000 grains', '40,000 grains', '54,000 grains'], Salt_per_regeneration=['7.5 lb', '9 lb', '15 lb', '18 lb'],
        Max_hardness=['50 gpg', '75 gpg', '100 gpg', '100 gpg'], Resin_per_tank=['0.75 cu ft', '1.0 cu ft', '1.5 cu ft', '2.0 cu ft'], Service_flow_per_tank=['8 gpm', '10 gpm', '11 gpm', '12 gpm'],
        Mineral_tanks=['(2) 8 x 44 in', '(2) 9 x 48 in', '(2) 10 x 54 in', '(2) 12 x 52 in']), 9, 'softener', note='V models (for example SD48V-TW) use the Vortech option.'))
CSI.append(fam('csi-tannin', 'softeners', 'Softener for tannin (MST series)', "An added tannin resin reduces the color, taste and odor that tannins give water.",
  table(['MST32-S4', 'MST48-S4', 'MST64-S4'], Capacity=['24,000 grains', '32,000 grains', '48,000 grains'], Salt_per_regeneration=['12 lb', '15 lb', '24 lb'], Max_hardness=['50 gpg', '75 gpg', '100 gpg'],
        Exchange_resin=['0.75 cu ft', '1.0 cu ft', '1.5 cu ft'], Tannin_resin=['0.25 cu ft', '0.5 cu ft', '0.5 cu ft'], Service_flow=['10 gpm', '11 gpm', '12 gpm'], Mineral_tank=['9 x 48 in', '10 x 54 in', '12 x 52 in']), 10, 'softener'))
CSI.append(fam('csi-nitrate', 'specialty', 'Nitrate and sulfate reduction (MN series)', "A resin that is chosen to hold nitrate and sulfate, cleaned with salt brine like a softener. Used on wells and supplies where tests show these in the water.",
  table(['MN15-S4', 'MN25-S4'], Capacity=['15,000 grains', '25,000 grains'], Salt_per_regeneration=['18 lb', '30 lb'], Max_nitrate_sulfate=['100 mg/L', '100 mg/L'], Resin=['1.5 cu ft', '2.5 cu ft'],
        Service_flow=['5 gpm', '8 gpm'], Mineral_tank=['10 x 54 in', '13 x 54 in']), 11, 'softener'))
CSI.append(fam('csi-optimizr', 'softeners', 'Optimizr combination softener and filter (MSF series)', "Softening resin and filter media share one tank, so one footprint handles hardness and filtering.",
  table(['MSF32-10D-S4', 'MSF48-15D-S4'], Capacity=['27,000 grains', '40,000 grains'], Salt_per_regeneration=['9 lb', '15 lb'], Resin=['1.0 cu ft', '1.5 cu ft'], Filter_media=['1 cu ft', '1.5 cu ft'],
        Service_flow=['5 gpm', '8 gpm'], Mineral_tank=['10 x 65 in', '13 x 65 in']), 12, 'softener'))
FILT = "Water passes through a tank of media that holds back what you want out. The valve backwashes the media on a schedule. No salt is used."
CSI.append(fam('csi-wf', 'whole-house', 'Whole house backwashing filter (WF series)', "Choose the media for your water: carbon, sediment, iron, pH and more (see the media guide in the manufacturer catalog).",
  table(['WF10-S4', 'WF15-S4', 'WF20-S4', 'WF25-S4', 'WF30-S4'], Media=['1.0 cu ft', '1.5 cu ft', '2.0 cu ft', '2.5 cu ft', '3.0 cu ft'], Mineral_tank=['9 x 48 in', '10 x 54 in', '12 x 52 in', '13 x 54 in', '13 x 65 in'],
        Continuous_flow=['4 gpm', '5 gpm', '6 gpm', '8 gpm', '9 gpm'], Intermittent_flow=['6 gpm', '7 gpm', '8 gpm', '10 gpm', '11 gpm'], Backwash_flow=['5 gpm', '5 gpm', '6 gpm', '7 gpm', '7 gpm']), 13, 'filter',
  note='Sold without media; the media is chosen for the water.'))
CSI.append(fam('csi-upflow', 'whole-house', 'Upflow filter (U series)', "Water flows up through the media, which keeps it loose and clean without a backwash valve. A simple, low-cost choice where it fits.",
  table(['U10', 'U15', 'U20', 'U25'], Media=['1.0 cu ft', '1.5 cu ft', '2.0 cu ft', '2.5 cu ft'], Mineral_tank=['9 x 48 in', '10 x 54 in', '12 x 52 in', '13 x 54 in'],
        Continuous_flow=['4 gpm', '5 gpm', '6 gpm', '8 gpm'], Intermittent_flow=['6 gpm', '7 gpm', '8 gpm', '10 gpm']), 18, 'filter', note='Sold without media. Chemical regenerants are not used.'))
CSI.append(fam('csi-smd', 'whole-house', 'Premium side-mount backwashing filter (SMD series)', "The valve sits on the side of the tank, and the tank has a top fill opening for media changes.",
  table(['SMD15-S4', 'SMD25-S4'], Media=['1.5 cu ft', '2.5 cu ft'], Mineral_tank=['10 x 54 in', '13 x 54 in'], Continuous_flow=['5 gpm', '8 gpm'], Intermittent_flow=['7 gpm', '10 gpm'], Backwash_flow=['5 gpm', '7 gpm']), 20, 'filter'))
CSI.append(fam('csi-ftp', 'whole-house', 'Fresh Tap scale-control filter (FTP series)', "De-scale media changes how calcium and magnesium behave, so scale is less likely to form. It does not remove hardness. No salt, no power and no drain line are used. Catalytic carbon in the same system reduces chlorine and chloramine.",
  table(['FTP6', 'FTP8', 'FTP10'], De_scale_media=['4 liters', '5 liters', '7 liters'], Catalytic_carbon=['1 cu ft'] * 3, Service_flow=['6 gpm', '8 gpm', '10 gpm'], Max_iron=['0.3 ppm'] * 3, Footprint_and_height=['10 x 10 x 64 in'] * 3), 17, 'filter'))
CSI.append(fam('csi-mf40', 'whole-house', 'Monstr Flow cartridge filter housing (MF-40)', "A large cartridge filter with full-flow 1 inch lines for the whole house. A bypass and a pressure release valve let you change the cartridge without tools.",
  [('MF-40', {'Tank': '8 x 40 in', 'Flow': 'Up to 25 gpm', 'Working pressure': 'Up to 150 psi', 'Footprint and height': '10 x 10 x 80 in'})], 15, 'filter',
  note='Cartridges (carbon block 20 and 5 micron, chloramine, sediment) are listed in the manufacturer catalog, page 15.'))
CSI.append(fam('csi-wfa', 'specialty', 'Arsenic and heavy metals filter (WFA series)', "A tank of titanium-oxide media that holds arsenic and several heavy metals. Pretreatment needs depend on the water, so a lab test comes first.",
  table(['WFA10-S4', 'WFA20-S4', 'WFA30-S4'], Media=['1.0 cu ft', '2.0 cu ft', '3.0 cu ft'], Max_service_flow=['5 gpm', '8 gpm', '11 gpm'], Backwash_flow=['2 gpm', '4 gpm', '5 gpm'], Mineral_tank=['9 x 48 in', '12 x 52 in', '13 x 65 in'],
        Max_iron=['< 0.30 ppm'] * 3, Max_manganese=['< 0.04 ppm'] * 3), 14, 'filter', note='The manufacturer asks to contact the factory for pretreatment needs and media capacity for each project.'))
CSI.append(fam('csi-uf', 'specialty', 'Ultrafilter (UF8C)', "Membranes with a 0.02 micron rating, backwashed automatically with clean water. Used where color, tannins, clay, bacteria or cysts are a concern. Needs a pressure tank with 15 gallons of draw-down.",
  [('UF8C', {'Rating': '0.02 micron', 'Service flow': '10 gpm', 'Backwash flow': '5 gpm', 'Water per backwash': '15 gal', 'Pre-filtration': '< 5 micron', 'Footprint and height': '8 x 14 x 56 in'})], 19, 'filter'))
CSI.append(fam('csi-aeration', 'specialty', 'Sidekick single-tank aeration filter (SK series)', "For well water with iron or sulfur. Air is drawn into the top of one tank and turns dissolved iron into particles the media then holds. The tank is backwashed on a schedule. The S version uses catalytic carbon and KDF for sulfur.",
  table(['SK15-S4', 'SK25-S4', 'SK15S-S4', 'SK25S-S4'], Media=['Smart Blend 1.5 cu ft', 'Smart Blend 2.5 cu ft', 'Catalytic carbon 1.5 cu ft', 'Catalytic carbon 2.5 cu ft'],
        Mineral_tank=['10 x 54 in', '13 x 54 in', '10 x 54 in', '13 x 54 in'], Continuous_flow=['5 gpm', '8 gpm', '5 gpm', '8 gpm'], Intermittent_flow=['7 gpm', '10 gpm', '7 gpm', '10 gpm']), 23, 'filter',
  note='Nitro (NTF15, NTF25 and the S versions) is the same idea on the Signature 3 valve, catalog pages 26-27.'))
CSI.append(fam('csi-reactr', 'specialty', 'ReactR aeration system (RF series)', "A separate aeration tank gives the water more contact time with air before the filter tank. Suited to higher iron and sulfur. An Oxyclean option cleans the system with every backwash.",
  table(['RF15-S4', 'RF20-S4', 'RF25-S4', 'RF30-S4'], Media=['1.5 cu ft', '2.0 cu ft', '2.5 cu ft', '3.0 cu ft'], ReactR_tank=['10 x 54 in', '10 x 54 in', '10 x 54 in', '13 x 54 in'], Mineral_tank=['10 x 54 in', '12 x 52 in', '13 x 54 in', '13 x 65 in'],
        Continuous_flow=['5 gpm', '6 gpm', '8 gpm', '9 gpm'], Backwash_flow=['5 gpm', '6 gpm', '7 gpm', '7 gpm']), 28, 'filter', note='The ReactR VS version (RF-VS-S3) is made for constant-pressure and jet pump systems.'))
CSI.append(fam('csi-zappr', 'specialty', 'ZappR radon aeration filter (ZPR13)', "An aeration system that releases radon from well water and vents the gas outside with a blower.",
  [('ZPR13', {'Treatment rate': '2.5 to 10 gpm (can be configured to the well)', 'Radon removal': '99% per manufacturer', 'Space required': '28 x 72 x 80 in'})], 25, 'filter',
  note='Needs a pressure tank with 12 gallons of draw-down downstream (not included).'))
CSI.append(fam('csi-uv', 'specialty', 'UV series ultraviolet systems', "Ultraviolet light inactivates microorganisms in water without chemicals. It works only if the light can pass through the water, so hardness, iron and turbidity must be low first.",
  table(['UV6', 'UV11', 'UV11D', 'UV15D'], Max_flow=['6 gpm', '11 gpm', '11 gpm', '15 gpm'], Ports=['3/4 in MNPT', '3/4 in MNPT', '3/4 in MNPT', '1 in MNPT'], Chamber=['20.5 x 2.5 in', '35.2 x 2.5 in', '35.2 x 2.5 in', '40 x 2.5 in'],
        Digital_display=['No', 'No', 'Yes', 'Yes'], Lamp_out_indicator=['Yes'] * 4), 33, 'uv', note='Flow rates are at 30 mJ/cm2. Water should have hardness below 7 gpg, iron below 0.3 ppm, manganese below 0.05 ppm and turbidity below 1 NTU.'))
CSI.append(fam('csi-tfc', 'ro', 'TFC reverse osmosis systems', "A compact under-sink reverse osmosis system with a sediment and carbon prefilter, a membrane and a carbon postfilter.",
  table(['TFC3', 'TFC4', 'TFC300'], System_production=['12 gal per day'] * 3, TDS_reduction=['95%'] * 3, Water_pressure=['40-100 psi'] * 3, Max_TDS=['2,000 ppm'] * 3), 34, 'ro',
  note='TFC3 and TFC4 are NSF certified. TFC4 adds a carbon polishing filter. Production ratings are at 50 psi, 77 F and 750 mg/L TDS.'))
CSI.append(fam('csi-pfas', 'ro', 'PFAS point-of-use filter (PF10J)', "A small filter for the cold line to one faucet, designed to reduce PFAS in drinking and cooking water.",
  [('PF10J', {'Size': '4.5 x 10 in', 'Flow': '1.51 gpm', 'Capacity': '8,575 gallons', 'Replacement filter': '200000X003'})], 32, 'filter'))
CSI.append(fam('csi-bluq', 'leak-protection', 'BluQ pump controller', "Controls a well pump, with pressure, voltage and current monitoring and a phone app over Bluetooth. It can shut the pump off when it detects a leak.",
  table(['B-PC115-25', 'B-PC115-30', 'B-PC230-25', 'B-PC230-30'], Voltage=['115 V', '115 V', '230 V', '230 V'], Current=['25 A', '30 A', '25 A', '30 A'], Max_working_pressure=['120 psi'] * 4), 31, 'pump',
  note='Each model also comes as a K1 kit with a flow meter (for example B-PC115-25-K1).'))

# ---------- DROP ----------
DROP_NOTE = 'All DROP devices work together through the DROP Hub, per the manufacturer.'
DROPD = [
 ('drop-hub', 'leak-protection', 'DROP Hub', 'The brain of the DROP system. It links DROP softeners and filters, valves, leak detectors, pumps and meters, and shows them in the DROP app.', 'drop-hub', 'hub'),
 ('drop-home-protection-valve', 'leak-protection', 'DROP Home Protection Valve', 'A shutoff valve for the main water line with a built-in flow meter and pressure sensors. It can close the water when it senses a problem, or on command from the app.', 'drop-home-protection-valve', 'valve'),
 ('drop-leak-detectors', 'leak-protection', 'DROP Leak Detectors', 'Low-profile sensors that sit on the floor where water could collect, such as under sinks and near appliances, and alert you through the app.', 'drop-leak-detectors', 'drop'),
 ('drop-alert', 'leak-protection', 'DROP Sump Alert', 'Watches a sump pump and tells you when it senses a problem.', 'drop-alert', 'drop'),
 ('drop-remote', 'leak-protection', 'DROP Remote', 'A button to turn the water on or off, which also reports system status and extends the wireless DROP-Link network.', 'drop-remote', 'hub'),
 ('drop-relay-box', 'leak-protection', 'DROP Relay Box', 'Gives the DROP system a programmable input and a relay output, so it can receive signals from and send signals to other equipment.', 'drop-relay-box', 'hub'),
 ('drop-pump-controller', 'leak-protection', 'DROP Pump Controller', 'Monitors water use and pump diagnostics. It can be added to a DROP system or used on its own with a DROP Hub.', 'drop-pump-controller', 'pump'),
 ('drop-smart-water-softeners', 'softeners', 'DROP Smart Water Softeners', 'A softener with a smart valve that reports salt level, water use and status to the DROP app. Two-piece construction.', 'drop-smart-water-softeners', 'softener'),
 ('drop-city-smart-water-softener', 'softeners', 'DROP City Smart Water Softener', 'A smart softener for city water that also reduces chlorine and chloramine.', 'drop-city-smart-water-softener', 'softener'),
 ('drop-whole-house-backwashing-filter', 'whole-house', 'DROP Whole House Backwashing Filter', 'A backwashing filter with the DROP smart valve for taste, odor, color and sediment on larger homes.', 'drop-whole-house-backwashing-filter', 'filter'),
 ('drop-whole-house-cartridge-filter', 'whole-house', 'DROP Whole House Cartridge Filter', 'A cartridge filter with the DROP smart bypass that treats sediment, chlorine and chloramine from city water before it reaches your taps.', 'drop-whole-house-cartridge-filter', 'filter'),
 ('pioneer-drop-cartridge-filter', 'whole-house', 'PIONEER DROP Whole House Cartridge Filter (lead and PFAS)', 'A whole house cartridge filter with the DROP smart bypass, made to reduce lead, PFOA and PFOS. A DROP Hub is included with the FC-40P.', 'pioneer%E2%84%A2-drop-cartridge-filter', 'filter'),
 ('drop-single-tank-aeration-filter', 'specialty', 'DROP Single Tank Aeration Filter', 'For well water with iron or sulfur. Air is drawn into the tank and the media holds the iron. Smart Blend media for iron, or a sulfur reduction option.', 'drop-single-tank-aeration-filter', 'filter'),
]
def build_drop():
    P = {p['handle']: p for p in json.load(urllib.request.urlopen(urllib.request.Request('https://dropconnect.com/products.json?limit=250', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60))['products']}
    out = []
    for id, cat, name, how, handle, icon in DROPD:
        p = P.get(handle) or P.get(handle.replace('%E2%84%A2', '™'))
        if not p: print('MISSING', handle); continue
        vs = [{'model': v['sku'], 'label': '' if v['title'] == 'Default Title' else v['title'], 'facts': {}} for v in p['variants']]
        out.append({'id': id, 'brand': 'DROP', 'cat': cat, 'name': name, 'icon': icon, 'how': how, 'variants': vs, 'checked': CHECKED,
                    'source_url': 'https://dropconnect.com/products/' + handle, 'source_label': 'dropconnect.com', 'photos': ['prod-drop-' + id.replace('drop-', '')] + [f'prod-drop-{id.replace("drop-", "")}-{i}' for i in range(2, len(p['images'][:4]) + 1)], 'photo_src': [i['src'] for i in p['images'][:4]], 'note': DROP_NOTE})
    return out

CSI_MAP = {'cabinet-softener': 'csi-cabinet', 'standard-two-tank-softener': 'csi-two-tank', 'the-terminatr': 'csi-terminatr', 'city-water-softener': 'csi-city', 'tc-city-water-softener': 'csi-city',
 'twin-softener-w-legacy-view': 'csi-twin', 'tannin-hardness': 'csi-tannin', 'nitrate-sulfate': 'csi-nitrate', 'the-optimizr': 'csi-optimizr', 'whole-house-filter': 'csi-wf', 'upflow-filter': 'csi-upflow',
 'premium-side-mount': 'csi-smd', 'fresh-tap': 'csi-ftp', 'monstr-flow': 'csi-mf40', 'arsenic-heavy-metals-filter': 'csi-wfa', 'ultrafilter': 'csi-uf', 'sidekick': 'csi-aeration', 'reactr': 'csi-reactr',
 'ultra-violet-systems': 'csi-uv', 'tfc-reverse-osmosis': 'csi-tfc', 'pfas-pou-point-of-use-removal-system': 'csi-pfas', 'bluq-pump-controller': 'csi-bluq'}

def csi_photos():
    """Official CSI product photos from csih2o.com (handle -> family id)."""
    P = json.load(urllib.request.urlopen(urllib.request.Request('https://csih2o.com/products.json?limit=250', headers={'User-Agent': 'Mozilla/5.0'}), timeout=60))['products']
    got = {}
    for p in P:
        h = re.sub(r'[^a-z0-9-]', '', p['handle'].replace('\u2122', ''))
        key = next((v for k, v in CSI_MAP.items() if h == k or h.startswith(k)), None)
        if key and p['images']: got.setdefault(key, []).append(p['images'][0]['src'])
    for f in CSI:
        L = got.get(f['id'], [])[:3]
        f['photos'] = ['prod-csi-' + f['id'][4:]] + [f'prod-csi-{f["id"][4:]}-{i}' for i in range(2, len(L) + 1)] if L else []
        f['photo_src'] = L

if __name__ == '__main__':
    csi_photos()
    json.dump({'checked': CHECKED, 'families': CSI}, open(os.path.join(HERE, 'catalog/csi.json'), 'w'), indent=1, ensure_ascii=False)
    D = build_drop()
    json.dump({'checked': CHECKED, 'families': D}, open(os.path.join(HERE, 'catalog/drop.json'), 'w'), indent=1, ensure_ascii=False)
    print(len(CSI), 'CSI', sum(1 for f in CSI if f['photos']), 'with photos;', len(D), 'DROP')
    if ROOT:
        from shop_images import save
        for fam_, host in ((CSI, 'csih2o.com'), (D, 'dropconnect.com')):
            for f in fam_:
                for name, src in zip(f['photos'], f['photo_src']): save(src, host, name, ROOT)
