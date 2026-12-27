// The page. For now only its first line and the menu: the cube comes next (PLAN.md).
import { menu } from '../../shared/menu.js';
import { ABOUT, NOTES } from './notes.js';
import { VERSION } from './version.js';

if (history.state?.again) history.replaceState(null, '');
document.getElementById('version').textContent = VERSION;
menu({ version: VERSION, notes: NOTES, ...ABOUT });
