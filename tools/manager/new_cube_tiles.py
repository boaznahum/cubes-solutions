#!/usr/bin/env python3
"""The one-time edit for the start of the cube "Bandaged 3x3 2x1 Tiles" (Boaz, 2026-12-31): its sessions are on Sonnet for now, so the
model check of role.sh and watch.sh must not stop or report them. Its row in the table of talks, and Polaris lines out of the queue.
Already applied, so a second run stops at its first check. Run from the root with the talk's ID: python3 tools/manager/new_cube_tiles.py ID
To end the exception: take the two lines marked "temporary" out of tools/role.sh and tools/manager/watch.sh.
"""
import sys

talk = sys.argv[1]


def sub(path, old, new):
    text = open(path).read()
    assert text.count(old) == 1 and new not in text, (path, old)
    open(path, "w").write(text.replace(old, new))


sub("tools/role.sh", "case $job in qa|manager|watcher) m=Sonnet ;; *) m=Opus ;; esac\n",
    "case $job in qa|manager|watcher) m=Sonnet ;; *) m=Opus ;; esac\n"
    "  [[ $1 != bandaged-3x3-tiles-* ]] || m=Sonnet      # temporary (Boaz, 2026-12-31)\n")
sub("tools/manager/watch.sh", "case $id in manager|*-qa|sessions-watcher) want=sonnet ;; *) want=opus ;; esac\n",
    "case $id in manager|*-qa|sessions-watcher) want=sonnet ;; *) want=opus ;; esac\n"
    "    [[ $id != bandaged-3x3-tiles-* ]] || want=sonnet      # temporary (Boaz, 2026-12-31)\n")
sub("rules/sessions.md", "| Hardware | | `hw` |",
    f"| Bandaged 3x3 2x1 Tiles: QA, App, Guide, Video (all on Sonnet for now) | `{talk}` as `qa`, `app`, `guide`, `video` | App `app-bandaged-3x3-tiles`, Video `video-bandaged-3x3-tiles` |\n| Hardware | | `hw` |")
q = "tools/manager/QUESTIONS.md"
lines = open(q).read().split("\n")
lines = [l for l in lines if not l.startswith(("- **[Clear Polaris video]**", "- **[Clear Polaris QA]**"))]
open(q, "w").write("\n".join(lines))
