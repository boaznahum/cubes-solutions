"""The check lists of conditions.py for steps 3-5 (ALG-RULES.md, rule 2), computed from the model's
cases (the cells of each case's piece and its target), then tested on random cubes of each step:
wherever a case's check holds (in any hold and set-up its conditions allow), its moves must make
progress (the step's count of pieces home goes up). The page's "or" parts (fallbacks(), any-of lists)
are its way out when no main case fits; they only have to leave no unfinished cube without a case.

Usage: python3 tools/bandaged-5x5/step345_conditions.py <guides/bandaged-5x5 folder> [n]
   prints the checks as Python, then the test.
"""
import os
import random
import sys

DIR = os.path.abspath(sys.argv[1])
N = int(sys.argv[2]) if len(sys.argv) > 2 else 150
sys.path.insert(0, DIR)
import model as m  # noqa: E402
import conditions as cnd  # noqa: E402

CELLS = {m.grid_sticker(f, r, c): f"{f}{r}{c}" for f in "UDFBLR" for r in range(1, 6) for c in range(1, 6)}
NRM = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}


def cl(pos, face):
    return CELLS[(pos, NRM[face])]


def whole(slots):
    """The white-edge halves at these slots home (white on top, side the face's colour)."""
    return [t for k in slots for t in (f"{cl(m.SLOT5C[k], 'U')} = U", f"{cl(m.SLOT5C[k], k[0])} = {k[0]}")]


# ------------------------------------------------------------------ the checks
def checks():
    out = {}
    # step 4 (finish the 3x3; page order since 2026-12-21), held white up; big-3x3 cells. Only the cases one "and" list can say.
    out["s5-middle-layer-edge-to-the-right"] = ["F13 = F", "U53 = R"]
    out["s5-middle-layer-edge-to-the-left"] = ["F13 = F", "U53 = L"]
    out["s5-white-cross-line"] = ["U31 = U", "U35 = U", "U13 != U", "U53 != U"]
    out["s5-white-cross-dot-or"] = ["U13 = U", "U31 = U", "U35 != U", "U53 != U"]     # the L; a dot is an "or"
    out["s5-twist-a-white-corner"] = ["U55 != U"]
    # top corners to their places: one in place at the front right, the others not; the first one also
    # when none is in place ("do it once from any side")
    out["s5-white-corners-three-round"] = [["place U55", "not place U51"],
                                           ["not place U55", "not place U51", "not place U11", "not place U15"]]
    out["s5-white-corners-three-round-the-other-way"] = ["place U55", "not place U51"]
    cross = ["U13 = U", "U31 = U", "U35 = U", "U53 = U"]      # the swap: the cross made, its side colours not all lined up
    out["s5-white-cross-swap-two-edges"] = [cross + [f"{f}13 != {f}"] for f in "FRBL"]
    # step 3 (tiles home; page order since 2026-12-21): the tile in front belongs on the other face of the swap
    for name, ((f1, s1), (f2, s2)) in m.STEP4_SWAP.items():
        cid = "s3-" + name.replace(": ", "-").replace(" ", "-")
        col = 2 if s1 == "L" else 4
        out[cid] = [f"F1{col} = {f2}"]
    # two swaps at once: in each of its two swaps, the tile in one place belongs in the other
    (a1, b1), (a2, b2) = list(m.STEP4_DOUBLE_SWAP.values())[0]
    cell = lambda pl: f"{pl[0]}1{2 if pl[1] == 'L' else 4}"
    out["s3-two-swaps"] = [[f"{cell(x)} = {y[0]}", f"{cell(u)} = {v[0]}"] for x, y in ((a1, b1), (b1, a1)) for u, v in ((a2, b2), (b2, a2))]
    # 5a: a yellow piece at the source; the target top spot not yellow
    for name, k, src, tgt, seq in m.STEP5A:
        face = "F" if src[2] == 2 else "D"
        out["s4-" + name] = [f"{cl(src, face)} = U", f"{cl(tgt, 'U')} != U"]
    # 5b (white up): the half in the top edge in front, its front colour the front's, top colour the side's
    for name, spot, dest, seq in m.STEP5B:
        side = "R" if dest[0] > 0 else "L"
        out["s6a-" + name] = [f"{cl(spot, 'F')} = F", f"{cl(spot, 'U')} = {side}"]
    # 5c: a half of the front edge (white + the front's colour) at `from`, white on top (way 1) or on the side
    sideface = lambda slot: slot[0]
    for name, seq, way, frm, to in m.STEP5C:
        p = m.SLOT5C[frm]
        top, side = (f"{cl(p, 'U')} = U", f"{cl(p, sideface(frm))} = F") if way == 1 else \
                    (f"{cl(p, sideface(frm))} = U", f"{cl(p, 'U')} = F")
        out["s6b-" + name.replace("'", "m")] = [top, side]
    for name, setup, seq, way, frm, to in m.STEP5C_LAST:
        p = m.SLOT5C[frm]
        good = "BR" if to == "FR" else "BL"
        top, side = (f"{cl(p, 'U')} = U", f"{cl(p, frm[0])} = F") if way == 1 else \
                    (f"{cl(p, frm[0])} = U", f"{cl(p, 'U')} = F")
        out["s6b-" + name.replace("'", "m")] = [top, side] + whole([good]) + whole(["LF", "LB", "RF", "RB"])
    # 5c parity: 6 of the 8 white halves home, 2 not (in one edge, or in two: both happen)
    keys = list(m.SLOT5C)
    top = {k: cl(m.SLOT5C[k], "U") for k in keys}
    out["s6b-parity"] = [[f"not home {top[a]}", f"not home {top[b]}"] + [f"home {top[k]}" for k in keys if k not in (a, b)]
                         for i, a in enumerate(keys) for b in keys[i + 1:]]
    # 5d: a wrong piece at the front spot, a piece of the front's colour at the top spot
    for name, spot, src, seq in m.STEP5D:
        out["s6c-" + name.replace(" ", "-")] = [f"{spot} != F", f"{src} = F"]
    return out


