// The solution (engine.js) as pages to read and play. Every sentence is in SAY, English and Hebrew; the names of pairs and steps come from the guide's words.json.
import { ARM_LIST, SIX, SIX_BACK, armOf } from './engine.js';

const SIDE = { U: ['white', 'הלבן'], D: ['yellow', 'הצהוב'], F: ['blue', 'הכחול'], B: ['green', 'הירוק'], R: ['orange', 'הכתום'], L: ['red', 'האדום'] };
const six = { en: `the six (${SIX})`, he: `השישייה (\u2066${SIX}\u2069)` }, back = { en: `the six backwards (${SIX_BACK})`, he: `השישייה הפוך (\u2066${SIX_BACK}\u2069)` };
const list = (l, and) => (l.length < 2 ? l.join() : l.slice(0, -1).join(', ') + and + l[l.length - 1]);
/** side(f), sides(['F', 'R']), pair(name), place(name): in this language */
const said = (lang, words) => { const i = +(lang === 'he'), side = f => SIDE[f][i]; return { side, sides: l => list([...l].map(side), i ? ' ו' : ' and '), pair: p => words.blocks[p][lang], place: p => words.blocks[p][lang].replace(/^the | pair$/g, '').replace(/^הזוג /, ''), of: l => [...l].map(side).join(', ') }; };
const SAY = {
  en: {
    begin: { shape: () => 'The rule: turn a free side until another side is free too. Then that one.', 'white-green': () => 'One waits at the place of the other. The other goes to the gate. Then a circle takes both home.', yellow: () => 'As before: one waits, the other goes to the gate, then a circle.', last: () => 'Once round, forwards or backwards.' },
    choose: (w, p) => (p.can.length > 1 ? `Free now: ${w.sides(p.can)}. The order is blue, orange, green, white: turn the ${w.side(p.side)} side.` : p.came && p.came !== p.side ? `The ${w.side(p.came)} side has just been turned. Now turn the ${w.side(p.side)} one.` : p.came ? `No other side is free: turn the ${w.side(p.side)} side again.` : `Only the ${w.side(p.side)} side is free: turn it.`),
    stop: (w, p) => (p.home ? 'Stop here: now every tile lies as on the solved cube.' : p.stops > 1 ? `It can stop in ${p.stops} places. Take the one where its arm points at ${w.side(p.at)}: first in the list ${w.of(ARM_LIST[p.side])}.` : 'Stop where another side is free.'),
    leave: (w, p) => `The ${w.side(p.side)} side: wherever it stops, no other side gets free. Leave it, and turn the side before it again.`,
    wait: (w, p) => `${big(w.pair(p.pair))} lies at ${w.place(p.from)}. It waits at ${w.place(p.to)}.`, gate: (w, p) => `${big(w.pair(p.pair))} lies at ${w.place(p.from)}. It goes to the gate, ${w.place(p.to)}.`,
    home: (w, p) => `${big(w.pair(p.first))} waits, ${w.pair(p.second)} is at the gate. This circle takes both home.`, last: () => 'Three pairs are left. One circle takes all three home.',
    nr: (w, p) => `Circle ${p.nr} of ${p.of}.`,
    'white-green': () => `U', then ${six.en}, U, ${back.en}. U' U in the middle falls away.`, yellow: () => `R, then ${back.en}, R', ${six.en}. R' R in the middle falls away.`, 'last circle': () => `${big(six.en)}, then F R2 B' R2.`, backwards: () => 'The same circle, backwards.',
    done: { shape: () => 'Every tile lies as on the solved cube. From now on only pairs change places.', 'white-green': () => 'Both white-green pairs are home. They stay there.', yellow: () => 'Two yellow pairs are home too. Three pairs are left.', last: () => 'Your cube is solved!' },
  },
  he: {
    begin: { shape: () => 'הכלל: מסובבים צד חופשי עד שעוד צד חופשי. אחר כך מסובבים אותו.', 'white-green': () => 'זוג אחד מחכה במקום של השני. השני הולך אל השער. אחר כך סבב אחד מביא את שניהם הביתה.', yellow: () => 'כמו קודם: זוג אחד מחכה, השני הולך אל השער, ואז סבב.', last: () => 'סבב אחד, קדימה או הפוך.' },
    choose: (w, p) => (p.can.length > 1 ? `חופשיים עכשיו: ${w.sides(p.can)}. הסדר הוא כחול, כתום, ירוק, לבן: סובבו את הצד ${w.side(p.side)}.` : p.came && p.came !== p.side ? `את הצד ${w.side(p.came)} סובבתם עכשיו. סובבו את הצד ${w.side(p.side)}.` : p.came ? `אין צד חופשי אחר: סובבו שוב את הצד ${w.side(p.side)}.` : `רק הצד ${w.side(p.side)} חופשי: סובבו אותו.`),
    stop: (w, p) => (p.home ? 'עצרו כאן: עכשיו כל אריח מונח כמו בקובייה הפתורה.' : p.stops > 1 ? `אפשר לעצור ב-${p.stops} מקומות. בחרו במקום שבו הזרוע שלו מצביעה על הצד ${w.side(p.at)}: הראשון ברשימה ${w.of(ARM_LIST[p.side])}.` : 'עצרו במקום שבו עוד צד חופשי.'),
    leave: (w, p) => `הצד ${w.side(p.side)}: בכל מקום שבו הוא נעצר, אף צד אחר לא משתחרר. השאירו אותו, וסובבו שוב את הצד שלפניו.`,
    wait: (w, p) => `${w.pair(p.pair)} נמצא במקום ${w.place(p.from)}. הוא יחכה במקום ${w.place(p.to)}.`, gate: (w, p) => `${w.pair(p.pair)} נמצא במקום ${w.place(p.from)}. הוא הולך אל השער, ${w.place(p.to)}.`,
    home: (w, p) => `${w.pair(p.first)} מחכה, ${w.pair(p.second)} בשער. הסבב הזה מביא את שניהם הביתה.`, last: () => 'נשארו שלושה זוגות. סבב אחד מביא את שלושתם הביתה.',
    nr: (w, p) => `סבב ${p.nr} מתוך ${p.of}.`,
    'white-green': () => `\u2066U'\u2069, אחר כך ${six.he}, \u2066U\u2069, ${back.he}. \u2066U' U\u2069 באמצע מתבטלים.`, yellow: () => `\u2066R\u2069, אחר כך ${back.he}, \u2066R'\u2069, ${six.he}. \u2066R' R\u2069 באמצע מתבטלים.`, 'last circle': () => `${six.he}, אחר כך \u2066F R2 B' R2\u2069.`, backwards: () => 'אותו סבב, הפוך.',
    done: { shape: () => 'כל אריח מונח כמו בקובייה הפתורה. מעכשיו רק זוגות מחליפים מקומות.', 'white-green': () => 'שני הזוגות הלבן-ירוק בבית. הם נשארים שם.', yellow: () => 'גם שני זוגות צהובים בבית. נשארו שלושה זוגות.', last: () => 'הקובייה שלכם פתורה!' },
  },
};
const big = t => t[0].toUpperCase() + t.slice(1);

