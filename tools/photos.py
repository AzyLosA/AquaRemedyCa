"""Photo registry for the site (Azy 12/19/2026: every page gets its own photos).

    python3 tools/photos.py "New Site w:o pictures"          # rewrite tools/PHOTO_REGISTRY.csv, report
    python3 tools/photos.py "New Site w:o pictures" --check  # exit 1 if a photo is on two pages

Rules for new pages (daily growth run):
- Pick a photo whose used_on is empty in PHOTO_REGISTRY.csv. Never reuse one already on another page.
- No free photo fits? Get new clean after-install photos from Workiz (owner tool equipment_evidence),
  crop/clean them (no clutter, faces, house numbers, cars, street views; never alter the equipment),
  save as images/opt/p-<subject>-800.webp + -1600.webp, then run this script.
- Product images (smart*, prod-*, brio-*) may repeat: they are not install photos.
"""
import csv, glob, os, re, sys
from PIL import Image

root = sys.argv[1]
here = os.path.dirname(os.path.abspath(__file__))
REPEAT_OK = ('smart', 'prod-', 'brio-')

files = sorted({re.sub(r'-(800|1600)\.webp$', '', os.path.basename(p)) for p in glob.glob(os.path.join(root, 'images/opt/*.webp'))})
used = {f: [] for f in files}
for page in sorted(glob.glob(os.path.join(root, '**/*.html'), recursive=True)):
    rel = '/' + os.path.relpath(page, root).replace('index.html', '').replace('.html', '')
    for f in sorted(set(re.findall(r'images/opt/([a-z0-9-]+?)-(?:800|1600)\.webp', open(page).read()))):
        used.setdefault(f, []).append(rel)

rows, dup = [], []
for f in files:
    w, h = Image.open(os.path.join(root, f'images/opt/{f}-800.webp')).size
    pages = used.get(f, [])
    if len(pages) > 1 and not f.startswith(REPEAT_OK):
        dup.append((f, pages))
    rows.append({'photo': f, 'orientation': 'portrait' if h > w else 'landscape', 'size_800': f'{w}x{h}', 'used_on': ' '.join(pages)})

with open(os.path.join(here, 'PHOTO_REGISTRY.csv'), 'w', newline='') as fh:
    wr = csv.DictWriter(fh, fieldnames=['photo', 'orientation', 'size_800', 'used_on'])
    wr.writeheader(); wr.writerows(rows)

free = [r['photo'] for r in rows if not r['used_on']]
print(f'{len(rows)} photos, {len(free)} free: {" ".join(free)}')
for f, pages in dup:
    print(f'DUPLICATE {f}: {" ".join(pages)}')
if '--check' in sys.argv and dup:
    sys.exit(1)
