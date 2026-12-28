"""Rebuild tools/water_zip_map.json: ZIP -> place, neighborhoods, community water systems.

Run by hand when EPA publishes a new release (not part of build.py). Needs: pip install shapely
  python3 tools/water_zip_map.py <ord_sab_model clone> <geo folder>
Inputs
  EPA service areas: git clone https://github.com/USEPA/ORD_SAB_Model (tract table V3.0, MIT license)
  geo/tract20.json, geo/zcta19.json: Census cartographic boundaries, github.com/loganpowell/census-geojson
  geo/lanb.json: Los Angeles neighborhoods, github.com/blackmad/neighborhoods (los-angeles.geojson)
  geo/geon.zip: ZIP place names (GeoNames, CC BY), github.com/zauberware/postal-codes-json-xml-csv (data/US.zip)
Method: buildings of each Census tract are split over ZIPs by area, then over water systems with EPA's
building weights. The share is used only to order systems and drop slivers; it is never shown on the site.
"""
import collections, csv, json, os, sys, zipfile
from shapely.geometry import shape
from shapely.strtree import STRtree

COUNTIES = {'037': 'Los Angeles', '059': 'Orange', '111': 'Ventura'}
MIN_SHARE, MIN_SMALL, SMALL_POP = .05, .08, 10000
# LADWP's EPA outline also covers cities inside it that run their own systems
ENCLAVES = {'CA1910156', 'CA1910030', 'CA1910143', 'CA1910052'}
# Wrong or non-household systems: Upland's mutual (San Bernardino County), Navy bases, a private campus
SKIP = {'CA3610086', 'CA3610047', 'CA5610700', 'CA5610701', 'CA5603301', 'CA5601122', 'CA3010097'}
# Casitas is mostly a wholesaler outside the Ojai Valley
CASITAS_ZIPS = {'93001', '93022', '93023'}
SCV = {'CA1910017', 'CA1910096', 'CA1910240', 'CA1910247', 'CA1910250', 'CA1910255'}

def num(s): return float(s) if s and s != 'NA' else 0.0

def main(epa, geo):
    load = lambda n: json.load(open(os.path.join(geo, n)))
    tracts = {}
    for f in load('tract20.json')['features']:
        p = f['properties']; g = p.get('GEOID') or p['STATEFP'] + p['COUNTYFP'] + p['TRACTCE']
        if g[2:5] in COUNTIES: tracts[g] = shape(f['geometry']).buffer(0)
    zips = {}
    for f in load('zcta19.json')['features']:
        c = f['properties'].get('ZCTA5CE10') or ''
        if '90001' <= c <= '93599': zips[c] = shape(f['geometry']).buffer(0)
    hoods = [(f['properties']['name'], shape(f['geometry']).buffer(0)) for f in load('lanb.json')['features']]
    place = {r['zipcode']: (r['place'], r.get('province')) for r in
             json.loads(zipfile.ZipFile(os.path.join(geo, 'geon.zip')).read('zipcodes.us.json'))}
    weights, buildings = collections.defaultdict(dict), {}
    for r in csv.DictReader(open(os.path.join(epa, 'Version_History/3_0/Census_Tables/Tracts_V_3_0.csv'))):
        g = r['GEOID20'].zfill(11)
        if g in tracts:
            weights[g][r['PWSID']] = num(r['Bldg_Weight']); buildings[g] = num(r['Tract_Buildings'])
    systems = {r['PWSID']: (r['PWS_Name'], int(num(r['Population_Served_Count']))) for r in
               csv.DictReader(open(os.path.join(epa, 'Analysis/Population_Served/CWS_Populations.csv')), delimiter='\t')}
    keys = list(tracts); tree = STRtree([tracts[k] for k in keys]); out = {}
    for z, g in sorted(zips.items()):
        if place.get(z, ('', ''))[1] not in COUNTIES.values(): continue
        w, total = collections.Counter(), 0
        for i in tree.query(g):
            k = keys[i]; s = tracts[k].intersection(g).area / tracts[k].area * buildings.get(k, 0)
            total += s
            for p, v in weights[k].items(): w[p] += s * v
        if not total: continue
        share = {}
        for p, v in w.items():
            v /= total; pop = systems.get(p, ('', 0))[1]
            if not pop or p in SKIP or (p == 'CA5610024' and z not in CASITAS_ZIPS): continue
            if v < (MIN_SHARE if pop >= SMALL_POP else MIN_SMALL): continue
            p = 'SCV' if p in SCV else p
            share[p] = max(v, share.get(p, 0))
        inner = sum(v for p, v in share.items() if p in ENCLAVES)
        if 'CA1910067' in share and inner:
            share['CA1910067'] = min(share['CA1910067'], 1 - inner)
            if share['CA1910067'] < MIN_SHARE: del share['CA1910067']
        if z == '93001' and 'CA5610024' in share: share['CA5610024'] = 0  # inside the city it is Ventura Water
        n = sorted(((g.intersection(h).area / g.area, a) for a, h in hoods if h.intersects(g)), reverse=True)
        out[z] = {'place': place[z][0], 'hoods': [a for v, a in n if v >= .1][:4],
                  'systems': sorted(share, key=lambda p: -share[p])[:5]}
    names = {p: systems[p][0] for o in out.values() for p in o['systems'] if p in systems}
    dst = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'water_zip_map.json')
    with open(dst, 'w') as f:
        f.write('{"epa_names": ' + json.dumps(names, indent=0, sort_keys=True) + ',\n"zips": {\n')
        f.write(',\n'.join(f'"{z}": {json.dumps(o)}' for z, o in out.items()) + '\n}}\n')
    print(len(out), 'ZIPs,', len(names), 'systems')

if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
