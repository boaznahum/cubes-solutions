"""Once, 2027-01-01: every skill of ours becomes a short SKILL.md (what it does, which file for which job) and files beside it with the long text (Boaz).
Run in the repository: python3 tools/designer/split_skills.py. It moves the text, and stops if a line got lost. Done already: it then says so."""
import re
from pathlib import Path
S = Path('.claude/skills')
if (S / 'manager/references/take-a-role.md').exists(): raise SystemExit('done already')
PULL = '**First pull main:** `git fetch origin main && git merge --no-edit origin/main`, then read this again if it changed.\n'

def load(name):
    """the head (front matter), and the sections: {heading: text}, '' for what stands before the first one"""
    t = (S / name / 'SKILL.md').read_text(); _, front, body = t.split('---\n', 2); parts = re.split(r'(?m)^(?=## )', body); d = {'': parts[0]}
    for p in parts[1:]: d[p.split('\n')[0]] = p
    return t, front, d
def pick(d, *starts): return '\n'.join(next(v for k, v in d.items() if k.startswith(s)).strip() + '\n' for s in starts)
def save(name, old, front, short, files, replaced):
    for f, t in files.items(): (S / name / f).write_text(t)
    (S / name / 'SKILL.md').write_text('---\n' + front + '---\n\n' + short)
    now = ''.join(p.read_text() for p in (S / name).iterdir())
    lost = [l for l in old.split('---\n', 2)[2].split('\n') if l.strip() and l not in now and not any(l.startswith(r) for r in replaced)]
    if lost: raise SystemExit(f'{name}: lost\n' + '\n'.join(lost))
    print(name, len(old), '->', len((S / name / 'SKILL.md').read_text()), {f: len(t) for f, t in files.items()})

# manager
old, front, d = load('manager')
save('manager', old, front, '''# The roles of the sessions

Gives a session its role, ends and starts the sessions of a cube, and holds the manager's own rounds. The tool is `tools/role.sh`.

''' + PULL + '''
`bash tools/role.sh who` (nothing printed: no role yet). **Then read only the file of your job,** beside this one in `.claude/skills/manager/`:

| The job | Read |
| --- | --- |
| **A.** take a role; "you are the 3x3 QA"; after a clear; "manager" | `take-a-role.md` |
| you are the manager and were rung, or a clear request came | `manager-rounds.md` |
| "kill", "shut down", "start" a tree, a cube or a session | the skill `sessions-watcher`, always, without Boaz saying it; who opens and closes whom: the next two |
| **B.** end the sessions of a cube, or one; "prepare to shut down" | `end-sessions.md` |
| **C.** start the sessions of a cube, or one; the auditor | `start-sessions.md` |
| **D.** prove that they all reach each other | `proof.md` |
| **E.** "show all roles", "session list" | `show-roles.md` |
| **F.** too many sessions, close idle ones, is a call to Boaz needed | `places.md` |

Boaz's words don't say which job: ask once, with buttons: "What shall I do?" → **Take a role** · **End the sessions of a cube** · **Start the sessions of a cube** · **Close idle sessions**. He remembers no ids: you ask.
''', {
    'take-a-role.md': '# Take a role\n\n' + pick(d, '## A.'),
    'manager-rounds.md': "# The manager's rounds\n\n" + pick(d, '## The manager is rung', '## Clear requests'),
    'end-sessions.md': '# End the sessions of a cube\n\n' + pick(d, '## B.', '## "Kill a tree"'),
    'start-sessions.md': '# Start the sessions of a cube\n\n' + pick(d, '## C.'),
    'proof.md': '# The proof\n\n' + pick(d, '## D.'), 'show-roles.md': '# Show all roles\n\n' + pick(d, '## E.'), 'places.md': '# Places\n\n' + pick(d, '## F.'),
    'about.md': '# What stood at the top of the skill until 2027-01-01\n\n' + '\n'.join(d[''].strip().split('\n')[1:]).strip() + '\n'}, ['# The roles'])

# sessions-watcher
old, front, d = load('sessions-watcher')
save('sessions-watcher', old, front, '''# SessionsWatcher

Starts and shuts down the tree of sessions, drawn in the chat; asks a session to get ready for a `/clear`; makes the page "Cube sessions".

''' + PULL + '''
**Read only the file of your job,** beside this one in `.claude/skills/sessions-watcher/`:

| The job | Read |
| --- | --- |
| "you are the SessionsWatcher", or a restart of it | `start.md` |
| start or shut down the tree, a cube or a session: also the manager and the QAs | `tree.md` |
| "clear the 3x3 QA" | `clear.md` |
| "Refresh", or the page "Cube sessions" | `page.md` |
''', {'start.md': '# The SessionsWatcher: who it is, and its start\n\n' + '\n'.join(d[''].strip().split('\n')[1:]).strip() + '\n\n' + d['## Start'].strip() + '\n',
    'tree.md': '# The tree\n\n' + pick(d, '## Start the tree', '## Shut down the tree'), 'clear.md': '# Clear requests\n\n' + pick(d, '## Clear requests'), 'page.md': '# The page\n\n' + pick(d, '## The page')}, ['# SessionsWatcher'])

# video-server
old, front, d = load('video-server'); intro = '\n'.join(d[''].strip().split('\n')[1:]).strip()
save('video-server', old, front, '''# Video creation server

Makes this session the one on Boaz's Windows computer that draws the pictures and makes the videos for all cubes.

''' + PULL + '''
**In the cloud, or on another computer: stop here.** This session can't be the server; it can ask the server.

| When | Read, beside this file in `.claude/skills/video-server/` |
| --- | --- |
| you start as the server, or go on after a restart | `start.md`, whole: do its steps in their order |
| there is a job, an order or a message | `job.md`; for the queue and who goes first also step 5 of `start.md` |
''', {'start.md': '# Start as the video creation server\n\n' + intro + '\n\n' + pick(d, '## 1.', '## 2.', '## 3.', '## 4.', '## 5.', '## 6.'), 'job.md': '# A job\n\n' + pick(d, '## When there is a job')}, ['# Video creation server'])

# usage
old, front, d = load('usage'); lines = d[''].strip().split('\n')
save('usage', old, front, '''Make the report of the tokens and the cost of all sessions for this window: `$ARGUMENTS` (empty: `current`).

Read `.claude/skills/usage/steps.md` and do its steps. You only collect and print: change no file, message no session except as step 4 there says.
''', {'steps.md': '# The token report, step by step\n\n`<window>` is the window that you were given.\n\n' + '\n'.join(lines[1:]).strip() + '\n'}, ['Make the token report'])

# cube: its table is short already; the long explanations go out
old, front, d = load('cube'); b = d['']; i, j = b.index('**"Sync" and "check" are two things**'), b.index('What a cube must have is in')
short = b[:i] + '**"Sync" is always the list `CAPABILITIES.md`, never a cube; a cube is checked.** Not sure which he means: `.claude/skills/cube/sync-or-check.md`.\n\n' + b[j:]
save('cube', old, front, short.strip() + '\n', {'sync-or-check.md': '# Sync or check?\n\n' + b[i:j].strip() + '\n'}, [])
