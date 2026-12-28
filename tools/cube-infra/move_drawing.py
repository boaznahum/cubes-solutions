"""Moved the drawing of the five apps to apps/shared/arrow.js, gl.js and drawing.js (#140): each app's src/arrows.js, render.js and draw.js lose what is shared now.
It ran once, on the apps as they were in commit 4e929a64 and on main of 2026-12-28; on the changed files it stops at the first text that it doesn't find, and that file stays as it is.
Kept as an example for the next part: every piece of text must be there exactly once.
    python3 tools/cube-infra/move_drawing.py      # from the root of such an old checkout, with the three shared files in it"""
import re
def sub(app, name, pairs):
    f = f'apps/{app}/src/{name}.js'; s = open(f, encoding='utf-8').read()
    for a, b in pairs:
        if isinstance(a, tuple):      # from the start of a[0] up to (not with) a[1]; a[1] None: to the end
            i = s.index(a[0]); assert s.count(a[0]) == 1, (f, a[0]); j = len(s) if a[1] is None else s.index(a[1], i); s = s[:i] + b + s[j:]
        else:
            assert s.count(a) == 1, (f, s.count(a), a[:90]); s = s.replace(a, b)
    open(f, 'w', encoding='utf-8').write(s)

ROW33 = "row = f => Array.from({ length: 33 }, (_, i) => f(i / 32))"
CUT = ("const PURPLE = ['#b05cff', '#7a1fd1'];", None)
B3, B2, B5, SK, PO = 'beginner-3x3', '2x2', 'bandaged-5x5-step2', 'skewb', 'polaris-cube'
IMP = "import { row } from '../../shared/arrow.js';\n"

# ---- arrows.js
sub(B3, 'arrows', [("import { PLACE, SPIN, quarters, square } from './cube.js';\n", "import { PLACE, SPIN, quarters, square } from './cube.js';\n" + IMP), ("const " + ROW33 + ", N = ", "const N = "), (("\n" + CUT[0], None), "")])
sub(B2, 'arrows', [("import { PLACE, SPIN, quarters, square } from './cube.js';\n", "import { PLACE, SPIN, quarters, square } from './cube.js';\n" + IMP), ("const " + ROW33 + ", N = ", "const N = "), (("\n" + CUT[0], None), "")])
sub(B5, 'arrows', [("import { PLACE, SPIN, spec } from './cube.js';\n", "import { PLACE, SPIN, spec } from './cube.js';\nimport { row as points } from '../../shared/arrow.js';\n"), ("row = f => Array.from({ length: 41 }, (_, i) => f(i / 40))", "row = f => points(f, 40)"), (("\n" + CUT[0], None), "")])
sub(SK, 'arrows', [("import { FLOAT, onPicture } from './render.js';\n", "import { FLOAT, onPicture } from './render.js';\n" + IMP), ("const LIFT = 1.1, " + ROW33 + ";", "const LIFT = 1.1;"), (("\n" + CUT[0], None), "")])
sub(PO, 'arrows', [("import { AXIS, corner, dot, held, on, spin } from './cube.js';\n", "import { AXIS, corner, dot, held, on, spin } from './cube.js';\n" + IMP), (", " + ROW33 + ";", ";"), (CUT, "")])

# ---- render.js
LINEAR = "const linear = h => [1, 3, 5].map(i => { const v = parseInt(h.slice(i, i + 2), 16) / 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });\n"
PINKW = "import { PINK, RIM_WHITE } from '../../shared/marks.js';\n"
for a, what in ((B3, 'the cube'), (B2, 'the cube')):
    s = open(f'apps/{a}/src/render.js', encoding='utf-8').read()
    names = re.search(r"\['turn', 'spin', 'place', 'grow'[^\]]*\]", s).group(0)
    sub(a, 'render', [
        (PINKW, "import { Canvas, ONE, linear, only, rgb, rotation } from '../../shared/gl.js';\n" + PINKW), (LINEAR, ""), ("[k, linear(v)]", "[k, linear(rgb(v))]"),
        (("const ONE = [1, 0, 0,", "\nlet shared = null;"), ""), ("let shared = null;\n", ""),
        (("class Scene {", "  /** sides: the colours of"), f"""class Scene extends Canvas {{
  constructor() {{
    super('{what}');
    this.u = this.program(VERTEX, PIXEL, {names}); this.g.useProgram(this.u.p);
    this.mesh = Object.fromEntries(Object.entries(MESH).map(([n, make]) => [n, this.net(this.u.p, NET[n] ??= new Float32Array(make()))]));
    this.solid();
  }}
"""),
        (("    const { g } = this; this.s = s; this.rim = 0;\n", "    g.uniform"), "    const { g } = this, view = this.wipe(w, h, s, ox, oy); this.s = s; this.rim = 0;\n"),
        ("g.uniform4f(this.u.view, 2 * s / w, 2 * s / h, 2 * ox / w - 1, 1 - 2 * oy / h);", "g.uniform4f(this.u.view, ...view);"),
        (("/** One for the whole page. A phone", "\n/** "), "export const scene = only(() => new Scene());\n")])
