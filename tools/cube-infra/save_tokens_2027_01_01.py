#!/usr/bin/env python3
"""The edits of 1 January 2027 that save tokens in the sessions: role.sh, wake.sh, pull-main.sh, their tests and rules.

    python3 tools/cube-infra/save_tokens_2027_01_01.py      # from the root, on commit b16957fc

Done already, kept as a record. On newer files it stops at the first text that it doesn't find, and that file stays as it is.
Small corrections by hand came after it: git log has them.
"""

# --- step 1
import re
def sub(path, *pairs):
    t=open(path).read()
    for a,b in pairs:
        assert t.count(a)==1,(path,t.count(a),a[:70]); t=t.replace(a,b)
    open(path,'w').write(t)
sub('tools/role.sh',
("#     bash tools/role.sh clear-check ID ","#     bash tools/role.sh clears                       # Boaz's open clear requests, one line each, with the link\n#     bash tools/role.sh clear-check ID "),
("(Boaz, 2026-12-30: ask for a /clear at 60% and 75% of the window)","(Boaz, 2027-01-01, Q-046a: ask for a /clear at 350,000)"),
('{ [ "${used:-0}" -ge 240000 ] && [ "${was:-0}" -lt 240000 ]; } || { [ "${used:-0}" -ge 300000 ] && [ "${was:-0}" -lt 300000 ]; }','{ [ "${used:-0}" -ge "$limit" ] && [ "${was:-0}" -lt "$limit" ]; }'),
("   # due.py: ask again at 75%",""),
("""clear_mark() {   #""","""clear_open() {   # ID, loaded: it asked for a /clear and Boaz hasn't typed it yet. An older session of the role doesn't count
  local c at since; c=$(git show "$ref:clear/$1.md" 2>/dev/null); grep -q '^state: ready' <<< "$c" || return 1
  [[ $(field state) == working* ]] || return 1
  at=$(sed -n 's/^at: //p' <<< "$c"); since=$(field state | sed -n 's/^working since //p'); since=$(date -u -d "${since:-1970-01-01}" +%s 2>/dev/null || echo 0)
  [ "${at:-0}" -ge "$since" ] && open_at=$at
}
clears() {       # the list for Boaz, made from the marks: nobody writes it by hand (2027-01-01)
  local i where some=; for i in $(ids); do load "$i" && clear_open "$i" || continue; some=1
    where="Open https://claude.ai/code/session_$(field session) and type /clear."; [ "$i" != hw ] || where="On your Windows computer, in its Claude window, type /clear."
    echo "- **[Clear $(field title)]** ($(TZ=Asia/Jerusalem date -d "@$open_at" '+%d %B, %H:%M')) Ready. $where"
  done; [ -n "$some" ] || echo "no clear request is open"
}
clear_mark() {   #"""),
("# Boaz has typed /clear here: note when, and take the request out of his queue\n  local was; was=$(git show \"$ref:clear/$1.md\" 2>/dev/null | sed -n 's/^state: //p')\n  clear_mark \"$1\" cleared\n","# Boaz has typed /clear here: note when; with that it is out of his list (clears)\n  clear_mark \"$1\" cleared\n"),
('full() {    # the context passed 60% or 75%: this session asks itself for a clear, once at each (before','full() {    # the context passed the limit: this session asks itself for a clear, once (before'),
('  [ "$used" -ge 240000 ] || { rm','  [ "$used" -ge "$limit" ] || { rm'),
('  [ "$used" -ge 300000 ] && at=300000 || at=240000; [ "$was" -lt "$at" ] || return 0; echo "$at" > "$gitdir/full-told"\n  [ $at = 300000 ] && at="now, also in the middle of a task, noting where you are" || at="at your next natural break (the task done, all committed)"\n',
 '  [ "$was" = 0 ] || return 0; echo "$used" > "$gitdir/full-told"\n  at="now, also in the middle of a task, noting where you are"\n'),
("local used was=0 at; used","local used was=0 at; used"),
("""
get 2>/dev/null
case $1 in""","""idle_queue() {   # the manager: its queue is empty and it looked less than half an hour ago, so the step for wake.sh take is saved (36 of 107 were empty, 2027-01-01)
  local raw last; raw=$(git show "$ref:manager/raw.md" 2>/dev/null) || return 0
  ! grep -q '^## ' <<< "$raw" || return 0
  last=$(sed -n '1s/^last: //p' <<< "$raw"); [ $(($(date +%s) - ${last:-0})) -lt 1800 ] || return 0
  echo "Your background queue is empty, looked up just now: no wake.sh take in this round. If a ring woke you, its message is handled already: end your turn."
}

limit=350000     # tokens in the context, then a clear request (Boaz, 2027-01-01, Q-046a); also in show-time.py and due.py
get 2>/dev/null || stale=1
case $1 in
clears) clears; exit 0 ;;"""),
('  [ "$id" = hw ] || full\n','  [ "$id" = hw ] || full\n  [ "$id" != manager ] || [ -n "$stale" ] || idle_queue\n'),
('''    [ "${used:-0}" -lt 240000 ] || when="at your next natural break (the task done, all committed)"
    [ "${used:-0}" -lt 300000 ] ||''','''    [ "${used:-0}" -lt "$limit" ] ||'''),
('extras_off; keep "$id"; load "$id"; clear_mark "$id" ready\n','extras_off; keep "$id"; load "$id"; again=; clear_open "$id" && again=1; clear_mark "$id" ready\n  [ -z "$again" ] || { echo "Saved; your request is open already, nobody is told twice. Go on working; after each task: bash tools/role.sh save < memory.md."; exit 0; }\n'),
("ready. Add this line under \"Clear requests\" in QUESTIONS.md:\\n- **[Clear","ready. Tell Boaz once; the list is role.sh clears, write it nowhere.\\n- **[Clear"),
('''  id=$(mine) && [ -n "$id" ] && load "$id" && { [ "$source" != clear ]''','''  if [ "$source" = resume ] && id=$(mine) && [ -n "$id" ] && load "$id" && [[ $(field state) == working* ]]; then      # only the computer started again: all is in the chat still (2027-01-01)
    echo "You are still the role $id, \\"$(field title)\\". Your start page and your memory are in this chat already. What is new: bash tools/role.sh news. All again: bash tools/role.sh who."; exit 0
  fi
  id=$(mine) && [ -n "$id" ] && load "$id" && { [ "$source" != clear ]'''),
('Compare with its line in QUESTIONS.md.','Ask Boaz when he typed it.'),
)
sub('tools/pull-main.sh',
('''  rules=$(git diff --name-only "$before" HEAD -- rules CLAUDE.md how-to-create-a-cube .claude/skills | tr '\\n' ' ')
  [ -z "$rules" ] || echo "Pulled main. Rules changed; read again those that are yours: $rules"
''','''  paths=(rules CLAUDE.md how-to-create-a-cube .claude/skills ':!how-to-create-a-cube/designs')      # a design is read when it is built
  rules=$(git diff --name-only "$before" HEAD -- "${paths[@]}" | tr '\\n' ' ')
  if [ -n "$rules" ]; then      # only what changed, never the whole file again (2027-01-01)
    diff=$(git diff -U0 "$before" HEAD -- "${paths[@]}" | grep -vE '^(diff|index|---|@@)')
    echo "Pulled main. Rules changed: $rules"
    if [ ${#diff} -le 1500 ]; then echo "This is all that changed, don't read the files again:"; printf '%s\\n' "$diff"
    else echo "Don't read the files again, only what changed, and only of those that are yours: git diff -U0 ${before:0:10} $(git rev-parse --short=10 HEAD) -- FILE"; fi
  fi
'''))
t=open('tools/sessions-watcher/due.py').read()
t=t.replace('most=240000, firm=300000','most=350000, firm=350000'); open('tools/sessions-watcher/due.py','w').write(t)

