#!/usr/bin/env python3
"""The tree of a start or a shut-down, from the roles on the inbox branch: no tokens (Boaz, 2026-12-28: "use less
token"; "the process that start tree should be the same, graphic").

    python3 tools/sessions-watcher/tree.py up all             a start begins (a cube, or "all"); draws it
    python3 tools/sessions-watcher/tree.py up 3x3 app          only the app and its QA
    python3 tools/sessions-watcher/tree.py down bandaged      a shut-down begins: who is in it now; draws it
    python3 tools/sessions-watcher/tree.py                    draws it
    python3 tools/sessions-watcher/tree.py wait               in the background: ends, with the tree, when it changes
    python3 tools/sessions-watcher/tree.py got ROLE ...       got the shut-down, for a node that didn't mark it itself
    python3 tools/sessions-watcher/tree.py note ROLE TEXT     what came by message: "starting", "NOT READY: why",
                                                              "REFUSED: what" (no TEXT: takes it away)

Start: a node is "role ready" once it has taken its role (role.sh take). Shut-down: it marks `bash tools/role.sh got`.
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REF = "origin/claude/step2-video-inbox"
CUBES = ["2x2", "3x3", "bandaged", "bandaged-3x3-tiles", "skewb", "polaris"]


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


STORE = Path(git("rev-parse", "--absolute-git-dir").strip()) / "tree.json"


def roles():
    git("fetch", "-q", "origin", "claude/step2-video-inbox")
    out = {}
    for path in git("ls-tree", "--name-only", REF, "roles/").split():
        lines = git("show", f"{REF}:{path}").splitlines()
        out[path[6:-3]] = dict(line.split(": ", 1) for line in lines if ": " in line)
    return out


NAMES = {}      # the id inside -> as people see it, guide:3x3


def inside(*words):
    """Roles said in any way, "guide:3x3", "3x3-guide", to the ids inside; the one place that knows: norm() in tools/talk.sh."""
    return subprocess.run(["bash", "tools/role.sh", "norm", *words], capture_output=True, text=True).stdout.split() if words else []


def shown(name):
    if not NAMES:
        NAMES.update(line.split() for line in subprocess.run(["bash", "tools/role.sh", "names"], capture_output=True, text=True).stdout.splitlines())
    return NAMES.get(name, name)


def open_(role):
    return bool(role.get("session", "").strip()) or role.get("state", "").startswith("working")      # a computer at home has no number there


def got_since(name, start):
    at = git("show", f"{REF}:got/{name}.md").partition("at: ")[2].strip()
    return at.isdigit() and int(at) >= start


def members_of(kind, what, now):
    cubes = CUBES if what == "all" else [what]
    wanted = [f"{c}-{job}" for c in cubes for job in ("qa", "guide", "app", "video", "auditor")]
    if what == "all":
        wanted = ["manager", "infra", "designer"] + wanted
    if kind == "up":      # an auditor is opened only when Boaz asks, never with the tree
        return [n for n in wanted if n in now and not n.endswith("-auditor")]
    return [n for n in wanted if n in now and open_(now[n])]


def draw(run):
    now = roles()
    members, up = run["members"], run["kind"] == "up"

    def children(name):
        if name == "manager":
            return [m for m in members if m in ("infra", "designer") or m.endswith("-qa")]
        if name.endswith("-qa"):
            return [m for m in members if m.startswith(name[:-2]) and m != name]
        return []

    def state(name):
        role = now[name]
        working = open_(role) and role.get("state", "").startswith("working")
        if name not in members:
            return "open (stays)" if open_(role) else "not opened"
        note = run["note"].get(name)
        if up:
            if working:
                return "role ready"
            return note or ("ready to end (old)" if open_(role) else "not opened")
        if not open_(role):
            return "archived"
        if not working:
            return "ready"
        if note:
            return note
        if not (name in run["got"] or got_since(name, run["start"])):
            return "open"
        return "waiting for its workers" if any(open_(now[c]) for c in children(name)) else "got the message"

    lines = []

    def node(name, prefix, branch, below):
        lines.append(f"{prefix + branch + shown(name):<36} {state(name)}")
        kids = children(name)
        for i, kid in enumerate(kids):
            last = i == len(kids) - 1
            node(kid, prefix + below, "└─ " if last else "├─ ", "   " if last else "│  ")

    node("manager", "", "", "")
    if up:
        ready = sum(now[m].get("state", "").startswith("working") and open_(now[m]) for m in members)
        lines.append(f"role ready: {ready} of {len(members)}")
    return "\n".join(lines)


def main():
    command, *args = sys.argv[1:] or ["draw"]
    load = lambda: json.loads(STORE.read_text()) if STORE.exists() else {}
    runs = load()                                  # one for each tree in work, by its cube (or "all")
    if "kind" in runs:                             # a file of the older form: one tree only
        runs = {}
    if command in ("up", "down") and args[0] != "all":
        args[0] = inside(f"qa:{args[0]}")[0][:-3]      # a cube said in any way
    if command == "got":
        args = inside(*args)
    if command == "note":
        args[:1] = inside(args[0])
    if command in ("up", "down"):
        extra = [f"{args[0]}-{job}" for job in args[1:] if job == "auditor"]      # "up polaris auditor": only when Boaz asks
        only = [f"{args[0]}-{job}" for job in ("qa", *args[1:]) if job != "auditor"]
        members = members_of(command, args[0], roles())
        if command == "up" and len(only) > 1:          # "up 3x3 app": the app and its QA, nothing more
            members = [n for n in members if n in only]
        runs[args[0]] = {"kind": command, "members": members + extra,
                         "start": int(time.time()), "got": [], "note": {}}
    for run in runs.values():
        if command == "got":
            run["got"] += args
        if command == "note" and args[0] in run["members"]:
            run["note"][args[0]] = " ".join(args[1:])
    if command in ("up", "down", "got", "note"):
        STORE.write_text(json.dumps(runs))
    drawn = lambda rs: "\n\n".join(f"{'start' if r['kind'] == 'up' else 'shut-down'}: {w}\n{draw(r)}" for w, r in rs.items())
    tree = drawn(runs)
    if command == "wait":
        first = tree
        while tree == first:
            time.sleep(60)
            tree = drawn(load())
    print(f"{datetime.now(timezone.utc):%H:%M} UTC\n{tree}")


main()