s = open(f'apps/{SK}/src/render.js', encoding='utf-8').read()
meshes = re.search(r"for \(const \[n, v\] of Object\.entries\((\{ corner: .*?\})\)\) \{\n", s, re.S).group(1)
sub(SK, 'render', [
    (PINKW, "import { Canvas, ONE, linear, only, rgb } from '../../shared/gl.js';\n" + PINKW), (LINEAR, ""), ("[k, linear(v)]", "[k, linear(rgb(v))]"),
    ("const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1], matrix", "const matrix"), ("let shared = null;\n", ""),
    (("class Scene {", "  put(mesh, colour"), f"""class Scene extends Canvas {{
  constructor() {{
    super('the Skewb');
    this.u = this.program(VERTEX, PIXEL, ['turn', 'spin', 'cam', 'place', 'view', 'shift', 'colour', 'plain', 'eye', 'cut', 'open']); this.g.useProgram(this.u.p);
    const nets = {meshes};
    this.mesh = Object.fromEntries(Object.entries(nets).map(([n, v]) => [n, this.net(this.u.p, v, [['at', 3], ['normal', 3], ['shade', 1], ['far', 1]])]));
    this.solid();
  }}
"""),
    (("  start(w, h, s, ox, oy) {", "}\n/** One for"), "  start(w, h, s, ox, oy) { this.g.uniform4f(this.u.view, ...this.wipe(w, h, s, ox, oy)); }\n"),
    (("/** One for the whole page. A phone", "const kind = "), "export const scene = only(() => new Scene());\n")])
sub(B5, 'render', [
    ("import { PINK } from '../../shared/marks.js';\n", "import { Canvas, ONE, linear, only, rgb, rotation } from '../../shared/gl.js';\nimport { PINK } from '../../shared/marks.js';\n"),
    (("const linear = c =>", "const LIN = "), ""), ("[k, rgb(h).map(linear)]", "[k, linear(rgb(h))]"),
    ("rgb(h).map((c, i) => linear(c * .3 + GREY[i] * .7))", "linear(rgb(h).map((c, i) => c * .3 + GREY[i] * .7))"), ("LIN.grey = GREY.map(linear);", "LIN.grey = linear(GREY);"),
    (("const ONE = [1, 0, 0,", "\nlet shared"), ""), ("let shared = null;\n", ""),
    (("class Scene {", "  /** A shape is made when"), """class Scene extends Canvas {
  constructor() { super('the cube'); this.u = this.program(VERTEX, PIXEL, ['turn', 'spin', 'place', 'view', 'colour', 'plain']); this.g.useProgram(this.u.p); this.mesh = {}; this.solid(); }
"""),
    (("  shape(name, make) {", "  put([a, n]"), "  shape(name, make) { return this.mesh[name] ??= this.net(this.u.p, make()); }\n"),
    (("  start(w, h, s, ox, oy) {", "}\n/** One for"), "  start(w, h, s, ox, oy) { this.g.uniform4f(this.u.view, ...this.wipe(w, h, s, ox, oy)); }\n"),
    (("/** One for the whole page. A phone", "\nconst PLACES"), """const get = only(() => new Scene()); let none = false;
/** One for the whole page (../../shared/gl.js). Null: this phone has none, or gives none at this moment (plain.js draws then). */
export function scene() { if (none) return null; try { return get(); } catch { none = true; return null; } }
""")])
sub(PO, 'render', [
    ("import { AXIS, ONE, PIECES, dot, spin, times } from './cube.js';\n", "import { AXIS, ONE, PIECES, dot, spin, times } from './cube.js';\nimport { Canvas, linear, only as onlyOne } from '../../shared/gl.js';\n"),
    (("const linear = c =>", "const LIN = "), ""), ("let shared = null;\nclass Scene {", "class Scene extends Canvas {"),
    (("    this.el = document.createElement('canvas');", "    this.shadow = "), "    super('the Polaris'); const { g } = this, IN = ['at', 'normal'];\n"),
    ("this.shadow = program(SHADOW, ['pose', 'from']); this.picture = program(PICTURE, ['pose', 'cam', 'view', 'lamp', 'paint', 'together', 'eye', 'power', 'alpha', 'sky', 'flatly', 'from', 'depth']);", "this.shadow = this.program(...SHADOW, ['pose', 'from'], IN); this.picture = this.program(...PICTURE, ['pose', 'cam', 'view', 'lamp', 'paint', 'together', 'eye', 'power', 'alpha', 'sky', 'flatly', 'from', 'depth'], IN);"),
    (("  start(w, h, scale, x, y) {", "}\n/** The one WebGL"), "  start(w, h, scale, x, y) { this.view = this.wipe(w, h, scale, x, y); }\n"),
    (("/** The one WebGL canvas", "/** Draws a Polaris into"), "export const scene = onlyOne(() => new Scene());\n")])

