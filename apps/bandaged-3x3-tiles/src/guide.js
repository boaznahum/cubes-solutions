// The solution (engine.js) as pages to read and play. Every sentence is in SAY, English and Hebrew, in the words of the guide's page: a corner, a centre, a face; where a corner lies is "top front left". Each page says where it is now, its goal, and what to do.
import { PAIRS, armOf, singleOf } from './engine.js';
import { CELLS, PLACE as AT, SPIN, carry, kind } from './cube.js';
import { slot } from './slot.js';
import { goes } from './arrows.js';
import { CIRCLE, LOOP } from './lesson.js';

const FACE = { U: ['white', 'הלבנה'], F: ['blue', 'הכחולה'], B: ['green', 'הירוקה'], R: ['orange', 'הכתומה'] }, CENTRE = { U: ['white', 'הלבן'], F: ['blue', 'הכחול'], R: ['orange', 'הכתום'] };
const TOWARDS = { U: ['up', 'למעלה'], D: ['down', 'למטה'], L: ['left', 'שמאלה'], R: ['right', 'ימינה'], F: ['to the front', 'קדימה'], B: ['to the back', 'אחורה'] };
const PLACE = { U: ['top', 'למעלה'], D: ['bottom', 'למטה'], F: ['front', 'מקדימה'], B: ['back', 'מאחור'], L: ['left', 'משמאל'], R: ['right', 'מימין'] };
const COLOUR = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', green: 'ירוק', red: 'אדום', orange: 'כתום' };
/** "white-green-red", in this language */
export const cornerName = (pair, lang) => (lang === 'he' ? pair.split('-').map(c => COLOUR[c]).join('-') : pair);
/** "top front left", in this language */
export const placeName = (place, lang) => [...place].map(f => PLACE[f][+(lang === 'he')]).join(' ');
const said = lang => { const i = +(lang === 'he'), all = (l, and) => (l.length < 2 ? l.join() : l.slice(0, -1).join(', ') + and + l[l.length - 1]);
  return { face: f => FACE[f][i], centre: f => CENTRE[f][i], faces: moves => all([...new Set(moves.map(m => m[0]))].map(f => FACE[f][i]), i ? ' ו' : ' and '), towards: f => TOWARDS[f][i], corner: p => cornerName(p, lang), at: p => placeName(p, lang) }; };
