"""The plan of the roles, for Boaz (skill "manager", how-to-create-a-cube/HOW-TO-MAKE-A-GUIDE.md, "The sessions of a cube"): python3 tools/sessions/roles.py OUT.svg"""
import sys

W,H=1400,1180; o=[]
def box(x,y,w,h,t,ls,f,e,ink="#1a1a2e",dash=""):
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{f}" stroke="{e}" stroke-width="3" {dash}/>')
    o.append(f'<text x="{x+w/2}" y="{y+38}" font-size="27" font-weight="700" fill="{ink}" text-anchor="middle">{t}</text>')
    for i,l in enumerate(ls): o.append(f'<text x="{x+w/2}" y="{y+72+i*28}" font-size="22" fill="{ink}" text-anchor="middle">{l}</text>')
def arrow(x1,y1,x2,y2,c="#334"): o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="4" marker-end="url(#a)"/>')
def head(y,t): o.append(f'<text x="40" y="{y}" font-size="30" font-weight="700" fill="#1f3a5f">{t}</text>')
head(50,"1. What a role is")
box(40,75,1320,60,"Role id, for example 3x3-qa",[], "#1f3a5f","#1f3a5f","#fff")
for i,(t,l) in enumerate((("Session",["who has the role now:","working, or ready to end"]),("Memory",["what is in work, what waits,","how to test, what Boaz said"]),("Work",["its own branch,","always the same one"]),("Talks",["all its inboxes,","one listener for all"]))):
    x=40+i*335; arrow(x+157,135,x+157,170); box(x,175,315,130,t,l,"#cfe3ff","#1f5fbf")
head(375,"2. End the sessions of a cube")
S=[("You",["/manager in my chat:","End the 3x3"],"#1f3a5f","#fff"),("Manager",["tells all its sessions:","prepare to shut down"],"#cfe3ff",None),("Each session",["stops, commits, pushes to","its role, writes its memory"],"#d9f2d9",None),("Manager",["checks all, calls you;","after your go it ends them"],"#cfe3ff",None)]
def row(y,S):
    for i,(t,l,f,k) in enumerate(S):
        x=40+i*340; box(x,y,300,130,t,l,f,"#1f5fbf" if f!="#d9f2d9" else "#2e8b40",k or "#1a1a2e")
        if i<3: arrow(x+300,y+65,x+335,y+65)
row(400,S)
head(605,"3. Start them again")
row(630,[("Manager",["opens QA, App, Guide and","Video, gives you the links"],"#cfe3ff",None),("Each session",["is told only its role:","You are the 3x3 QA"],"#d9f2d9",None),("The session",["gets its memory, its work","and its talks, and listens"],"#d9f2d9",None),("The session",["reports: who I am, what","was in work, what is next"],"#d9f2d9",None)])
o.append('<text x="40" y="800" font-size="22" fill="#445">One session alone: open it and write /manager; it asks which cube and which job. After /clear: write "go on".</text>')
head(870,"4. Safety")
for i,l in enumerate(("Never two sessions with one role: the second one is refused, and asks you.","One session, one role. Work that is not committed: it refuses to end.","Sessions are closed only after your go.")):
    o.append(f'<circle cx="55" cy="{903+i*40}" r="7" fill="#2e8b40"/><text x="80" y="{911+i*40}" font-size="24" fill="#1a1a2e">{l}</text>')
head(1060,"The roles")
o.append('<text x="40" y="1100" font-size="24" fill="#1a1a2e">3x3, bandaged, skewb, polaris: each with -qa, -app, -guide, -video</text><text x="40" y="1136" font-size="24" fill="#1a1a2e">and manager, infra (shared app code), cloud (reserve), hw (computer at home)</text>')
open(sys.argv[1], 'w', encoding='utf-8').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Arial, sans-serif"><defs><marker id="a" markerWidth="5" markerHeight="5" refX="3.5" refY="2.5" orient="auto"><path d="M0,0 L5,2.5 L0,5 z" fill="#334"/></marker></defs><rect width="{W}" height="{H}" fill="#fff"/>{"".join(o)}</svg>')
