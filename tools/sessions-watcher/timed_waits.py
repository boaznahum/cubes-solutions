#!/usr/bin/env python3
"""Which timed waits did a session start or stop? (Boaz, 2026-12-31: nobody wakes on a timer)

Save the session's events with list_events (kinds ["assistant"], limit 100; a big answer goes to a file by itself), then:
    python3 -I tools/sessions-watcher/timed_waits.py FILE [FILE ...]
Prints each call that starts or stops a background wait, and what the session wrote after SINCE.
"""
import json
import re
import sys

SINCE = '2026-12-31T07:40'      # UTC: the order; change it to look from another time
WAITS = re.compile(r'role\.sh listen|wake\.sh wait|wait\.sh|run_in_background')

for path in sys.argv[1:]:
    text = open(path).read()
    events = json.loads(text[text.index('{"ccr"'):text.rindex('}') + 1])['ccr']['data']
    print('==', path[-16:], len(events), 'events')
    for event in events:
        if 'assistant' not in event:
            continue
        at = event['created_at']
        for part in event['assistant']['internal_anthropic_catchall']['message']['content']:
            if part.get('type') == 'tool_use':
                call = json.dumps(part.get('input'))
                if WAITS.search(call) or part['name'] in ('TaskStop', 'Monitor', 'ScheduleWakeup'):
                    print(at[11:19], part['name'], call[:110])
            elif part.get('type') == 'text' and at > SINCE:
                print(at[11:19], 'TEXT', part['text'][:200])