const SAY = {
  en: {
    title: {
      shape: 'Step 1: the shape', bottom: 'Step 2: the bottom layer', top: 'Step 3: the top layer', advanced: 'Step 2: straight home', end: 'Solved',
      '1.1': 'Step 1.1: the white centre', '1.2': 'Step 1.2: the blue centre', '1.3': 'Step 1.3: the orange centre', '1.4': 'Step 1.4: the single corner', '2.1.1': 'Step 2.1.1: straight home',
      loop: n => `Step ${n}: the loop`, circle: n => `Step ${n}: the top loop`, gate: n => `Step ${n}: launch position`, home: n => `Step ${n}: bring it home`, corner: (w, p) => `Step ${p.sub}: ${w.corner(p.pair)}`, straight: (w, p) => `Corner ${p.sub} of 5: ${w.corner(p.pair)}`, hold: n => `Before step ${n}: orange on top`,
    },
    now: 'Now', goal: 'Goal', todo: 'What to do',
    begin: {
      shape: () => ['White on top, blue in front, orange on the right.', 'Goal: every tile lies as on the solved cube. The corners\' colours don\'t matter yet.', 'Three centres, then the single corner.'],
      bottom: () => ['Goal: the four corners with red are home, in the bottom layer.', 'One corner after the other goes home. The three corners without red don\'t matter yet.'],
      top: () => ['Goal: the white-green-orange corner is home, and the cube is solved.', 'Its home is in the top loop, so it needs no launch position. The other two corners on top come home with it. So look at one corner only.'],
      advanced: () => ['Goal: all corners are home.', 'One corner after the other goes straight home, each with one sequence. By Jaap Scherphuis.'],
    },
    signs: 'Small signs: a tick is home, a cross is not home yet, a lock is finished.',
    story: {
      '2.1': (w, p) => (p.out ? 'Two places are not in the loop, and it is in one of them. From here one move takes it straight home.' : `Its home is not in the loop. So it goes through the launch position, ${w.at(p.goal)}: the loop brings it there, and from there one move takes it home.`), '2.2': (w, p) => `Its home is not in the loop. Its launch position is ${w.at(p.goal)}: the loop brings it there, and from there one move takes it home.`,
      '2.3': () => 'Its home is in the loop, so it needs no launch position: the loop itself brings it home.', '2.4': (w, p) => `No loop now: it would move a corner that is home. The top loop brings it to its launch position, ${w.at(p.goal)}. From there one move takes it home.`,
    },
    is: (w, p) => `The corner is ${w.at(p.from)}.`, gate: 'This is the launch position.', out: 'This place is not in the loop.', wants: (w, p) => `It is home, ${w.at(p.to)}.`,
    points: (w, p) => `The ${w.centre(p.side)} centre points ${w.towards(p.at)}.`, stuck: (w, p) => `The ${w.centre(p.side)} centre points ${w.towards(p.at)}, and ${w.face(p.side)} doesn't turn.`,
    pointsTo: (w, p) => `It points ${w.towards(p.to)}.`, turns: (w, p) => `${big(w.face(p.side))} turns.`,
    point: (w, p) => `Turn ${w.face(p.side)} until its centre points ${w.towards(p.to)}.`, free: (w, p) => `Turn ${w.faces(p.moves)}, until ${w.face(p.side)} turns.`, seek: (w, p) => `Turn ${w.faces(p.moves)}, until the single corner lies as in the picture.`, seekGoal: () => 'From there, one sequence makes the cube ready.',
    never: (w, p) => ({ '1.2': 'Blue can\'t be freed without turning white.', '1.3': 'Orange and green don\'t turn.', '1.4': 'The three centres are right, but the single corner is not in its place.' })[p.sub], ready: () => 'The single corner is in its place too: step 1 is finished.', these: () => 'Do these moves.', single: () => 'The single corner is in its place: step 1 is finished.', later: 'The single corner is not in its place yet: step 1.4 brings it.',
    hold: () => ['Every tile lies right. White is on top.', 'Orange on top, white in front, blue on the right.', 'Turn the whole cube, no face. The single corner stays there.'],
    until: (w, p) => (p.goal === p.home ? `It is home, ${w.at(p.goal)}.` : `It is at the launch position, ${w.at(p.goal)}.`),
    loop: (w, p) => `The number says how many times to do the loop: ${p.times}.`, top: (w, p) => `The number says how many times to do the top loop: ${p.times}.`, straight: () => 'This sequence brings it straight home.', home: () => 'This sequence brings it home.', on: (w, p) => `This sequence brings it ${w.at(p.to)}. From there the next one brings it home.`,
    after: { point: (w, p) => `The ${w.centre(p.side)} centre points ${w.towards(p.to)}.`, free: (w, p) => `${big(w.face(p.side))} turns.`, seek: () => 'The single corner lies right.', ready: () => 'The cube is ready.', hold: top => `${big(top)} is on top.`, at: (w, p) => `The corner is ${w.at(p.to)}.`, home: (w, p) => `The corner is ${w.at(p.to)}. It is home.` },
    done: { shape: () => ['Every tile lies as on the solved cube. Step 1 is finished.', 'From now on only corners change places.'], bottom: () => ['The four corners with red are home. The bottom layer is ready.'], end: () => ['Your cube is solved!'] },
  },
  he: {
    title: {
      shape: 'שלב 1: הצורה', bottom: 'שלב 2: השכבה התחתונה', top: 'שלב 3: השכבה העליונה', advanced: 'שלב 2: ישר הביתה', end: 'פתורה',
      '1.1': 'שלב 1.1: המרכז הלבן', '1.2': 'שלב 1.2: המרכז הכחול', '1.3': 'שלב 1.3: המרכז הכתום', '1.4': 'שלב 1.4: הפינה הבודדת', '2.1.1': 'שלב 2.1.1: ישר הביתה',
      loop: n => `שלב ${n}: הלולאה`, circle: n => `שלב ${n}: הלולאה העליונה`, gate: n => `שלב ${n}: אל עמדת הזינוק`, home: n => `שלב ${n}: הביתה`, corner: (w, p) => `שלב ${p.sub}: ${w.corner(p.pair)}`, straight: (w, p) => `פינה ${p.sub} מתוך 5: ${w.corner(p.pair)}`, hold: n => `לפני שלב ${n}: כתום למעלה`,
    },
    now: 'עכשיו', goal: 'המטרה', todo: 'מה עושים',
    begin: {
      shape: () => ['לבן למעלה, כחול מקדימה, כתום מימין.', 'המטרה: כל אריח מונח כמו בקובייה הפתורה. צבעי הפינות עדיין לא חשובים.', 'קודם שלושה מרכזים, אחר כך הפינה הבודדת.'],
      bottom: () => ['המטרה: ארבע הפינות עם אדום בבית, בשכבה התחתונה.', 'פינה אחרי פינה הולכת הביתה. שלוש הפינות בלי אדום עדיין לא חשובות.'],
      top: () => ['המטרה: הפינה לבן-ירוק-כתום בבית, והקובייה פתורה.', 'הבית שלה בלולאה העליונה, ולכן היא לא צריכה עמדת זינוק. שתי הפינות האחרות למעלה מגיעות איתה. לכן מסתכלים רק על פינה אחת.'],
      advanced: () => ['המטרה: כל הפינות בבית.', 'פינה אחרי פינה הולכת ישר הביתה, כל אחת ברצף אחד. השיטה של Jaap Scherphuis.'],
    },
    signs: 'סימנים קטנים: וי, הפינה בבית. איקס, עדיין לא בבית. מנעול, הפינה גמורה.',
    story: {
      '2.1': (w, p) => (p.out ? 'שני מקומות אינם בלולאה, והיא באחד מהם. מכאן מהלך אחד מביא אותה ישר הביתה.' : `הבית שלה לא בלולאה. הלולאה מביאה אותה אל עמדת הזינוק, ${w.at(p.goal)}, ומשם מהלך אחד מביא אותה הביתה.`), '2.2': (w, p) => `הבית שלה לא בלולאה. הלולאה מביאה אותה אל עמדת הזינוק, ${w.at(p.goal)}, ומשם מהלך אחד מביא אותה הביתה.`,
      '2.3': () => 'הבית שלה בתוך הלולאה, ולכן היא לא צריכה עמדת זינוק: הלולאה עצמה מביאה אותה הביתה.', '2.4': (w, p) => `בלי הלולאה: היא תזיז פינה שבבית. הלולאה העליונה מביאה אותה לעמדת הזינוק, ${w.at(p.goal)}, ומשם מהלך אחד הביתה.`,
    },
    is: (w, p) => `הפינה נמצאת ${w.at(p.from)}.`, gate: 'זאת עמדת הזינוק.', out: 'המקום הזה לא בתוך הלולאה.', wants: (w, p) => `היא בבית, ${w.at(p.to)}.`,
    points: (w, p) => `המרכז ${w.centre(p.side)} מצביע ${w.towards(p.at)}.`, stuck: (w, p) => `המרכז ${w.centre(p.side)} מצביע ${w.towards(p.at)}, והפאה ${w.face(p.side)} לא מסתובבת.`,
    pointsTo: (w, p) => `הוא מצביע ${w.towards(p.to)}.`, turns: (w, p) => `הפאה ${w.face(p.side)} מסתובבת.`,
    point: (w, p) => `סובבו את הפאה ${w.face(p.side)} עד שהמרכז שלה מצביע ${w.towards(p.to)}.`, free: (w, p) => `סובבו את הפאה ${w.faces(p.moves)}, עד שהפאה ${w.face(p.side)} מסתובבת.`, seek: (w, p) => `סובבו את הפאה ${w.faces(p.moves)}, עד שהפינה הבודדת מונחת כמו בתמונה.`, seekGoal: () => 'משם, רצף אחד מסיים את הצורה.',
    never: (w, p) => ({ '1.2': 'אי אפשר לשחרר את הפאה הכחולה בלי לסובב את הלבנה.', '1.3': 'הפאות הכתומה והירוקה לא מסתובבות.', '1.4': 'שלושת המרכזים נכונים, אבל הפינה הבודדת לא במקומה.' })[p.sub], ready: () => 'גם הפינה הבודדת במקומה: שלב 1 הסתיים.', these: () => 'עשו את המהלכים האלה.', single: () => 'הפינה הבודדת במקומה: שלב 1 הסתיים.', later: 'הפינה הבודדת עדיין לא במקומה: שלב 1.4 מביא אותה.',
    hold: () => ['כל אריח מונח נכון. לבן למעלה.', 'כתום למעלה, לבן מקדימה, כחול מימין.', 'סובבו את כל הקובייה, בלי לסובב אף פאה. הפינה הבודדת נשארת במקומה.'],
    until: (w, p) => (p.goal === p.home ? `היא בבית, ${w.at(p.goal)}.` : `היא בעמדת הזינוק, ${w.at(p.goal)}.`),
    loop: (w, p) => `המספר אומר כמה פעמים לעשות את הלולאה: ${p.times}.`, top: (w, p) => `המספר אומר כמה פעמים לעשות את הלולאה העליונה: ${p.times}.`, straight: () => 'הרצף הזה מביא אותה ישר הביתה.', home: () => 'הרצף הזה מביא אותה הביתה.', on: (w, p) => `הרצף הזה מביא אותה ${w.at(p.to)}. משם הרצף הבא מביא אותה הביתה.`,
    after: { point: (w, p) => `המרכז ${w.centre(p.side)} מצביע ${w.towards(p.to)}.`, free: (w, p) => `הפאה ${w.face(p.side)} מסתובבת.`, seek: () => 'הפינה הבודדת מונחת נכון.', ready: () => 'הצורה מוכנה.', hold: top => `${COLOUR[top]} למעלה.`, at: (w, p) => `הפינה נמצאת ${w.at(p.to)}.`, home: (w, p) => `הפינה נמצאת ${w.at(p.to)}. היא בבית.` },
    done: { shape: () => ['כל אריח מונח כמו בקובייה הפתורה. שלב 1 הסתיים.', 'מעכשיו רק פינות מחליפות מקומות.'], bottom: () => ['ארבע הפינות עם אדום בבית. השכבה התחתונה מוכנה.'], end: () => ['הקובייה שלכם פתורה!'] },
  },
};
const big = t => t[0].toUpperCase() + t.slice(1);

