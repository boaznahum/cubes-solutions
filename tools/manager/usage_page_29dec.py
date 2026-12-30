"""One-off: the usage report of 29 Dec 02:20-07:20 as a page with tables and bars.

The numbers are fixed, copied from the SessionsWatcher's report (tools/usage_report.py
makes new reports). Run: python3 tools/manager/usage_page_29dec.py OUT.html
"""
import sys

def table(head, rows, foot=None):
    tr=lambda r,t='td': '<tr>'+''.join(f'<{t}>{c}</{t}>' for c in r)+'</tr>'
    return '<div class="w"><table>'+tr(head,'th')+''.join(map(tr,rows))+(f'<tr class="t">'+''.join(f'<td>{c}</td>' for c in foot)+'</tr>' if foot else '')+'</table></div>'
def bar(name,val,pct): return f'<div class="row"><div class="l"><span>{name}</span><span>{val}</span></div><div class="bar" style="width:{pct}%"></div></div>'
H='''<!DOCTYPE html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Token use 29 Dec 07:20</title><style>
:root{color-scheme:light dark;--bg:#fcfcfb;--ink:#0b0b0b;--mu:#52514e;--ln:#e4e3df;--bar:#2a78d6}
@media (prefers-color-scheme:dark){:root{--bg:#1a1a19;--ink:#fff;--mu:#c3c2b7;--ln:#383835;--bar:#3987e5}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 system-ui,sans-serif}main{max-width:36rem;margin:0 auto;padding:1.25rem 1rem 2rem}
h1{font-size:1.1rem;margin:0}h2{font-size:1rem;margin:1.75rem 0 .5rem}p{color:var(--mu);margin:.25rem 0}.hero{font-size:2.4rem;font-weight:650;color:var(--ink);margin-top:.75rem}
.row{margin:.8rem 0}.l{display:flex;justify-content:space-between}.l span+span{color:var(--mu)}.bar{height:10px;background:var(--bar);border-radius:0 4px 4px 0;margin-top:.3rem}
.w{overflow-x:auto}table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums;font-size:.9rem}th,td{text-align:right;padding:.4rem 0 .4rem .5rem;border-bottom:1px solid var(--ln)}th:first-child,td:first-child{text-align:left;padding-left:0}th{color:var(--mu);font-weight:500}.t td{font-weight:650}
</style></head><body><main><h1>Token use</h1><p>29 Dec 02:20 to 07:20 (Asia/Jerusalem)</p><p class="hero">40.1 M tokens</p><p>est. $22.55 · 8 sessions</p>'''
H+='<h2>By cube</h2>'+bar('3x3','20.1 M · 50% · $12.15',50)+'<p>QA 9.9 (49%) · app 8.0 (40%) · guide 0.9 (5%) · video 1.3 (6%)</p>'+bar('Other','20.0 M · 50% · $10.40',50)+'<p>Infra 13.5 (67%) · Manager 4.6 (23%) · Video server 1.1 (6%) · SessionsWatcher 0.8 (4%)</p>'
h=['Job','M tokens','Est. $','Of cube','Of all']
H+='<h2>3x3</h2>'+table(h,[['QA','9.9','2.00','49%','25%'],['app','8.0','3.21','40%','20%'],['guide','0.9','2.76','5%','2%'],['video','1.3','4.18','6%','3%']],['Total','20.1','12.15','100%','50%'])
H+='<h2>Other</h2>'+table(h,[['Infra','13.5','7.96','67%','34%'],['Manager','4.6','1.02','23%','11%'],['Video server','1.1','0.00','6%','3%'],['SessionsWatcher','0.8','1.42','4%','2%']],['Total','20.0','10.40','100%','50%'])
H+='<h2>By job</h2>'+table(['Job','Sessions','M tokens','%','Est. $'],[['Infra',1,'13.5','34%','7.96'],['QA',1,'9.9','25%','2.00'],['app',1,'8.0','20%','3.21'],['Manager',1,'4.6','11%','1.02'],['video',1,'1.3','3%','4.18'],['Video server',1,'1.1','3%','0.00'],['guide',1,'0.9','2%','2.76'],['Other',1,'0.8','2%','1.42']],['Total',8,'40.1','100%','22.55'])
H+='<h2>All sessions</h2>'+table(['Session, started','M','%','Est. $','Wakes','/h','Lived'],[
['Cube infra, 28 Dec 21:12','13.5','34%','7.96',9,'1.8','10h 09m'],['3x3 QA, 29 Dec 00:07','9.9','25%','2.00',10,'2.0','7h 14m'],['3x3 app, 29 Dec 00:08','8.0','20%','3.21',7,'1.4','7h 13m'],['Cube manager, 28 Dec 21:10','4.6','11%','1.02',7,'1.4','10h 11m'],['3x3 video, 29 Dec 00:08','1.3','3%','4.18',2,'0.4','7h 13m'],['Video server at home','1.1','3%','0.00','?','?',''],['3x3 guide, 29 Dec 00:08','0.9','2%','2.76',2,'0.4','7h 13m'],['SessionsWatcher, 28 Dec 21:08','0.8','2%','1.42',3,'0.6','10h 12m']])
H+="<p>Wakes: the turns a session ended in the window. Per hour: of its own time in the window. Lived: the whole life of the session. The video server at home gives tokens only, so its cost is not in the dollar numbers. Cost is the system's estimate, not a bill. A turn still running in an older session is not in.</p></main></body></html>"
open(sys.argv[1],'w').write(H)
