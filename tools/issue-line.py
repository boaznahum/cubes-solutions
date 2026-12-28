#!/usr/bin/env python3
"""Add a note to one app's or guide's line of an "All apps" issue (rules/issues.md).

Only the line "- [ ] NAME: ..." (or ticked) changes; exactly one must match.

    gh api repos/OWNER/REPO/issues/N --jq .body > body.md
    python3 tools/issue-line.py body.md "3x3 app" "(Boaz, DATE: ...)"
    gh api -X PATCH repos/OWNER/REPO/issues/N -F body=@body.md
"""
import sys

path, name, note = sys.argv[1:4]
lines = open(path, encoding="utf-8").read().split("\n")
hits = [i for i, l in enumerate(lines)
        if l.startswith(("- [ ] %s:" % name, "- [x] %s:" % name))]
if len(hits) != 1:
    sys.exit("%d lines for %r, nothing changed" % (len(hits), name))
lines[hits[0]] = lines[hits[0]].rstrip("\r") + " " + note
open(path, "w", encoding="utf-8").write("\n".join(lines))
