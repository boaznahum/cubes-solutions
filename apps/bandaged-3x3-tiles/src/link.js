// A link from the guide into the app:   #ready=wgr-ubl&step=2.1   opens the ready cube wgr-ubl where step 2.1 begins (#219).
//   ready  the id of a ready cube (cubes.json). An id never changes and is never used again.
//   step   1, 2, 3, or a sub-step of the guide: 1.1 to 1.4, 2.1 to 2.4. Without it: the first page.
//   way    beginner or advanced; without it: beginner.
import { number } from './parts.js';
//   #learn=moves&step=Up   opens a lesson of the Tutorial at one of its pages (lesson.js).
/** '#ready=...' -> {ready, step, way}, '#learn=...' -> {learn, step}, or null: it is no such link */
export function asked(hash) { const q = new URLSearchParams(hash.replace(/^#/, '')); return q.has('learn') ? { learn: q.get('learn'), step: q.get('step') || '' } : q.has('ready') ? { ready: q.get('ready'), step: q.get('step') || '', way: q.get('way') === 'advanced' ? 'advanced' : 'beginner' } : null; }
/** The page where this step begins; this cube has no such step: the first page */
export const pageOf = (pages, step) => Math.max(0, step ? pages.findIndex(p => (step.includes('.') ? String(p.sub) === step : String(number(p)) === step)) : 0);
