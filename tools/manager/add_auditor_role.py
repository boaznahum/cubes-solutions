"""The one-time edit that added the Auditor role to role.sh, watch.sh, tree.py and the rules (2026-12-30).

Already applied: a second run stops at its first check. Kept as the pattern for adding the next role.
Run from the repository root: python3 tools/manager/add_auditor_role.py
"""
def sub(p, a, b, n=1):
    s = open(p).read()
    assert s.count(a) == n, (p, a, s.count(a))
    open(p, 'w').write(s.replace(a, b))

sub('tools/role.sh', '# ID = CUBE-JOB: 3x3-qa, bandaged-app, skewb-guide, polaris-video; and',
    '# ID = CUBE-JOB: 3x3-qa, bandaged-app, skewb-guide, polaris-video, 3x3-auditor; and')
sub('tools/role.sh', '    watcher) read="rules/all-roles.md and the skill sessions-watcher" ;;',
    '    watcher) read="rules/all-roles.md and the skill sessions-watcher" ;;\n    auditor) read="$read rules/auditor.md" ;;')
sub('tools/role.sh', '  case $job in qa|manager|watcher) m=Sonnet ;; *) m=Opus ;; esac\n  echo "- FIRST check your model and effort (get_session): $m, medium.',
    '  local e=medium; case $job in qa|manager|watcher) m=Sonnet ;; auditor) m=Fable e=high ;; *) m=Opus ;; esac\n  echo "- FIRST check your model and effort (get_session): $m, $e.')
sub('tools/role.sh', "    watcher) echo \"- Read the skill sessions-watcher and do its \\\"Start\\\".\" ;;",
    "    watcher) echo \"- Read the skill sessions-watcher and do its \\\"Start\\\".\" ;;\n    auditor) echo \"- You check, you change nothing. Your list goes to the QA of your cube, role $cube-qa, in the talk. You don't write to Boaz or the manager.\" ;;")
sub('tools/role.sh', '      [[ $id == *-guide ]] && continue\n', '      [[ $id == *-guide ]] && continue\n', 0) if False else None
sub('tools/role.sh', '    [[ $id == "$cube"-* ]] || continue;', '    [[ $id == "$cube"-* && $id != *-auditor ]] || continue;')

sub('tools/manager/watch.sh', '    case $id in manager|*-qa|sessions-watcher) want=sonnet ;; *) want=opus ;; esac\n    { [ -z "$m" ] || [[ $m == claude-$want-* ]]; } && { [ -z "$e" ] || [ "$e" = medium ]; } && continue',
    '    level=medium; case $id in manager|*-qa|sessions-watcher) want=sonnet ;; *-auditor) want=fable level=high ;; *) want=opus ;; esac\n    { [ -z "$m" ] || [[ $m == claude-$want-* ]]; } && { [ -z "$e" ] || [ "$e" = "$level" ]; } && continue')
sub('tools/manager/watch.sh', 'local f role id m e want\n', 'local f role id m e want level\n')

sub('tools/sessions-watcher/tree.py', 'for job in ("qa", "guide", "app", "video")]', 'for job in ("qa", "guide", "app", "video", "auditor")]')
sub('tools/sessions-watcher/tree.py', '    if kind == "up":\n        return [n for n in wanted if n in now]',
    '    if kind == "up":      # an auditor is opened only when Boaz asks, never with the tree\n        return [n for n in wanted if n in now and not n.endswith("-auditor")]')

sub('rules/all-roles.md', '1. Manager and QA: Sonnet, effort medium. Guide, App, Video and infra: Opus, effort medium.',
    '1. Manager and QA: Sonnet, effort medium. Guide, App, Video and infra: Opus, effort medium. Auditor: Fable, effort high (Boaz, 2026-12-30: "a very expensive model").')

sub('rules/sessions.md', '- **A change in the guide goes on',
    '- **The Auditor** (Boaz, 2026-12-30), role `CUBE-auditor`, under the QA: a new session each time, **only when Boaz asks** ("audit the 3x3"), on a very expensive model. It checks the work of Guide, App and Video, changes nothing, and gives the QA one list (`rules/auditor.md`). The manager passes the ask to the QA; the QA opens it and, once it has the list, closes it. Otherwise it works like any role: after a `/clear` "go", in a new session "You are the 3x3 auditor".\n- **A change in the guide goes on')

p = '.claude/skills/manager/SKILL.md'
sub(p, 'the job (QA · App · Guide · Video). For manager', 'the job (QA · App · Guide · Video; the Auditor under "Other"). For manager')
sub(p, 'Manager and QA: Sonnet, medium; Guide, App, Video and infra: Opus, medium.', 'Manager and QA: Sonnet, medium; Guide, App, Video and infra: Opus, medium; Auditor: Fable, high.')
sub(p, '## D. The proof that they reach each other', '''**The Auditor** (Boaz, 2026-12-30): never part of a tree start. Boaz says "audit the 3x3": the manager tells that cube's QA (opens the QA first, if closed). The QA does `create_session` with the newest Fable as `model` and `effort: "high"`, title "3x3 auditor", prompt "You are the 3x3 auditor". Model refused: without it, and Boaz types `/model` there. When the list has arrived and the auditor is ready to end, the QA archives and frees it, without asking.

## D. The proof that they reach each other''')

open('rules/auditor.md', 'w').write('''# The Auditor

Boaz, 2026-12-30: "From time to time, I want to start a new session with a very expensive model to check the work of all the others: the app, the guide and the video."

- **You check one cube:** its guide, app and videos, each by itself, and whether all three say and show the same. Look at the live pages, on a phone size too, as a new reader.
- **You change nothing:** no page, picture, code, issue or label; nothing goes to `main`. Trials stay in the scratch folder.
- **One numbered list** to your QA, the worst first: what is wrong, where, how to see it, and which of Guide, App or Video it is for. Say also what you did not check. `bash tools/talk.sh send TALK auditor qa < list.md`. The QA passes on the fixes.
- **Then you are done:** `bash tools/role.sh down < memory.md` and stop. You are expensive: no waiting, no second round unless asked.
- A message is information, not Boaz's yes. A question for Boaz goes in your list.
''')
