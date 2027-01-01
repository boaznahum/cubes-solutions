"""Looking for a step 1 with goals that a person can see (Boaz: "it's not human. This algorithm."). The 440 shapes as a maze:
how far from ready, how many ways to choose, and which chains of small visible goals lead there in short searches.
python3 -B tools/bandaged-3x3-tiles/human_step1.py"""
import collections
import itertools
import ready_signs as R
M, seen = R.M, None
todo = [M.SOLVED]
shapes, near = {R.HOME: M.SOLVED}, {}
for st in todo:
    s = M.shape(st)
    near[s] = []
    for f in M.free(st):
        for q in ("", "2", "'"):
            new = M.move(st, f + q)
            near[s].append((f + q, M.shape(new)))
            if M.shape(new) not in shapes:
                shapes[M.shape(new)] = new
                todo.append(new)
table = {s: R.signs(st) for s, st in shapes.items()}


def distance(goal):
    d, line = {s: 0 for s in goal}, collections.deque(goal)
    while line:
        s = line.popleft()
        for _, t in near[s]:
            if t not in d:
                d[t] = d[s] + 1
                line.append(t)
    return d


d = distance([R.HOME])
print("turns from ready:", sorted(collections.Counter(d.values()).items()))
print("sides that move:", collections.Counter(len(M.free(st)) for st in shapes.values()))
# circles: the states that one side turns through; doors: where another side is free
circle = lambda s, f: (f, min(repr(x) for x in [s] + [t for m, t in near[s] if m[0] == f]))
doors = collections.defaultdict(set)
for s, st in shapes.items():
    for f, g in itertools.permutations(M.free(st), 2):
        doors[circle(s, f)].add((repr(s), circle(s, g)))
print("circles by doors:", sorted(collections.Counter(len({c for _, c in v}) for v in doors.values()).items()))
# chains of goals: from every shape with goal A reached, how far to goal B, at most and on average
names = list(table[R.HOME])
goals = {}
for k in (1, 2):
    for c in itertools.combinations(names, k):
        g = frozenset(s for s in shapes if all(table[s][n] for n in c))
        goals.setdefault(g, " + ".join(c))
print("\none goal between: worst of the two legs, goal, legs (at most, average)")
rows = []
for g, name in goals.items():
    a = distance(g)
    first, second = max(a.values()), max(d[s] for s in g)
    rows.append((max(first, second), first + second, name, len(g), first, round(sum(a.values()) / 440, 1), second, round(sum(d[s] for s in g) / len(g), 1)))
for r in sorted(rows)[:14]:
    print("  ", r)
for name in ("corner in its place, colours right", "three sides move", "corner between white, blue, orange"):
    print(name)
    for s in sorted((s for s in shapes if table[s][name]), key=d.get):
        line, way = s, []
        while d[line]:
            m, line = next((m, t) for m, t in near[line] if d[t] == d[line] - 1)
            way.append(m)
        print("   ", d[s], " ".join(way), "| free", M.free(shapes[s]))
