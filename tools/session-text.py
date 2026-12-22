"""What was said in another Claude session: the words only, from a saved list_events result.

    python3 -I tools/session-text.py SAVED.txt      # the file the claude-code-remote list_events tool result was saved in
"""
import json,sys
t=open(sys.argv[1]).read()
i=t.index('{')
d, _ = json.JSONDecoder().raw_decode(t[i:])
def texts(o,k=None):
    if isinstance(o,dict):
        if o.get('type')=='text' and isinstance(o.get('text'),str): yield o['text']
        else:
            for a,v in o.items(): yield from texts(v,a)
    elif isinstance(o,list):
        for v in o: yield from texts(v)
def find(o):
    if isinstance(o,dict):
        if isinstance(o.get('data'),list): return o
        for v in o.values():
            r=find(v)
            if r: return r
r=find(d); print(r.get('first_id'),r.get('has_more'))
for e in r['data']:
    k='user' if 'user' in e else 'assistant'
    for x in texts(e.get(k,{})): print(f'\n[{k}] {x}')
