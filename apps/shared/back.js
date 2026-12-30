// "Back" at the top of the guiding, beside "Home" (Boaz, #231): one screen back, to where this cube was opened: the ready cubes, "My cubes", the scramble, "Is this your cube?"; also after a reload. The cube stays in "My cubes".
// In index.html: <button class="link" id="out">Back</button> in #tools, before #restart.
import { address } from './cubes.js';

const GUIDING = ['guide', 'lost'];
/**
 * key: the app's name for what the browser keeps.  screens: the names of its screens, the first screen first.  screen(name): shows one.  halt(): the guiding stops.
 * opens: { name: () => ... }, how a screen opens again as it was; it gives false when it can't any more, because after a reload the photos and the scramble are gone: then the first screen comes.
 * Gives opened(): the app calls it when a cube is opened, before the guiding is on the screen; not after a reload.
 */
export function wayBack({ key, screens, screen, halt, opens }) {
  const $ = id => document.getElementById(id), KEY = key + '-back'; let last = null;      // in this tab only, so that two tabs don't mix; last: for a browser that keeps nothing
  const from = () => { try { return sessionStorage.getItem(KEY) || last; } catch { return last; } };
  $('out').onclick = () => { halt(); address(''); const open = opens[from()]; if (!open || open() === false) screen(screens[0]); };
  return { opened() { const s = screens.find(s => !$(s).hidden); if (!s || GUIDING.includes(s)) return; last = s; try { sessionStorage.setItem(KEY, s); } catch { /* not allowed here */ } } };
}
