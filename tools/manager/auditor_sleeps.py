"""The one-time edit: a finished auditor stays open but does no more rounds (30 December 2026).

Already applied: a second run stops at its first check. Run from the repository root: python3 tools/manager/auditor_sleeps.py
"""
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a, s.count(a))
    open(p, 'w').write(s.replace(a, b))

sub('rules/auditor.md', '- **Then you are done:** `bash tools/role.sh down < memory.md` and stop. You are expensive: no waiting, no second round unless asked.',
    '- **Then you sleep** (Boaz, 2026-12-30: "it\'s expensive [...] make sure that we stop doing any rounds. I\'m not saying killing it, but [...] go to sleep"): `bash tools/role.sh down < memory.md`, then stop `role.sh listen` and everything else in the background (only your own tasks), schedule nothing, and end your turn. You stay open and are not archived. You wake only when Boaz writes to you.')
sub('tools/role.sh', '  [ "$job" = manager ] || echo "- Listen, always,', '  [ "$job" != auditor ] || echo "- Listen only while you work: bash tools/role.sh listen. Your list sent: stop it and sleep (rules/auditor.md)."\n  [ "$job" = manager ] || [ "$job" = auditor ] || echo "- Listen, always,')
sub('.claude/skills/manager/SKILL.md', 'When the list has arrived and the auditor is ready to end, the QA archives and frees it, without asking.',
    'When the list has arrived, **the auditor is not archived: it stays open and asleep** (Boaz, 2026-12-30). Nobody sends it anything, not the QA, not the SessionsWatcher: each wake costs much. It is archived and freed when Boaz says so, or before a new auditor is opened for that cube.')
sub('rules/sessions.md', 'the QA opens it and, once it has the list, closes it.', 'the QA opens it; once the list is sent it stays open and asleep, and nobody writes to it.')
