#!/usr/bin/env python3
"""Changes one session's row on the page "Cube sessions" (ROWS and OTHERS in sessions_page.py): its state and text.

    python3 tools/manager/set_row.py SESSION STATE "TEXT"

SESSION is the session id or a part of it that only one row has. STATE: work, wait, blocked, held, you, archived, closed.
For "held", add its blocker to BY in sessions_page.py; for another state, take it out. Then build the page.
"""
import json
import pathlib
import re
import sys

if len(sys.argv) != 4:
    sys.exit(__doc__)
session, state, text = sys.argv[1:]
page = pathlib.Path(__file__).with_name("sessions_page.py")
lines = page.read_text().split("\n")
# a row of a cube: (state, text, id, ...); a row of OTHERS: (name, state, text, id)
row = re.compile(r'^(\s+\((?:"(?:Manager|Home computer|Google \(reserve\)|Shared code)", )?)"(?:work|wait|blocked|held|you|archived|closed)", "(?:[^"\\]|\\.)*"(, "session_\w+".*)$')
hits = [(i, m) for i, m in ((i, row.match(line)) for i, line in enumerate(lines)) if m and session in m[2]]
if len(hits) != 1:
    sys.exit(f"{len(hits)} rows have {session}, not one")
i, m = hits[0]
lines[i] = f'{m[1]}"{state}", {json.dumps(text, ensure_ascii=False)}{m[2]}'
page.write_text("\n".join(lines))
