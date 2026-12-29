"""A copy of the app that stands alone, to try it as a private artifact before it is on the site.   python3 build/preview.py OUTDIR
The guide's steps 1 to 6 and the site's style are packed in (a copy: it does not follow the guide); the clips become .mp3, all in voice/index.json."""
import base64, glob, json, os, shutil, subprocess, sys  # noqa: E401
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES, OUT, SITE = os.path.join(APP, "../../guides"), os.path.abspath(sys.argv[1]), "https://boaznahum.github.io/cubes-solutions/guides/"
os.makedirs(os.path.join(OUT, "voice"), exist_ok=True)
shutil.copytree(os.path.join(APP, "src"), os.path.join(OUT, "src"), dirs_exist_ok=True)
os.makedirs(os.path.join(OUT, "shared"), exist_ok=True)      # the code of all apps lies beside src/ there
for f in glob.glob(os.path.join(APP, "../shared/*.js")):
    shutil.copy(f, os.path.join(OUT, "shared"))
for f in glob.glob(os.path.join(OUT, "src/*.js")):
    s = open(f, encoding="utf-8").read()
    open(f, "w", encoding="utf-8").write(s.replace("'../../shared/", "'../shared/"))
notes = os.path.join(OUT, "src/notes.js"); s = open(notes, encoding="utf-8").read(); assert "../../guides/" in s
open(notes, "w", encoding="utf-8").write(s.replace("../../guides/", SITE))
menu = os.path.join(OUT, "shared/menu.js"); s = open(menu, encoding="utf-8").read(); assert "APPS, '../'" in s      # "All apps": the page on the site
open(menu, "w", encoding="utf-8").write(s.replace("APPS, '../'", "APPS, '" + SITE.replace("/guides/", "/apps/") + "'"))
for f in ("app.css", "cubes.json"):
    shutil.copy(os.path.join(APP, f), OUT)
shutil.copy(os.path.join(GUIDES, "assets/style.css"), os.path.join(OUT, "style.css"))
shutil.copy(os.path.join(GUIDES, "assets/logo/letter-colours-round.svg"), os.path.join(OUT, "logo.svg"))
html = open(os.path.join(GUIDES, "bandaged-5x5/index.html"), encoding="utf-8").read()
end = html.index('<h2 id="step6">')
open(os.path.join(OUT, "guide-index.html.txt"), "w", encoding="utf-8").write(html[html.index('<h2 id="step2">'):end] + '<h2 id="step6">')
shutil.copy(os.path.join(GUIDES, "bandaged-5x5/algs.json"), os.path.join(OUT, "guide-algs.json.txt"))
shutil.copy(os.path.join(GUIDES, "beginner-3x3/index.html"), os.path.join(OUT, "guide-3x3.html.txt"))      # step 5


def change(name, pairs):
    p = os.path.join(OUT, name)
    s = open(p if os.path.exists(p) and name != "index.html" else os.path.join(APP, name), encoding="utf-8").read()
    for a, b in pairs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    open(p, "w", encoding="utf-8").write(s)


change("src/app.js", [("../beginner-3x3/index.html", "3x3.html"), ("fetch('../../guides/bandaged-5x5/' + name", "fetch('guide-' + name + '.txt'"), ("../../guides/", SITE)])
change("index.html", [('<link rel="icon" href="../../guides/bandaged-5x5/img/icon.svg" type="image/svg+xml">\n', '<meta name="claude:search" content="A phone page that reads a bandaged 5x5 cube from six photos and guides the reader through step 2 of its guide, move by move, with a drawn cube, a voice and subtitles.">\n'),
                      ("../../guides/assets/style.css", "style.css"), ("../../guides/assets/logo/letter-colours-round.svg", "logo.svg")])
# the private page is served whole, one version at a time: no loader that asks for the newest files
page = os.path.join(OUT, "index.html")
text = open(page, encoding="utf-8").read()
i = text.index('<script type="module">')
open(page, "w", encoding="utf-8").write(text[:i] + '<script type="module" src="src/app.js">' + text[text.index("</script>", i):])
index = json.load(open(os.path.join(APP, "voice/index.json"), encoding="utf-8"))
for text, f in index.items():
    mp3 = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(APP, "voice", f), "-b:a", "48k", "-f", "mp3", "-"], check=True, capture_output=True).stdout
    index[text] = "data:audio/mpeg;base64," + base64.b64encode(mp3).decode()
json.dump(index, open(os.path.join(OUT, "voice/index.json"), "w", encoding="utf-8"), indent=1)
for folder, _, names in os.walk(OUT):      # nothing may point out of the copy
    for n in names:
        if n.endswith((".js", ".html")):
            text = open(os.path.join(folder, n), encoding="utf-8").read(); assert not any("../../" in l.split("//")[0] for l in text.split("\n")), (n, "points out of the copy")
print(sum(len(f) for _, _, f in os.walk(OUT)), "files in", OUT)
