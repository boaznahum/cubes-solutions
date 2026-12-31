#!/usr/bin/env python3
"""MessageDisplay hook: the time in Israel, in bold, before every answer.

Claude Code sends the answer in parts; only the first one (index 0) gets the time.
On any error it prints nothing and exits 0, so the answer is shown as it is.
"""
import json
import re
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

# Markdown that works only at the start of a line: the time goes on a line of its own.
BLOCK = re.compile(r"\s*(#{1,6}\s|```|~~~|\||>|[-*+]\s|\d+[.)]\s|---)")

try:
    data = json.load(sys.stdin)
    index, delta = data["index"], data["delta"]
    if index == 0 and isinstance(delta, str):
        now = datetime.now(ZoneInfo("Asia/Jerusalem")).strftime("%H:%M:%S")
        gap = "\n\n" if BLOCK.match(delta) else " "
        print(json.dumps({"hookSpecificOutput": {
            "hookEventName": "MessageDisplay",
            "displayContent": f"**[{now}]**{gap}{delta}",
        }}))
except Exception:
    pass
