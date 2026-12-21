"""Builds es/index.html from index.html. Run after every edit: python3 tools/build_es.py
Each entry of T is (English, Spanish), copied exactly from the HTML. The build stops if an
entry is no longer in the page, or if English text is left without a translation."""
import re, sys, pathlib
from html.parser import HTMLParser
ROOT = pathlib.Path(__file__).resolve().parent.parent
from es_text import T, SAME

class Text(HTMLParser):
    def __init__(s): super().__init__(); s.skip = 0; s.out = []
    def handle_starttag(s, t, a):
        if t in ('script', 'style'): s.skip += 1
        s.out += [v.strip() for k, v in a if k in ('alt', 'aria-label') and v and v.strip()]
    def handle_endtag(s, t):
        if t in ('script', 'style'): s.skip -= 1
    def handle_data(s, d):
        if not s.skip and d.strip(): s.out.append(d.strip())
def texts(h): p = Text(); p.feed(h); return p.out

en = (ROOT / 'index.html').read_text(encoding='utf-8'); es = en; missing = []
for a, b in sorted(T, key=lambda t: -len(t[0])):
    if a not in es: missing.append(a)
    es = es.replace(a, b)
es = re.sub(r'((?:src|href|poster|data-full)=")(img|media|fonts|Luis)', r'\1../\2', es)
es = es.replace('url(fonts/', 'url(../fonts/').replace('rastro-how-it-works.svg', 'rastro-how-it-works-es.svg')
left = sorted(set(texts(es)) & {t for t in texts(en) if re.search(r'[A-Za-z]{3}', t)} - set(SAME))
if missing or left:
    sys.exit('Not found in index.html:\n  ' + '\n  '.join(missing) + '\nStill in English:\n  ' + '\n  '.join(left))
(ROOT / 'es').mkdir(exist_ok=True); (ROOT / 'es/index.html').write_text(es, encoding='utf-8')
print('es/index.html built,', len(T), 'texts')
