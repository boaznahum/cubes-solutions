#!/usr/bin/env python3
"""Did Boaz type in a session lately? For the SessionsWatcher, before it ends one.

    python3 -I tools/sessions-watcher/typed.py SAVED-RESULT

SAVED-RESULT: the file where list_events (kinds user, limit 100) was saved because it is too long to show.
Prints one line for each user event that is not a tool's result: time, marks of its origin, the start of the text.
Nothing printed: there is none in this page of events.
"""
import json
import sys

s = open(sys.argv[1]).read()
page = json.loads(s[s.index('{"ccr"'):s.rindex("</other-session")].strip())["ccr"]
for event in page["data"]:
    user = event.get("user") or {}
    inner = user.get("internal_anthropic_catchall") or user
    text = (inner.get("message") or {}).get("content")
    if isinstance(text, list):
        if any(isinstance(x, dict) and x.get("type") == "tool_result" for x in text):
            continue
        text = " ".join(x.get("text", "") for x in text if isinstance(x, dict))
    marks = {k: v for k, v in inner.items() if k in ("isSynthetic", "inbound_origin", "origin", "isMeta")}
    print(event["created_at"][:19], marks, str(text)[:110].replace("\n", " "))
