"""The extras of a session: tools and skills that are off at every start, because their descriptions fill the context (Boaz, 2027-01-01).
  python3 tools/extras.py            what there is, and what is on
  python3 tools/extras.py on NAME    switch one on, for this session only
  python3 tools/extras.py off        all off (the hook at a start and after a /clear does this)
All are off in .claude/settings.json in git: a hook at the start would come too late. "on" changes only the copy of this session."""
import json, os, subprocess, sys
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
ROOT = os.environ.get('CLAUDE_PROJECT_DIR') or os.getcwd(); F = os.path.join(ROOT, '.claude/settings.json')
OURS = {t for l in TOOLS.values() for t in l}; NAMES = {**TOOLS, **SKILLS}
def git(*a): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, text=True)
def write(d): open(F, 'w').write(json.dumps(d, indent=2, ensure_ascii=False) + '\n')
what, name = (sys.argv[1:] + ['', ''])[:2]
def flagged(): return git('ls-files', '-v', '.claude/settings.json').stdout.startswith('S')
if what == 'off' and flagged():          # back to the file as it is in git, where all are off. Not flagged: no extra was switched on, and a change there is somebody's work
    git('update-index', '--no-skip-worktree', '.claude/settings.json'); r = git('checkout', '--', '.claude/settings.json')
    if r.returncode: raise SystemExit(r.stderr)
d = json.load(open(F)); deny = d.setdefault('permissions', {}).setdefault('deny', []); skills = d.setdefault('skillOverrides', {})
if what == 'commit-off':   # for the one who changes the lists above: writes them into the settings, then commit
    deny[:] = [t for t in deny if t not in OURS] + [t for l in TOOLS.values() for t in l]; skills.update({s: 'off' for l in SKILLS.values() for s in l}); write(d)
elif what == 'on' and name in NAMES:
    if name in TOOLS: deny[:] = [t for t in deny if t not in TOOLS[name]]
    else: [skills.pop(s, None) for s in SKILLS[name]]
    write(d); git('update-index', '--skip-worktree', '.claude/settings.json')   # git doesn't see the change: nobody commits it, and main is still pulled
elif what and what != 'off': raise SystemExit('no such extra: ' + ' '.join(sys.argv[1:]) + '. There are: ' + ', '.join(NAMES))
for n in NAMES: print(n + ':', 'off' if (all(t in deny for t in TOOLS[n]) if n in TOOLS else all(skills.get(s) == 'off' for s in SKILLS[n])) else 'on')
if what == 'off':
    on = [n for n in NAMES if not (all(t in deny for t in TOOLS[n]) if n in TOOLS else all(skills.get(s) == 'off' for s in SKILLS[n]))]
    print('STILL ON: ' + ', '.join(on) if on else 'All extra tools are off: tell Boaz so in your chat.'); sys.exit(bool(on))
