#!/usr/bin/env python3
"""Which videos are on YouTube, and has anything changed since they were made? (#273) The records: tools/published.json.

    python3 tools/published.py [CUBE]                     what is published, and what changed since, compared with origin/main
    python3 tools/published.py add CUBE "VIDEO" LINK [--date 2027-01-01] [--commit COMMIT] [--note "..."]
                                                          Boaz pasted a link: the record is written (and looked up on YouTube); then commit and push it
CUBE: the folder in guides/ (beginner-3x3, 2x2, ...). VIDEO: the name of its film in Drive, such as "0 The full video".
COMMIT: what the film was made from; not given: the newest commit of that date. --note says what isn't sure.
A clone in the cloud holds only the newest part of the history: what is missing, back to the oldest record, is fetched first.
"""
import argparse
import datetime
import json
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "tools/published.json"
MAIN = "origin/main"
# what a viewer of the film would miss, then what only the page or the text under the video has
KINDS = [("the moves", True, ["guides/{0}/model.py"]),
         ("the words of the film", True, [":(glob)tools/{0}/video/*part[0-9]*.txt", ":(glob)tools/{0}/video/solve.txt", ":(glob)tools/{0}/video/step*.txt", ":(glob)tools/{0}/video/my-cube*.txt"]),
         ("the Hebrew of the film", True, ["tools/{0}/video/hebrew.txt"]),
         ("the text of the guide", False, ["guides/{0}/index.html"]),
         ("the pictures of the guide", False, ["guides/{0}/figures.py", "guides/{0}/img"]),
         ("the text under the video", False, [":(glob)tools/{0}/video/description*.txt", ":(glob)tools/{0}/video/youtube/*.txt", ":(glob)tools/{0}/video/youtube*.txt"])]


def git(*args):
    return subprocess.run(["git", "-C", str(ROOT), *args], capture_output=True, text=True, check=True).stdout.strip()


def changes(cube, commit):
    """[(what, does it concern the film?, [the commits' first lines])] between the film's commit and main, only where the files really differ."""
    found = []
    for what, film, paths in KINDS:
        paths = [p.format(cube) for p in paths]
        if git("diff", "--name-only", commit, MAIN, "--", *paths):
            found.append((what, film, git("log", "--no-merges", "--format=%ad %s", "--date=format:%d %b", f"{commit}..{MAIN}", "--", *paths).split("\n")))
    return found


def deepen(since):
    """In a short clone the oldest commit seems to have made every change; so fetch main back to some days before that date."""
    if git("rev-parse", "--is-shallow-repository") == "true":
        day = datetime.date.fromisoformat(since) - datetime.timedelta(days=3)
        subprocess.run(["git", "-C", str(ROOT), "fetch", "-q", f"--shallow-since={day}", "origin", "main"], check=True)


def show(only):
    bad, records = 0, json.loads(FILE.read_text(encoding="utf-8"))
    if records:
        deepen(min(r["date"] for r in records))
    for r in records:
        if only and r["cube"] != only:
            continue
        print(f"\n{r['cube']}, \"{r['video']}\": {r['link'] or 'the link is not known: ask Boaz for it'}\n  published {r['date']}" + (f"; {r['note']}" if r.get("note") else ""))
        try:
            git("merge-base", "--is-ancestor", r["commit"], MAIN)
            found = changes(r["cube"], r["commit"])
        except subprocess.CalledProcessError:
            print(f"  NOT KNOWN: the commit {r['commit']} is not in the history of main")
            bad = 1
            continue
        film = [what for what, film, _ in found if film]
        print("  THE FILM: " + ("LOOK, " + " and ".join(film) + " changed since" if film else "moves and words as published") + ("" if found else "; nothing else changed either"))
        for what, _, lines in found:
            print(f"  changed since: {what}, {len(lines)} time{'s' if len(lines) > 1 else ''}")
            for line in lines[:3]:
                print(f"      {line[:150]}")
    return bad


def video(link):
    """The 11 characters of the link, whatever form it has."""
    m = re.search(r"(?:youtu\.be/|[?&]v=|/shorts/|/embed/|/live/)([\w-]{11})(?![\w-])", link)
    return m and m[1]


def look_up(key):
    """(title, channel) as YouTube gives them, None when it can't be reached or the video is private."""
    try:
        url = "https://www.youtube.com/oembed?format=json&url=" + urllib.parse.quote(f"https://youtu.be/{key}", safe="")
        with urllib.request.urlopen(url, timeout=15) as answer:
            d = json.load(answer)
        return d["title"], d["author_name"]
    except (OSError, ValueError, KeyError):
        return None


def add(a):
    key = video(a.link)
    if not key:
        sys.exit(f"no link to a YouTube video: {a.link}")
    if not (ROOT / "guides" / a.cube).is_dir():
        sys.exit(f"no guide {a.cube} in guides/")
    datetime.date.fromisoformat(a.date)
    deepen(a.date)
    commit = git("rev-parse", "--short=9", a.commit + "^{commit}") if a.commit else git("log", "-1", "--format=%h", "--abbrev=9", f"--until={a.date} 23:59:59", MAIN)
    if not commit:
        sys.exit(f"no commit of {a.date} in this clone: give --commit")
    records = json.loads(FILE.read_text(encoding="utf-8"))
    link, old = f"https://youtu.be/{key}", [r for r in records if (r["cube"], r["video"]) == (a.cube, a.video)]
    seen = look_up(key)
    print(f"on YouTube: \"{seen[0]}\", channel {seen[1]}" if seen else "YouTube doesn't show this video: private, not there yet, or no way out from here. Written all the same: look at it.")
    note = a.note or ("" if a.commit else "the commit is the newest one of that day, not noted when the film was made")
    records = [r for r in records if r not in old] + [dict(cube=a.cube, video=a.video, link=link, date=a.date, commit=commit, **({"note": note} if note else {}))]
    FILE.write_text("[\n" + ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in sorted(records, key=lambda r: (r["cube"], r["video"]))) + "\n]\n", encoding="utf-8")
    print(f"{'in place of ' + (old[0]['link'] or 'the record without a link') if old else 'new'}: {a.cube}, \"{a.video}\", {link}, {a.date}, {commit}. Now commit tools/published.json and push it.")


if __name__ == "__main__":
    if sys.argv[1:2] == ["add"]:
        p = argparse.ArgumentParser(prog="published.py add")
        for x in ("cube", "video", "link"):
            p.add_argument(x)
        p.add_argument("--date", default=datetime.date.today().isoformat())
        p.add_argument("--commit", default="")
        p.add_argument("--note", default="")
        add(p.parse_args(sys.argv[2:]))
    else:
        sys.exit(show(sys.argv[1] if len(sys.argv) > 1 else ""))