/** The name of a step, for the ready cubes: 'shape', 'bottom', 'top' */
export const stepName = (stage, lang) => SAY[lang].title[stage];
/** A line as the voice says it, and as it stands on the page: with its label, or "It is home" would sound as if it were so already (#251) */
export const heard = ([label, t]) => (label ? `${label}: ${t}` : t);
/** {title, lines, then} of a part of the solution. lines: [[its label or '', the sentence, 'signs': it explains the signs], ...]; then: the lines when all its turns are made: what is so now, and the goal */
export function page(part, lang) {
  if (part.says) { const i = +(lang === 'he'), lines = part.says.map(s => ['', s.t[i]]); return { title: part.title[i], lines, then: part.after ? [['', part.after[i]]] : lines }; }      // a page of a lesson (lesson.js)
  const { title, lines, after } = told(part, lang);
  return { title, lines, then: after ? [[SAY[lang].now, after], lines[1]] : lines };
}
function told(part, lang) {
  const S = SAY[lang], t = S.title, w = said(lang), p = part, three = (now, goal, todo) => [[S.now, now], [S.goal, goal], [S.todo, todo]], plain = l => l.map(x => ['', x]);
  if (p.kind === 'done') return { title: t[p.stage], lines: plain(S.done[p.stage]()) };
  if (p.kind === 'begin') return p.pair ? { title: t.corner(w, p), lines: [[S.now, S.is(w, p)], [S.goal, S.wants(w, p)], ['', S.story[p.sub](w, p)]] } : { title: t[p.stage], lines: [...plain(S.begin[p.stage]()), ...(p.signs ? [['', S.signs, 'signs']] : [])] };
  if (p.kind === 'hold') return { title: t.hold(p.then), lines: three(...S.hold()), after: S.after.hold(p.top) };
  if (p.stage === 'shape') {
    const [now, goal, todo, after] = { free: [S.stuck, S.turns, S.free, S.after.free], point: [S.points, S.pointsTo, S.point, S.after.point], seek: [S.never, S.seekGoal, S.seek, S.after.seek], picture: [S.never, S.ready, S.these, S.after.ready] }[p.kind];
    return { title: t[p.sub], lines: three(now(w, p), (p.sub === '1.4' ? S.single : goal)(w, p), todo(w, p)), after: after(w, p) + (p.later ? ` ${S.later}` : '') };
  }
  const gate = p.stage !== 'advanced' && p.goal !== p.home, after = (p.to === p.home ? S.after.home : S.after.at)(w, p) + (gate && p.to === p.goal ? ` ${S.gate}` : '');      // gate: the goal of this page is the launch position
  if (p.kind === 'home') return { title: p.stage === 'advanced' ? t.straight(w, p) : t[p.sub] || t.home(p.sub), lines: three(S.is(w, p) + (p.stage === 'advanced' ? '' : ` ${p.name === 'straight' ? S.out : S.gate}`), S.until(w, p), (p.name === 'straight' ? S.straight : p.to === p.home ? S.home : S.on)(w, p)), after };
  return { title: (gate ? t.gate : p.name === 'top' ? t.circle : t.loop)(p.sub), lines: three(S.is(w, p), S.until(w, p), S[p.name](w, p)), after };
}
/** Where the piece of this page goes: its squares, and a cube on which they have its tiles. A corner: its next place; a centre: the same arm, where it must point; the single corner: where it lies at the end. null: nothing goes anywhere */
function goal(p, E) {
  if (p.kind === 'hold' || !p.moves.length && !p.pair) return null;
  if (p.pair) return p.to !== p.from ? [E.squaresAt(p.before, p.to), p.before] : null;
  const end = p.before.copy().turn(p.moves.join(' ')), ids = p.kind === 'point' ? armOf(end, p.side) : ['picture', 'seek'].includes(p.kind) ? singleOf(end) : null;
  return ids && !ids.every(id => (p.kind === 'point' ? armOf(p.before, p.side) : singleOf(p.before)).includes(id)) ? [ids, end] : null;
}
/** The outlines: pink what the page speaks of, cyan where it goes. cube: as it is now; made: how many turns of the page are made. The cyan one stays to the last turn (slot.js). line: in a lesson each sentence has its own; -1: the last one */
export function marks(part, cube, E, made = 0, line = -1, turning = made > 0 && made < part.moves.length) {
  const p = part, pink = ids => ({ ids, colour: 'orange' }), whole = made === p.moves.length, place = (ids, c) => slot(ids, c, p.moves, made);
  if (p.says) {      // (in a lesson the places are those of its first picture)
    const { marks: of } = p.says.at(line), is = c => m => m.colour === c, to = whole && made ? [] : of(p.before).filter(is('cyan'));
    return [...to.map(m => (p.moves.length ? place(m.ids, p.before) : m)), ...(turning && p.movers ? p.movers.map(x => pink(E.pairAt(cube, x))) : of(cube).filter(is('orange')))];      // the loop: while it turns, every corner that it moves has its outline (#3), not only the one that the page follows
  }
  const to = whole && made ? null : goal(p, E), cyan = to ? [place(...to)] : [];
  if (p.pair) return [...cyan, pink(E.pairAt(cube, p.pair))];
  if (p.kind === 'hold' || ['picture', 'seek'].includes(p.kind) && !(p.kind === 'picture' && whole)) return [...cyan, pink(singleOf(cube))];
  return p.side && p.kind !== 'picture' ? [...cyan, pink(armOf(cube, p.side))] : [];
}
/** The arrow from the piece to its place, before the first turn (#265). line: in a lesson the sentence; -1: the last one. faces: the hidden ones that are drawn */
export function flight(part, E, line = -1, faces) {
  const all = marks(part, part.before, E, 0, line), [[from, more], [to, two]] = ['orange', 'cyan'].map(c => all.filter(m => m.colour === c)); return from && to && !more && !two ? goes(from.ids, to.ids, faces) : [];
}
const ORDER = { advanced: ['yellow-green-red', 'yellow-blue-red', 'white-green-red', 'white-blue-red', 'yellow-green-orange'], beginner: ['yellow-green-red', 'white-blue-red', 'yellow-blue-red', 'white-green-red'] };
/** The corners that are in colour on this page; null: the whole cube is */
function inColour(p) {
  if (p.stage === 'end' || p.stage === 'top' || p.kind === 'begin' && !p.pair) return null;
  const order = ORDER[p.stage] || ORDER.beginner, upTo = p.pair ? order.indexOf(p.pair) + 1 : p.stage === 'bottom' ? 4 : 0;
  return p.stage === 'advanced' && upTo === 5 ? null : new Set(order.slice(0, upTo));
}
/** The small signs on the corners (#266), in steps 2 and 3, on those that are in colour: a cross: not home yet, a tick: it has come home on this page, a lock: home for good. [{ids: the tile it stands on, kind}]. Not in step 1 and not in a lesson. */
export function signs(part, cube, E) {
  const p = part; if (p.says || p.end || !['bottom', 'top', 'advanced'].includes(p.stage)) return [];
  const order = p.stage === 'advanced' ? ORDER.advanced : ORDER.beginner, now = p.pair ? order.indexOf(p.pair) : p.kind === 'done' ? 4 : -1, before = p.stage === 'top' ? order : order.slice(0, Math.max(0, now)), lit = inColour(p) || new Set(p.kind === 'begin' && p.stage === 'bottom' ? order : PAIRS), long = cube.long();
  return [...lit].map(pair => {
    const ids = E.pairAt(cube, pair), id = [...'UFRDLB'].map(f => ids.find(x => x[0] === f && kind(x) === 'corner')).find(Boolean);
    return { pair, ids: long[id] ? [id, long[id]] : [id], kind: !E.atHome(cube, pair) ? 'no' : before.includes(pair) ? 'safe' : 'yes' };
  });
}
/** The same signs after one turn (#276): each goes with its tile; lies that one on a hidden face now, the sign goes over to a side of its corner that is seen. cube: after the turn */
export function carried(signs, move, cube) {
  const to = carry(move), long = cube.long(), back = id => SPIN[id].some(v => v < 0), at = id => AT[id].join();
  return signs.map(s => { const ids = s.ids.map(id => to[id]), corner = ids.find(id => kind(id) === 'corner'), seen = back(corner) && [...'UFR'].map(f => CELLS.find(id => id[0] === f && at(id) === at(corner))).find(Boolean); return { ...s, ids: !seen ? ids : long[seen] ? [seen, long[seen]] : [seen] }; });
}
/** The signs when so many turns of the page are made: what they say changes only when all of them are */
export function signsAt(part, E, made) {
  const c = part.before.copy(); let l = signs(part, c, E); for (const m of part.moves.slice(0, made)) { c.turn(m); l = carried(l, m, c); }
  if (!made || made < part.moves.length) return l; const end = Object.fromEntries(signs(part, c, E).map(s => [s.pair, s.kind])); return l.map(s => ({ ...s, kind: end[s.pair] ?? s.kind }));
}
/** On a page of the loop, before its first turn: at each place of the loop how many times to do it from there, 0 at the launch position, or at home (Boaz, 2027-01-01). [{ids: a tile that is seen, number, colour: the corner's own number is pink, the 0 is cyan}] */
export function numbers(part, E) {
  const p = part; if (p.kind !== 'loop') return []; const way = p.name === 'top' ? CIRCLE : LOOP, end = way.indexOf(p.goal), long = p.before.long();
  return way.map((place, i) => { const ids = E.squaresAt(p.before, place), id = [...'FRU'].map(f => ids.find(x => x[0] === f && kind(x) === 'corner')).find(Boolean), number = (end - i + way.length) % way.length; return { place, ids: long[id] ? [id, long[id]] : [id], number, colour: place === p.from ? 'orange' : number ? null : 'cyan' }; });
}
/** What stands on the cube while it waits: the signs; before the first turn of a loop the numbers, and no sign at their places */
export function standing(part, E, made) {
  const l = signsAt(part, E, made), all = made ? [] : numbers(part, E), at = new Set(all.map(n => n.place)); return [...l.filter(s => !at.has(E.whereIs(part.before, s.pair)) || made), ...all];
}
/** In step 2, how many of its four corners are home for good on this page; null: another step, or its opening words (#281) */
export function homes(part, cube, E) {
  const p = part; if (p.says || p.stage !== 'bottom' || !p.pair) return p.kind === 'done' && p.stage === 'bottom' ? 4 : null;
  const four = ORDER.beginner; let n = four.indexOf(p.pair); while (n < 4 && E.atHome(cube, four[n])) n++; return n;      // with it those that come after it and are home already
}
/** Grey: the corners that don't matter on this page. In step 1 all of them; then those that are neither home for good nor the one that is looked at. */
export function dimmed(part, cube, E, line = -1) {
  if (part.says) { const { lit } = part.says.at(line), c = cube.copy(); if (lit) { const on = new Set(lit(cube)); for (const id in c.colours) if (!on.has(id)) c.colours[id] = 'grey'; } return c; }
  const p = part, lit = inColour(p); if (!lit) return cube;
  const c = cube.copy(); for (const pair of PAIRS) if (!lit.has(pair)) for (const id of E.pairAt(cube, pair)) c.colours[id] = 'grey';
  return c;
}