# --- step 2
sub('tools/role.sh',("sed -n '2,18p'","sed -n '2,19p'"))
sub('tools/show-time.py',('CLEAR_AT = 240000','CLEAR_AT = 350000'),('passed 60%','passed 350,000 tokens'))
sub('tools/sessions-watcher/due.py',
('240,000 tokens or more, 60% of 400,000\n(Boaz, 2026-12-30; before: 120 minutes since its last clear), and no request open. At 300,000, 75%, it is asked again, to\nget ready at once (role.sh clear-ask words the message by the number).','350,000 tokens or more\n(Boaz, 2027-01-01, Q-046a; before: 240,000 and 300,000), and no request open.'),
('only at 75% or after 120','only after 120'))
sub('tools/talk_test.sh',
('once at 60% and once at 75%','once, at 350,000'),
('has "full: 60%" "next natural break" "$(step 250000)"\n[ -z "$(step 260000)" ]','[ -z "$(step 349000)" ] && ok "full: nothing under the limit" || bad "full: said something under the limit"\nhas "full: at the limit" "now, also in the middle" "$(step 350000)"\n[ -z "$(step 360000)" ]'),
('has "full: 75%" "now, also in the middle" "$(step 310000)"\n',''),
('"next natural break" "$(step 250000)"\nsleep','"now, also in the middle" "$(step 355000)"\nsleep'),
('has "clear: the manager takes it out" "CLEARED: x-qa" "$(inbox manager/raw.md)"','hasnt "clear: no message for it" "CLEARED" "$(inbox manager/raw.md)"; has "clear: it is out of the list" "no clear request is open" "$(as qa bash "$here/role.sh" clears)"'),
('echo \'{"source":"compact"}\' |','''has "clear: it is in the list" "[Clear x qa]" "$(as app bash "$here/role.sh" clears)"
has "clear: a second request tells nobody" "nobody is told twice" "$(echo "memory of qa, newer" | as qa bash "$here/role.sh" clear-ready)"
is1=$(inbox manager/raw.md | grep -c "CLEAR REQUEST: x-qa"); [ "$is1" = 1 ] && ok "clear: one message in the queue" || bad "clear: $is1 messages in the queue"
has "clear: but the memory is the new one" "memory of qa, newer" "$(inbox memory/x-qa.md)"
resume=$(echo '{"source":"resume"}' | as qa bash "$here/role.sh" who); has "resume: who it is" "still the role x-qa" "$resume"; hasnt "resume: not the rules again" "# Every role, at its start" "$resume"
has "resume: the request stays" "state: ready" "$(inbox clear/x-qa.md)"
compact=$(echo '{"source":"compact"}' | as qa bash "$here/role.sh" who); has "compaction: all is printed" "# Every role, at its start" "$compact"
echo '{"source":"compact"}' |'''),
('"context": 240000}\n','"context": 350000}\n'),('"context": 239999','"context": 349999'),
('"used": 240000}, full','"used": 350000}, full'),
('"used": 240000}, {"last": t + 150, "context": 300000}, t + 200)','"used": 350000}, full, t + 7400)'),
('due at 60% of the context, again at 75%, not while one is open" "240000 None None None None 300000"','due at 350,000, again after two hours with no answer, not while one is open" "350000 None None None None 350000"'),
)
sub('tools/manager/wake_test.sh',('out=$(wake manager wait);','''idle() { (cd "$tmp/manager" && CLAUDE_CODE_REMOTE_SESSION_ID=cse_Mm bash "$here/../role.sh" step < /dev/null); }
hasnt "something waits: the hook doesn't say empty" "queue is empty" "$(idle)"
wake manager take > /dev/null; wake manager done > /dev/null; has "nothing waits: the hook saves the look" "queue is empty" "$(idle)"
echo ready | wake app add 3x3-app --now > /dev/null; hasnt "urgent waits: the hook doesn't say empty" "queue is empty" "$(idle)"
wake manager take > /dev/null; wake manager done > /dev/null
out=$(wake manager wait);'''))
t=open('rules/all-roles.md').read()
t=t.replace('the context passed 60%.','the context passed 350,000 tokens.')
t=t.replace("`clear-ready` saves and tells the manager. The manager puts its line under \"Clear requests\" in `QUESTIONS.md`; Boaz","`clear-ready` saves; the first time it tells the manager, who tells Boaz once. The list of open requests makes itself: `bash tools/role.sh clears`. Boaz")
t=t.replace(' The line goes out when the queue says "CLEARED".',' With that you are out of the list.')
t=t.replace("(Boaz, 2026-12-30; it replaces the 120 minutes): by the context, of 400,000 tokens.","(Boaz, 2027-01-01, Q-046a: \"350\"; it replaces 240,000 and 300,000): by the context, at 350,000 of 400,000 tokens.")
t=re.sub(r"  - at 60% .*\n  - at 75% \(300,000\): (.*)\n",r"  - \1\n",t)
t=t.replace("is only the safety net.","is the safety net, and close: get ready at once.")
open('rules/all-roles.md','w').write(t)
sub('.claude/skills/manager/references/manager-rounds.md',
('1. **First at every wake, also when Boaz writes:** `bash tools/manager/wake.sh take`.','1. **First at every wake, also when Boaz writes:** `bash tools/manager/wake.sh take`. Not when the hook says "Your background queue is empty": it has just looked (2027-01-01).'),
('with the line for Boaz: put that line under "Clear requests" in `QUESTIONS.md` and push. **Then tell','once, with the line for Boaz. Write it nowhere: `bash tools/role.sh clears` prints all open ones, and a cleared one is out by itself (2027-01-01). **Tell'),
(' "CLEARED: ROLE": take its line out.',''))

