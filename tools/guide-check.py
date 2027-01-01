"""Check every guide page against the contents rule in how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md: every <h2>/<h3> has an id and a
contents entry, and every section and sub-section ends with a "↑ Contents" link (an <h2> that goes
straight on into its first <h3> needs none there: the section ends after its last <h3>).
A contents box with data-short (only where Boaz agreed) needs the sections, and the sub-sections named "Step 1.1: ...", no others.
Run from the repository root:  python3 tools/guide-check.py
"""
import glob, re, sys

bad_pages = 0
for p in sorted(glob.glob('guides/*/index.html')):
    s = open(p).read()
    nav = s[s.index('id="contents"'):]
    nav = nav[:nav.index('</nav>')]
    links = set(re.findall(r'href="#([^"]+)"', nav))
    short = 'data-short' in nav[:nav.index('>')]
    body = s[s.index('</nav>', s.index('id="contents"')):]
    hs = [(m.start(), m.group(1), re.search(r'id="([^"]+)"', m.group(2))) for m in re.finditer(r'<(h[23])([^>]*)>', body)]
    end = body.index('</main>')
    bad = []
    for k, (st, tag, mm) in enumerate(hs):
        if not mm:
            bad.append(f'{tag} without id'); continue
        i = mm.group(1)
        step = re.match(r'>Step \d', body[body.index('>', st):])
        if i not in links and not (short and tag == 'h3' and not step):
            bad.append(f'#{i} not in contents')
        nxt = hs[k + 1][0] if k + 1 < len(hs) else end
        ntag = hs[k + 1][1] if k + 1 < len(hs) else 'h2'
        if 'href="#contents"' not in body[st:nxt] and not (tag == 'h2' and ntag == 'h3'):
            bad.append(f'no ↑ Contents after #{i}')
    bad_pages += bool(bad)
    print(p, 'OK' if not bad else '; '.join(bad))
sys.exit(1 if bad_pages else 0)
