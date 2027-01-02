"""List, for every guide, where its page, cheat sheet or pictures don't follow the house rules in how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md and Boaz's later
rules (no model talk on the page, a goal with "Matters / Doesn't matter" in every step, "front" written on cube pictures...).
It only reads files and finds what a script can see; pictures still need a look by eye. Contents boxes and back links have
their own checks (tools/guide-check.py, tools/contents-links.js).
Run from the repository root:  python3 tools/guide-rules-check.py [guide-folder ...]
"""
import glob, os, re, sys

SITE = 'https://boaznahum.github.io/cubes-solutions/'
NOT_CUBES = {'shengshou-3-layer-pentahedron', 'shengshou-five-axis-5x5', '3x3-octahedron', 'void-cube-pyraminx',
             'star-square-1', 'skewb', 'polaris-cube'}   # other shapes or their own view: no check for the word "front"


STEP = re.compile(r'(step|part|phase)\s*\d|\d+[a-z]\b', re.I)      # the title of a step or sub-step


def text(html):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', html)).strip()


def check(folder):
    name, out = os.path.basename(folder), []
    page = open(f'{folder}/index.html', encoding='utf-8').read()
    main = page[page.index('<main'):page.index('</main>')] if '<main' in page else page
    sitemap = open('sitemap.xml', encoding='utf-8').read()
    # head, opening and end of the page
    for what, ok in (('meta description', '<meta name="description"' in page),
                     ('canonical link', f'rel="canonical" href="{SITE}guides/{name}/' in page),
                     ('sitemap entry', f'guides/{name}/' in sitemap),
                     ('credit under the title', re.search(r'<p class="credit"', main[:main.find('id="contents"')])),
                     ('contact line last', re.search(r'<footer class="contact">.*?</footer>\s*$', main, re.S))):
        if not ok:
            out.append(f'missing: {what}')
    if 'window.print()' in page:
        out.append('Print button on the guide')
    # cheat sheet
    sheets = sorted(glob.glob(f'{folder}/cheat-sheet*.html'))
    if not sheets:
        out.append('missing: cheat sheet')
    if not any('-bw' in s for s in sheets):
        out.append('no black-and-white cheat sheet')
    for s in sheets:
        t = open(s, encoding='utf-8').read()
        for what, ok in (('Print button', 'window.print()' in t), ('zoom.js', 'zoom.js' in t), ('body class cheat', 'class="cheat' in t)):
            if not ok:
                out.append(f'{os.path.basename(s)} missing: {what}')
    if 'id="cheat-sheet"' not in page:
        out.append('no Cheat sheet section')
    # every step and sub-step: goal, matters, doesn't matter, goal picture
    heads = [(m.start(), m.group(1), text(m.group(2))) for m in re.finditer(r'<h([23])[^>]*>(.*?)</h\1>', main, re.S)]
    for k, (at, level, title) in enumerate(heads):
        if not STEP.match(title):
            continue
        # down to the next step, or the next heading as large as this one: a smaller heading ("How do you know?") still belongs to the step
        end = next((h[0] for h in heads[k + 1:] if h[1] <= level or STEP.match(h[2])), len(main))
        body = main[at:end]
        t = text(body)
        miss = [w for w, ok in (('goal', re.search(r'\bgoal\b', t, re.I)), ('matters', re.search(r'(?<!t )\bmatters?\b', t, re.I)),
                                ("doesn't matter", re.search(r"(doesn.t|don.t|does not) matter", t, re.I)),
                                ('goal picture', re.search(r'(src|href|data)="[^"]*goal', body) or '<figure' in body and 'goal' in t.lower())) if not ok]
        if miss:
            out.append(f'"{title[:50]}" has no {", ".join(miss)}')
    if re.search(r'<h[23][^>]*>[^<]*\btools?\b', main, re.I):
        out.append('a separate "tools" section: ' + text(re.search(r'<h[23][^>]*>([^<]*\btools?\b[^<]*)', main, re.I).group(1)))
    # words that don't belong on the page
    body = text(main)
    for what, rx in (('model or checking talk', r'[^.]*\b(on (a|the|our) (computer )?model|the model|checked (on|by|with)|simulat\w+)[^.]*\.'),
                     ('Boaz named', r"[^.]*\bBoaz\b(?!nahum)[^.]*\."), ('"the PDF"', r'[^.]*\bthe PDF\b[^.]*\.')):
        hits = [m.group(0).strip() for m in re.finditer(rx, body)]
        if hits:
            out.append(f'{what}: {len(hits)}x, e.g. "{hits[0][:110]}"')
    # pictures
    pics = re.findall(r'<img[^>]*src="(img/[^"]+)"', page)
    old = sorted({p for p in pics if '?v=' not in p and p.endswith('.svg')})
    if old:
        out.append(f'{len(old)} pictures without ?v=: {", ".join(old[:3])}')
    svgs = sorted({p.split('?')[0] for p in pics if '.svg' in p})
    if any(not os.path.exists(f'{folder}/{p}') for p in svgs):
        out.append('a picture file is missing')
    drawn = {p: open(f'{folder}/{p}', encoding='utf-8').read() for p in svgs if os.path.exists(f'{folder}/{p}')}
    bad = [p for p, s in drawn.items() if re.search(r'@media\s*\(prefers-color-scheme', s)]
    if bad:
        out.append(f'{len(bad)} pictures would print in dark colours: {", ".join(bad[:3])}')
    if name not in NOT_CUBES:
        bad = [p[4:-4] for p, s in drawn.items() if not re.search(r'>\s*front(\s*<|:| (view|edge|face)\b)', s, re.I)]
        if bad:
            out.append(f'{len(bad)} of {len(drawn)} drawings without the word "front": {", ".join(bad)}')
    turns = re.findall(r"<code>[^<]*(?<![A-Za-z])y['2’]?(?![A-Za-z])[^<]*</code>", main)
    if turns and not re.search(r'whole (cube|puzzle)', body, re.I):
        out.append(f'uses y ({len(turns)}x) and never says it turns the whole puzzle')
    real = len({p for p in re.findall(r'img/[^"?]+\.(?:webp|jpg|png)', page)})
    out.append(f'info: {len(drawn)} drawings, {real} photos or realistic pictures')
    return out


folders = [f'guides/{a}' for a in sys.argv[1:]] or [os.path.dirname(p) for p in sorted(glob.glob('guides/*/index.html'))]
for f in folders:
    print('==', os.path.basename(f))
    for line in check(f):
        print('  -', line)
