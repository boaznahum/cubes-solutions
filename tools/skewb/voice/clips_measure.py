# Measures every clip of the Skewb app: missing or left over, loudness, silence at the end, pauses, speed.   python3 tools/skewb/voice/clips_measure.py   (from the top folder)
import json,subprocess,hashlib,os,re,sys
import numpy as np
b='apps/skewb/voice/'; out={}
for lang,d in(('en',b),('he',b+'he/')):
    ix=json.load(open(d+'index.json')); files=set(os.listdir(d)); rows=[]
    print(lang,'sentences',len(ix),'different files',len(set(ix.values())),'missing',[v for v in ix.values() if v not in files],'left over',len([f for f in files if f.endswith('.m4a')])-len(set(ix.values())))
    for t,f in ix.items():
        raw=subprocess.run(['ffmpeg','-v','error','-i',d+f,'-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout
        a=np.frombuffer(raw,'f4'); fr=np.sqrt(np.mean(a[:len(a)//320*320].reshape(-1,320)**2,1)); loud=fr>0.01
        s=np.argmax(loud)*.02; e=(len(fr)-np.argmax(loud[::-1]))*.02
        gap=mx=0
        for x in loud[np.argmax(loud):len(fr)-np.argmax(loud[::-1])]:
            gap=0 if x else gap+1; mx=max(mx,gap)
        rows.append((t,len(a)/16000,s,len(a)/16000-e,mx*.02,20*np.log10(np.sqrt(np.mean(a**2))+1e-9),float(abs(a).max())))
    out[lang]={r[0]:r for r in rows}
    v=[r[5] for r in rows]; print(' loudness dB',round(min(v),1),round(max(v),1),'peak',max(r[6] for r in rows),'tail s min',round(min(r[3] for r in rows),2),'longest pause',round(max(r[4] for r in rows),2),'total s',round(sum(r[1] for r in rows)))
    sp=sorted((len(re.sub(r'\W','',r[0]))/(r[1]-r[2]-r[3]),r[0]) for r in rows) if lang=='en' else []
    print(' slowest',sp[:3],'fastest',sp[-4:])
print('same sentences', set(out['en'])==set(out['he']), len(out['en']))
r=sorted((out['he'][t][1]/out['en'][t][1],t,round(out['en'][t][1],1),round(out['he'][t][1],1)) for t in out['en'] if t in out['he'])
print('Hebrew : English length'); [print('  %.2f %s %s %s'%x) for x in r[:4]+r[-4:]]