# --- step 3
sub('tools/manager/queue_line.py',('import pathlib, re\n','import pathlib, re, subprocess\n'),
('          (len(re.findall(r"^- ", section("Clear requests"), re.M)), "clear','          (len(re.findall(r"^- ", subprocess.run(["bash", str(pathlib.Path(__file__).parent.parent / "role.sh"), "clears"], capture_output=True, text=True).stdout, re.M)), "clear'))
p='tools/manager/QUESTIONS.md'; t=open(p).read()
a=t.index('## Clear requests\n'); b=t.index('## Pending\n'); t=t[:a]+'## Clear requests\n\nThe list makes itself: `bash tools/role.sh clears`. Write no lines here (2027-01-01).\n\n'+t[b:]
t=t.replace('one line each under that heading, with the link to its chat.','`bash tools/role.sh clears` prints them, one line each, with the link to its chat.')
t=t.replace('it stays until the session says "CLEARED".','it is out of the list by itself when he has cleared.')
t=t.replace('show the first line under "Clear requests" (its link','show the first line of `bash tools/role.sh clears` (its link')
t=t.replace(' (also when its line went out already with "CLEARED"). YES: take the line out, say',' . YES: say'.replace(' .','.')).replace('NO or UNSURE: keep the line and say','NO or UNSURE: say')
open(p,'w').write(t)