# ---- draw.js
FADE, FLASH = "\n  /** From the outlines `old`", "  /** The outlines of this colour flash, softly"
for a in (B3, B2):
    s = open(f'apps/{a}/src/draw.js', encoding='utf-8').read(); two = a == B2
    sub(a, 'draw', [
        ("import { arrow, drawn } from './arrows.js';\n", "import { drawn } from './arrows.js';\n"),
        (("/** The first n points of an arrow", "import { CELLS"), ""),
        (("\nconst frameTime = ", "const PLACE_OF"), "import { arrow } from '../../shared/arrow.js';\nimport { Moving, inside } from '../../shared/drawing.js';\n\n"),
        (("/** The cubes of the page, the small", "export class Drawing"), ""), ("export class Drawing {", "export class Drawing extends Moving {"),
        (("  constructor(canvas, small", "  size() {"), "  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; }\n" +
            ("  again() { if (this.el.clientWidth) { this.kept = null; super.again(); } }\n" if two else "  again() { if (this.kept) this.kept.key = null; super.again(); }      // the phone may have emptied what is kept too\n")),
        (("      const side = q.map(", "    }\n    return null;"), "      if (inside(q, P)) return id;\n"),
        ("for (const a of this.arrows) arrow(g, a.pts.map(p => this.at(p)), this.s, a);", "for (const a of this.arrows) arrow(g, a.pts.map(p => this.at(p)), this.s, " + ("{ ...a, most: a.both ? .33 : .42 });" if two else "a);")),
        (("    const dark = matchMedia", "    for (const [t, p] of [['left'"), ""),
        ("    for (const [t, p] of [['left'", "    this.names([['left'"),
        ("]]]) g.fillText(T(t), ...this.at(p.map(v => v * K)));" if two else "]]]) g.fillText(T(t), ...this.at(p));", "]]].map(([t, p]) => [T(t), p.map(v => v * K)]), .37 * K * this.s);" if two else "]]].map(([t, p]) => [T(t), p]), .37 * this.s);"),
        (("  stop() { this.run++; }", "  /** Arrows that say what"), "\n"),
        (("  async grow(cube", "  /** Plays moves"), "  grow(cube, marks, list, ms) { return this.growing(cube, marks, drawn(list), ms); }\n\n"),
        ("        await frameTime();\n", "        await this.next();\n")])
sub(SK, 'draw', [
    ("import { arrow, drawn } from './arrows.js';\n", "import { drawn } from './arrows.js';\n"),
    ("import { floating, onPicture, scene, solid } from './render.js';\n", "import { floating, onPicture, scene, solid } from './render.js';\nimport { arrow } from '../../shared/arrow.js';\nimport { Moving, inside, quiet } from '../../shared/drawing.js';\n"),
    (("/** The first n points of an arrow", "const goes = "), ""), (("/** The pictures of the page, the small", "const NAMED = "), ""), ("export class Drawing {", "export class Drawing extends Moving {"),
    (("  constructor(canvas, small", "  size() {"), "  constructor(canvas, small = false) { super(canvas, small, PACE.flash); this.matters = null; }\n"),
    (", side = q.map((a, m) => { const b = q[(m + 1) % q.length]; return (b[0] - a[0]) * (P[1] - a[1]) - (b[1] - a[1]) * (P[0] - a[0]) > 0; });\n      return side.every(v => v === side[0]);", ";\n      return inside(q, P);"),
    ("g.fillStyle = matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64';", "g.fillStyle = quiet();"),
    ("  stop() { this.run++; this.away = false; }", "  stop() { super.stop(); this.away = false; }"),
    (("  rate = 1; ", "  /** Arrows (the kinds"), "\n"), (("  async grow(cube", "  /** Plays moves"), "  grow(cube, marks, list, ms) { return this.growing(cube, marks, drawn(list), ms); }\n\n"),
    ("await frameTime();", "await this.next();")])
