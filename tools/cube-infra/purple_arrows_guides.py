"""Changed the figures.py of four guides to purple movement arrows with a white edge (commit 38648314): Mefferts Pocket Cube, Centre Orientation, 3x3 Octahedron, ShengShou 3-Layer. The Five Axis 5x5: purple_arrows_5x5.py.
It ran once, on the files before that commit; on newer ones it stops at the first text that it doesn't find. Kept as an example for other guides.
    python3 tools/cube-infra/purple_arrows_guides.py      # from the root of such an old checkout"""
import re
def sub(g, pairs):
    f=f'guides/{g}/figures.py'; s=open(f,encoding='utf-8').read()
    for a,b in pairs:
        assert s.count(a)==1,(g,s.count(a),a[:80]); s=s.replace(a,b)
    open(f,'w',encoding='utf-8').write(s)
P="PURPLE, HALO = \"#8f35e6\", \"#ffffff\"   # movement arrows: purple with a white edge, as in the apps\n"
sub('mefferts-pocket-cube',[
 ('GREY = "#bdbab2"', P+'GREY = "#bdbab2"'),
 ("""    f.p.append(f'<path d="{d}" class="arrow" stroke-width="8" fill="none" stroke-linecap="round"/>')
    (ax, ay)""","    (ax, ay)"),
 ("""    f.p.append(f'<path d="M{bx + ux * 4:.1f},{by + uy * 4:.1f} L{bx - ux * 18 - uy * w:.1f},{by - uy * 18 + ux * w:.1f} '
               f'L{bx - ux * 18 + uy * w:.1f},{by - uy * 18 - ux * w:.1f} Z" class="head"/>')
""","""    head = (f'M{bx + ux * 4:.1f},{by + uy * 4:.1f} L{bx - ux * 18 - uy * w:.1f},{by - uy * 18 + ux * w:.1f} '
            f'L{bx - ux * 18 + uy * w:.1f},{by - uy * 18 - ux * w:.1f} Z')
    f.p.append(f'<path d="{head}" fill="{HALO}" stroke="{HALO}" stroke-width="5" stroke-linejoin="round"/>')
    for col, wide in ((HALO, 13), (PURPLE, 8)):
        f.p.append(f'<path d="{d}" stroke="{col}" stroke-width="{wide}" fill="none" stroke-linecap="round"/>')
    f.p.append(f'<path d="{head}" fill="{PURPLE}"/>')
""")])
sub('centre-orientation',[
 ('COL = {"W": "#f4f4f0", "R"', P+'COL = {"W": "#f4f4f0", "R"'),
 ("""        f.p.append(f'<path d="M{ax:.0f},{ay:.0f} L{bx:.0f},{by:.0f}" class="ln" stroke-width="5" '
                   'marker-end="url(#hd)"/>')
""","""        for col, wide, tip in ((HALO, 10, "hw"), (PURPLE, 5, "hd")):
            f.p.append(f'<path d="M{ax:.0f},{ay:.0f} L{bx:.0f},{by:.0f}" stroke="{col}" stroke-width="{wide}" '
                       f'stroke-linecap="round" marker-end="url(#{tip})"/>')
"""),
 ("""    f.p.insert(0, '<defs><marker id="hd" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="3.2" markerHeight="3.2" '
                  'orient="auto"><path d="M0,0 L10,5 L0,10 z" class="ink"/></marker></defs>')
""","""    tip = ('<marker id="{}" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="18" markerHeight="18" '
           'markerUnits="userSpaceOnUse" overflow="visible" orient="auto"><path d="M0,0 L10,5 L0,10 z" {}/></marker>')
    f.p.insert(0, "<defs>" + tip.format("hd", f'fill="{PURPLE}"')
               + tip.format("hw", f'fill="{HALO}" stroke="{HALO}" stroke-width="2.8" stroke-linejoin="round"') + "</defs>")
""")])
s=open('guides/3x3-octahedron/figures.py',encoding='utf-8').read()
s=s.replace('GREY = "#cfcec8"\n','GREY = "#cfcec8"\n'+P.replace('PURPLE, HALO','MOVE, HALO'),1)
a="""        self.f.add(f'<path d="{d}" class="arrow" stroke-width="5" marker-end="url(#ah)"/>')
"""; assert s.count(a)==1
s=s.replace(a,"""        (ax, ay), (bx, by) = pts[-6], pts[-1]
        n = math.hypot(bx - ax, by - ay)
        ux, uy = (bx - ax) / n, (by - ay) / n
        tip = (bx + ux * 10, by + uy * 10)
        head = "M%.1f,%.1f L%.1f,%.1f L%.1f,%.1f Z" % (*tip, bx - ux * 8 - uy * 10, by - uy * 8 + ux * 10,
                                                      bx - ux * 8 + uy * 10, by - uy * 8 - ux * 10)
        move_arrow(self.f, d, head, 5)
""")
i=s.index("def orange_arrow("); j=s.index("def fig_corner(")
s=s[:i]+'''def move_arrow(f, d, head, w):
    """Purple with a white edge. d: the path of the body, w wide; head: the path of its head."""
    f.add(f'<path d="{d}" fill="none" stroke="{HALO}" stroke-width="{w + 5}" stroke-linecap="round"/>')
    f.add(f'<path d="{head}" fill="{HALO}" stroke="{HALO}" stroke-width="5" stroke-linejoin="round"/>')
    f.add(f'<path d="{d}" fill="none" stroke="{MOVE}" stroke-width="{w}" stroke-linecap="round"/>')
    f.add(f'<path d="{head}" fill="{MOVE}"/>')


def piece_arrow(f, x0, y0, x1, y1):
    """The tracked piece's path, ending at (x1, y1)."""
    d = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / d, (y1 - y0) / d
    x0, y0 = x0 + ux * 16, y0 + uy * 16              # start clear of the piece
    hl, hw = 18, 11                                  # head length and half width
    bx, by = x1 - ux * hl, y1 - uy * hl
    head = f"M{x1:.1f},{y1:.1f} L{bx - uy * hw:.1f},{by + ux * hw:.1f} L{bx + uy * hw:.1f},{by - ux * hw:.1f} Z"
    move_arrow(f, f"M{x0:.1f},{y0:.1f} L{bx + ux * 2:.1f},{by + uy * 2:.1f}", head, 8)


'''+s[j:].replace("orange_arrow(","piece_arrow(")
open('guides/3x3-octahedron/figures.py','w',encoding='utf-8').write(s)
# the two ShengShou guides: the heads are markers; the white edge is a second, wider line with a white head of its own
MARK='''

def tips(name, w, back=None):
    """The arrow heads of a colour picture: name, and name + "w" under it, a little bigger, for the white edge. w: how big;
    back: the name of the heads at the start of a two-headed arrow."""
    one = ('<marker id="{}" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="{}" markerHeight="{}" '
           'markerUnits="userSpaceOnUse" overflow="visible" orient="{}"><path d="M0,0 L10,5 L0,10 z" {}/></marker>')
    ink, edge = f'fill="{PURPLE}"', f'fill="{HALO}" stroke="{HALO}" stroke-width="2.4" stroke-linejoin="round"'
    return "<defs>" + "".join(one.format(n, w, w, way, ink) + one.format(n + "w", w, w, way, edge)
                              for n, way in ((name, "auto"), (back, "auto-start-reverse")) if n) + "</defs>"


def two_lines(f, d, w, name, back=None, dash="", cap="round"):
    """A purple arrow with a white edge along the path d."""
    for col, wide, more, e in ((HALO, w + 4, ' stroke-linecap="round"', "w"), (PURPLE, w, f' stroke-linecap="{cap}"{dash}', "")):
        f.p.append(f'<path d="{d}" fill="none" stroke="{col}" stroke-width="{wide}"{more} marker-end="url(#{name}{e})"'
                   + (f' marker-start="url(#{back}{e})"' if back else "") + "/>")
'''
sub('shengshou-3-layer-pentahedron',[
 ('GREY = "#c9c7c0"\n',P+'GREY = "#c9c7c0"\n'),
 ("def flow_arrow(",MARK.lstrip()+"\n\ndef flow_arrow("),
 ("left of its direction, < 0 to the right. Orange with a dark halo;","left of its direction, < 0 to the right. Purple with a white edge;"),
 ('    head = "#000" if BW else "#f08a24"\n    start','    head = "#000"\n    start'),
 ("""    if not any('id="fah"' in q for q in f.p):
""","""    if not BW and not any('id="fah"' in q for q in f.p):
        f.p.append(tips("fah", 16, "fas"))
    elif not any('id="fah"' in q for q in f.p):
"""),
 ("""        f.p.append(f'<path d="{path}" fill="none" stroke="{BODY}" stroke-width="7.5" stroke-linecap="round"/>')
        f.p.append(f'<path d="{path}" fill="none" stroke="#f08a24" stroke-width="4" stroke-linecap="round" '
                   f'marker-end="url(#fah)"{start}/>')
""","""        two_lines(f, path, 4, "fah", "fas" if both else None)
""")])
s=open('guides/shengshou-five-axis-5x5/figures.py',encoding='utf-8').read()
i=s.index("def orange_arrow("); k=s.index("\n\n\n",i); print(s[i:k][-700:])
