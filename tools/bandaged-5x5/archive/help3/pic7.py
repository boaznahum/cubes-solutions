import sys, pickle
sys.path.insert(0,'guides/bandaged-5x5')
import model as M, figures as F
F.OUT='tools/bandaged-5x5/archive/help3'
st2,st3=pickle.load(open('tools/bandaged-5x5/archive/design/now_state.pkl','rb'))
PART=F.PARTNER
CENT={p for p in M.POSITIONS if M.kind(p)=='centre'}
TOPFR={p for p in M.POSITIONS if p[1]==2 and M.kind(p) in ('corner','midge')}
NOW=TOPFR|{PART[p] for p in TOPFR if p in PART}|CENT
GOAL3=F.FRAME
def draw(f, st, cx, show, title):
    f.text(cx, 22, title, 15, True)
    s, c, top = 15, 15, 34
    oy=top+5*s
    F.cube(f, st, cx, oy, s, show=lambda hp: hp in show, bar_line=True)
    F.bottom(f, st, cx-2.5*c, oy+5*s+22, c, show=lambda hp: hp in show)
w,h=420,312
f=F.Fig(w,h,"Left, now (after step 2): the yellow layer of the 3x3 in colour, the 8 other long tiles up next to yellow (outlined, grey: their face doesn't matter yet), the centres; the rest grey. Right, the goal of step 3: the whole 3x3 in colour (corners, edge middles, centres on every face), the long tiles still up.")
draw(f, st2, 105, NOW, 'Now (after step 2)')
draw(f, st3, w-105, GOAL3, 'Goal of step 3')
f.save('state3.svg')
