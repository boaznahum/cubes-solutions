"""Gives every open issue the "<cube>-live" label of each cube that has it on its site, and takes
"live-check" off the "All apps" issues (rules/issues.md, "Live, for each cube", 2026-12-28).

An "All apps" issue: an unticked line "3x3 app: live ..." (or guide, video) means live for that cube.
An issue of one cube: it has "live-check" and the cube's label. It only adds what is missing, so it can
run again. An "All apps" issue keeps "live-check" if nothing on it is live and it has no other status.

    python3 tools/manager/live_labels.py          # changes the issues on GitHub
"""
import json
import re
import subprocess

R = 'repos/boaznahum/cubes-solutions'
CUBES = {'2x2': '0e8a16', '3x3': '1d76db', 'skewb': '5319e7', 'bandaged': 'b60205', 'polaris': 'd93f0b'}


def api(*args):
    return subprocess.run(['gh', 'api', *args], capture_output=True, text=True)


for cube, colour in CUBES.items():      # fails harmlessly where the label is there already
    api('-X', 'POST', R + '/labels', '-f', f'name={cube}-live', '-f', 'color=' + colour,
        '-f', f'description=On the site for the {cube}, Boaz looks')

issues, page = [], 1
while True:
    some = json.loads(api(R + f'/issues?state=open&per_page=100&page={page}').stdout)
    issues += some
    if len(some) < 100:
        break
    page += 1

for issue in issues:
    if 'pull_request' in issue:
        continue
    number, labels = issue['number'], [label['name'] for label in issue['labels']]
    if 'all-apps' in labels:
        found = re.findall(r'^- \[ \] (\w+) (?:app|guide|video): *live\b', issue['body'] or '', re.M)
        live = {cube.lower() for cube in found}
    else:
        live = {c for c in CUBES if 'live-check' in labels and {c + '-app', c + '-guide'} & set(labels)}
    live &= set(CUBES)
    add = [c + '-live' for c in sorted(live) if c + '-live' not in labels]
    if add:
        done = api('-X', 'POST', R + f'/issues/{number}/labels', *[x for name in add for x in ('-f', 'labels[]=' + name)])
        print(number, '+', add, done.returncode)
    if 'all-apps' in labels and 'live-check' in labels:
        if live or {'todo', 'working', 'blocked'} & set(labels):
            print(number, '- live-check', api('-X', 'DELETE', R + f'/issues/{number}/labels/live-check').returncode)
        else:
            print(number, 'nothing live, left as it is')
