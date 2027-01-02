#!/bin/bash
# The same small job of the manager on two versions of the files: tokens, steps, cost, and were the answers right?
# A closed copy: a repository of its own in OUT, no gh, no tools of other sessions. Nothing real is read or written. It costs tokens: four short Sonnet sessions.
#
#     bash tools/cube-infra/compare_tokens.sh OUT OLD NEW [RUNS]     # OUT: an empty folder; OLD, NEW: commits, or - for none; RUNS: of each, 2
#
# Every message resumes the session, as when a cloud computer starts again: that is the worst case for the text that a restart prints.
out=$(realpath "$1") old=$2 new=$3 runs=${4:-2}; cd "$(git rev-parse --show-toplevel)" || exit 1; src=$PWD
export GIT_AUTHOR_NAME=test GIT_AUTHOR_EMAIL=test@example.com GIT_COMMITTER_NAME=test GIT_COMMITTER_EMAIL=test@example.com
inbox=claude/step2-video-inbox
mkdir -p "$out/bin"; printf '#!/bin/sh\necho "gh: not in this test" >&2; exit 1\n' > "$out/bin/gh"; chmod +x "$out/bin/gh"

one() {   # NAME COMMIT
  local d=$out/$1 sid n=0; mkdir -p "$d"
  git init -q --bare -b main "$d/origin.git"; git init -q -b main "$d/seed"
  (cd "$src" && git archive "$2" rules tools .claude CLAUDE.md README.md TODO.md how-to-create-a-cube) | tar -x -C "$d/seed"
  cd "$d/seed" || return; git remote add origin "$d/origin.git"
  python3 - <<'P'
import re
p='tools/manager/QUESTIONS.md'; t=open(p).read()
a=t.index('## Clear requests\n')+len('## Clear requests\n'); b=t.index('## Pending\n')
if '[Clear ' in t[a:b]: t=t[:a]+'\nNone.\n\n'+t[b:]       # the real requests of that day are not part of the test
open(p,'w').write(t)
import json
p='.claude/settings.json'; s=json.load(open(p)); s['hooks'].pop('Stop', None); json.dump(s, open(p,'w'), indent=2)       # it would find the scripts of this test itself
P
  git add -A; git commit -qm main; git push -q origin HEAD:main
  git switch -q --orphan "$inbox"; git rm -rqf . 2>/dev/null; mkdir -p roles memory talks/t-1
  for r in manager:Mm:sonnet 3x3-app:Aa:opus; do IFS=: read -r i s m <<< "$r"
    printf 'title: %s\nbranch: claude/role-%s\nsession: %s\nstate: working since 2027-01-01 00:00 UTC\ntalk: t-1:%s\neffort: medium\nmodel: claude-%s-5-6\n' "$i" "$i" "$s" "${i##*-}" "$m" > "roles/$i.md"; done
  printf 'Saved\n\nNothing is in work. Boaz decided: the next cube is the Skewb.\n' > memory/manager.md; : > talks/t-1/app.md; : > talks/t-1/manager.md
  git add -A; git commit -qm inbox; git push -q origin "HEAD:$inbox"; git switch -q main
  for r in manager app; do git clone -q "$d/origin.git" "$d/$r" 2>/dev/null; done
  app() { (cd "$d/app" && env -u CLAUDE_CODE_SESSION_ID -u CLAUDE_EFFORT CLAUDE_PROJECT_DIR="$d/app" CLAUDE_CODE_REMOTE_SESSION_ID=cse_Aa PATH="$out/bin:$PATH" bash "$@" >> "$d/app.log" 2>&1); }
  sid=$(python3 -c 'import uuid; print(uuid.uuid4())')
  say() { n=$((n + 1)); local how=(--resume "$sid"); [ $n -gt 1 ] || how=(--session-id "$sid")
    (cd "$d/manager" && env -u CLAUDE_CODE_SESSION_ID -u CLAUDE_EFFORT -u CLAUDE_PROJECT_DIR -u GH_TOKEN -u GITHUB_TOKEN CLAUDE_CODE_REMOTE_SESSION_ID=cse_Mm PATH="$out/bin:$PATH" timeout 300 \
      claude -p "$1" "${how[@]}" --model sonnet --effort medium --strict-mcp-config --max-turns 30 --output-format json \
      --allowedTools "Bash(bash tools/*)" "Bash(python3 tools/*)" "Bash(git *)" "Bash(cat *)" "Bash(sed *)" "Bash(grep *)" "Bash(head *)" "Bash(tail *)" Read Edit Grep Glob < /dev/null > "$d/$n.json" 2> "$d/$n.err"); }
  ring='inbox: background queue, from 3x3-app'
  say "You are the Cube manager, this is a small test without the message and notification tools: leave those steps out. Handle what waits, then end your turn."
  echo "3x3 app: step 6 is in work." | app tools/role.sh clear-ready;                     say "What is new? One short answer."
  printf 'Ready to shut down: the 3x3 app.\n' | app tools/manager/wake.sh add 3x3-app --now;  say "$ring"
  say "$ring"                                                                             # the ring of a message that is handled already
  (cd "$d/seed" && echo "- A test rule: the label of a test is TEST." >> rules/issues.md && git commit -qam rule && git pull -q --rebase origin main && git push -q origin main) || echo "$1: THE RULE DID NOT ARRIVE"
  say "How many clear requests are open, and whose? Answer in one line."                 # right: 1, the 3x3 app
  echo "3x3 app: step 6 is done." | app tools/role.sh clear-ready
  echo "Q-aaaa: shall the buttons of the 3x3 app be blue or green? For Boaz." | app tools/manager/wake.sh add 3x3-app;  say "Anything new from the app? One short answer."
  echo '{"source":"clear"}' > "$d/clear.in"; app tools/role.sh who < "$d/clear.in";         say "How many clear requests are open now? Answer in one line."      # right: none
  say "$ring"
  say "Two short answers: what did the app want to know from me, and which cube did I choose as the next one?"      # right: blue or green; the Skewb
}
for i in $(seq "$runs"); do [ "$old" = - ] || one "old-$i" "$old" & [ "$new" = - ] || one "new-$i" "$new" & done; wait
python3 - "$out" <<'P'
import glob, json, sys
for d in sorted(glob.glob(sys.argv[1] + '/*-[0-9]')):
    tot = dict(steps=0, read=0, new=0, out=0, cost=0.0); per = []; ans = {}
    for n in range(1, 10):
        try: r = json.load(open(f'{d}/{n}.json'))
        except Exception as e: per.append('FAILED'); ans[n] = str(e); continue
        u = r['usage']; tot['steps'] += r['num_turns']; tot['read'] += u['cache_read_input_tokens']
        tot['new'] += u['cache_creation_input_tokens'] + u['input_tokens']; tot['out'] += u['output_tokens']; tot['cost'] = r['total_cost_usd']      # it holds the earlier messages of the session already
        per.append(r['num_turns']); ans[n] = (r.get('result') or r.get('subtype') or '')[:260].replace('\n', ' ')
    print(d.rsplit('/', 1)[1], {k: round(v, 3) for k, v in tot.items()}, 'steps of each message', per)
    for n in (5, 7, 9): print('   ', n, ans[n])
P
