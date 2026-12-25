"""A copy of the app that stands alone, to try it as a private artifact before it is on the site.   python3 build/preview.py OUTDIR
The guide's steps and the site's style are packed in (a copy: it does not follow the guide); clips become .mp3, all in voice/index.json."""
import base64, json, os, shutil, subprocess, sys  # noqa: E401
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES, OUT, SITE = os.path.join(APP, "../../guides"), os.path.abspath(sys.argv[1]), "https://boaznahum.github.io/cubes-solutions/guides/"
os.makedirs(os.path.join(OUT, "voice"), exist_ok=True)
shutil.copytree(os.path.join(APP, "src"), os.path.join(OUT, "src"), dirs_exist_ok=True)
for f in ("app.css", "cubes.json"):
    shutil.copy(os.path.join(APP, f), OUT)
shutil.copy(os.path.join(GUIDES, "assets/style.css"), os.path.join(OUT, "style.css"))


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
                      ("../../guides/assets/style.css", "style.css"), ("../../guides/", SITE)])
change("src/app.js", [("location.search === '?he'", 'true'), ("fetch('../../guides/beginner-3x3/index.html'", "fetch('guide.txt'"), ("../../guides/", SITE)])
for folder in ("voice", "voice/he"):
    if not os.path.exists(os.path.join(APP, folder, "index.json")):
        continue
    index = json.load(open(os.path.join(APP, folder, "index.json"), encoding="utf-8"))
    for text, f in index.items():
        mp3 = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(APP, folder, f), "-b:a", "48k", "-f", "mp3", "-"], check=True, capture_output=True).stdout
        index[text] = "data:audio/mpeg;base64," + base64.b64encode(mp3).decode()
    os.makedirs(os.path.join(OUT, folder), exist_ok=True)
    json.dump(index, open(os.path.join(OUT, folder, "index.json"), "w", encoding="utf-8"), indent=1)
# ready cubes that begin right before something new that is to be judged; only here, not on the site
TRY = [{"name": "Arrows: the swap", "colours": "GGYGGGGGGWWWWWWWWWROYBBBBBBOBBOOOOOORRYRRRRRRBYOYYYYYG"}]
cubes = json.load(open(os.path.join(OUT, "cubes.json"), encoding="utf-8"))
json.dump(TRY + cubes, open(os.path.join(OUT, "cubes.json"), "w", encoding="utf-8"), indent=1)
print(sum(len(f) for _, _, f in os.walk(OUT)), "files in", OUT)
