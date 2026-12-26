"""Done, for the record: the one-time edit of 2026-12-26 that fixed the four faults of #113 (commits 900d25a to ef9c683).
Do not run it again: it changes and commits guides/skewb/, and stops because the old text is gone."""
import re,subprocess,sys
def sub(path,pairs):
    s=open(path).read()
    for a,b in pairs:
        assert s.count(a)==1,(path,a,s.count(a)); s=s.replace(a,b)
    open(path,'w').write(s)
def commit(msg):
    subprocess.run(['git','add','-A','guides/skewb'],check=True)
    subprocess.run(['git','commit','-q','-m',msg+"\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\nClaude-Session: https://claude.ai/code/session_01YRgLpbo5HT5tRpeePLPpnu"],check=True)
P='guides/skewb/index.html';F='guides/skewb/figures.py';M='guides/skewb/model.py';C='guides/skewb/cheat-sheet.html'
def figs(): subprocess.run([sys.executable,'-B','figures.py'],cwd='guides/skewb',check=True,stdout=subprocess.DEVNULL)

sub(P,[('  <ul>\n    <li><strong>None of them right:</strong>','  <ul>\n    <li><strong>All four right:</strong> the puzzle is solved.</li>\n    <li><strong>None of them right:</strong>')])
sub(C,[('<p><strong>None of the 4 side centres right:</strong>','<p><strong>All 4 side centres right:</strong> solved.</p>\n        <p><strong>None right:</strong>')])
sub(M,[('@check("Step 4: none of the 4','''@check("Step 4 begins with 4, 1 or 0 of the side centres right, never 2 or 3; all four right = solved (all 540 cases)")
def _():
    seen = set()
    for st in white_face_states():
        t = step3(step2(st))
        n = sum(t[(f, f)] == f_colour(t, f) for f in (F, R_, B, L_))
        assert (n == 4) == is_solved(t)
        seen.add(n)
    assert seen == {0, 1, 4}


@check("Step 4: none of the 4''')])
commit('Skewb step 4: say that all four right means solved, page and cheat sheet; checked #113')

sub(P,[("<pre>Right down, Left down, Right up, Left up       (R' L R L')</pre>","<pre>Right down, Left down,\nRight up, Left up\n(R' L R L')</pre>"),
("<pre>Right down, Left down, Right up, Left up,\nturn half round,\nRight down, Left down, Right up, Left up</pre>","<pre>Right down, Left down,\nRight up, Left up,\nturn half round,\nRight down, Left down,\nRight up, Left up</pre>")])
commit('Skewb steps 2 and 3: all four moves show on a phone #113')

sub(F,[('''    if bottom:
        f.text(x, y + 34, bottom, 20, True)''','''    for i, line in enumerate(t for t in bottom.split("|") if t):
        f.text(x, y + 34 + 24 * i, line, 20, True)'''),
('''    for name, seq, top, label in (
            ("turn-left.svg", "y", "turn left|top stays on top", ''','''    for name, seq, top, bottom, label in (
            ("turn-left.svg", "y", "turn left|top stays on top", "", '''),
('"turn half round|top stays on top", ','"turn half round|top stays on top", "", '),
('"lay it on its side|top goes to the right", ','"lay it on|its side", "top goes|to the right", '),
('        move_arrow(f, 320, 140, top)\n','        move_arrow(f, 320, 140, top, bottom)\n')])
figs(); sub(P,[('img/turn-side.svg"','img/turn-side.svg?v=1226a"')])
commit('Skewb: the words on the "lay it on its side" picture no longer run into the cubes #113')

sub(F,[('"moves": [[mv, False] for mv in ms]}','"moves": [[TOKEN.get(mv, mv), False] for mv in ms]}'),
('def anim_data(','# under the player, as the page says it: never a letter for a whole-puzzle turn\nTOKEN = {"y": "(turn left)", "y\'": "(turn right)", "y2": "(half round)", "side": "(lay on its side)"}\n\n\ndef anim_data(')])
figs(); sub(P,[('src="anim.js"','src="anim.js?v=1226a"')])
commit('Skewb players: whole-puzzle turns in words, not y and y2 #113')