sub(B5, 'draw', [
    ("import { arrow, drawn } from './arrows.js';\n", "import { drawn } from './arrows.js';\n"),
    ("import { show } from './words.js';\n", "import { show } from './words.js';\nimport { arrow } from '../../shared/arrow.js';\nimport { Moving, inside, keepDrawn, kept } from '../../shared/drawing.js';\n"),
    (("/** The first n points of an arrow", "const FLOAT = "), ""), (("/** The cubes and faces of the page", "/** One face, seen straight"), ""),
    ("flats.get(canvas)?.w", "kept(canvas)?.w"), ("listen(); flats.set(canvas, { cube, f, w });", "keepDrawn(canvas, { w, again: () => flat(canvas, cube, f) });"),
    ("export class Drawing {", "export class Drawing extends Moving {"),
    (("  constructor(canvas, small", "\n  size() {"), """  constructor(canvas, small = false) { super(canvas, small, PACE.flashNamed); this.pale = null; }      // pale: guide5.js, guide6.js
  again() { this.behind = null; super.again(); }                      // the phone may have emptied the kept floating faces too
  next() { return new Promise(r => setTimeout(r, 30)); }
"""),
    (("      const side = q.map(", "    }\n    return null;"), "      if (inside(q, P)) return id;\n"),
    ("for (const pts of this.arrows) arrow(g, pts.map(p => this.at(p)), 1.6 * this.s, pts);", "for (const a of this.arrows) arrow(g, a.pts.map(p => this.at(p)), 1.6 * this.s, a);"),
    (("    const dark = matchMedia", "    for (const [t, p] of [['left'"), ""), ("    for (const [t, p] of [['left'", "    this.names([['left'"), ("]]]) g.fillText(show(t), ...this.at(p));", "]]].map(([t, p]) => [show(t), p]), .62 * this.s);"),
    (("  stop() { this.run++; }", "  /** Arrows (the kinds"), "\n"),
    (("  async grow(cube", "  /** The outlines of one colour flash"), "  grow(cube, marks, list, ms) { return this.growing(cube, marks, drawn(list).map(pts => ({ pts, both: pts.both, dash: pts.dash })), ms); }\n\n"),
    (("  /** The outlines of this colour flash, softly", "  /** Plays moves"), "  /** One soft flash after the other, while a sentence names these outlines (#202): the flash of the other apps. */\n  glow(...what) { return super.flash(...what); }\n\n"),
    ("      await new Promise(r => setTimeout(r, 30));\n", "      await this.next();\n")])
sub(PO, 'draw', [
    ("import { arrow, arrows } from './arrows.js';\n", "import { arrows } from './arrows.js';\n"),
    (PINKW, "import { arrow, row } from '../../shared/arrow.js';\nimport { Moving, quiet } from '../../shared/drawing.js';\n" + PINKW),
    ((", frame = () => new Promise", "\nconst SMALL"), ";"), (("const drawn = new Map(), again", "\nexport class Drawing"), ""), ("export class Drawing {", "export class Drawing extends Moving {"),
    (("  constructor(canvas, small", "  size() {"), """  constructor(canvas, small = false) { super(canvas, small, PACE.flash); Object.assign(this, { matters: null, close: null, faces: [], fine: 3, mask: sheet(), ring: sheet(), side: sheet() }); }
  patience = 500;                                                     // the phone took the picture away: so long until it is drawn anew
  again() { if (this.el.clientWidth) super.again(); }
"""),
    ("for (const a of this.arrows) arrow(this.g, a.map(p => this.at(p)), this.s * .62);", "for (const a of this.arrows) arrow(this.g, a.pts.map(p => this.at(p)), this.s * .62);"),
    ("this.g.fillStyle = matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64'; this.g.font", "this.g.fillStyle = quiet(); this.g.font"),
    ("    g.fillStyle = matchMedia('(prefers-color-scheme: dark)').matches ? '#b9b7ae' : '#6b6a64'; g.font", "    g.fillStyle = quiet(); g.font"),
    ("Array.from({ length: 33 }, (_, i) => { const t = from + 1.75 * i / 32; return [x + R * Math.cos(t), y - R * Math.sin(t)]; })", "row(f => { const t = from + 1.75 * f; return [x + R * Math.cos(t), y - R * Math.sin(t)]; })"),
    ("  stop() { this.run++; }\n", ""), (("  /** How much of ms is over", "  /** The arrows of a movement"), ""),
    (("  async grow(cube", FLASH), "  grow(cube, marks, m, ms) { return this.growing(cube, marks, arrows(m, camera(VIEW.yaw, VIEW.pitch).slice(6)).map(pts => ({ pts })), ms); }\n"),
    ("await frame(); if (run !== this.run) return false;\n    }\n    this.show(cube, marks); return true;", "await this.next(); if (run !== this.run) return false;\n    }\n    this.show(cube, marks); return true;"),
    ("more }); await frame();", "more }); await this.next();")])
