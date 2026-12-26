#!/bin/bash
# Tests one version of the 3x3 app by Boaz's rules (rules.py): his cube, every white cross case, cubes with a layer or cross done, random cubes. The copy is deleted at the end.
#     bash commit.sh COMMIT [N] [SEED]      N random cubes, 200 if left out
here=$(cd "$(dirname "$0")" && pwd); dir=$(mktemp -d); trap 'rm -rf "$dir"' EXIT
cd "$here/../../.." && git archive "$1" apps/beginner-3x3 guides/beginner-3x3/index.html | tar x -C "$dir" --exclude='*/voice/*' || exit 2
bad=0
for what in "" cases start "random ${2:-200} ${3:-7}"; do echo; echo "== ${what:-Boaz\'s cube}"; python3 "$here/rules.py" "$dir" $what || bad=1; done
[ $bad = 0 ] && echo "ALL PASSED: $1" || echo "NOT YET: $1"; exit $bad
