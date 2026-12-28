"""Make links.json and usage.json for sessions_page.py again from the live page "Cube sessions".

The Drive links are private and never in git. Read the page with read_artifact (the result then stands in this
session's record under ~/.claude/projects), and run:  python3 -I tools/sessions-watcher/page_links.py OUTDIR
OUTDIR is the folder of the OUT.html that sessions_page.py will write.
"""
import json
import pathlib
import re
import sys

# a real folder id, so that a record of this script itself is not taken for the page
FOLDER = re.compile(r'href="(https://drive\.google\.com/drive/folders/[\w-]{20,})"')


def walk(x):
    if isinstance(x, str):
        yield x
    elif isinstance(x, (dict, list)):
        for v in (x.values() if isinstance(x, dict) else x):
            yield from walk(v)


def newest_page():
    """the newest whole page in the records: it has the videos with the Drive folder"""
    found = None
    records = [f for f in (pathlib.Path.home() / ".claude/projects").rglob("*") if f.is_file()]
    for f in sorted(records, key=lambda f: f.stat().st_mtime):
        for line in f.read_text(errors="replace").splitlines():
            if "drive/folders" not in line:
                continue
            try:
                strings = list(walk(json.loads(line)))
            except ValueError:
                strings = [line]
            for s in strings:
                if FOLDER.search(s) and '<div class="videos"' in s and "<main>" in s:
                    found = s
    if not found:
        sys.exit('page not found: read the artifact "Cube sessions" first')
    return found


def main(out):
    doc = newest_page()
    videos = doc[doc.index('<div class="videos"'):doc.index("<main>")]
    links = {}
    for cube, body in re.findall(r"<section><h3>(.*?)</h3>(.*?)</section>", videos):
        for what, gos in re.findall(r"<p>(.*?)</p><p class='gos'>(.*?)</p>", body):
            for i, (url, title) in enumerate(re.findall(r'<a class=chip href="(.*?)">(.*?)</a>', gos)):
                if cube == "3x3":
                    links[("3x3 GAN " if "GAN" in what else "3x3 Hebrew ") + str(i)] = url
                elif cube == "2x2":
                    links[f"2x2 English {i + 1}"] = url
                elif cube == "Polaris":
                    links[f"Polaris English {title}"] = url
    links["all videos"] = FOLDER.search(videos)[1]
    rows = [[t, int(n), d] for t, n, d in
            re.findall(r"<li><h3>(.*?)</h3><b>\d+%</b><span>\$(\d+)</span><i [^>]*></i><p>(.*?)</p></li>", videos)]
    out.mkdir(parents=True, exist_ok=True)
    (out / "links.json").write_text(json.dumps(links))
    if rows:
        (out / "usage.json").write_text(json.dumps({"at": re.search(r"As of (.*?), counted", videos)[1], "rows": rows}))
    print(len(links), "links,", len(rows), "usage rows")


if __name__ == "__main__":
    main(pathlib.Path(sys.argv[1]))
