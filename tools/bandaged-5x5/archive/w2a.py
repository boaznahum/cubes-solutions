exec(open('tools/bandaged-5x5/archive/comp.py').read())
W=[p for p in POSITIONS if kind(p)=="wing"]
lowreg={p for p in W if p[1]<0}
t=(1,2,2)
for s in [(-1,-2,2),(1,-2,2),(2,-1,2),(-2,-1,2),(1,2,-2),(-1,2,2),(2,2,1),(2,2,-1),(-1,2,-2),(-2,2,1),(-2,2,-1)]:
    reg = lowreg|{s,t}
    print(s, best("wing", s, t, reg, setups=[""]))
