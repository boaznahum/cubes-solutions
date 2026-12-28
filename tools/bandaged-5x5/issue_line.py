"""Change one line of "Where it stands" in an issue, and nothing else of it.

    python3 tools/bandaged-5x5/issue_line.py 188 "bandaged app" "live, Boaz looks. To check: since 2.17: ..."

Reads the issue fresh, changes the one open line that begins with that name,
writes it back and prints the labels and the new line. A line that Boaz has
ticked is not touched, and the box stays open: only his word ticks it.
"""
import json
import subprocess
import sys


def api(*args, **kw):
    r = subprocess.run(['gh', 'api', *args], capture_output=True, text=True, check=True, **kw)
    return json.loads(r.stdout)


if len(sys.argv) != 4:
    sys.exit(__doc__)
number, name, text = sys.argv[1:]
path = 'repos/boaznahum/cubes-solutions/issues/%d' % int(number)
start = '- [ ] %s: ' % name
lines = api(path)['body'].replace('\r\n', '\n').split('\n')
at = [i for i, line in enumerate(lines) if line.startswith(start)]
if len(at) != 1:
    sys.exit('#%s: %d open lines begin with "%s", nothing changed' % (number, len(at), start))
if lines[at[0]] != start + text:
    lines[at[0]] = start + text
    api('-X', 'PATCH', path, '--input', '-', input=json.dumps({'body': '\n'.join(lines)}))
now = api(path)
print('labels:', ', '.join(l['name'] for l in now['labels']))
print(next(l for l in now['body'].split('\n') if l.startswith(start)))
