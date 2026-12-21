from boaz import *
fr=pickle.load(open('frame_tp.pkl','rb'))
used,rest=pipeline(STATE, fr)
allm=fr+[x for u in used for x in u.split()]+[x for r in rest for x in r]
fin=m.run(' '.join(allm), STATE, m.BARS, check=True)
ok=all(m.STICKERS[fin[i]][1]==m.STICKERS[i][1] for i in range(m.NS))
print('frame',len(fr),'shape',sum(len(u.split()) for u in used),'rest',sum(len(r) for r in rest),'total',len(allm),'solved-looking',ok)
pickle.dump((fr,used,rest),open('boaz_solution2.pkl','wb'))
