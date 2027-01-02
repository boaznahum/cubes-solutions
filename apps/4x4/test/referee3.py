"""The referee of the 3x3 steps, word for word from apps/beginner-3x3/test/stress.py. Never change it here: test/like3.mjs compares the two.
Its cube is the one of guides/beginner-3x3/model.py; stress.py reads the 4x4 as such a cube."""
import importlib.util, os  # noqa: E401
_spec = importlib.util.spec_from_file_location("model_3x3", os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../guides/beginner-3x3/model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)

P, U, D = M.pos, M.NORMAL["U"], M.NORMAL["D"]
TOP = [P(k) for k in ("UF", "UR", "UB", "UL")]
CORNERS = [P(k) for k in ("UFR", "UBR", "UBL", "UFL")]
MIDDLE = [P(k) for k in ("FR", "BR", "BL", "FL")]
LOW = [p for p in M.PIECES if p[1] < 1 and M.kind(p) != "centre"]
FULL = {v: k for k, v in {"yellow": "Y", "white": "W", "blue": "B", "green": "G", "red": "R", "orange": "O"}.items()}


def fitting(st, ps):
    """The pieces (their colours) of these places that are right."""
    return {M.colours(st, p) for p in ps if M.fits(st, p)}


def yellow(st, ps):
    return [p for p in ps if M.col(st, p, U) == "yellow"]


def in_place(st):
    return [p for p in CORNERS if M.colours(st, p) == M.wanted(st, p)]


def done(step, st):
    """Is this step's goal reached, and those of all steps before it? (Asked at the end of every step.)"""
    white = fitting(st, TOP if step == "cross" else TOP + CORNERS)
    if step in ("cross", "corners"):
        return len(white) == (4 if step == "cross" else 8) and M.centre(st, U) == "white"
    low = len(fitting(st, LOW)) == len(LOW) and M.centre(st, U) == "yellow"
    return low and {"middle": True, "up": len(yellow(st, TOP)) == 4, "sides": len(fitting(st, TOP)) == 4,
                    "places": len(fitting(st, TOP)) == 4 and len(in_place(st)) == 4, "twist": M.solved(st)}[step]


def referee(step, was, now, hit, way, again=False):
    """One case was played: what is wrong, or ''."""
    case, piece = hit["rule"]["case"], frozenset(FULL[c] for c in hit.get("piece", ""))
    at = M.where(now, piece) if piece else None
    if [M.centre(was, n) for n in M.NORMAL.values()] != [M.centre(now, n) for n in M.NORMAL.values()]:
        return "the centres are not where they were"
    keep = {"cross": TOP, "corners": TOP + CORNERS, "middle": LOW}.get(step, LOW)
    if step != "twist" and not fitting(was, keep) <= fitting(now, keep):
        return "something that was done is broken"
    if step in ("sides", "places") and len(yellow(now, TOP)) != 4 or step == "places" and len(fitting(now, TOP)) != 4:
        return "the yellow cross is broken"
    if case == "cross-out":
        return "" if at == P("FR") else "the edge is not at the front right"
    if case == "corner-out":
        return "" if at[1] == -1 else "the corner is not at the bottom"
    if case == "corner-in" and hit["rule"]["shows"] == "white D":
        return "" if at == P("DFR") and M.col(now, at, D) != "white" else "white does not face a side now"
    if case in ("cross-in", "corner-in", "middle-in"):
        return "" if M.fits(now, at) and at == P(hit["to"]) or case == "middle-in" and M.fits(now, at) else "the piece is not in its place"
    if case == "middle-out":
        return "" if at in TOP else "the edge is not on top"
    if case == "cross-up":
        a, b = (yellow(x, TOP) for x in (was, now))
        if way == "guide":
            return "" if len(b) == 4 else "no yellow cross"
        line = len(b) == 2 and b[0][0] == -b[1][0] and b[0][2] == -b[1][2]
        ok = {"dot": line, "line": len(b) == 2 and not line, "L": len(b) == 4}[hit["shape"]]      # one sequence, that of the L (#278)
        return "" if ok and len(a) < 4 else "not dot to line, line to L, L to cross"
    if case == "sides":
        return "" if M.fits(now, P("UR")) and M.fits(now, P("UB")) else "the back edge does not fit"
    if case == "swap":
        return "" if len(fitting(now, TOP)) == 4 else "the edges do not fit"
    if case == "places-none":
        return "" if len(in_place(now)) == 1 else "no corner in its place"
    if case == "places":
        n = len(in_place(now))                                  # once or twice; the second time all four must be home
        if any(M.colours(now, P(b)) != M.colours(was, P(a)) for a, b in (("UFL", "UBR"), ("UBR", "UBL"), ("UBL", "UFL"))):
            return "the three corners did not go anticlockwise"
        return "" if P("UFR") in in_place(now) and (n == 4 or not again) else "the corners are not in their places"
    if case == "twist":
        others = CORNERS[1:]
        return "" if M.col(now, P("UFR"), U) == "yellow" and all(was[p] == now[p] for p in TOP + others) else "not only this corner turned"
    return "an unknown case: " + case
