"""A copy of the app that stands alone, to try it as a private artifact before it is on the site.   python3 build/preview.py OUTDIR
The site's style is packed in; the clips become .mp3, a few files of data (new sentences have none: they stay with the subtitle). Publish the folder with publish_files."""
import base64, glob, json, os, re, shutil, subprocess, sys  # noqa: E401
from concurrent.futures import ThreadPoolExecutor
APP = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GUIDES, OUT, SITE = os.path.join(APP, "../../guides"), os.path.abspath(sys.argv[1]), "https://boaznahum.github.io/cubes-solutions/guides/"
for d in ("src", "shared", "voice/he"):
    os.makedirs(os.path.join(OUT, d), exist_ok=True)
SOURCES = [(f, "src") for f in glob.glob(os.path.join(APP, "src/*.js"))] + [(f, "shared") for f in glob.glob(os.path.join(APP, "../shared/*.js"))]
for f, d in SOURCES:
    s = open(f, encoding="utf-8").read().replace("'../../shared/", "'../shared/").replace("../../guides/", SITE)
    if os.path.basename(f) == "menu.js":
        assert "APPS, '../'" in s; s = s.replace("APPS, '../'", "APPS, '" + SITE.replace("/guides/", "/apps/") + "'")      # "All apps": the page on the site
    if os.path.basename(f) == "version.js":
        s = re.sub(r"VERSION = '([\d.]+)'", r"VERSION = '\1 side'", s)
    open(os.path.join(OUT, d, os.path.basename(f)), "w", encoding="utf-8").write(s)
shutil.copy(os.path.join(APP, "cubes.json"), OUT)
shutil.copy(os.path.join(GUIDES, "assets/style.css"), os.path.join(OUT, "style.css"))
shutil.copy(os.path.join(GUIDES, "assets/logo/logo-round-96.png"), os.path.join(OUT, "logo.png"))
s = open(os.path.join(APP, "index.html"), encoding="utf-8").read()
for a, b in [('<link rel="icon" href="icon.png" type="image/png">\n', '<meta name="claude:search" content="A phone page that guides through a Polaris Cube, move by move, with a drawn cube, a voice and subtitles, in English and Hebrew. A copy to try before it is on the site.">\n'), ("../../guides/assets/style.css", "style.css"), ("../../guides/assets/logo/logo-round-96.png", "logo.png")]:
    assert a in s, a; s = s.replace(a, b)
TRY = [("All the moves", [("Which side is the front", "#learn=moves&step=front"), ("The five corners", "#learn=moves&step=corners"), *((m, "#learn=moves&step=" + m.replace("'", "p")) for m in ("R", "R'", "L", "L'", "T", "T'", "f", "f'", "r", "r'", "B", "B'", "l", "l'", "y", "y2")), ("Read R' L R L'", "#learn=moves&step=read")]),
       ("A ready cube at a step", [("Introduction 1, the pieces", "#ready=p01"), ("Introduction 2, the moves", "#ready=p01&step=front"), ("Step 1, begin", "#ready=p01&step=1"), ("Step 1, corner 3", "#ready=p01&step=1.3"), ("Step 1, corner 4", "#ready=p01&step=1.4"), ("Step 1, corner 3, Advanced", "#ready=p01&step=1.3&way=advanced"), ("Step 2, from its start", "#ready=p08&step=2"), ("Step 2, the first star", "#ready=p08&step=2.1"), ("Step 2, white opposite its home", "#ready=p13&step=2.1"), ("Step 2, the opposite star", "#ready=p08&step=2.2"), ("Step 2, the last four, none in place", "#ready=p08&step=2.3"), ("Step 2, the last four, one in place", "#ready=p08&step=2.4"), ("Step 3, the leaves", "#ready=p01&step=3.1"), ("Step 3, the puzzle is turned round Front", "#ready=p01&step=3.2"), ("Step 3, a leaf goes to the source", "#ready=p10&step=3.3"), ("The last corner, wrong order, at Left (1)", "#ready=p09&step=3.1"), ("The same at Right (2)", "#ready=p09&step=3.1&last=2")])]      # as if from the guide (src/link.js); test/link_open.cjs taps them
esc = lambda h: h.replace("&", "&amp;")  # noqa: E731
box = '<div id="tryLinks" lang="en" dir="ltr"><h2>Side version 5: from 2 to 3, turning only 5</h2><p>In Step 3 the leaf always goes from 2 to 3: T&#39; r T. T is round corner 5. <b>The last corner, its leaves in the wrong order:</b> now at the top, at Left, where all three leaves are seen: B l B&#39; l B l B&#39;. To compare, at Right: T&#39; r T r T&#39; r T. Both are the last two links under &quot;A ready cube at a step&quot;.</p><p>The new sentences have no voice yet and are in English only.</p>' + "".join(f'<p style="margin:.8rem 0 .4rem">{name}</p><div style="display:flex;flex-wrap:wrap;gap:.5rem">' + "".join(f'<a style="display:inline-flex;align-items:center;justify-content:center;min-width:56px;min-height:48px;padding:0 .9rem;box-sizing:border-box;border:1px solid var(--accent);border-radius:10px;text-decoration:none;font-weight:600;{"font-family:ui-monospace,Menlo,monospace;font-size:1.2rem;" if len(t) < 3 else ""}color:var(--accent)" href="{esc(h)}">{t}</a>' for t, h in l) + "</div>" for name, l in TRY) + "</div>"
at = '<section id="begin"'; assert at in s, at; k = s.index("</section>", s.index(at)); s = s[:k] + box + s[k:]
i = s.index('<script type="module">'); j = s.index("</script>", i)      # served whole, one version at a time: no loader that asks for the newest files
open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(s[:i] + '<script type="module" src="src/app.js">' + s[j:])


def mp3(f):
    return "data:audio/mpeg;base64," + base64.b64encode(subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-ac", "1", "-b:a", "40k", "-f", "mp3", "-"], check=True, capture_output=True).stdout).decode()


for name in ("voice/index.json", "voice/he/index.json"):
    index, folder = json.load(open(os.path.join(APP, name), encoding="utf-8")), os.path.dirname(os.path.join(APP, name))
    with ThreadPoolExecutor(4) as pool:
        data = dict(zip(index, pool.map(lambda f: mp3(os.path.join(folder, f)), index.values())))
    json.dump(data, open(os.path.join(OUT, name), "w", encoding="utf-8"), ensure_ascii=False, indent=0)
for folder, _, names in os.walk(OUT):      # nothing may point out of the copy
    for n in names:
        if n.endswith((".js", ".html")):
            text = open(os.path.join(folder, n), encoding="utf-8").read(); assert not any("../../" in x.split("//")[0] for x in text.split("\n")), (n, "points out of the copy")
print(sum(len(f) for _, _, f in os.walk(OUT)), "files,", sum(os.path.getsize(os.path.join(d, n)) for d, _, f in os.walk(OUT) for n in f) // 1024, "KB in", OUT)
