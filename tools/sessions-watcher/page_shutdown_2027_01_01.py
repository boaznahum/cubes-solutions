"""One-time edit of tools/manager/sessions_page.py after the shut-down of all teams on 1 January 2027: rows to Archived,
replaced sessions to OLD. Already applied; kept as the record and as an example for the next shut-down.

    cd tools/manager && python3 ../sessions-watcher/page_shutdown_2027_01_01.py
"""
import re
p='sessions_page.py'; s=open(p).read()
S='session_01YRgLp'
def cell(state,text,sid,url=None):
    t=(state,text,S+sid) if sid else (state,text,'')
    return t if url is None else t+(url,)
def block(name, cells):
    out=f'    "{name}": [\n'
    for st,text,sid,*u in cells:
        out+=f'        ({st!r}, {text!r}, {sid!r}'+(f', SITE + {u[0]!r}' if u else '')+'),\n'
    return out+'    ],\n'
def repl(name, cells):
    global s
    a=s.index(f'    "{name}": [\n'); b=s.index('    ],\n',a)+7
    s=s[:a]+block(name,cells)+s[b:]
repl('3x3',[cell('archived','Shut down. App 1.41 is live; 1.42 (Moves list, arrows) is not on main and needs a full test.','bD7cvPoDFkRN3GK8B'),
 cell('archived','Shut down. Done, all on main.','akjsH54qFHYiQzAkR'),
 cell('archived','Shut down. The 1.42 work is committed, half done.','crL1yDjfq5XQB2v8m'),
 cell('archived','Shut down. The videos can be uploaded from For YouTube.','cSxqqT53kBRfWFyoS')])
s=s.replace('("wait", "You approved the logo in videos; only new videos get it.", "session_01YRgLpYL41LUCwm6tWg2kxS")','("archived", "Shut down.", "session_01YRgLpYL41LUCwm6tWg2kxS")')
repl('Polaris',[cell('archived','Shut down. Asks: how to send the star clip, through your computer or as a smaller file?','cfe64aYHWc8fkQtoy'),
 cell('archived','Shut down. Your review of the open items, any time.','ZQvTyx2c8ZDbo1DTr','guides/polaris-cube/'),
 cell('archived','Shut down.','Z5zviQ7jM1y2sYG2r','apps/polaris-cube/'),
 cell('archived','Shut down.','a8NajzTKMLX7W7fgf')])
a=s.index('ROWS = {\n')+len('ROWS = {\n')
s=s[:a]+block('Bandaged 3x3 2x1 Tiles',[cell('archived','Shut down.','c9AmKmPqfr5fGPVYC'),
 cell('archived','Shut down. The guide is live.','ZoBvLyNms6idjkvvi'),
 cell('archived','Shut down. App 0.7 is live.','YYP9zAResXm4pfiox'),
 cell('archived','Shut down. Eight films in Drive wait for your review (#252).','bE3BE4o2u6yNRAFWT')])+s[a:]
def other(name,state,text,sid):
    global s
    s,n=re.subn(r'\n    \([\'"]'+re.escape(name)+r'[\'"], .*\),',lambda m:f'\n    ({name!r}, {state!r}, {text!r}, {S+sid!r}),',s,count=1); assert n==1,name
other('Manager','archived','Shut down on your word, with all its teams. Say “start the manager” to the SessionsWatcher.','chH4D31L1PUdXnt6Z')
other('SessionsWatcher','wait','Makes this page. No timers.','bjL45Pn46JaxfxZiM')
other('Home computer','wait','Open, nothing asked of it.','bKV71d4GnZf6phYaJ')
other('Shared code','archived','Shut down. Published 2x2 1.31, Skewb 1.31 and bandaged 2.36 for your review.','a3nkcvXXHL6YuQfDF')
other('Google Photos','archived','No Google Photos connector was found.','Yme8ednsZw5xwpSL8')
other('Usage report','archived','Made your usage report again.','cXzT3zpL81sp6bzAr')
a=s.index('OLD = [\n')+8
s=s[:a]+''.join(f'    ({t!r}, "1 January.", {S+i!r}),\n' for t,i in [('3x3 QA','aRTVnYXaxeZYJJTSN'),('3x3 app','ZtB4rHHy4MhQmRa1z'),('Polaris QA','ZPa7NpfJAZRyzACmX'),('Polaris guide','YYz8FBnYUb6cQfpvK'),('Polaris app','cjta4KCDRYGvagtxQ'),('Polaris video','bXtUVKSBLpDTEqQFq'),('video-creation-hw-server','cNrnYz4zqYj4cdmkz')])+s[a:]
a=s.index('    ("Your queue",'); b=s.index('\n',a)
s=s[:a]+'    ("Questions waiting for you", "2e, 2j, 2u and 2w are queued. Say “start the manager” to the SessionsWatcher when you want them.", CHAT + "session_01YRgLpbjL45Pn46JaxfxZiM"),'+s[b:]
open(p,'w').write(s)
