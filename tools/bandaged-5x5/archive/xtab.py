import sys, pickle; sys.path.insert(0, '.')
exec(open('tools/bandaged-5x5/archive/cyc.py').read().split("for name, seq")[0])
res=pickle.load(open('tools/bandaged-5x5/archive/tools.pkl','rb'))
import collections
def scyc(seq, kd):
    # follow sticker on the face of interest: return list of sticker cycles
    return cycles(seq)
target = sys.argv[1]; kd=sys.argv[2]
tab=collections.defaultdict(list)
for seq in res[kd]:
    for c in cycles(seq):
        parts=c.split(" -> ")
        if target in parts:
            i=parts.index(target)
            src=parts[i-1]; buf=parts[(i+1)%3]
            tab[src].append((buf,seq))
for src in sorted(tab):
    opts=sorted(tab[src], key=lambda t:(t[0][0]=='U', len(t[1].split())))
    print(src, len(opts), opts[:3])
