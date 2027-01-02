// The lessons of the Tutorial: pages like those of a solution (engine.js), on the solved cube, in the guide's own words. app.js plays them as it plays the guiding.
// A link to one page:   #learn=moves&step=Up   (Up: U'). The name of a page never changes.
//   says    its sentences, one after the other: {t: [English, Hebrew], marks: cube => outlines, lit: cube => the squares in colour, all others grey; null: all, fresh: these outlines begin here}
//   after   the sentence when its turns are made
import { PAIRS, LAYER, PARTS, TO_ORANGE, TO_WHITE, armOf, singleOf } from './engine.js';
import { CELLS } from './cube.js';

export const LESSONS = ['puzzle', 'moves', 'shape', 'loop', 'circle'];
const pink = ids => ({ ids, colour: 'orange' }), cyan = ids => ({ ids, colour: 'cyan' }), WGR = 'white-green-red', WGO = 'white-green-orange', WBR = 'white-blue-red';
const PLACES = { UFL: ['top front left', 'למעלה מקדימה משמאל'], DFL: ['bottom front left', 'למטה מקדימה משמאל'], DBR: ['bottom back right', 'למטה מאחור מימין'], UBR: ['top back right', 'למעלה מאחור מימין'], UBL: ['top back left', 'למעלה מאחור משמאל'] };
export const LOOP = ['DFL', 'UFL', 'DBR', 'UBR', 'UBL'], CIRCLE = ['UFL', 'UBR', 'UBL'];      // the way of a corner, orange on top
/** The names of the turns: [the face, clockwise as you look at it from where] */
const TURN = { U: ['the top', 'למעלה'], F: ['the front', 'מקדימה'], R: ['the right', 'מימין'], B: ['the back', 'מאחור'], L: ['the left', 'משמאל'] };
/** What stands before each turn, so that the face is free: on the solved cube, for L with orange on top */
export const FIRST = { U: '', F: '', R: '', B: 'R', L: `${TO_ORANGE} U2` };
export const MOVES = ['U', "U'", 'U2', 'F', "F'", 'F2', 'R', "R'", 'R2', 'B', "B'", 'B2', 'L', "L'"], idOf = m => m.replace("'", 'p');