def fallbacks(main):
    """The page's "or" parts: case id -> more lists, any one of which is enough."""
    out = {
        "s5-white-cross-dot-or": [["U13 != U", "U31 != U", "U35 != U", "U53 != U"],      # a dot
                                  ["U31 = U", "U35 = U", "U13 != U", "U53 != U"]],      # Beginner: a line too, it becomes an L
        # middle layer: no edge on top free of white, a wrong (or flipped) edge in the front-right slot:
        # the right case lifts it out (the beginner guide gives only the right case for this)
        "s5-middle-layer-edge-to-the-right": [["not home F35", "U53 = U"], ["not home F35", "F13 = U"]],
        # step 4: or the other face's tile belongs in front
        "s3-left-front-and-left-face": [["L12 = F"]],
        "s3-right-front-and-right-face": [["R14 = F"]],
        # 5b: none on top, but the front-right side edge's upper half is wrong: a white half goes in
        "s6a-right": [["not home F25", "U52 = U"], ["not home F25", "F12 = U"]],
    }
    # 5c part 1: none in the store, a wrong half in the front edge: any picture's moves for that place
    for name, seq, way, frm, to in m.STEP5C:
        out["s6b-" + name.replace("'", "m")] = [[f"not home {cl(m.SLOT5C[to], 'U')}"]]
    # 5c part 2: all 4 wrong: any picture's moves once
    for name, *_ in m.STEP5C_LAST:
        out["s6b-" + name.replace("'", "m")] = [[f"not home {cl(m.SLOT5C[k], 'U')}" for k in ("FR", "FL", "BR", "BL")]
                                                + whole(["LF", "LB", "RF", "RB"])]
    # 5d: none of the front's colour on top: the case done on the face that has it sends it up
    for cid, chk in main.items():
        if cid.startswith("s6c-"):
            out[cid] = [[chk[0]]]
    return out


def combined():
    main = checks()
    fb = fallbacks(main)
    anyof = lambda c: c if c and isinstance(c[0], list) else [c]
    return {cid: (anyof(c) + fb[cid] if cid in fb else c) for cid, c in main.items()}


def parity_test(n=30):
    """The parity check holds wherever the test's solver plays s6b-parity (6 of 8 home, odd)."""
    rec = []
    orig = st_.Run.play
    def play(self, seq, step, ids=None, trailing=()):
        if ids == ["s6b-parity"]:
            rec.append(self.st)
        return orig(self, seq, step, ids, trailing)
    st_.Run.play = play
    for i in range(n):
        st_.follow(st_.make("tiles-up", 7, i))
    st_.Run.play = orig
    good = sum(st_.holds(s, ALL["s6b-parity"]) for s in rec)
    print(f"{'ok ' if good == len(rec) else 'BAD'} 5c parity: the check holds on {good} of the {len(rec)} parity plays "
          f"in {n} test cubes")
    return good == len(rec)


