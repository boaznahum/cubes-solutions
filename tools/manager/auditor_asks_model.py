"""The one-time edit: before an auditor is started, Boaz is asked which model and effort (30 December 2026).

Already applied: a second run stops at its first check. Run from the repository root: python3 tools/manager/auditor_asks_model.py
"""
def sub(p, a, b):
    s = open(p).read()
    assert s.count(a) == 1, (p, a, s.count(a))
    open(p, 'w').write(s.replace(a, b))

sub('rules/all-roles.md', 'Auditor: Fable, effort high (Boaz, 2026-12-30: "a very expensive model").',
    'Auditor: what Boaz chose for that start; ask him each time, before it is opened (2026-12-30).')
sub('rules/sessions.md', 'on a very expensive model. It checks', 'on a very expensive model. **Before each start, ask Boaz which model and which effort** (2026-12-30). It checks')
sub('.claude/skills/manager/SKILL.md', 'Auditor: Fable, high.', 'Auditor: what Boaz chose for that start.')
sub('.claude/skills/manager/SKILL.md', 'The QA does `create_session` with the newest Fable as `model` and `effort: "high"`,',
    '**Before anything is opened, the manager asks Boaz which model and which effort** (Boaz, 2026-12-30), also when the auditor comes with a tree start, and tells the QA his answer; a QA that hears the ask first sends it to the manager for that question. The QA does `create_session` with exactly that `model` and `effort`,')
sub('tools/role.sh', 'auditor) m=Fable e=high ;; ', '')
sub('tools/role.sh', '  echo "- FIRST check your model and effort (get_session): $m, $e. Wrong: do nothing else, tell Boaz which /model and /effort to type, and wait."',
    '  if [ "$job" = auditor ]; then echo "- Your model and effort are what Boaz chose for this start: change nothing."\n  else echo "- FIRST check your model and effort (get_session): $m, $e. Wrong: do nothing else, tell Boaz which /model and /effort to type, and wait."; fi')
sub('tools/role.sh', '  local e=medium; case', '  local e=medium; case')
sub('tools/manager/watch.sh', "    grep -q '^session: .' <<<\"$role\" || continue\n", "    grep -q '^session: .' <<<\"$role\" || continue\n    [[ $id != *-auditor ]] || continue      # Boaz chooses its model and effort at each start\n")
sub('tools/manager/watch.sh', '*-auditor) want=fable level=high ;; ', '')
