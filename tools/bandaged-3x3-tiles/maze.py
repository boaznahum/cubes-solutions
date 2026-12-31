#!/usr/bin/env python3
"""The 440 shapes as a maze, for the method (#243): a room = the shapes that turning one side alone goes through, a door =
a shape in which two or more sides can turn. Prints how rooms and doors hang together, and how far each room is from home.

    python3 tools/bandaged-3x3-tiles/maze.py [--rooms]
"""
import importlib.util
import os
import sys
from collections import Counter, deque

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("model", os.path.join(HERE, "..", "..", "guides", "bandaged-3x3-tiles", "model.py"))
M = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(M)
NUM, STATES, EDGES = M.shape_graph()
N = len(STATES)
FREE = [tuple(M.free(s)) for s in STATES]


def room(i, f):
    """The shapes reached from shape i by turning side f: after 0, 1, 2, 3 quarter turns."""
    return (i,) + tuple(EDGES[i, f + s][0] for s in ("", "2", "'"))


ROOMS = {}
for i in range(N):
    for f in FREE[i]:
        r = room(i, f)
        ROOMS.setdefault((f, frozenset(r)), r)
DIST = {0: 0}
todo = deque([0])
while todo:
    i = todo.popleft()
    for mv in M.MOVES:
        if (i, mv) in EDGES and EDGES[i, mv][0] not in DIST:
            DIST[EDGES[i, mv][0]] = DIST[i] + 1
            todo.append(EDGES[i, mv][0])


def arms(i):
    return "".join(f + M.points_at(STATES[i], f).lower() + " " for f in M.TURNS).strip()


if __name__ == "__main__":
    print(N, "shapes,", len(ROOMS), "rooms; shapes in a room:", Counter(len(k[1]) for k in ROOMS))
    doors = {k: [i for i in k[1] if len(FREE[i]) > 1] for k in ROOMS}
    print("doors in a room:", sorted(Counter(len(d) for d in doors.values()).items()))
    print("arms, how many ways:", len({arms(i) for i in range(N)}))
    print("doors by sides:", Counter(FREE[i] for i in range(N) if len(FREE[i]) > 1))
    print("home:", arms(0), FREE[0])
    print("rooms by nearest shape:", sorted(Counter(min(DIST[i] for i in k[1]) for k in ROOMS).items()))
    joins = sum(len(FREE[i]) - 1 for i in range(N) if len(FREE[i]) > 1)
    print("loops in the maze (joins - rooms + 1):", joins - len(ROOMS) + 1)
    # cut away dead ends again and again
    left = {k: set(d) for k, d in doors.items()}
    live = {i: {k for k in ROOMS if i in k[1]} for i in range(N) if len(FREE[i]) > 1}
    go = True
    while go:
        go = False
        for k in list(left):
            if len([i for i in left[k] if len(live[i]) > 1]) <= 1 and len(left) > 1:
                for i in left[k]:
                    live[i].discard(k)
                del left[k]
                go = True
    print("rooms left without dead ends:", len(left), "their doors:", Counter(len([i for i in d if len(live[i]) > 1]) for d in left.values()))
    if "--rooms" in sys.argv:
        for k in sorted(ROOMS, key=lambda k: min(DIST[i] for i in k[1])):
            print(k[0], min(DIST[i] for i in k[1]), "dead end" if k not in left else "", " | ".join(f"{i}:{arms(i)}{'*' + ''.join(FREE[i]) if len(FREE[i]) > 1 else ''}" for i in ROOMS[k]))
