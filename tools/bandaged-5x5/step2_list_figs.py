"""Pictures for the step 2 list preview (Boaz, 2026-12-21: "in the previous version you drew the
red blocking"): every list picture with red outlines where another tile would block its moves, on
all six faces (left, back and bottom as shadow faces floating outside the cube, as in his cube's
preview). Before = the alg's moves undone from solved (its tiles down, nothing else), after = solved.
    python3 tools/bandaged-5x5/step2_list_figs.py <out img folder> id id ...
Design tool of the step 2 session (2026-12-21)."""
import os
import sys

G_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "guides", "bandaged-5x5")
sys.path.insert(0, G_DIR)
os.chdir(G_DIR)
OUT, IDS = os.path.abspath(sys.argv[1]), sys.argv[2:]
sys.argv = sys.argv[:1]
import figures as G  # noqa: E402
import model as M  # noqa: E402
import solve_test as T  # noqa: E402


def fig(cid):
    c = T.BY_ID[cid]
    seq = c["moves"]
    before, after = M.run(M.invert(seq)), M.SOLVED
    if cid == "s2-yellow-L":        # the page's own set-up: the front place full, its tile goes down
        make, seq2 = G.STEP2X["s2-yellow"][1]()
        assert seq2 == seq, seq2
        before = M.run(make)
        after = M.run(seq, before)
    chk = c["conditions"].get("check")
    ok = T.holds(before, chk) if chk else True
    down = [t for t in M.EDGE_TILES if M.tile_places(before)[M.tile_place(t[0])] is None]
    blk = M.step2_blockers(before, seq)
    moved = [t for t in M.EDGE_TILES if M.where(before)[t[0]] != M.where(after)[t[0]]]   # the tiles it moves
    show = lambda hp: hp in G.STEP2_SHOW  # noqa: E731
    # phone width: the before cube big with its hidden faces, the after cube small at the right
    w, h = 480, 345
    f = G.Fig(w, h, f"{cid}: before, red outlines where another tile blocks {seq}; after, the tile up")
    loc = M.where(before)
    G.cube(f, before, 165, 140, 15, track=[loc[x] for t in moved for x in t], show=show, blk=blk, shadows=True)
    loc = M.where(after)
    G.cube(f, after, 405, 250, 9, track=[loc[x] for t in moved for x in t], show=show)
    lines = G.split_moves(seq)
    for i, ln in enumerate(lines):
        f.text(400, 92 - 10 * (len(lines) - 1) + 21 * i, ln, 17, True, mono=True)
    f.arrow(345, 120, 465)
    f.text(405, 312, "after", 12, cls="muted")
    name = f"list-{cid}.svg"
    with open(os.path.join(OUT, name), "w") as fh:
        fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" role="img" aria-label="{f.label}">'
                 f'{G.STYLE}' + "\n".join(f.p) + "</svg>\n")
    legal = M.legal(seq, before, M.BARS)
    print(f"{name}: check holds {ok}, legal {legal}, red spots {len(blk)}, tiles down {len(down)}")
    return name


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for cid in IDS:
        fig(cid)
