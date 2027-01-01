"""What another session read at its start, step by step: the context before each step, the calls, the size of each result.
Input: the saved result of list_events (kinds assistant and user, limit 100), a file each.   python3 tools/designer/start_look.py FILE ... """
import json, sys
for f in sys.argv[1:]:
    s = open(f).read(); d = json.JSONDecoder().raw_decode(s[s.index('{"ccr"'):])[0]['ccr']['data']; last = None; print('\n#', f[-16:])
    for e in d:
        for k in ('assistant', 'user'):
            if k not in e: continue
            m = e[k]['internal_anthropic_catchall'].get('message', {}); c = m.get('content'); u = m.get('usage')
            if u and m.get('id') != last: last = m['id']; print('context', u['input_tokens'] + u['cache_read_input_tokens'] + u['cache_creation_input_tokens'])
            for b in c if isinstance(c, list) else [{'type': 'text', 'text': c or ''}]:
                t = b.get('content'); t = t if isinstance(t, str) else json.dumps(t)
                if b['type'] == 'tool_use': print('  call', b['name'], json.dumps(b['input'])[:230])
                elif b['type'] == 'tool_result': print('    result', len(t), t[:70].replace('\n', ' | '))
                elif b['type'] == 'text' and k == 'user': print('  text', len(b['text']), b['text'][:60].replace('\n', ' | '))