/** {title, lines} of a part of the solution. words: the guide's words.json*/
export function page(part, words, lang) {
  const S = SAY[lang], w = said(lang, words), p = part, step = words.steps[p.stage], lines = [];
  if (p.kind === 'done') lines.push(S.done[p.stage]());
  else if (p.kind === 'begin') lines.push(step.goal[lang], S.begin[p.stage]());
  else if (p.stage === 'shape') lines.push(...(p.kind === 'leave' ? [S.leave(w, p)] : [S.choose(w, p), S.stop(w, p)]));
  else { const name = p.circle.replace(' back', ''); lines.push(S[p.kind](w, p) + (p.of > 1 ? ' ' + S.nr(w, p) : ''), name === p.circle ? S[name === 'last' ? 'last circle' : name]() : S.backwards()); }
  return { title: step[lang], lines };
}
/** The outlines: pink what the page speaks of, cyan where it goes. cube: as it is now; made: how many turns of the page are made. After the first one only the pink ones are left: the places are of the whole shape */
export function marks(part, cube, E, made = 0) {
  if (part.stage === 'shape') return part.side ? [{ ids: armOf(cube, part.side), colour: 'orange' }] : [];
  if (['begin', 'done'].includes(part.kind)) return [];
  const pairs = part.kind === 'home' ? [part.first, part.second] : [part.pair], to = part.kind === 'home' ? pairs : [part.to];
  return [...(made ? [] : to).map(p => ({ ids: E.squaresAt(p), colour: 'cyan' })), ...pairs.map(p => ({ ids: E.pairAt(cube, p), colour: 'orange' }))];
}
