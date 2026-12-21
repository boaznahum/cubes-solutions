import sys, pickle
sys.path.insert(0,'guides/bandaged-5x5')
import model as M, figures as F
F.OUT='tools/bandaged-5x5/archive/help3'
st2,st3=pickle.load(open('tools/bandaged-5x5/archive/design/now_state.pkl','rb'))
CENT={p for p in M.POSITIONS if M.kind(p)=='centre'}
TOPFR={p for p in M.POSITIONS if p[1]==2 and M.kind(p) in ('corner','midge')}
NOW=TOPFR|{F.PARTNER[p] for p in TOPFR if p in F.PARTNER}|CENT
POS={'U':(1,0),'L':(0,1),'F':(1,1),'R':(2,1),'B':(3,1),'D':(1,2)}
NAME={'U':'yellow','D':'white','F':'blue','B':'green','R':'red','L':'orange'}
def net(f, st, x0, y0, show, c=17, gap=7):
    loc=M.where(st)
    for face,(i,j) in POS.items():
        fx, fy = x0+i*(5*c+gap), y0+j*(5*c+gap)
        f.p.append(f'<rect x="{fx-2}" y="{fy-2}" width="{5*c+4}" height="{5*c+4}" rx="3" class="body"/>')
        cell={}
        for r in range(1,6):
            for col in range(1,6):
                p,n=M.grid_sticker(face,r,col); cell[p]=(fx+(col-1)*c, fy+(r-1)*c)
        tiles=F.bar_tiles(st, M.NORMAL[face]); inbar={s for t in tiles for s in t}
        def fill(slot):
            hp=M.STICKERS[st[slot]][0]
            return F.HEX[M.FACE_OF[M.STICKERS[st[slot]][1]]] if hp in show else F.HEX['grey']
        for a,b in tiles:
            (xa,ya),(xb,yb)=cell[M.STICKERS[a][0]],cell[M.STICKERS[b][0]]
            x,y=min(xa,xb),min(ya,yb); w=abs(xa-xb)+c; h=abs(ya-yb)+c
            f.p.append(f'<rect x="{x+1.5:.1f}" y="{y+1.5:.1f}" width="{w-3:.1f}" height="{h-3:.1f}" rx="2" fill="{fill(a)}" class="ln" stroke-width="1"/>')
            f.p.append(f'<rect x="{x+0.5:.1f}" y="{y+0.5:.1f}" width="{w-1:.1f}" height="{h-1:.1f}" rx="3" fill="none" class="track" stroke-width="2.2"/>')
        for p,(x,y) in cell.items():
            i_=M.SIDX[(p,M.NORMAL[face])]
            if i_ in inbar: continue
            f.p.append(f'<rect x="{x+2:.1f}" y="{y+2:.1f}" width="{c-4}" height="{c-4}" rx="2" fill="{fill(i_)}" class="ln" stroke-width="1"/>')
        f.text(fx+2.5*c, fy+5*c+gap+9 if face in ('L','R','B') and False else fy-6, '', 11)
W=4*(5*17+7)+20
H=2*(3*(5*17+7)+40)+10
f=F.Fig(W,H,"Two unfolded cubes, yellow face on top, then orange, blue, red, green in a row, white below blue. Top: now, after step 2: only the yellow layer of the 3x3 and the centres in colour. Bottom: the goal of step 3: on every face the 4 corners, the 4 edge middles and the centre in its colour; the long tiles (orange outline) still next to yellow.")
f.text(W/2,22,'Now: end of step 2',16,True)
net(f, st2, 14, 36, NOW)
y2=36+3*(5*17+7)+30
f.text(W/2,y2-12+0,'Goal of step 3: every face like a solved 3x3',16,True)
net(f, st3, 14, y2+2, F.FRAME)
f.save('nets.svg')
print(W,H)
