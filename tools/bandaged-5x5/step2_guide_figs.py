"""Draw step 2's pictures FLAT (figures.list_fig, from model.STEP2_LIST and algs.json), a quick look while working. The site has
the realistic ones (Boaz, 2026-12-23): real3d_guide.py with the s2l-*.svg names, after this. Doesn't touch the other
pictures in img/ (figures.py empties img/ and draws everything flat). Old s2l-*.svg that are no case any more are removed.
    python3 tools/bandaged-5x5/step2_guide_figs.py                 # after algs.py, before step2_list_page.py
    python3 tools/bandaged-5x5/step2_guide_figs.py same DIR        # only compare them with the preview page's DIR/img/h1R.svg ...
About 3 s; run from anywhere."""
import os
import re
import sys

G = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
ARGS, sys.argv = sys.argv[1:], sys.argv[:1]
ARGS = [os.path.abspath(a) if i else a for i, a in enumerate(ARGS)]
sys.path.insert(0, G)
os.chdir(G)
import figures as F  # noqa: E402

files = {f"s2l-{num}-{cid}.svg": (num, cid, mv, mk) for num, _, _, algs in F.M.STEP2_LIST for cid, mv, mk in algs}


def drawn(svg):
    """Every drawing element, whatever the order; the title text left out."""
    return sorted(re.findall(r"<[^>]+>[^<]*", re.sub(r'aria-label="[^"]*"|<title>.*?</title>', "", svg, flags=re.S)))


if ARGS[:1] == ["same"]:
    for name, (num, cid, _, _) in files.items():
        a, b = open(f"img/{name}").read(), open(f"{ARGS[1]}/img/h{num}{cid[-1]}.svg").read()
        print("same" if drawn(a) == drawn(b) else "DIFFERENT", name)
else:
    for old in os.listdir("img"):
        if old.startswith("s2l-") and old not in files:
            os.remove(f"img/{old}")
    for a in files.values():
        F.list_fig(*a)
    print("drawn:", len(files))
