"""Changed the Five Axis 5x5 guide's figures.py to purple movement arrows with a white edge (commit 38648314); takes the drawing of the arrow from purple_arrows_guides.py. Ran once, as that one.
The finished realistic pictures: tools/shengshou-five-axis-5x5/purple_arrows.py.
    python3 tools/cube-infra/purple_arrows_5x5.py      # from the root of an old checkout"""
import os, re  # noqa: E401
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'purple_arrows_guides.py'), encoding='utf-8').read()
MARK=re.search(r"MARK='''\n\n(.*?)'''\nsub\('shengshou-3",src,re.S).group(1)
f='guides/shengshou-five-axis-5x5/figures.py'; s=open(f,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a[:80]); s=s.replace(a,b)
r('GREY = "#c9c7c0"\n','GREY = "#c9c7c0"\nPURPLE, HALO = "#8f35e6", "#ffffff"   # movement arrows: purple with a white edge, as in the apps\n')
r("def _path_arrow(",MARK+"\n\ndef _path_arrow(")
s=s.replace("orange_arrow(","piece_arrow(").replace('"""Orange arrows on a picture','"""Purple arrows on a picture')
r("""    if not BW and not dotted:                     # colour: the piece you want, orange on a dark halo
        f.p.append(f'<path d="{d}" fill="none" stroke="{BODY}" stroke-width="7.5" stroke-linecap="round"/>')
        f.p.append(f'<path d="{d}" fill="none" stroke="#f08a24" stroke-width="4.5" stroke-linecap="round" '
                   f'marker-end="url(#ah)"/>')
        return
""","""    if not BW and not dotted:                     # colour: the piece you want
        two_lines(f, d, 4.5, "ah")
        return
""")
r("""    if not BW:                                    # colour: store pieces, dark dotted on a white halo
        if not any('id="ao"' in q for q in f.p):
            f.p.append('<defs><marker id="ao" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="4" '
                       'markerHeight="4" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#222"/></marker></defs>')
        f.p.append(f'<path d="{d}" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round"/>')
        f.p.append(f'<path d="{d}" fill="none" stroke="#222" stroke-width="4" stroke-dasharray="0.1 7" '
                   f'stroke-linecap="round" marker-end="url(#ao)"/>')
        return
""","""    if not BW:                                    # colour: store pieces, dotted
        if not any('id="ao"' in q for q in f.p):
            f.p.append(tips("ao", 16))
        two_lines(f, d, 4, "ao", dash=' stroke-dasharray="0.1 7"')
        return
""")
r('''a dark dashed arrow on a white halo (black in black-and-white)."""
    if not any(\'id="ao"\' in q for q in f.p):''','''a dashed arrow (dotted black in black-and-white)."""
    if not BW and not any('id="ao"' in q for q in f.p):
        f.p.append(tips("ao", 14))
    elif not any('id="ao"' in q for q in f.p):''')
r("""x1 - ux * 12, y1 - uy * 12
""","""x1 - ux * 12, y1 - uy * 12
    if not BW:
        two_lines(f, f"M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}", 3.5, "ao", dash=' stroke-dasharray="7 5"', cap="butt")
        return
""")
i=s.index("    dash = 'stroke-dasharray=\"0.1 6\""); j=s.index("def piece_arrow(",i)
s=s[:i]+"""    f.p.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="#222" stroke-width="3.5" '
               'stroke-dasharray="0.1 6" stroke-linecap="round" marker-end="url(#ao)"/>')      # dotted, unlike the dashed one in


"""+s[j:]
r("""    head = "#000" if BW else "#f08a24"
    if not any('id="ah"' in q for q in f.p):
""","""    head = "#000"
    if not BW and not any('id="ah"' in q for q in f.p):
        f.p.append(tips("ah", 18.4, "ah2"))
    elif not any('id="ah"' in q for q in f.p):
""")
i=s.index("""    f.p.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{BODY}" '
               f'stroke-width="7" """); j=s.index("\n\n\nFLAT_BULGE",i)
s=s[:i]+'''    two_lines(f, f"M{x0:.1f},{y0:.1f} L{x1:.1f},{y1:.1f}", 4, "ah", "ah2" if both else None)'''+s[j:]
open(f,'w',encoding='utf-8').write(s)
