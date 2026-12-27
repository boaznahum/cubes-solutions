"""How many real cubes fit six photographed faces, each in any of its four turns?   python3 test/count_cubes.py TRUTH.json
Counted from nothing but the pieces, without a line of the app's code: 12 edges and 8 corners, each once, turned right, an even number of swaps.
Counts it for the usual colours (white on top, green in front: red on the right) and for a cube whose red and orange have changed sides.
Prints each cube as the reader holds it at the question: yellow on top, blue in front, then the right side, and the rest."""
import itertools, json, sys  # noqa: E401

N = {"U": (0, 1, 0), "D": (0, -1, 0), "F": (0, 0, 1), "B": (0, 0, -1), "R": (1, 0, 0), "L": (-1, 0, 0)}
# row and column of a face, seen from outside: where "right" and "down" point
AXES = {"U": ((1, 0, 0), (0, 0, 1)), "D": ((1, 0, 0), (0, 0, -1)), "F": ((1, 0, 0), (0, -1, 0)), "B": ((-1, 0, 0), (0, -1, 0)), "R": ((0, 0, -1), (0, -1, 0)), "L": ((0, 0, 1), (0, -1, 0))}


def place(f, r, c):
    a, b = AXES[f]
    return tuple(N[f][i] + (c - 1) * a[i] + (r - 1) * b[i] for i in range(3))


PIECES = {}
for f_ in N:
    for k_ in range(9):
        PIECES.setdefault(place(f_, k_ // 3, k_ % 3), []).append((f_, k_))
EDGES, CORNERS = ([p for p, s in PIECES.items() if len(s) == n] for n in (2, 3))


def turns(s):
    out = [s]
    for _ in range(3):
        out.append("".join(out[-1][i] for i in (6, 3, 0, 7, 4, 1, 8, 5, 2)))
    return out


def clockwise(p):          # the three sides of a corner, clockwise seen from outside, the top or bottom one first
    s = sorted(PIECES[p], key=lambda x: "UDFBRL".index(x[0]))
    a, b, c = (N[x[0]] for x in s)
    det = a[0] * (b[1] * c[2] - b[2] * c[1]) - a[1] * (b[0] * c[2] - b[2] * c[0]) + a[2] * (b[0] * c[1] - b[1] * c[0])
    return s if det < 0 else [s[0], s[2], s[1]]


def odd(perm):
    return sum(perm[i] > perm[j] for i in range(len(perm)) for j in range(i)) % 2


def count(faces, scheme):          # scheme: side -> colour of its centre
    got = set()
    home_c = {tuple(scheme[x[0]] for x in clockwise(p)): i for i, p in enumerate(CORNERS)}
    home_e = {tuple(scheme[x[0]] for x in sorted(PIECES[p], key=lambda x: "UDFBRL".index(x[0]))): i for i, p in enumerate(EDGES)}
    for combo in itertools.product(*[sorted(set(turns(faces[scheme[f]]))) for f in "UDFBRL"]):
        look = dict(zip("UDFBRL", combo))
        cp, co = [], 0
        for p in CORNERS:
            t = tuple(look[f][k] for f, k in clockwise(p))
            hit = [(home_c[t[n:] + t[:n]], n) for n in range(3) if t[n:] + t[:n] in home_c]
            if not hit:
                break
            cp.append(hit[0][0])
            co += hit[0][1]
        else:
            ep, eo = [], 0
            for p in EDGES:          # good or bad: the side of white/yellow first, else green/blue, as at home
                s = sorted(PIECES[p], key=lambda x: "UDFBRL".index(x[0]))
                t = tuple(look[f][k] for f, k in s)
                if t in home_e:
                    ep.append(home_e[t])
                elif t[::-1] in home_e:
                    ep.append(home_e[t[::-1]])
                    eo += 1
                else:
                    break
            else:
                if len(set(cp)) == 8 and len(set(ep)) == 12 and co % 3 == 0 and eo % 2 == 0 and odd(cp) == odd(ep):
                    got.add(combo)
    return got


if __name__ == "__main__":
    faces = {s[4]: s for s in json.load(open(sys.argv[1]))["seen"]}
    for name, scheme in (("usual colours, red on the right", dict(U="Y", D="W", F="B", B="G", R="R", L="O")), ("red and orange changed sides, orange on the right", dict(U="Y", D="W", F="B", B="G", R="O", L="R"))):
        got = count(faces, scheme)
        print(f"{name}: {len(got)} cubes, {len({(c[0], c[2]) for c in got})} ways to turn yellow and blue")
        for c in sorted(got):
            print("  top", c[0], " front", c[2], " right", c[4], " | left", c[5], " back", c[3], " bottom", c[1])
