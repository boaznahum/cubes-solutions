"""A copy of the app that stands alone, to try it as a private artifact before it is on the site.   python3 build/preview.py OUTDIR
So far: the photos and "Is this your cube?". The guiding is not in it yet, and the button Yes says so."""
import os, shutil, sys  # noqa: E401
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES, OUT, SITE = os.path.join(APP, "../../guides"), os.path.abspath(sys.argv[1]), "https://boaznahum.github.io/cubes-solutions/guides/"
os.makedirs(OUT, exist_ok=True)
shutil.copytree(os.path.join(APP, "src"), os.path.join(OUT, "src"), dirs_exist_ok=True, ignore=shutil.ignore_patterns("guide.js", "engine.js", "simple.js", "page.js"))
shutil.copy(os.path.join(APP, "app.css"), OUT)
shutil.copy(os.path.join(GUIDES, "assets/style.css"), os.path.join(OUT, "style.css"))


def change(name, pairs):
    s = open(os.path.join(APP, name), encoding="utf-8").read()
    for a, b in pairs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)


change("index.html", [('<link rel="icon" href="../../guides/beginner-3x3/img/icon.svg" type="image/svg+xml">\n', '<meta name="claude:search" content="A phone page that reads a 3x3 cube from six photos, draws it in a realistic way, and lets the reader put a wrong square right. The first part of a guided app for solving a 3x3.">\n'),
                      ("../../guides/assets/style.css", "style.css"), ("../../guides/", SITE)])
with open(os.path.join(OUT, "src/app.js"), "a", encoding="utf-8") as f:
    f.write("$('yes').onclick = () => { $('warn').textContent = 'Read right! The guiding comes next.'; };\n")
print(sum(len(f) for _, _, f in os.walk(OUT)), "files in", OUT)
