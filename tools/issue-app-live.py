#!/usr/bin/env python3
"""An "All apps" issue after an app's change is live: its line, its label, and "working" (rules/issues.md, "All apps").

    python3 tools/issue-app-live.py APP CUBE NUMBER "WHAT TO CHECK" [--dry]
    python3 tools/issue-app-live.py "3x3 app" 3x3 219 "1.39, open apps/beginner-3x3/#ready=c06&step=2.3"

The line "- [ ] APP: ..." becomes "- [ ] APP: live, Boaz looks. To check: ...", the label CUBE-live comes on. "working" goes off only when no other app's line says working.
A ticked line is left alone: only Boaz's word changes it. --dry: only says what it would do.
"""
import json, re, subprocess, sys

ISSUES = 'repos/boaznahum/cubes-solutions/issues/'


def gh(*args, body=None):
    return subprocess.run(['gh', 'api', *args], input=body, capture_output=True, text=True, check=True).stdout


def main():
    args = [a for a in sys.argv[1:] if a != '--dry']
    if len(args) != 4:
        sys.exit(__doc__)
    app, cube, number, check = args
    issue = json.loads(gh(ISSUES + number))      # read just before the change: other apps edit their lines too
    line = re.compile(rf'^- \[ \] {re.escape(app)}: .*$', re.I | re.M)
    if len(line.findall(issue['body'])) != 1:
        sys.exit(f'#{number}: not exactly one open line "- [ ] {app}: ..."')
    body = line.sub(lambda m: f'{m[0][:6 + len(app)]}: live, Boaz looks. To check: {check}', issue['body'])
    others = re.findall(r'^- \[ \] (.+?): working', body, re.M)
    off = not others and any(l['name'] == 'working' for l in issue['labels'])
    print(f'#{number}: {line.search(body)[0]}\n  + {cube}-live; "working" ' + ('goes off' if off else f'stays: {", ".join(others)}' if others else 'is not there'))
    if '--dry' in sys.argv:
        return
    gh('-X', 'PATCH', ISSUES + number, '--input', '-', body=json.dumps({'body': body}))
    gh('-X', 'POST', f'{ISSUES}{number}/labels', '-f', f'labels[]={cube}-live')
    if off:
        gh('-X', 'DELETE', f'{ISSUES}{number}/labels/working')


main()