/** All pages of a lesson. E: the engine; solved: the guide's solved cube */
export function lesson(name, E, solved) {
  const pages = [], on = moves => solved.copy().turn(moves), pair = p => c => E.pairAt(c, p), single = c => [pink(singleOf(c))], arms = l => c => l.map(f => pink(armOf(c, f)));
  /** says: [[English, Hebrew, {marks, lit}], ...]; what a sentence doesn't set stays as it was */
  const page = (id, title, before, says, moves = '', after = null, movers = null) => {
    let marks = () => [], lit = null; const list = says.map(([en, he, m = {}]) => { if (m.marks) marks = m.marks; if ('lit' in m) lit = m.lit; return { t: [en, he], marks, lit, fresh: !!m.marks }; });
    pages.push({ stage: 'lesson', lesson: name, kind: 'lesson', id, title, before: before.copy(), moves: moves.split(' ').filter(Boolean), says: list, after, ...(movers && { movers }) }); return before.copy().turn(moves);
  };
  ({ puzzle, moves, shape, loop, circle })[name](); pages.forEach((p, i) => { p.nr = i + 1; }); pages[pages.length - 1].end = true; return pages;

  function puzzle() {
    const small = singleOf(solved).filter(id => id[0] === 'F'), tile = c => { const l = c.long(), a = CELLS.find(id => id[0] === 'F' && l[id]); return [a, l[a]]; };
    page('tiles', ['The tiles', 'האריחים'], solved, [
      ['This is the solved cube. A tile is one coloured plate on it.', 'זאת הקובייה הפתורה. אריח הוא לוח צבעוני אחד עליה.'],
      ['A long tile covers two squares.', 'אריח ארוך מכסה שתי משבצות.', { marks: c => [pink(tile(c))] }],
      ['A small tile covers one.', 'אריח קטן מכסה משבצת אחת.', { marks: () => [pink(small)] }],
      ['A long tile joins the two pieces under it, so they always move together.', 'אריח ארוך מחבר את שני החלקים שמתחתיו, ולכן הם תמיד זזים יחד.', { marks: c => [pink(tile(c))] }]]);
    page('hold', ['How to hold it', 'איך מחזיקים'], solved, [
      ['White on top, blue in front, orange on the right.', 'לבן למעלה, כחול מקדימה, כתום מימין.', { marks: c => ['U', 'F', 'R'].map(f => pink([f + '22'])) }],
      ['The centres, in the middle of the faces, never change their face.', 'הסתכלו על המרכזים, באמצע הפאות: הם אף פעם לא עוברים לפאה אחרת.'],
      ['Beside the cube: red, the left; green, the back; yellow, the bottom.', 'ליד הקובייה: אדום, משמאל; ירוק, מאחור; צהוב, למטה.', { marks: () => ['L', 'B', 'D'].map(f => pink([f + '22'])) }]]);
    page('centres', ['Four centres that turn', 'ארבעה מרכזים שמסתובבים'], solved, [
      ['The white, the blue, the orange and the green centre are long tiles.', 'המרכזים הלבן, הכחול, הכתום והירוק הם אריחים ארוכים.', { lit: c => ['U', 'F', 'R', 'B'].flatMap(f => armOf(c, f)), marks: arms(['U', 'F', 'R', 'B']) }],
      ['Each one points at a face. The white centre points left, at red.', 'כל אחד מצביע על פאה. המרכז הלבן מצביע שמאלה, על האדומה.', { marks: arms(['U']) }],
      ['When its face turns, it points another way.', 'כשהפאה שלו מסתובבת, הוא מצביע לכיוון אחר.']], 'U', ['Now it points to the back.', 'עכשיו הוא מצביע אחורה.']);
    const two = () => [...new Set(['L22', 'D22', solved.long().L22, solved.long().D22])];
    page('fixed', ['The red and yellow centre', 'המרכז האדום-צהוב'], solved, [
      ['The red and the yellow centre are stuck together.', 'המרכז האדום והמרכז הצהוב מחוברים זה לזה.', { lit: two, marks: () => [pink(two())] }],
      ['So the red and the yellow face never turn.', 'לכן הפאה האדומה והפאה הצהובה אף פעם לא מסתובבות.']]);
    page('corner', ['A long corner', 'פינה ארוכה'], on('R'), [
      ['A long corner has an edge stuck to it: they move as one piece.', 'לפינה ארוכה מחובר חלק צד: שניהם זזים כחלק אחד.', { lit: pair('yellow-blue-orange'), marks: c => [pink(pair('yellow-blue-orange')(c))] }],
      ['Its three colours are its name: yellow-blue-orange.', 'שלושת הצבעים שלה הם השם שלה: צהוב-כחול-כתום.'],
      ['Its home is where these three centres meet.', 'הבית שלה הוא המקום שבו שלושת המרכזים האלה נפגשים.', { lit: c => [...pair('yellow-blue-orange')(c), 'D22', 'F22', 'R22'], marks: c => [pink(pair('yellow-blue-orange')(c)), ...['D22', 'F22', 'R22'].map(id => cyan([id]))] }]], "R'", ['Now it is home.', 'עכשיו היא בבית.']);
    page('single', ['The single corner', 'הפינה הבודדת'], solved, [
      ['One corner has nothing stuck to it: the white-blue-orange one.', 'לפינה אחת לא מחובר כלום: הפינה לבן-כחול-כתום.', { lit: singleOf, marks: single }],
      ['It has three small tiles, and it is the only piece that moves alone.', 'יש לה שלושה אריחים קטנים, והיא החלק היחיד שזז לבדו.']]);
    page('free', ['When can a face turn?', 'מתי פאה יכולה להסתובב?'], on('F2'), [
      ['The blue centre points up, at white.', 'המרכז הכחול מצביע למעלה, על הלבנה.', { lit: null, marks: arms(['F']) }],
      ['It crosses the edge of the white face. So white is blocked: never use force.', 'הוא חוצה את הגבול של הפאה הלבנה. לכן היא חסומה: לא מפעילים כוח.'],
      ['Turn blue until nothing crosses. Then white is free.', 'סובבו את הכחולה עד ששום דבר לא חוצה. אז הלבנה חופשייה.']], 'F2 U', ['White has turned.', 'הלבנה הסתובבה.']);
    page('find', ['Find a free face', 'למצוא פאה חופשייה'], on('F2'), [
      ['A free face always has the single corner in it.', 'בפאה חופשייה תמיד נמצאת הפינה הבודדת.', { marks: single }],
      ['So look for the single corner, and try only its faces.', 'לכן חפשו את הפינה הבודדת, ונסו רק את הפאות שלה.']]);
    page('steps', ['Three steps', 'שלושה שלבים'], solved, [
      ['Step 1, the shape: every tile lies right, whatever the corners\' colours.', 'שלב 1, הצורה: כל אריח מונח נכון, בלי קשר לצבעי הפינות.', { marks: () => [], lit: c => [...['U', 'F', 'R', 'B'].flatMap(f => armOf(c, f)), ...two(), ...singleOf(c)] }],
      ['Step 2, the bottom layer: the four corners with red go home.', 'שלב 2, השכבה התחתונה: ארבע הפינות עם אדום הולכות הביתה.', { lit: c => [...['U', 'F', 'R', 'B'].flatMap(f => armOf(c, f)), ...two(), ...singleOf(c), ...[WGR, WBR, 'yellow-green-red', 'yellow-blue-red'].flatMap(p => pair(p)(c))] }],
      ['Step 3, the top layer: the last three corners go home. The cube is solved.', 'שלב 3, השכבה העליונה: שלוש הפינות האחרונות הולכות הביתה. הקובייה פתורה.', { lit: null }]]);
  }
  /** Every turn, each on a page of its own */
  function moves() {
    for (const m of MOVES) {
      const [en, he] = TURN[m[0]], from = { B: [' from behind', ' מאחור'], L: [' from the left', ' משמאל'] }[m[0]] || ['', ''];
      const how = m[1] === '2' ? ['The 2 means a half turn. Both ways end the same.', 'ה-2 פירושו חצי סיבוב. שני הכיוונים מגיעים לאותו מקום.'] : m[1] ? [`The stroke means anticlockwise, as you look straight at this face${from[0]}.`, `הגרש פירושו נגד כיוון השעון, כשמסתכלים ישר על הפאה${from[1]}.`] : [`The letter alone is a quarter turn clockwise, as you look straight at this face${from[0]}.`, `האות לבדה היא רבע סיבוב בכיוון השעון, כשמסתכלים ישר על הפאה${from[1]}.`];
      page(idOf(m), [`${m}: ${en}`, `\u2066${m}\u2069: ${he}`], on(FIRST[m[0]]), [
        m[0] === 'L' ? ['You need L only in steps 2 and 3, with orange on top.', 'את L צריך רק בשלבים 2 ו-3, כשהכתום למעלה.'] : [`${m[0]} is always ${en}, whatever colour is there.`, `${m[0]} היא תמיד הפאה ש${he}, בכל צבע.`], how], m);
    }
  }
  function shape() {
    const right = on(`${TO_ORANGE} ${LAYER.loop} ${TO_WHITE}`), last = PARTS.last[1], back = last.split(' ').reverse().map(m => (m[1] === '2' ? m : m[1] ? m[0] : m + "'")).join(' ');
    const matters = c => [...['U', 'F', 'R'].flatMap(f => armOf(c, f)), ...singleOf(c)], smalls = c => { const l = c.long(); return 'UFR'.split('').flatMap(f => CELLS.filter(id => id[0] === f && !l[id])); };
    page('goal', ['The goal of step 1', 'המטרה של שלב 1'], right, [
      ['The shape is the pattern that the long and the small tiles make.', 'הצורה היא הדוגמה שיוצרים האריחים הארוכים והקטנים.'],
      ['The corners are still mixed. That doesn\'t matter yet.', 'הפינות עדיין מעורבבות. זה עוד לא חשוב.', { lit: matters }]]);
    page('ready', ['How do you know it is right?', 'איך יודעים שהיא נכונה?'], right, [
      ['White on top, blue in front, orange on the right. Look only at these three faces.', 'לבן למעלה, כחול מקדימה, כתום מימין. הסתכלו רק על שלוש הפאות האלה.', { lit: matters }],
      ['The white centre points left.', 'המרכז הלבן מצביע שמאלה.', { marks: arms(['U']) }], ['The blue centre points down.', 'המרכז הכחול מצביע למטה.', { marks: arms(['F']) }], ['The orange centre points to the back.', 'המרכז הכתום מצביע אחורה.', { marks: arms(['R']) }],
      ['Only three tiles here are small: the single corner.', 'רק שלושה אריחים כאן קטנים: הפינה הבודדת.', { marks: single }]]);
    page('not', ['Not right yet', 'עדיין לא נכונה'], right.copy().turn(back), [
      ['The three centres are right here, but there are more small tiles in front.', 'כאן שלושת המרכזים נכונים, אבל יש עוד אריחים קטנים בפאות האלה.', { lit: null, marks: c => smalls(c).filter(id => !singleOf(c).includes(id)).map(id => pink([id])) }],
      ['The single corner is not in its place yet. Step 1.4 brings it.', 'הפינה הבודדת עדיין לא במקומה. שלב 1.4 מביא אותה.']], last, ['Now only the single corner has small tiles here. Step 1 is finished.', 'עכשיו רק לפינה הבודדת יש כאן אריחים קטנים. שלב 1 הסתיים.']);
    page('way', ['The way there', 'הדרך לשם'], right, [
      ['First turn white, until its centre points left.', 'קודם מסובבים את הלבנה, עד שהמרכז שלה מצביע שמאלה.', { lit: null, marks: arms(['U']) }], ['Then blue, until its centre points down.', 'אחר כך את הכחולה, עד שהמרכז שלה מצביע למטה.', { marks: arms(['F']) }],
      ['Then orange, until its centre points to the back.', 'אחר כך את הכתומה, עד שהמרכז שלה מצביע אחורה.', { marks: arms(['R']) }], ['A face doesn\'t turn? Then first turn another one that is free.', 'פאה לא מסתובבת? אז קודם מסובבים אחרת, שחופשייה.', { marks: () => [] }], ['Last comes the single corner.', 'בסוף באה הפינה הבודדת.', { marks: single }]]);
  }
  /** One corner on its way: a page for each time the sequence is done */
  /** movers: the corners that the sequence moves, all of them are outlined in the sentence about it and while it turns; then the one that the page follows */
  function rounds(way, id, title, p, seq, c, first, again, end) {
    const movers = way.map(x => PAIRS.find(q => E.whereIs(c, q) === x)), all = k => movers.map(q => pink(pair(q)(k)));
    for (let n = 0; n < way.length; n++) {
      const from = way[n], to = way[(n + 1) % way.length], goes = [`This corner is ${PLACES[from][0]}. It goes to the next place, ${PLACES[to][0]}.`, `הפינה הזאת נמצאת ${PLACES[from][1]}. היא עוברת למקום הבא, ${PLACES[to][1]}.`, { marks: k => (E.whereIs(k, p) === from ? [cyan(E.squaresAt(k, to)), pink(pair(p)(k))] : [pink(pair(p)(k))]) }];
      c = page(`${id}${n + 1}`, title(n + 1), c, [...(n ? [again] : first).map(([en, he, m]) => [en, he, { ...m, marks: all }]), goes], seq, n === way.length - 1 ? end : [`Now it is ${PLACES[to][0]}.`, `עכשיו היא ${PLACES[to][1]}.`], movers);
    }
    return c;
  }
  function loop() {
    let c = page('hold', ['Orange on top', 'כתום למעלה'], solved, [
      ['Step 1 is finished: every tile lies right.', 'שלב 1 הסתיים: כל אריח מונח נכון.'],
      ['Now turn the whole cube, without turning any face. The single corner stays in its place.', 'עכשיו סובבו את כל הקובייה, בלי לסובב אף פאה. הפינה הבודדת נשארת במקומה.', { marks: single }]], TO_ORANGE, ['Orange on top, white in front, blue on the right. Hold it like this until the end.', 'כתום למעלה, לבן מקדימה, כחול מימין. כך מחזיקים עד הסוף.']);
    page('places', ['Where a corner lies', 'איפה נמצאת פינה'], c, [
      ['Three words say it: top or bottom, front or back, left or right.', 'שלוש מילים אומרות את זה: למעלה או למטה, מקדימה או מאחור, משמאל או מימין.'],
      ['This corner is top front left.', 'הפינה הזאת נמצאת למעלה מקדימה משמאל.', { marks: k => [pink(E.squaresAt(k, 'UFL'))] }], ['This one is bottom back right.', 'הפינה הזאת נמצאת למטה מאחור מימין.', { marks: k => [pink(E.squaresAt(k, 'DBR'))] }]]);
    c = rounds(LOOP, 'loop', n => [`The loop, ${n} of 5`, `הלולאה, ${n} מתוך 5`], WGR, LAYER.loop, c, [['The loop is one short sequence. It sends five corners on, each to the next place.', 'הלולאה היא רצף קצר אחד. היא מעבירה חמש פינות, כל אחת למקום הבא.', { lit: k => LOOP.flatMap(x => E.squaresAt(k, x)) }]], ['The same loop again.', 'שוב אותה לולאה.', { lit: k => LOOP.flatMap(x => E.squaresAt(k, x)) }],
      ['After five loops every corner is back. So the loop brings a corner to any of the five places.', 'אחרי חמש לולאות כל פינה חזרה. כך הלולאה מביאה פינה לכל אחד מחמשת המקומות.']);
    page('out', ['Two corners stay', 'שתי פינות נשארות'], c, [
      ['Two places are not in the loop: bottom front right and bottom back left.', 'שני מקומות אינם בלולאה: למטה מקדימה מימין, ולמטה מאחור משמאל.', { lit: k => ['DFR', 'DBL'].flatMap(x => E.squaresAt(k, x)), marks: k => ['DFR', 'DBL'].map(x => pink(E.squaresAt(k, x))) }],
      ['A corner whose home is there goes through a launch position: the loop brings it to this position, and from there one move takes it home.', 'פינה שהבית שלה שם עוברת דרך עמדת הזינוק: הלולאה מביאה אותה אל העמדה, ומשם מהלך אחד מביא אותה הביתה.']]);
  }
  function circle() {
    const top = k => CIRCLE.flatMap(x => E.squaresAt(k, x));
    const c = rounds(CIRCLE, 'circle', n => [`The top loop, ${n} of 3`, `הלולאה העליונה, ${n} מתוך 3`], WGO, LAYER.top, on(TO_ORANGE), [['The bottom layer is ready. The top loop moves only the three long corners on top.', 'השכבה התחתונה מוכנה. הלולאה העליונה מזיזה רק את שלוש הפינות למעלה.', { lit: top }]], ['The top loop again.', 'שוב הלולאה העליונה.', { lit: top }],
      ['It is home, and the other two came home with it.', 'היא בבית, ושתי האחרות הגיעו הביתה יחד איתה.']);
    page('one', ['Look at one corner only', 'מסתכלים רק על פינה אחת'], c, [
      ['When one of the three is home, all three are home.', 'כשאחת מהשלוש בבית, שלושתן בבית.', { lit: null, marks: () => [] }], ['So do the top loop until this corner is home: 2 times at most.', 'לכן עושים את הלולאה העליונה עד שהפינה הזאת בבית: לכל היותר פעמיים.', { marks: k => [pink(pair(WGO)(k))] }]]);
  }
}
