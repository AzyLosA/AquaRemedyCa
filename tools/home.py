"""Build the home page: python3 tools/home.py "New Site w:o pictures"
Edit tools/home_head.html (meta, JSON-LD) and tools/home_body.html (sections); header/footer come from tools/chrome.py."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from chrome import header, FOOTER, HEAD_EXTRA, BOOK
D = os.path.dirname(os.path.abspath(__file__))
head = open(os.path.join(D, 'home_head.html')).read().replace('@@HEAD_EXTRA@@', HEAD_EXTRA)
body = open(os.path.join(D, 'home_body.html')).read().replace('@@FOOTER@@', FOOTER).replace('@@BOOK@@', BOOK)
open(os.path.join(sys.argv[1], 'index.html'), 'w').write(head + '<body>\n' + header() + '\n\n' + body)
print('wrote index.html')
