// The WebGL canvas in which a puzzle is drawn (#140): how it begins, takes a program and nets, and comes back when the phone took it away. What is drawn, the shapes and the light, is each app's own: its src/render.js.
// One hidden canvas draws for every puzzle on the page: a phone allows only a few WebGL canvases.

/** A colour '#rrggbb' as three numbers from 0 to 255; and such numbers as light, for the lamps to work with. */
export const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));
export const linear = c => c.map(v => { v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4; });
/** Matrices by columns, as WebGL takes them: nothing turned; turned round an axis (0 = x, 1 = y, 2 = z). */
export const ONE = [1, 0, 0, 0, 1, 0, 0, 0, 1];
export function rotation(axis, angle) { const m = [...ONE], i = (axis + 1) % 3, j = (axis + 2) % 3, c = Math.cos(angle), s = Math.sin(angle); m[i * 3 + i] = c; m[i * 3 + j] = s; m[j * 3 + i] = -s; m[j * 3 + j] = c; return m; }

/** An app's Scene is one of these. el: the canvas, g: its WebGL. what: the puzzle, for the error in a browser without WebGL. The document gets "picturelost" when the phone takes the picture away. */
export class Canvas {
  constructor(what) {
    this.el = document.createElement('canvas');
    this.el.addEventListener('webglcontextlost', () => document.dispatchEvent(new Event('picturelost')));
    this.g = this.el.getContext('webgl2', { antialias: true, alpha: true, preserveDrawingBuffer: true });
    if (!this.g) throw new Error(`This browser can't draw ${what} (no WebGL).`);
  }
  /** From the two texts of a program: {p: the program, and where each of its uniforms is}. fixed: names of inputs that get the places 0, 1 ... */
  program(vertex, pixel, uniforms, fixed = []) {
    const { g } = this, p = g.createProgram();
    for (const [t, s] of [[g.VERTEX_SHADER, vertex], [g.FRAGMENT_SHADER, pixel]]) { const x = g.createShader(t); g.shaderSource(x, s); g.compileShader(x); if (!g.getShaderParameter(x, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(x)); g.attachShader(p, x); }
    fixed.forEach((n, i) => g.bindAttribLocation(p, i, n)); g.linkProgram(p);
    return { p, ...Object.fromEntries(uniforms.map(n => [n, g.getUniformLocation(p, n)])) };
  }
  /** A net of triangles: [what WebGL draws, how many points]. parts: for each input of the program p its name and how many numbers a point has for it, in their order. */
  net(p, numbers, parts = [['at', 3], ['normal', 3]]) {
    const { g } = this, a = g.createVertexArray(), all = parts.reduce((s, [, n]) => s + n, 0); let from = 0;
    g.bindVertexArray(a); g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, numbers instanceof Float32Array ? numbers : new Float32Array(numbers), g.STATIC_DRAW);
    for (const [name, n] of parts) { const l = g.getAttribLocation(p, name); g.enableVertexAttribArray(l); g.vertexAttribPointer(l, n, g.FLOAT, false, 4 * all, 4 * from); from += n; }
    return [a, numbers.length / all];
  }
  /** What lies behind is hidden, and a colour can be half clear. */
  solid() { const { g } = this; g.enable(g.DEPTH_TEST); g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA); }
  /** An empty picture of w x h points at the bottom left of the canvas, which only grows. s: points for one unit; [x, y]: where the middle of the puzzle is. Gives the four numbers that bring a place there: times and plus, across and up. */
  wipe(w, h, s, x, y) {
    const { g, el } = this; if (el.width < w || el.height < h) { el.width = Math.max(w, el.width); el.height = Math.max(h, el.height); }
    g.viewport(0, el.height - h, w, h); g.clearColor(0, 0, 0, 0); g.clear(g.COLOR_BUFFER_BIT | g.DEPTH_BUFFER_BIT);
    return [2 * s / w, 2 * s / h, 2 * x / w - 1, 1 - 2 * y / h];
  }
}
/** scene(): the one of the whole page, made by make(). A phone may take it away while the page is in the background: then a new one (#100). Null: there is none now, ask again later. A browser that never had one: an error. */
export function only(make) {
  let one = null;
  return () => {
    if (one && !one.g.isContextLost()) return one;
    try { one = make(); } catch (e) { if (!one) throw e; return null; }
    return one.g.isContextLost() ? null : one;
  };
}
