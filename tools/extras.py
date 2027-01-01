"""The extras of a session: tools and skills that are off at every start, because their descriptions fill the context (Boaz, 2027-01-01).
  python3 tools/extras.py            what there is, and what is on
  python3 tools/extras.py on NAME    switch one on, for this session only
  python3 tools/extras.py off        all off (the hook at a start and after a /clear does this)
It writes .claude/settings.local.json, which is not in git: no other session is touched."""
import json, os, sys
R = 'mcp__claude-code-remote__'
TOOLS = {
    'timers': [R + x for x in 'create_trigger update_trigger fire_trigger delete_trigger get_trigger list_triggers send_later'.split()] + ['ScheduleWakeup', 'CronCreate', 'CronDelete', 'CronList'],
    'pull-requests': [R + x for x in 'subscribe_pr_activity unsubscribe_pr_activity'.split()],
    'environments': [R + x for x in 'create_environment update_environment switch_environment'.split()],
    'computer': [R + x for x in 'request_computer_folder list_computer_folders'.split()],
    'repositories': [R + x for x in 'add_repo register_repo_root list_repos'.split()],
    'web-hooks': [R + x for x in 'watch_url unwatch_url audience_information set_session_tags'.split()],
    'workflows': ['Workflow', 'ReportFindings'],
    'plugins': 'ShowOnboardingRolePicker SuggestPluginInstall SuggestSkills SearchPlugins'.split(),
    'pages': ['mcp__claude-artifacts__*']}
A = 'anthropic-skills:'
SKILLS = {'office': [A + x for x in 'docs docx pptx xlsx pdf google-workspace'.split()],
    'browser': [A + x for x in 'built-in-browser chrome-browser computer-use'.split()],
    'more-skills': [A + x for x in 'android-widget-builder iphone-widget-builder artifact-emulator import-memory morning deep-research'.split()] + 'claude-api workflow-authoring plugin-authoring keybindings-help fewer-permission-prompts session-start-hook init dataviz loop'.split()}
F = os.path.join(os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd(), '.claude/settings.local.json')
OURS = {t for l in TOOLS.values() for t in l}; NAMES = {**TOOLS, **SKILLS}
d = json.load(open(F)) if os.path.exists(F) else {}
deny = d.setdefault('permissions', {}).setdefault('deny', []); skills = d.setdefault('skillOverrides', {})
def state(n): return 'off' if (all(t in deny for t in TOOLS[n]) if n in TOOLS else all(skills.get(s) == 'off' for s in SKILLS[n])) else 'on'
what, name = (sys.argv[1:] + ['', ''])[:2]
if what == 'off': deny[:] = [t for t in deny if t not in OURS] + [t for l in TOOLS.values() for t in l]; skills.update({s: 'off' for l in SKILLS.values() for s in l})
elif what == 'on' and name in TOOLS: deny[:] = [t for t in deny if t not in TOOLS[name]]
elif what == 'on' and name in SKILLS: [skills.pop(s, None) for s in SKILLS[name]]
elif what: raise SystemExit('no such extra: ' + ' '.join(sys.argv[1:]) + '. There are: ' + ', '.join(NAMES))
if what: open(F, 'w').write(json.dumps(d, indent=2) + '\n')
if what != 'off': print('\n'.join(f'{n}: {state(n)}' for n in NAMES))
