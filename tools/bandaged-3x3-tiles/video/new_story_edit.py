"""One-time edit, applied already in 278dabee8: the films' scripts get the guide's new story (the home gate, the top loop, the numbers
on the loop), and make.py the command "times". Kept for the record; it only runs on the files as they were before that commit:

    git worktree add DIR 278dabee8~1 && cp new_story_edit.py DIR/tools/bandaged-3x3-tiles/video/ && cd DIR/tools/bandaged-3x3-tiles/video && python3 new_story_edit.py
"""
import sys
def sub(f, pairs):
    s = open(f, encoding="utf-8").read()
    for a, b in pairs:
        assert s.count(a) == 1, (f, s.count(a), a)
        s = s.replace(a, b)
    open(f, "w", encoding="utf-8").write(s)

sub("make.py", [
('    """go: (blocks, the cube after the moves): a cyan outline round their new places, and an arrow to each."""\n',
 '    """go: (blocks, the cube after the moves): a cyan outline round their new places, and an arrow to each. Or (the block at the goal,\n    the cube, {block: number}): no arrows, but a number on each of these blocks, as in the guide\'s pictures times-1 to times-5."""\n'),
('    if go and still:\n        C.arrows(d, [C.way(b, state, go[1], faces, far, ox, oy, s) for b in sorted(go[0])], s)\n',
 '''    if go and still and len(go) == 2:
        C.arrows(d, [C.way(b, state, go[1], faces, far, ox, oy, s) for b in sorted(go[0])], s)
    elif go and still:
        for b, n in go[2].items():
            x, y = C.spot([t for t in state if t[3] == b], faces, far, ox, oy, s)
            r = 0.27 * s
            d.ellipse((x - r, y - r, x + r, y + r), fill="#ffffff", outline=C.INK, width=round(0.05 * s))
            d.text((x, y), str(n), font=font(round(s / SS * 0.38), True), fill=C.INK, anchor="mm")
'''),
('            elif cmd in ("follow", "way"):',
 '''            elif cmd == "times":           # times 2.1 = 1: how many loops from each place, as in the guide; it stops if our corner isn't at the 1
                step, _, ours = arg.partition(" = ")
                key = {"2.1": 1, "2.2": 2, "2.3": 3, "2.4": 4, "3": 5}.get(step) or stop("there are: times 2.1, 2.2, 2.3, 2.4, 3")
                there = {lies_at(sc["state"], C.G.AT[x]): n for x, n in C.G.times(key).items()}
                who = C.G.GO_HOME[key][0]
                if there.get(who) != int(ours):
                    stop(f"{who} is at number {there.get(who)}, not {ours}")
                sc["new"] = frozenset(b for b, n in there.items() if n)
                sc["go"] = (frozenset(b for b, n in there.items() if not n), sc["state"], there)
            elif cmd in ("follow", "way"):'''),
])
sub("check.py", [
("text All of them go on.\n", "text The numbers on the loop.\ntimes 2.4 = 2\nwait 1\ntext All of them go on.\n"),
('"no place": "outline place top left"', '"is at number": "hold orange\\ntimes 2.3 = 1", "there are: times": "times 5 = 1", "no place": "outline place top left"'),
])

