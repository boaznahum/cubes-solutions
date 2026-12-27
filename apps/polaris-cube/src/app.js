// The page: its first line, the menu, and the solved cube. The buttons come next (PLAN.md): what they do is in live.js.
import { menu } from '../../shared/menu.js';
import { solved } from './cube.js';
import { ABOUT, NOTES } from './notes.js';
import { VERSION } from './version.js';

if (history.state?.again) history.replaceState(null, '');
document.getElementById('version').textContent = VERSION;
menu({ version: VERSION, notes: NOTES, ...ABOUT });

const canvas = document.getElementById('cube'), problem = document.getElementById('problem'), VIEW = { yaw: -28, pitch: 24 };      // the look of the guide's pictures
let paint = null, pose = solved().pose;
/** Draws the cube as big as its place on the page; on a screen with large points twice as fine, so its edges are smooth. */
function show(now = pose) {
  pose = now; if (!paint) return;
  const { width, height } = canvas.getBoundingClientRect(), sharp = Math.min(Math.max(devicePixelRatio || 1, 2), 3), w = Math.round(width * sharp), h = Math.round(height * sharp); if (!w || !h) return;
  if (canvas.width !== w || canvas.height !== h) { canvas.width = w; canvas.height = h; }
  paint(canvas, pose, { ...VIEW, scale: Math.min(w, h) / 3.55, x: w / 2, y: h / 2 });      // 3.55: the turned corners fit in it too
}
try {
  paint = (await import('./render.js')).draw; show(); new ResizeObserver(() => show()).observe(canvas);
  document.addEventListener('picturelost', () => setTimeout(show, 500));      // the phone took the picture away: draw it again
} catch (e) { console.warn(e); paint = null; canvas.hidden = true; problem.textContent = "This browser can't draw the cube."; problem.hidden = false; }
