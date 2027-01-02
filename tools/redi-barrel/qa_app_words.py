"""Line 13 (#329): only the words of the app, played on the QA's own engine: every turn and every turn of the whole barrel comes from a sentence,
and what a sentence says of a piece (its colour, its place, how many are wrong) is true at that moment.

    python3 tools/redi-barrel/qa_app_words.py [N]        # N random barrels, both ways
"""
import collections, json, pathlib, re, subprocess, sys
import numpy as np
import qa_engine as qa
from qa_page import Hand, C, FLIP, Y, TOP, UF, UR, UL, UB, FL, FR, RIGHT_OF, solved
ROOT = pathlib.Path(__file__).resolve().parents[2]
assert (Y @ (-1,0,0) == (0,0,1)).all()                                    # left -> front
WHOLE = {"the left side comes to the front": (Y, 1), "the right side comes to the front": (Y, 3), "the back comes to the front": (Y, 2), "Turn the barrel over": (FLIP, 1)}
BOTTOM = {"front left": (-1,-1,1), "back right": (1,-1,-1), "back left": (-1,-1,-1)}; ROW = r"[RLD]'?(?: [RLD]'?)*"
AT = {"at the top front": UF, "at the top left": UL, "at the top right": UR, "at the front right": FR, "at the front left": FL}
HEARD = collections.Counter(); NAMES = dict(R="red", B="blue", Y="yellow", G="green")
class Named(Hand):
    def colour(s, v): return NAMES[super().colour(v)]
def true(b, s, edge, kind):
    """Checks a sentence; gives back the colour of the edge that is spoken of, and its kind."""
    wrong = [v for v in TOP if not b.fits(v)]; ok = []
    if m := re.match(r"Corner R is (\w+), so a (\w+) edge belongs", s): ok.append(m[1] == m[2] == b.colour(C["R"]))
    if m := re.match(r"Corner ([RL]) is at the top (right|left)", s): ok.append((m[1] == "R") == (m[2] == "right"))
    if m := re.match(r"The (\w+) edge, highlighted in pink", s): edge, kind = m[1], "edge"
    if m := re.match(r"The (\w+) middle edge, highlighted in pink", s): edge, kind = m[1], "middle"
    if m := re.match(r"The (?:edge|\w+ edge, highlighted in pink,) is (at the \w+ \w+)\.", s): ok.append((b.kind(AT[m[1]]), b.colour(AT[m[1]])) == (kind, edge))
    if m := re.match(r"Both (\w+) edges are at the top", s): edge, kind = m[1], "edge"; ok.append(sum(b.kind(v) == "edge" and b.colour(v) == edge for v in TOP) == 2)
    if s.startswith("No middle edge is at the top"): ok.append(all(b.kind(v) != "middle" for v in TOP))
    if s.startswith("All eight corners"): ok.append(all(b.done(v) for v in qa.CORNER.values()))
    if s.startswith("All middle edges"): ok.append(all(b.middle_fits(v) for v in qa.EDGES if not v[1]))
    if s.startswith("The first layer is done"): ok.append(not wrong and all(b.done(v) for v in RIGHT_OF.values()))
    if s.startswith("This corner, highlighted in pink, is twisted"): ok.append(any(not b.done(v) for v in RIGHT_OF.values()))
    if s.startswith("All four edges at the top") or s.startswith("Still all four"): ok.append(len(wrong) == 4)
    if s.startswith("Three have the wrong"): ok.append(len(wrong) == 3)
    if s.startswith("Two edges, highlighted"): ok.append(len(wrong) == 2)
    if s.startswith("They are neighbours"): ok.append(len(wrong) == 2 and tuple(np.sum(wrong, 0)) != (0, 2, 0))
    if s.startswith("They are opposite"): ok.append(len(wrong) == 2 and tuple(np.sum(wrong, 0)) == (0, 2, 0))
    if s.startswith("Now the two, highlighted"): ok.append(set(wrong) == {UF, UL})
    if s.startswith("The edge in front") and "back right" in s: ok.append(set(wrong) == {UF, UL, UR} and b.colour(UF) == b.colour(RIGHT_OF[UR]))
    if s.startswith("The edge in front") and "front left" in s: ok.append(set(wrong) == {UF, UL, UR} and b.colour(UF) == b.colour(C["L"]))
    if s.startswith("The barrel is solved"): ok.append(solved(b))
    HEARD[bool(ok)] += 1; assert all(ok), ("not true: " + s)
    return edge, kind
def play(r):
    b = Named(); edge = kind = corner = None; stage, turns = "start", 0
    for w in r["mix"]: b.hold(Y) if w == "y" else b.hold(FLIP) if w == "flip" else b.turns(w)
    for p in r["pages"]:
        if stage == "1a" and p["stage"] == "1b" or stage == "2a" and p["stage"] == "2b": assert all(b.done(v) for v in RIGHT_OF.values()), "corners not done after " + stage
        stage = p["stage"]; done = []
        for s in p["said"]:
            assert isinstance(s, str), s
            edge, kind = true(b, s, edge, kind)
            whole = [v for k, v in WHOLE.items() if k in s]
            if whole: b.hold(*whole[0])
            else: assert not re.search("whole barrel|barrel over", s), "a turn that I don't know: " + s
            if m := re.match(r"Turn the bottom corner at the (\w+ \w+)\.", s): corner = BOTTOM[m[1]]
            if m := re.match(r"(Clockwise|Anticlockwise), as you look straight at that corner", s): b.turn(corner, m[1] == "Anticlockwise"); corner = None; turns += 1
            elif re.fullmatch(ROW + r"\.", s): b.turns(s[:-1]); done += s[:-1].split(); turns += len(s[:-1].split())
        assert (done == p["title"].split()) if re.fullmatch(ROW, p["title"]) else not done, ("the title says " + p["title"], done)
    assert solved(b), "not solved"; return turns
if __name__ == "__main__":
    runs = json.loads(subprocess.run(["node", str(ROOT / "tools/redi-barrel/qa_app_words.mjs"), sys.argv[1] if len(sys.argv) > 1 else "300"], capture_output=True, check=True, text=True).stdout); most = 0
    for r in runs:
        try: most = max(most, play(r))
        except AssertionError as e: raise AssertionError(e, r["way"], " ".join(r["mix"])) from None
    print(f"ok  {len(runs)} times from mixed to solved by the app's words alone, at most {most} turns; {HEARD[True]} sentences about the barrel, all true")
    bad = json.loads(json.dumps(max(runs, key=lambda r: len(r["pages"])))); page = next(p for p in bad["pages"] if re.fullmatch(ROW, p["title"])); page["said"] = [x for x in page["said"] if not re.fullmatch(ROW + r"\.", x)]; page["title"] = "x"
    try: play(bad)
    except AssertionError: print("ok  with one turn taken out, the test fails, as it should")
    else: raise SystemExit("the test finds nothing")