# --- step 4
sub('tools/manager/wake.sh',
('# Boaz typed it in your chat, his words in it: always a ring','# Boaz said "send to the manager" in your chat, his words in quotes: a ring'),
('words he typed (--boaz). All else waits','words he sends to the manager (--boaz; Boaz, 2027-01-01: "I need to explicitly say send to the manager"). All else waits'),
('''  block=$(sed 's/^/    /'); [ -n "${block// /}" ] || { echo "no message"; exit 1; }
''','''  block=$(sed 's/^/    /'); [ -n "${block// /}" ] || { echo "no message"; exit 1; }
  if [ "$3" = --boaz ] && ! grep -qiE '["“][^"”]*(manager|מנהל)[^"”]*["”]' <<<"$block"; then      # his own words must name the manager
    from="$id, Boaz" ring=""; echo "NO RING: in his words, in quotes, Boaz didn't say to send it to the manager. It waits in the queue. Is it urgent, tell him: say \\"send to the manager\\"."
  fi
'''))
sub('tools/manager/wake_test.sh',
('has "Boaz\'s words always ring" "$RING" "$(printf \'"good, now the 2x2"\\nThe 2x2 is yours to start.\\n\'','''out=$(printf '"make the buttons bigger"\\nThe manager should know.\\n' | wake app add 3x3-app --boaz); hasnt "his words to this session don't ring the manager" "RING manager NOW" "$out"; has "but they wait in the queue" "NO RING" "$out"
has "his words in Hebrew ring" "$RING" "$(printf '"תשלח למנהל"\\n' | wake app add 3x3-app --boaz)"
has "send to the manager: rings" "$RING" "$(printf '"good, now the 2x2, send to the manager"\\nThe 2x2 is yours to start.\\n\''''),
('"good, now the 2x2"\' "$out"','"good, now the 2x2, send to the manager"\' "$out"\nhas "the one without a ring is there too" "make the buttons bigger" "$out"'))
sub('rules/all-roles.md',
('ring only if urgent or Boaz typed it**','ring only if urgent or Boaz says "send to the manager"**'),
('- **Boaz typed it in your chat: the manager hears it only when it must** (Boaz, 2026-12-31: "only when my decision is needed or you need to pass something to other and is usually done by qa").','- **What Boaz types in your chat is for you. The manager gets it at once only when he says so, "send to the manager" or "tell the manager"** (Boaz, 2027-01-01: "I need to explicitly say send to the manager"; it replaces "the manager hears it only when it must").'),
('always a ring.\n  - Only when: a decision of Boaz is needed that the manager has to ask him, or the manager has to pass something on to another cube or session. Also when Boaz says "tell the manager".','a ring; the script rings only when the words in quotes name the manager.\n  - He didn\'t say it, but the manager must ask him something, or pass something on to another cube: without `--boaz`, no ring; it waits for the manager\'s next wake. Tell Boaz so in one line.'))
sub('rules/worker.md',('("the manager hears it only when it must")','(only when he says "send to the manager")'))
sub('rules/issues.md',('He typed it himself: `--boaz`.','He said "send to the manager": `--boaz`.'))
sub('.claude/skills/manager/references/manager-rounds.md',('words Boaz typed (`--boaz`) ring you','words that Boaz sends you from another chat, "send to the manager" (`--boaz`), ring you'))
sub('tools/role.sh',('urgent, or typed by Boaz)','urgent, or Boaz said \\"send to the manager\\")'))