# ------------------------------------------------------------------ the test (solve_test's check reader)
sys.argv = [sys.argv[0]]
import solve_test as st_  # noqa: E402

YT = ["", "y", "y2", "y'"]


def powers(fam):
    return [fam, fam + "'", fam + "2"]


def tries(cid, chk, s):
    """Every (hold, set-up) the case allows where its check holds: the moves played from s."""
    cd = cnd.CONDITIONS[cid]
    setups = [""]
    for fam in cd["setup"]:
        setups = [" ".join(x for x in (a, b) if x) for a in setups for b in [""] + powers(fam)]
    moves = MOVES[cid]
    for t in (YT if "y" in cd["turns"] else [""]):
        for su in setups:
            pre = " ".join(x for x in (t, su) if x)
            s1 = m.run(pre, s) if pre else s
            if st_.holds(s1, chk):
                yield " ".join(x for x in (pre, moves, m.invert(t) if t else "") if x)


MOVES = {c["id"]: c["moves"] for c in st_.DB["cases"]}
S0 = m.run(m.HOLD5B)
S0U = [m.run(u, S0) if u else S0 for u in ("", "U", "U2", "U'")]


def mix(base, cids, rng, n, extra=(), ys=YT):
    """base, then n random cases (in holds from ys) and turns from extra."""
    s = base
    for _ in range(n):
        if extra and rng.random() < 0.3:
            s = m.run(rng.choice(extra), s, m.BARS, check=True)
            continue
        cid = rng.choice(cids)
        cd = cnd.CONDITIONS[cid]
        t = rng.choice(ys) if "y" in cd["turns"] else ""
        mv = MOVES[cid] if rng.random() < 0.5 else m.invert(MOVES[cid])
        s = m.run(" ".join(x for x in (t, mv, m.invert(t) if t else "") if x), s, m.BARS, check=True)
    return s


def score4(s):
    return sum(all(s[i] == i for x in (p, q) for i in m.PIECE_ST[x]) for p, q in m.EDGE_TILES)


def score5a(s):
    return sum(m.on_top(s, p) for p in m.TOP_CENTRES)


def score5b(s):
    return max(sum(all(s[i] == z[i] for i in m.PIECE_ST[p]) for p in st_.SIDE5B) for z in S0U)


def slot_ok(s, slot):
    """The white-edge half at slot is home: white on top, its side the colour of the face below."""
    p = m.SLOT5C[slot]
    f, r, c = cl(p, "U")
    g, r2, c2 = cl(p, slot[0])
    return m.facelet(s, "U", int(r), int(c)) == m.facelet(s, "U", 3, 3) and \
        m.facelet(s, g, int(r2), int(c2)) == m.facelet(s, g, 3, 3)


def score5c(s):
    return sum(slot_ok(s, k) for k in m.SLOT5C)


def score5c1(s):
    """Part 1: the front and back edges, as held (the left and right edges are the store)."""
    return sum(slot_ok(s, k) for k in ("FR", "FL", "BR", "BL"))


def score5d(s):
    return sum(m.STICKERS[s[i]][1] == m.STICKERS[S0[i]][1] for i in st_.SIDE_CENTRE_ST)


def progress(score, s, seq):
    """The step's count goes up. Part 1 of 5c counts in the frame of the play's hold (y), the
    front and back edges as held then; the others count on the whole cube."""
    if score is not score5c1:
        return score(m.run(seq, s, m.BARS, check=True)) > score(s)
    t = seq.split()[0] if seq.split()[0][0] == "y" else ""
    body = seq[len(t):].strip()
    if t:
        body = body[: body.rindex(" ")]          # leave the hold on: count as held
    a = m.run(t, s) if t else s
    return score(m.run(body, a, m.BARS, check=True)) > score(a)


def ids(prefix):
    return [c for c in MOVES if c.startswith(prefix) and c != "s6b-parity"]


