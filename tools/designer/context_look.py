"""What fills the context of this session? Run it inside a session: python3 tools/designer/context_look.py

Reads the session's own record: the tokens at the first step, the steps that added most, the descriptions of the tools
by where they come from, and how much the tools in SPARE would save (4 characters are counted as one token)."""
import collections, glob, json, os

# not used by the cube sessions, as far as the rules say: environments, credentials, timers, the computer folder, workflows
SPARE = """create_environment update_environment switch_environment get_environment request_credential create_trigger update_trigger
fire_trigger delete_trigger get_trigger list_triggers send_later request_computer_folder list_computer_folders watch_url unwatch_url
confirm_repository_trust audience_information set_session_tags add_repo register_repo_root list_repos subscribe_pr_activity
unsubscribe_pr_activity ScheduleWakeup Workflow ShowOnboardingRolePicker SuggestPluginInstall SuggestSkills SearchPlugins""".split()

path = glob.glob(os.path.expanduser('~/.claude/projects/*/' + os.environ['CLAUDE_CODE_SESSION_ID'] + '.jsonl'))[0]
steps, seen, names, results, tools, prev = [], set(), {}, collections.Counter(), None, 0
for line in open(path):
    r = json.loads(line); a = r.get('attachment') or {}; m = r.get('message') or {}; c = m.get('content')
    if r.get('isSidechain'): continue
    if a.get('type') == 'prompt_snapshot' and 'tools' in a and tools is None: tools = a['tools']
    if r.get('type') == 'assistant':
        u = m.get('usage') or {}; t = sum(u.get(k, 0) or 0 for k in ('input_tokens', 'cache_read_input_tokens', 'cache_creation_input_tokens'))
        if t and m.get('id') not in seen: seen.add(m.get('id')); steps.append((r['timestamp'][11:16], t, t - prev)); prev = t
        for b in c or []:
            if b.get('type') == 'tool_use': names[b['id']] = b['name']
    elif isinstance(c, list):
        for b in c:
            if b.get('type') == 'tool_result' and '"image"' not in json.dumps(b)[:300]: results[names.get(b.get('tool_use_id'), '?')] += len(json.dumps(b.get('content', '')))
print(f'first step {steps[0][1]:,} tokens, now {steps[-1][1]:,}, steps {len(steps)}')
print('added most:', ', '.join(f'{t} +{d:,}' for t, _, d in sorted(steps[1:], key=lambda s: -s[2])[:8]))
print('results, in tokens:', ', '.join(f'{k} {v // 4:,}' for k, v in results.most_common(6)))
by, spare = collections.Counter(), 0
for x in tools or []:
    n, s = x.get('name', '?'), len(json.dumps(x)) // 4
    by[n.split('__')[1] if n.startswith('mcp__') else 'built in'] += s
    if n.split('__')[-1] in SPARE: spare += s
print('descriptions of the tools, in tokens:', dict(by.most_common()), '| could go:', f'{spare:,}')
