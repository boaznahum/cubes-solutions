"""Second look at the step 2 video's script, apart from the video session's own check: are the things it SAYS true?

    git show origin/claude/affectionate-shannon-ic7x4a:tools/bandaged-5x5/video/part3-step2.txt > /tmp/s.txt
    python3 tools/bandaged-5x5/step2_video_review.py /tmp/s.txt

Plays the script on the model. For each line spoken about a cube it prints what is true there: the tiles that are down and
show in front, the cases that fit, and why the case named by nofit doesn't. Read it beside the script. It also stops at moves
that are blocked or aren't the shown case's, and lists each alg of the page that the script never plays."""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT, sys.argv = sys.argv[1], sys.argv[:1]
import step2_video_cases as V  # noqa: E402
M, T = V.M, V.T
CHECK = {k: (mv, chk) for k, _, mv, chk in V.CASES}
ROWS = {}
for key, n, i, moves, more in V.read():
    ROWS.setdefault(key, []).append((n, i, moves, more))


def front(st):
    """The long tiles that are down and show in front, by the way they lie."""
    seen, out = set(), []
    for key, (mv, chk) in CHECK.items():
        t = next(p for p in chk if p.startswith("tile"))
        if t not in seen and T.test(st, t, {}):
            seen.add(t)
            out.append(t[5:])
    return ", ".join(out) or "none"


def fits(st):
    return " ".join(k for k, (mv, chk) in CHECK.items() if not V.why_not(st, chk)) or "none"


st, shown, played = None, None, set()
for no, line in enumerate(open(SCRIPT, encoding="utf-8"), 1):
    cmd, _, arg = line.strip().partition(" ")
    if cmd == "title":
        print(f"\n== {arg}")
    elif cmd == "show":
        w = arg.split()
        st = M.run(" ".join(w[2:]), V.start(int(w[1]))[0], M.BARS, check=True) if w[0] == "step2" else None
        shown = None
    elif cmd == "cube":
        name, _, nth = arg.split()[0].partition(":")
        n, i, moves, more = ROWS[name][int(nth or 1) - 1]
        st, shown = M.run(moves, T.make("full", 1, i), M.BARS, check=True), name.replace("red-", "")
        print(f"{no}: cube {arg} (scramble {i}): in front {front(st)}; fits {fits(st)}")
    elif cmd in ("match", "nofit"):
        bad = V.why_not(st, CHECK[arg][1])
        print(f"{no}: {cmd} {arg}: {bad or 'fits'}")
        assert bool(bad) == (cmd == "nofit"), no
        shown = arg
    elif cmd == "alone":
        shown = None
    elif cmd == "do" and st:
        turns = [t for t in arg.split() if t.rstrip("'2") not in ("y", "Dw")]
        if turns and shown:
            assert arg == CHECK[shown][0], (no, arg, shown)
            assert not V.why_not(st, CHECK[shown][1]), (no, shown)
            played.add(shown)
        elif turns:
            print(f"{no}: moves with no case shown: {arg}")
        for t in ([arg] if turns else arg.split()):
            st = M.run(t, st, M.BARS, check=True)
            if not turns:
                print(f"{no}:   {t}: in front {front(st)}; fits {fits(st)}")
        if turns:
            print(f"{no}: {arg}: {len(T.down(st))} still down; in front {front(st)}; fits {fits(st)}")
    elif cmd == "text":
        print(f"{no}: \"{arg}\"" + (f"   [{len(T.down(st))} down]" if st else ""))
print("\nnever played:", " ".join(k for k in CHECK if k not in played) or "none")
