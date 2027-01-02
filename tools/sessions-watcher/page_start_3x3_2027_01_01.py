"""One-time edit of tools/manager/sessions_page.py after the 3x3 team, infra and a new manager were started on 1 January 2027.
Already applied; kept as the record and as an example for the next start. Run from the repository root:

    python3 tools/sessions-watcher/page_start_3x3_2027_01_01.py
"""
import re
p='tools/manager/sessions_page.py'; s=open(p).read(); S='session_01YRgLp'
old=[]
a=s.index('    "3x3": [\n'); b=s.index('    ],\n',a)+7
cells=[('Started: finish all tonight.','ZZyBXC1wxDuk7WCpG','3x3 QA'),('Started.','bUDDfnTwNiLzEkPBf','3x3 guide'),
       ('Started.','YYNREjEqFyjy3zX7B','3x3 app'),('Started.','aUypomjopnZHijb1r','3x3 video')]
old=re.findall(r"'(session_\w+)'",s[a:b])
s=s[:a]+'    "3x3": [\n'+''.join(f"        ('work', {t!r}, {S+i!r}),\n" for t,i,_ in cells)+'    ],\n'+s[b:]
for name,text,sid in (('Manager','The manager. Write "next" in its chat for your queue.','bsPz4AqibcXk5y3jh'),('Shared code','Started: finish all tonight.','YcaB3Vj7JjuNynimj')):
    old.append(re.search(r"\('"+name+r"', .*'(session_\w+)'\),",s)[1])
    s=re.sub(r"\('"+name+r"', .*\),",lambda m:f"({name!r}, 'work', {text!r}, {S+sid!r}),",s,count=1)
names=['3x3 QA','3x3 guide','3x3 app','3x3 video','Cube manager','Shared code']
i=s.index('OLD = [\n')+8
s=s[:i]+''.join(f'    ({n!r}, "1 January.", {o!r}),\n' for n,o in zip(names,old) if f'"{o}"' not in s[i:] and f"'{o}'" not in s[i:])+s[i:]
s=re.sub(r'\n    \("Questions waiting for you",.*\),',f'\n    ("Your queue", "Write \\\\"next\\\\" in the manager\'s chat.", CHAT + "{S}bsPz4AqibcXk5y3jh"),',s)
open(p,'w').write(s)
