#!/usr/bin/env python3
"""The tree of a shut-down, from the roles on the inbox branch: no tokens (Boaz, 2026-12-28: "use less token").

    python3 tools/sessions-watcher/tree.py start bandaged     who is in it now (a cube, or "all"); then draws it
    python3 tools/sessions-watcher/tree.py got ROLE ...       got the message, for a node that didn't mark it itself
    python3 tools/sessions-watcher/tree.py                    draws it
    python3 tools/sessions-watcher/tree.py wait               in the background: ends, with the tree, when it changes

A node marks "got the message" by `bash tools/role.sh got`. NOT READY and REFUSED come by message: add them by hand.
"""
import json
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

REF = "origin/claude/step2-video-inbox"


def git(*args):
    return subprocess.run(["git", *args], capture_output=True, text=True).stdout


STORE = Path(git("rev-parse", "--absolute-git-dir").strip()) / "shutdown.json"


def roles():
    git("fetch", "-q", "origin", "claude/step2-video-inbox")
    out = {}
    for path in git("ls-tree", "--name-only", REF, "roles/").split():
        lines = git("show", f"{REF}:{path}").splitlines()
        out[path[6:-3]] = dict(line.split(": ", 1) for line in lines if ": " in line)
    return out


def open_(role):
    return bool(role.get("session", "").strip())


def got_since(name, start):
    at = git("show", f"{REF}:got/{name}.md").partition("at: ")[2].strip()
    return at.isdigit() and int(at) >= start


def draw(run):
    now = roles()
    members, start = run["members"], run["start"]

    def state(name):
        if name not in members:
            return "open (stays)"
        role = now[name]
        if not open_(role):
            return "archived"
        if role.get("state", "").startswith("ready"):
            return "ready"
        if not (name in run["got"] or got_since(name, start)):
            return "open"
        waiting = any(open_(now[c]) for c in children(name))
        return "waiting for its workers" if waiting else "got the message"

    def children(name):
        if name == "manager":
            return [m for m in members if m == "infra" or m.endswith("-qa")]
        if name.endswith("-qa"):
            return [m for m in members if m.startswith(name[:-2]) and m != name]
        return []

    lines = []

    def node(name, prefix, branch, below):
        lines.append(f"{prefix + branch + name:<24}{state(name)}")
        kids = children(name)
        for i, kid in enumerate(kids):
            last = i == len(kids) - 1
            node(kid, prefix + below, "└─ " if last else "├─ ", "   " if last else "│  ")

    node("manager", "", "", "")
    return "\n".join(lines)


def show(tree):
    print(f"{datetime.now(timezone.utc):%H:%M} UTC\n{tree}")


def main():
    command, *args = sys.argv[1:] or ["draw"]
    if command == "start":
        now = roles()
        cube = "" if args[0] == "all" else args[0] + "-"
        members = [n for n, r in now.items() if open_(r) and n != "sessions-watcher" and n != "hw" and n.startswith(cube)]
        STORE.write_text(json.dumps({"members": members, "start": int(time.time()), "got": []}))
    run = json.loads(STORE.read_text())
    if command == "got":
        run["got"] += args
        STORE.write_text(json.dumps(run))
    tree = draw(run)
    if command == "wait":
        first = tree
        while tree == first:
            time.sleep(60)
            tree = draw(run)
    show(tree)


main()
