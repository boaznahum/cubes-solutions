"""A copy of the app that stands alone, to try it as a private artifact before it is on the site.   python3 build/preview.py OUTDIR
The guide's steps and the site's style are packed in (a copy: it does not follow the guide); clips become .mp3, all in voice/index.json."""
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
    open(f, "w", encoding="utf-8").write(s.replace("'../../shared/", "'../shared/").replace("'../../guides/", "'" + SITE))
menu = os.path.join(OUT, "shared/menu.js"); s = open(menu, encoding="utf-8").read(); assert "APPS, '../'" in s      # "All apps": the page on the site
open(menu, "w", encoding="utf-8").write(s.replace("APPS, '../'", "APPS, '" + SITE.replace("/guides/", "/apps/") + "'"))
shutil.copy(os.path.join(APP, "cubes.json"), OUT)
shutil.copy(os.path.join(GUIDES, "assets/style.css"), os.path.join(OUT, "style.css"))
shutil.copy(os.path.join(GUIDES, "assets/logo/letter-colours-round.svg"), os.path.join(OUT, "logo.svg"))


def change(name, pairs):
    s = open(os.path.join(APP, name), encoding="utf-8").read()
    for a, b in pairs:
        assert a in s, (name, a)
        s = s.replace(a, b)
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(s)


html = open(os.path.join(GUIDES, "beginner-3x3/index.html"), encoding="utf-8").read()
end = html.index("<h2 ", html.index('<h2 id="twist">') + 5)
open(os.path.join(OUT, "guide.txt"), "w", encoding="utf-8").write(html[html.index('<h2 id="cross">'):end] + "<h2 >")
change("index.html", [('<link rel="icon" href="../../guides/beginner-3x3/img/icon.svg" type="image/svg+xml">\n', '<meta name="claude:search" content="A phone page that reads a 3x3 cube from six photos, or scrambles one, and guides to the solved cube move by move, with a realistic drawn cube, a voice and subtitles.">\n'),
                      ("../../guides/assets/style.css", "style.css"), ("../../guides/assets/logo/letter-colours-round.svg", "logo.svg")])
# the private page is served whole, one version at a time: no loader that asks for the newest files
page = os.path.join(OUT, "index.html"); text = open(page, encoding="utf-8").read(); i = text.index('<script type="module">'); j = text.index("</script>", i)
open(page, "w", encoding="utf-8").write(text[:i] + '<script type="module" src="src/app.js">' + text[j:])
change("src/app.js", [("fetch('../../guides/beginner-3x3/index.html'", "fetch('guide.txt'"), ("'../../shared/", "'../shared/"), ("../../guides/", SITE)])
for folder in ("voice", "voice/he"):
    if not os.path.exists(os.path.join(APP, folder, "index.json")):
        continue
    index = json.load(open(os.path.join(APP, folder, "index.json"), encoding="utf-8"))
    for text, f in index.items():
        mp3 = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(APP, folder, f), "-b:a", "48k", "-f", "mp3", "-"], check=True, capture_output=True).stdout
        index[text] = "data:audio/mpeg;base64," + base64.b64encode(mp3).decode()
    os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    json.dump(index, open(os.path.join(OUT, folder, "index.json"), "w", encoding="utf-8"), indent=1)
for folder, _, names in os.walk(OUT):      # nothing may point out of the copy
    for n in names:
        if n.endswith((".js", ".html")):
            text = open(os.path.join(folder, n), encoding="utf-8").read(); assert not any("../../" in l.split("//")[0] for l in text.split("\n")), (n, "points out of the copy")
print(sum(len(f) for _, _, f in os.walk(OUT)), "files in", OUT)
