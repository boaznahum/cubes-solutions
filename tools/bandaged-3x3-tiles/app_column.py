#!/usr/bin/env python3
"""After a merge conflict in the list of what each app has (how-to-create-a-cube/CAPABILITIES.md): keeps the other apps' columns as they are on main, and takes the last column, the Bandaged 3x3 app's, from our own version.
Rows are matched by the words of their first cell. It prints each cell that it changes, and the rows of ours that main doesn't have.
    git show HEAD:how-to-create-a-cube/CAPABILITIES.md > OURS; git show origin/main:how-to-create-a-cube/CAPABILITIES.md > THEIRS
    python3 tools/bandaged-3x3-tiles/app_column.py OURS THEIRS how-to-create-a-cube/CAPABILITIES.md"""
import re
import sys

APPS = 6


def cells(line):
    c = line.rstrip("\n").rsplit(" | ", APPS)
    return c if line.startswith("| ") and len(c) == APPS + 1 else None


def key(cell):
    return re.sub(r"\W", "", re.sub(r"\]\([^)]*\)", "", cell))[:70]


def main(ours, theirs, to):
    mine = {key(c[0]): c for c in map(cells, open(ours)) if c}
    out, seen, changed = [], set(), 0
    for line in open(theirs):
        c = cells(line)
        if c and key(c[0]) in mine:
            k = key(c[0])
            seen.add(k)
            if mine[k][-1] != c[-1]:
                print(f"{c[0][:80]} :: {c[-1][:60]} -> {mine[k][-1][:60]}")
                c[-1], changed = mine[k][-1], changed + 1
                line = " | ".join(c) + "\n"
        out.append(line)
    open(to, "w").writelines(out)
    print(changed, "cells; rows of ours that main doesn't have:", [k[:40] for k in mine if k not in seen])


if __name__ == "__main__":
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    main(*sys.argv[1:])
