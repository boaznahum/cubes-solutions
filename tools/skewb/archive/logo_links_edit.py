"""The edit of 2 January 2027 to the Skewb guide: logo, link lines, photo size, table (#215 #313 #219). Done once; kept as a record.
Ran from the repository root:  python3 tools/skewb/archive/logo_links_edit.py"""
import re
G='guides/skewb/'
def sub(path, pairs):
    t=open(path).read()
    for a,b in pairs:
        assert t.count(a)==1,(path,a,t.count(a)); t=t.replace(a,b)
    open(path,'w').write(t)
sub(G+'figures.py',[('''    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
''','''    def text(self, x, y, s, size=16, bold=False, cls="ink", anchor="middle"):
        if not BW and TAG == 15:                           # a picture of the page (the cheat sheets have big words already)
            size = max(size, -(-17 * self.w // 560))       # on a phone no word is smaller than "front" in hold.svg (#313)
''')])
L=lambda c,s,t:f'<a href="../../apps/skewb/#ready={c}&amp;step={s}">▶ {t}, in the app</a>'
S=lambda *l:' <span class="inapp">'+' '.join(l)+'</span></figcaption>'
def cap(text,*l): return (text+'</figcaption>', text+S(*l))
sub(G+'index.html',[
 ('<div class="crumb"><a href="../">','<div class="crumb"><img class="logo" src="../assets/logo/logo-round-96.png" width="28" height="28" alt=""><a href="../">'),
 ('<script src="../assets/zoom.js" defer></script>\n','<script src="../assets/zoom.js" defer></script>\n<script src="../assets/logo.js" defer></script>\n'),
 ('img/photo-hold.png" style="max-width:320px','img/photo-hold.png" style="max-width:250px'),
 ('  <table>\n    <tr><th>Step','  <table class="tight">\n    <tr><th>Step'),
 cap('Here white then faces the front: twist it next.',L('c05','1.3','On top at the front left'),L('c07','1.3','On top at the back right')),
 cap('half round, Right up, half round.',L('c05','1.2','At the bottom back left')),
 cap('you see white arrive. The corners done stay.',L('c07','1.1','White facing the front'),L('c05','1.1','White facing the right')),
 cap('facing the same way (outlined in orange) on the right.',L('c05','2.1','No yellow on top')),
 cap('yellow facing the front (outlined in orange).',L('c04','2.1','Two with yellow on top')),
 cap('goes from the back to the top.',L('c03','3.1','The yellow centre')),
 cap('has the colour of the front: do the moves at once.',L('c04','4.1','One matches')),
 cap('turn half round first, then do the moves.',L('c01','4.1','One matches, with the half turn')),
 cap('Go on with the case above.',L('c02','4.1','None match')),
])
sub(G+'cheat-sheet.html',[('<h1>Skewb cheat sheet</h1>','<div class="title"><img class="logo" src="../assets/logo/logo-round-96.png" width="30" height="30" alt=""><h1>Skewb cheat sheet</h1></div>'),
 ('</body>','<script src="../assets/logo.js" defer></script>\n</body>')])
sub(G+'bw_sheet.py',[('    rep("<h1>Skewb cheat sheet</h1>"','    rep("logo-round-96.png", "logo-round-gray-96.png")\n    rep("<h1>Skewb cheat sheet</h1>"')])
