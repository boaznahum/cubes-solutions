"""Finds the sequences of PARTS in model.py: for each cube on which blue or orange gets stuck in step 1, and for the ten endings,
the shortest one to ready (and to the goal of that part).   python3 -B tools/bandaged-3x3-tiles/parts_sequences.py"""
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import human_step1 as H
M=H.M;T=H.table
W,B,O="white arm to red","blue arm to yellow","orange arm to green"
have=lambda *g:{s for s in T if all(T[s][n] for n in g)}
def reach(s,sides):
    out,l={s},[s]
    for x in l:
        for m,t in H.near[x]:
            if m[0] in sides and t not in out: out.add(t);l.append(t)
    return out
def best(s,want):
    d=H.distance(want);w=[]
    while d[s]:
        m,s=min(((m,t) for m,t in H.near[s] if d[t]==d[s]-1),key=lambda x:("2" in x[0],x[0]))
        w.append(m)
    return " ".join(w),T[s]
for nm,first,keep,sides in(("blue",B,(W,),"FRB"),("orange",O,(W,B),"RB")):
    st,want=have(*keep),have(first,*keep)
    left={s for s in st if not reach(s,sides)&want}
    print(nm)
    while left:
        g=reach(next(iter(left)),sides);left-=g
        s=min(g,key=lambda s:(H.distance(want)[s],H.d[s]))
        print("  group",len(g),"way in",M.free(H.shapes[s]),"| goal:",best(s,want)[0],"| ready:",best(s,{H.R.HOME})[0])
print("endings")
for s in sorted(have(W,B,O),key=H.d.get): print("  ",best(s,{H.R.HOME})[0])
print("blue already by F alone etc:",sum(bool(reach(s,"F")&have(W,B)) for s in have(W)))