def run_test(chk, rng):
    STEPS = [
        ("3", ids("s3-"), lambda: mix(m.SOLVED, ids("s3-"), rng, 6), score4),
        ("4", ids("s4-"), lambda: mix(m.SOLVED, ids("s4-"), rng, 12, ("Uw", "Uw'")), score5a),
        ("6a", ids("s6a-"), lambda: mix(S0, ids("s6a-") + ids("s6b-") + ids("s6c-"), rng, 14, ("U", "U'")), score5b),
        ("5c part 1", [c for c in ids("s6b-") if "-S" not in c],
         lambda: mix(S0, [c for c in ids("s6b-") if "-S" not in c] + ids("s6c-"), rng, 14), score5c1),
        ("5c part 2", [c for c in ids("s6b-") if "-S" in c],
         lambda: mix(S0, [c for c in ids("s6b-") if "-S" in c], rng, 10, ys=("", "y2")), score5c),
        ("6c", ids("s6c-"), lambda: mix(S0, ids("s6c-"), rng, 14, ("U", "U'")), score5d),
    ]
    ok = True
    for step, cs, make, score in STEPS:
        bad, used, nocase, unfinished = [], {c: 0 for c in cs}, 0, 0
        for _ in range(N):
            s = make()
            sc = score(s)
            any_case = any(True for cid in cs if cid in ALL for _ in tries(cid, ALL[cid], s))
            for cid in cs:
                if cid not in chk:
                    continue
                for seq in tries(cid, chk[cid], s):
                    used[cid] += 1
                    if not progress(score, s, seq):
                        bad.append((cid, seq))
            if sc < score(m.SOLVED if step in ("3", "4") else S0):
                unfinished += 1
                nocase += not any_case
        ok &= not bad
        print(f"{'ok ' if not bad else 'BAD'} {step}: {N} cubes; each check, where it holds, makes progress"
              f"{'' if not bad else f' except {len(bad)} plays, e.g. {bad[0]}'}; "
              f"unfinished cubes with no case: {nocase} of {unfinished}")
        print("      plays per case: " + ", ".join(f"{c} {n}" for c, n in used.items()))
    return ok


def corners_test(n=300):
    """Step 4 (finish the 3x3), top corners (held white up, the cross lined up): the checks say yes exactly where the
    beginner rule does, and following them puts every corner in its place."""
    rng = random.Random(1)
    A, B = MOVES["s5-white-corners-three-round"], MOVES["s5-white-corners-three-round-the-other-way"]
    ca, cb = ALL["s5-white-corners-three-round"], ALL["s5-white-corners-three-round-the-other-way"]
    corners = ("U55", "U51", "U11", "U15")
    bad = done = views = 0
    for _ in range(n):
        s = S0
        for _ in range(4):
            s = m.run(" ".join(x for x in (rng.choice(YT), rng.choice([A, B, "Uw", "Uw'"])) if x), s)
        u = [u for u in ("", "Uw", "Uw2", "Uw'") if st_.holds(m.run(u, s) if u else s, ["F13 = F", "R13 = R", "B13 = B", "L13 = L"])][0]
        s = m.run(u, s) if u else s
        for _ in range(6):
            if all(st_.holds(s, [f"place {c}"]) for c in corners):
                done += 1
                break
            for y in YT:
                sy = m.run(y, s) if y else s
                views += 1
                here, others = st_.holds(sy, ["place U55"]), [st_.holds(sy, [f"place {c}"]) for c in corners[1:]]
                bad += ((here and not all(others)) or (not here and not any(others))) != st_.holds(sy, ca)
                bad += (here and not all(others)) != st_.holds(sy, cb)
            y = [y for y in YT if st_.holds(m.run(y, s) if y else s, ca)][0]
            s = m.run(" ".join(x for x in (y, A, m.invert(y) if y else "") if x), s)
    ok = not bad and done == n
    print(f"{'ok ' if ok else 'BAD'} 4 top corners: {views} views, {bad} where a check and the beginner rule differ; "
          f"{done} of {n} cubes get every corner in place")
    return ok


ALL = combined()

if __name__ == "__main__":
    chk = checks()
    print("# checks (paste into conditions.py)")
    for cid, c in ALL.items():
        print(f"    {cid!r}: {c!r},")
    ok = run_test(chk, random.Random(3))
    ok = corners_test() and ok
    sys.exit(0 if parity_test() and ok else 1)
