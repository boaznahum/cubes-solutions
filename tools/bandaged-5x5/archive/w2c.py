exec(open('tools/bandaged-5x5/archive/comp.py').read())
W=[p for p in POSITIONS if kind(p)=="wing"]
vert={p for p in W if p[1]==-1}
bot={p for p in W if p[1]==-2}
t=(2,-1,2)
print("2b: vertical target FR-low, buffer bottom")
for s in sorted(bot|vert):
    if s==t: continue
    print(s, best("wing", s, t, bot|{s,t}, setups=["","D","D'","D2"],n=2))
t=(1,-2,2)
print("2c: bottom only")
for s in sorted(bot):
    if s==t: continue
    print(s, best("wing", s, t, bot, setups=["","D","D'","D2"],n=2))