sub("make.py", [("r = 0.27 * s\n", "r = 0.36 * s\n"), ("width=round(0.05 * s))\n", "width=round(0.06 * s))\n"), ("round(s / SS * 0.38), True", "round(s / SS * 0.52), True")])
LOOP="F R U F R' F2 U'"; TOP="R U R' F2 L F L' U' F"
sub("part1-story.txt", [
("text Three centres, one after the other, and then one short sequence.\n", "text Three centres, one after the other, and then the single corner.\n"),
("text One short sequence does most of the work: the loop.|First the yellow-green-red corner.\n",
 "text One short sequence does most of the work: the loop.|It brings a corner to its home gate. From there, one move takes it home.\nwait 0.5\ntext First the yellow-green-red corner.\n"),
("text The yellow-blue-red corner.\n", "text The yellow-blue-red corner. Here the loop itself brings it home.\n"),
("text One sequence, the top circle, moves just these three.|", "text Another sequence, the top loop, moves just these three.|"),
])
sub("part2-step1.txt", [
("text The single corner has the only small tiles that you see.|All other", "text The single corner lies in the middle, where the three faces meet.|It has the only small tiles that you see.\noutline single corner\nwait 0.5\ntext All other"),
("title Before you start\ntext\nshow solve\nwait 1\ntext Here is our mixed cube.\n",
 "title The story of step 1\ntext\nshow solve\nwait 1\ntext Here is our mixed cube.\ntext Four pieces go to their places, one after the other:|the white, the blue and the orange centre, and then the single corner.\noutline tile top white centre, front blue centre, right orange centre\nwait 1\n"),
("title Step 1.1: white\n", "title Step 1.1: the white centre\n"),
("title Step 1.2: blue\n", "title Step 1.2: the blue centre\n"),
("title Step 1.3: orange\n", "title Step 1.3: the orange centre\n"),
("text Orange doesn't turn? Turn green, until orange turns.\nwait 0.5\n",
 "text Orange doesn't turn? Turn green, until orange turns.\nwait 0.5\ntext The single corner is not in its place yet.|That is right: step 1.4 brings it.\noutline single corner\nwait 1\n"),
("title Step 1.4: the last moves\ntext The three centres are right.|Now only ten cubes are possible, and one of them is ready.\n",
 "title Step 1.4: the single corner\ntext The three centres are right.|Now the single corner goes to its place: on top, in front, on the right.\n"),
("text Ours isn't ready. Look where the single corner is.\n", "text Is it there already? Then the cube is ready. Ours is not.|Look where the single corner is.\n"),
("text These are the nine others. Find yours:|look first where the single corner is.\n", "text Then your cube is one of these nine. Find yours:|look first where the single corner is.\n"),
("text Only three small tiles in front, all at the single corner.|", "text The single corner is in its place: only three small tiles in front.|"),
("text It is ready. Skip steps 1.3 and 1.4.\n", "text These moves brought the single corner to its place too.|The cube is ready. Skip steps 1.3 and 1.4.\n"),
("text Ready too. Step 1 is finished.\n", "text The single corner is in its place, and the cube is ready.|Step 1 is finished.\n"),
])
sub("part3-loop.txt", [
("text It sends five corners on,", "text It sends five long corners on,"),
("text The two grey corners are not in the loop:|", "text Only two places are not in the loop:|"),
])
W=lambda name,body: open(name,"w",encoding="utf-8").write(body)
W("part4-step21.txt", f"""# Part 4, step 2.1: the yellow-green-red corner. Words: the page's. Commands: README.md.
voice Umbriel
card Step 2.1|The corner|yellow-green-red
show solve_hold
colour step1
text Step 2: the four corners with red go home, one after the other.
wait 0.5
card off
title Step 2.1: the yellow-green-red corner
text Orange is on top, white in front. It stays like this until the end.
during shadows left back bottom
text The first one: the yellow-green-red corner.|Its home is where these three centres meet: bottom back left.
goal 2.1 5 step2.1
text Look for it on your cube. Look at the left, the back and the bottom too.
outline yellow-green-red
wait 0.5
text The way home goes through the home gate: top front left.|The loop brings it there, and from there one move takes it home.
outline place top front left
wait 1

title Step 2.1.1: is it bottom front right?
text Two places are not in the loop. One is the home of this corner.|The other one is bottom front right.
outline place bottom front right
wait 1
text Is your corner there? Then another move takes it straight home.|You see it at the end of this film.
wait 0.5
text Ours is not there: it is bottom front left. So it is in the loop.
lies yellow-green-red: bottom front left
outline yellow-green-red
wait 0.5

title Step 2.1.2: bring it to the home gate
text The corner is at one of these five places. The number says|how many times to do the loop, until it is at the home gate.
times 2.1 = 1
wait 2.5
text Ours is at number 1. So one loop.
follow yellow-green-red: {LOOP}
speed 1
do {LOOP}
lies yellow-green-red: top front left
outline yellow-green-red
wait 0.5

title Step 2.1.3: bring it home
text Now it is top front left. This is the home gate.
wait 0.3
text Bring it home: seven turns.
follow yellow-green-red: U2 L U' F' L' U' F
wait 0.5
speed 1.2
do U2 L U' F' L' U' F
merge
same solve_step2.1
text The yellow-green-red corner is home.
outline yellow-green-red
wait 1.5

title Step 2.1.1: yes, it is bottom front right
text
show before orange F' U L F U L' U2
wait 1
text Is your corner bottom front right?|The loop doesn't come here, so it doesn't go through the home gate.
lies yellow-green-red: bottom front right
outline yellow-green-red
wait 1
text This move takes it straight home.
follow yellow-green-red: F' U L F U L' U2
wait 0.5
speed 1.2
do F' U L F U L' U2
lies yellow-green-red: bottom back left
text It is home. Step 2.1 is finished: go on with step 2.2.
outline yellow-green-red
wait 1.5
""")
W("part5-step22.txt", f"""# Part 5, step 2.2: the white-blue-red corner. Words: the page's. Commands: README.md.
voice Umbriel
card Step 2.2|The corner|white-blue-red
show solve_step2.1
colour step2.1
text Step 2.2: the white-blue-red corner.
wait 0.5
card off
title Step 2.2: the white-blue-red corner
text The yellow-green-red corner is home already.
during shadows left back bottom
text The goal: the white-blue-red corner is home.|The white, the blue and the red centre meet bottom front right.
goal 2.2 5 step2.2
text Look for it on your cube. Is it home already? Then go to step 2.3.
outline white-blue-red
wait 0.5
text Its home is not in the loop. It is the last one like that.|So if this corner is not home, it must be in the loop.
outline place bottom front right
wait 1
text Its home gate is bottom front left. The loop brings it there,|and from there one move takes it home.
outline place bottom front left
wait 1

title Step 2.2.1: bring it to the home gate
text The number says how many times to do the loop,|until the corner is at the home gate.
times 2.2 = 1
wait 2.5
text Ours is top back left, at number 1. So one loop.
lies white-blue-red: top back left
follow white-blue-red: {LOOP}
speed 1
do {LOOP}
lies white-blue-red: bottom front left
outline white-blue-red
wait 0.5

title Step 2.2.2: bring it home
text Now it is bottom front left. This is the home gate. Bring it home.
way white-blue-red: U F R U F' U2 R'
wait 0.5
text Easy to remember: it is the loop, only each letter is the next one.|F becomes U, U becomes R, and R becomes F.
wait 0.5
text Like this.
follow white-blue-red: U F R U F' U2 R'
speed 1.3
do U F R U F' U2 R'
merge
same solve_step2.2
text It is home. Step 2.2 is finished.
outline white-blue-red
wait 1.5
""")
W("part6-step23.txt", f"""# Part 6, step 2.3: the yellow-blue-red corner. Words: the page's. Commands: README.md.
voice Umbriel
card Step 2.3|The corner|yellow-blue-red
show solve_step2.2
colour step2.2
text Step 2.3: the yellow-blue-red corner. This is the easiest one.
wait 0.5
card off
title Step 2.3: the yellow-blue-red corner
text Two corners are home already. The loop doesn't move them.
during shadows left back bottom
text The goal: the yellow-blue-red corner is home.|The yellow, the blue and the red centre meet bottom back right.
goal 2.3 5 step2.3
text Is it home already? Then go to step 2.4.|Not home? Then it must be in the loop.
outline yellow-blue-red
wait 0.5
text Its home is in the loop too, the first one like that.|So it needs no home gate: the loop itself brings it home.
outline place bottom back right
wait 1
text The number says how many times to do the loop,|until the corner is home.
times 2.3 = 1
wait 2.5
text Ours is top front left, at number 1. So one loop.
lies yellow-blue-red: top front left
follow yellow-blue-red: {LOOP}
speed 1
do {LOOP}
merge
same solve_step2.3
text It is home.
outline yellow-blue-red
wait 1

title Step 2.3: more than one loop
text
show before orange {LOOP} {LOOP}
wait 1
text Is your corner at another place? Then you need more loops.
lies yellow-blue-red: bottom front left
outline yellow-blue-red
wait 1
text Here it is at number 2. So two loops.
times 2.3 = 2
wait 1.5
text The first loop.
follow yellow-blue-red: {LOOP}
speed 0.8
do {LOOP}
lies yellow-blue-red: top front left
text The second loop.
follow yellow-blue-red: {LOOP}
do {LOOP}
lies yellow-blue-red: bottom back right
text It is home. Step 2.3 is finished. Four loops are the most that you need.
outline yellow-blue-red
wait 1
text From now on, don't use the loop any more.|It would take this corner away from its home.
wait 1.5
""")
W("part7-step24.txt", f"""# Part 7, step 2.4: the white-green-red corner. Words: the page's. Commands: README.md.
voice Umbriel
card Step 2.4|The corner|white-green-red
show solve_step2.3
colour step2.3
text Step 2.4: the last corner of the bottom layer.
wait 0.5
card off
title Step 2.4: the white-green-red corner
text Three corners are home.
during shadows left back bottom
text The goal: the white-green-red corner is home.|The white, the green and the red centre meet bottom front left.
goal 2.4 5 step2.4
text Is it home already? Then go to step 3.|Not home? Then it must be on top, for the other three are home.
outline white-green-red
wait 0.5
text We can't use the loop any more: it would move this corner,|the yellow-blue-red one, and that is home.
outline yellow-blue-red
wait 0.5
text So we use another loop, the top loop.|It moves only the three long corners on top.
outline place top front left
way {{TOPS}}: {TOP}
wait 1
text The home gate is top back left. The top loop brings the corner there,|and from there one move takes it home.
outline place top back left
wait 1

title Step 2.4.1: bring it to the home gate
text The number says how many times to do the top loop,|until the corner is at the home gate.
times 2.4 = 1
wait 2.5
text Ours is top back right, at number 1. So one top loop: nine turns.
lies white-green-red: top back right
follow white-green-red: {TOP}
speed 1.2
do {TOP}
lies white-green-red: top back left
outline white-green-red
wait 0.5

title Step 2.4.2: bring it home
text Now it is top back left. This is the home gate.
way white-green-red: U L F2 R' F L' F2 R F' U'
wait 0.5
text Bring it home: ten turns.
follow white-green-red: U L F2 R' F L' F2 R F' U'
speed 1.3
do U L F2 R' F L' F2 R F' U'
merge
same solve_step2.4
text It is home, and the bottom layer is ready.
outline white-green-red
wait 1
text Step 2 is finished. Only three corners are left.
outline none
wait 1.5
""")
W("part8-step3.txt", f"""# Part 8, step 3: the top layer. Words: the page's. Commands: README.md.
voice Umbriel
card Step 3|The top layer
show solve_step2.4
colour step2
text Step 3: the top layer.
wait 0.5
card off
title Step 3: the top layer
text The bottom layer is ready. Hold the cube as before:|orange on top, white in front.
during shadows left back bottom
text The goal: the last three long corners are home, and the cube is solved.
goal 3 5 step3
text They come home together.|So look at one corner only: the white-green-orange one.
outline white-green-orange
wait 0.5
text Its home is top front left, and that is in the top loop.|So it needs no home gate: the top loop itself brings it home.
outline place top front left
wait 1
text The number says how many times to do the top loop,|until the corner is home.
times 3 = 1
wait 2.5
text Ours is top back left, at number 1. So one top loop.
lies white-green-orange: top back left
follow white-green-orange: {TOP}
speed 1.2
do {TOP}
lies white-green-orange: top front left
merge
text It is home, and with it the others. The cube is solved.
outline none
wait 1.5

title Step 3: two top loops
text
show before orange {TOP} {TOP}
wait 1
text Is your corner top back right? That is number 2: do the top loop twice.
lies white-green-orange: top back right
times 3 = 2
wait 1.5
text The first time.
follow white-green-orange: {TOP}
speed 0.8
do {TOP}
lies white-green-orange: top back left
text The second time.
follow white-green-orange: {TOP}
do {TOP}
lies white-green-orange: top front left
text Solved.
outline none
wait 1
text That is the whole way: the shape, the bottom layer, the top layer.|The written guide and the cheat sheet are in the description.
wait 2
""")
# the three corners that lie on top at 2.4
sys.path.insert(0,"."); import make as K
st=K.start("solve_step2.3")
tops=[K.lies_at(st,p) for p in ("top front left","top back left","top back right")]
sub("part7-step24.txt",[("outline place top front left\nway {TOPS}","way "+", ".join(tops))])
print(tops)
sub("part1-story.txt",[
("and the single corner is in front.|A pink outline means: look here. Grey means: it doesn't matter now.","and the single corner is in front.|Pink outline: look here. Grey: it doesn't matter now."),
("the loop.|It brings a corner to its home gate. From there, one move takes it home.","the loop. It brings a corner|to its home gate, and from there one move takes it home."),
])
sub("part2-step1.txt",[
("one after the other:|the white, the blue and the orange centre, and then the single corner.","one after the other:|three centres, and then the single corner."),
("The three centres are right.|Now the single corner goes to its place: on top, in front, on the right.","The three centres are right. Now the single corner goes|to its place: on top, in front, on the right."),
])
sub("part3-loop.txt",[("each to the next place.|Pink: where it is now. Light blue: where it goes. The arrow shows the way.","each to the next place, along its arrow.|Pink: where it is now. Light blue: where it goes.")])
sub("part4-step21.txt",[
("the home gate: top front left.|The loop brings it there, and from there one move takes it home.","the home gate: top front left. The loop|brings it there, and from there one move takes it home."),
("Is your corner bottom front right?|The loop doesn't come here, so it doesn't go through the home gate.","Is your corner bottom front right? The loop doesn't come here,|so it doesn't go through the home gate."),
])
sub("part7-step24.txt",[("Then go to step 3.|Not home? Then it must be on top, for the other three are home.","Then go to step 3. Not home?|Then it must be on top, for the other three are home.")])
sub("README.md",[
("**Status (1 January 2027):** V1 (#252). All eight silent drawn films are in Drive, `My-Videos-ai/Bandaged 3x3 2x1 Tiles/Temp, not for YouTube`, for Boaz to judge the story. No voice yet (after Gate 2); the realistic films are V2. Boaz's rules for a video: [`PRINCIPLES.md`](../../bandaged-5x5/video/PRINCIPLES.md) and `HOW-TO-MAKE-A-GUIDE.md`, sections 6 to 8.",
 "**Status (1 January 2027, evening):** V1 (#252), with the new story of the guide (b23ff5e5f): the home gate, the top loop, 2.1.1 straight home, the numbers on the loop, no turn of the whole cube in steps 2 and 3. The silent drawn films are in Drive, `My-Videos-ai/Bandaged 3x3 2x1 Tiles/Temp, not for YouTube`, for Boaz to judge the story. No voice yet (after Gate 2); the realistic films are V2. The rules for a video: `how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md` and `HOW-TO-MAKE-A-GUIDE.md`, sections 6 to 8."),
("| `text` with nothing |","| `times 2.1 = 1` | the guide's numbers on the cube: how many times to do the loop (`2.4`, `3`: the top loop) from each place, 0 in light blue. `= 1`: our corner is at number 1, or it stops |\n| `text` with nothing |"),
])
