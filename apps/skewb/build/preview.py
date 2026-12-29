"""A copy of the app that stands alone, to try it as a private artifact before it is on the site.   python3 build/preview.py OUTDIR
The guide's steps and the site's style are packed in (a copy: it does not follow the guide)."""
import glob, os, shutil, sys  # noqa: E401
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES, OUT, SITE = os.path.join(APP, "../../guides"), os.path.abspath(sys.argv[1]), "https://boaznahum.github.io/cubes-solutions/guides/"
os.makedirs(OUT, exist_ok=True)
shutil.copytree(os.path.join(APP, "src"), os.path.join(OUT, "src"), dirs_exist_ok=True)
shutil.copy(os.path.join(APP, "cubes.json"), OUT)
shutil.copytree(os.path.join(APP, "voice"), os.path.join(OUT, "voice"), dirs_exist_ok=True, ignore=shutil.ignore_patterns("sentences.txt"))
os.makedirs(os.path.join(OUT, "shared"), exist_ok=True)      # the code of all apps lies beside src/ there
for f in glob.glob(os.path.join(APP, "../shared/*.js")):
    shutil.copy(f, os.path.join(OUT, "shared"))
shutil.copy(os.path.join(GUIDES, "assets/style.css"), os.path.join(OUT, "style.css"))
shutil.copy(os.path.join(GUIDES, "assets/logo/letter-colours-round.svg"), os.path.join(OUT, "logo.svg"))


def change(name, pairs):
    s = open(os.path.join(APP, name), encoding="utf-8").read()
    for a, b in pairs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)


shutil.copy(os.path.join(GUIDES, "skewb/index.html"), os.path.join(OUT, "guide.txt"))
change("index.html", [('<link rel="icon" href="../../guides/skewb/img/icon.svg" type="image/svg+xml">\n', '<meta name="claude:search" content="A phone page that scrambles a Skewb, or takes a ready one, and guides to the solved puzzle move by move, with a realistic drawn Skewb and subtitles, in English and Hebrew.">\n'),
                      ("../../guides/assets/style.css", "style.css"), ("../../guides/assets/logo/letter-colours-round.svg", "logo.svg")])
# the private page is served whole, one version at a time: no loader that asks for the newest files
page = os.path.join(OUT, "index.html"); text = open(page, encoding="utf-8").read(); i = text.index('<script type="module">'); j = text.index("</script>", i)
open(page, "w", encoding="utf-8").write(text[:i] + '<script type="module" src="src/app.js">' + text[j:])
change("src/app.js", [("fetch('../../guides/skewb/index.html'", "fetch('guide.txt'"), ("../../guides/", SITE)])
change("src/notes.js", [("../../guides/", SITE)])
for f in glob.glob(os.path.join(OUT, "src/*.js")):
    s = open(f, encoding="utf-8").read()
    open(f, "w", encoding="utf-8").write(s.replace("'../../shared/", "'../shared/"))
# "All apps" leads to the page on the site
menu = os.path.join(OUT, "shared/menu.js"); s = open(menu, encoding="utf-8").read(); assert "APPS, '../')" in s
open(menu, "w", encoding="utf-8").write(s.replace("APPS, '../')", f"APPS, '{SITE.replace('guides/', 'apps/')}')"))
print(sum(len(f) for _, _, f in os.walk(OUT)), "files in", OUT)