# --- step 5
sub('tools/role.sh',
('  [ "$was" = 0 ] || return 0; echo "$used"','  [ "$was" = 0 ] && ! clear_open "$1" || return 0; echo "$used"      # once, also when the computer started again and the note is lost (Boaz, 2027-01-01: "ask only once")'.replace('echo "$used"      # once','echo "$used"@@ # once')) ,
('|| full\n','|| full "$id"\n'),
('    t=$(field talk | head -1)\n    used=','    clear_open "$i" && { echo "$i has asked already and is ready: Boaz may type /clear there"; continue; }\n    t=$(field talk | head -1)\n    used='))
t=open('tools/role.sh').read()
m=re.search(r'echo "\$used"@@ (# once[^\n]*?\)) > "\$gitdir/full-told"',t); t=t.replace(m[0],'echo "$used" > "$gitdir/full-told"      '+m[1]); open('tools/role.sh','w').write(t)
sub('tools/talk_test.sh',('has "clear: but the memory is the new one"','''echo "memory of app" | as app bash "$here/role.sh" clear-ready > /dev/null; rm -f "$tmp/app/.git/full-told"
[ -z "$(step 356000)" ] && ok "full: a request is open, the computer started again: not asked twice" || bad "full: asked twice"
has "clear: the watcher asks nobody who has asked" "has asked already" "$(as app bash "$here/role.sh" clear-ask x-qa)"
has "clear: but the memory is the new one"'''))
sub('rules/all-roles.md',('- **From then on, after each task:**','- **Ask only once** (Boaz, 2027-01-01): one `clear-ready` for each `/clear`. Don\'t remind Boaz in your chat either; the ❗ and the list do it.\n- **From then on, after each task:**'))
