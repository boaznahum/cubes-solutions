"""Title, description and tags of every film, English and Hebrew, as the text files in youtube/ (#264). Nothing is drawn, spoken or uploaded.

    python3 youtube_texts.py            # writes youtube/"1 The story, English title, description, tags.txt", ..., and checks them
    python3 youtube_texts.py --check    # only: are the files the same as the scripts make them? Exit 1: no

youtube.py makes the English, youtube_he.py the Hebrew. The subtitles and the script stay out of these files. About 20 seconds.
"""
import glob
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", ".."))
import contact  # noqa: E402

OUT = os.path.join(HERE, "youtube")
APP = "https://boaznahum.github.io/cubes-solutions/apps/bandaged-5x5-step2/"
FILMS = 11                                  # the full video, its nine parts, step 2 cases advanced 1


def made():
    """{file name: text} of all films."""
    out = {}
    with tempfile.TemporaryDirectory() as d:
        en, he = os.path.join(d, "en"), os.path.join(d, "he")
        jobs = [subprocess.Popen([sys.executable, os.path.join(HERE, "youtube.py"), en, "--old-sound", *a], stdout=subprocess.DEVNULL)
                for a in ([], ["step2-advanced-1"], ["full", "--text"])]
        assert not any([j.wait() for j in jobs]), "youtube.py stopped"
        subprocess.check_call([sys.executable, os.path.join(HERE, "youtube_he.py"), en, he], stdout=subprocess.DEVNULL)
        for f in sorted(glob.glob(os.path.join(en, "*.txt"))):
            label = os.path.basename(f)[:-4]
            with open(f, encoding="utf-8") as g:
                out[f"{label}, English title, description, tags.txt"] = g.read().split("\n\n\nSCRIPT\n")[0].replace("\n\n\nTAGS\n", "\n\nTAGS\n") + "\n"
            with open(os.path.join(he, label + ", Hebrew.txt"), encoding="utf-8") as g:
                out[f"{label}, Hebrew title, description, tags.txt"] = g.read()
    return out


def wrong(texts):
    bad = [] if len(texts) == 2 * FILMS else [f"{len(texts)} texts, not {2 * FILMS}"]
    for name, text in texts.items():
        hebrew = ", Hebrew " in name
        for need in (contact.ALL_HE if hebrew else contact.ALL, contact.LINE_HE if hebrew else contact.LINE, APP):
            if text.count(need) != 1:
                bad.append(f"{name}: {text.count(need)} times: {need}")
        if len(re.search(r"DESCRIPTION\n(.*)\n\nTAGS", text, re.S)[1]) > 5000 or "\nSCRIPT\n" in text:
            bad.append(f"{name}: too long, or the script is in it")
    return bad


if __name__ == "__main__":
    texts = made()
    bad = wrong(texts)
    if "--check" not in sys.argv:
        os.makedirs(OUT, exist_ok=True)
        for name, text in texts.items():
            with open(os.path.join(OUT, name), "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
    have = {os.path.basename(f): open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(OUT, "*.txt"))}
    bad += [f"{n}: not the same as the scripts make it" for n in sorted({*have, *texts}) if have.get(n) != texts.get(n)]
    print("\n".join(bad) or f"ok: {len(texts)} texts, each with the mail, all guides and applications, and the app")
    sys.exit(bool(bad))
