exec(open('tools/bandaged-5x5/archive/comp.py').read())
W=[p for p in POSITIONS if kind(p)=="wing"]
vert={p for p in W if p[1]==-1}
bot={p for p in W if p[1]==-2}
t=(1,-2,2)
print("bottom target DF-right, buffer must be vertical-low")
for s in sorted(bot|vert):
    if s==t: continue
    reg = vert|{s,t}
    print(s, best("wing", s, t, reg, setups=["","d","d'","d2"],n=2))
print("vertical: all within vert")
t=(2,-1,2)
for s in sorted(vert):
    if s==t: continue
    print(s, best("wing", s, t, vert, setups=["","d","d'","d2","D","D'","D2"],n=3))
