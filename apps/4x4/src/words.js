// Every sentence of the 4x4's own part, English and Hebrew side by side: [English, Hebrew]. The words are the guide's, short. The 3x3 steps keep the sentences of the 3x3 app.
// A part in {…} is filled in by say(); a colour gets the form that the Hebrew needs. Hebrew as in the 3x3 app: צלע, פינה, פאה, שכבה, מרכז; a pair is זוג; the reader in the plural.
// Without vowel points: they come with the voice (#351), like ../beginner-3x3/src/he.js.
const EN = { W: 'white', Y: 'yellow', B: 'blue', R: 'red', G: 'green', O: 'orange' };
const HE = { W: ['לבן', 'לבנים'], Y: ['צהוב', 'צהובים'], B: ['כחול', 'כחולים'], R: ['אדום', 'אדומים'], G: ['ירוק', 'ירוקים'], O: ['כתום', 'כתומים'] };      // one; more than one

export const TEXT = {
  // the steps
  step1: ['Step 1: centres', 'שלב 1: המרכזים'],
  step2: ['Step 2: edge pairs', 'שלב 2: זוגות הצלעות'],
  step3: ['Step 3: like a 3x3', 'שלב 3: כמו קובייה 3x3'],
  caseA: ['Special case A: one pair is flipped', 'מקרה מיוחד A: זוג אחד הפוך'],
  caseB: ['Special case B: two corners to swap', 'מקרה מיוחד B: שתי פינות להחלפה'],
  goal1: ['The goal: the four centre pieces of each side have one colour.', 'המטרה: לארבעת חלקי המרכז של כל פאה יש צבע אחד.'],
  goal2: ['The goal: all 12 pairs are joined.', 'המטרה: כל 12 הזוגות מחוברים.'],
  goal3: ['A pair is now one edge, and four centre pieces are one centre. From here only the outer layers turn.', 'מעכשיו זוג הוא צלע אחת, וארבעה חלקי מרכז הם מרכז אחד. מכאן מסתובבות רק השכבות החיצוניות.'],
  done1: ['All six centres are done.', 'כל ששת המרכזים מוכנים.'],
  done2: ['All 12 pairs are joined.', 'כל 12 הזוגות מחוברים.'],
  // step 1
  firstSide: ['We start with {colour}. This side has the most {colour}.', 'מתחילים עם {colour}. בפאה הזאת יש הכי הרבה {colour}.'],
  opposite: ['{Colour} goes on the side opposite {other}.', 'ה{colour} בא בפאה שמול ה{other}.'],
  blueSide: ['Yellow on top. Now {colour}: this side has the most of it.', 'צהוב למעלה. עכשיו {colour}: בפאה הזאת יש הכי הרבה ממנו.'],
  nextSide: ['Yellow on top. The next side on the right is {colour}.', 'צהוב למעלה. הפאה הבאה מימין: {colour}.'],
  row: ['A whole row: it brings {n} {colour} pieces more.', 'שורה שלמה: היא מביאה עוד {n} חלקים {colours}.'],
  one: ['One {colour} piece: from the front left of the bottom to the upper left of the front.', 'חלק {colour} אחד: מהמרכז התחתון, קדימה משמאל, אל המרכז הקדמי, למעלה משמאל.'],
  sideDown: ['The {colour} piece is on another side. We turn that side to the bottom.', 'החלק ה{colour} בפאה אחרת. מסובבים את הפאה הזאת למטה.'],
  behind: ['The {colour} piece is at the back. First we bring it to the bottom.', 'החלק ה{colour} מאחור. קודם מביאים אותו למטה.'],
  behindHow: ['The whole cube turns, the piece goes to the front there, and the cube turns back. Now the piece is at the bottom.', 'כל הקובייה מסתובבת, החלק עולה שם לפאה הקדמית, והקובייה חוזרת. עכשיו החלק למטה.'],
  lastSide: ['Orange is done too: no other colour is left.', 'גם הכתום מוכן: לא נשאר צבע אחר.'],
  // step 2
  openLeft: ['We bring an edge that is not joined to the front left.', 'מביאים צלע לא מחוברת לקדימה משמאל.'],
  partner: ['Here is the other piece with the same two colours: {colour} and {other}. We bring it to the front right.', 'הנה החלק השני עם אותם שני צבעים: {colour} ו{other}. מביאים אותו לקדימה מימין.'],
  flip: ['The colours in front are different. We turn the right edge round.', 'הצבעים מקדימה שונים. הופכים את הצלע הימנית.'],
  join: ['The same colour in front on both: slice, flip, slice back.', 'אותו צבע מקדימה בשניהם: מזיזים שכבה, הופכים, מחזירים.'],
  lastTwo: ['The last two pairs: the same moves join both.', 'שני הזוגות האחרונים: אותם מהלכים מחברים את שניהם.'],
  // what the guiding adds: the plan, turning the whole cube, what comes to its place first
  plan: ['We solve it in three steps: centres, edge pairs, then like a 3x3.', 'פותרים בשלושה שלבים: מרכזים, זוגות צלעות, ואז כמו קובייה 3x3.'],
  already1: ['All six centres are done already.', 'כל ששת המרכזים כבר מוכנים.'],
  already2: ['All 12 pairs are joined already.', 'כל 12 הזוגות כבר מחוברים.'],
  some1: ['Centres that are done already: {n}.', 'מרכזים שכבר מוכנים: {n}.'],
  some2: ['Pairs that are joined already: {n}.', 'זוגות שכבר מחוברים: {n}.'],
  setRow: ['The row comes to the left of the bottom, its place to the right of the front.', 'השורה באה למטה משמאל, והמקום שלה לקדימה מימין.'],
  setOne: ['The piece comes to the front left of the bottom, its place to the upper left of the front.', 'החלק בא למרכז התחתון, קדימה משמאל, והמקום שלו למרכז הקדמי, למעלה משמאל.'],
  "holdx": ['Turn the whole cube, x: the front goes to the top.', 'סובבו את כל הקובייה, x: הפאה הקדמית עוברת למעלה.'],
  "holdx'": ["Turn the whole cube, x': the top comes to the front.", "סובבו את כל הקובייה, x': הפאה העליונה עוברת קדימה."],
  "holdx2": ['Turn the whole cube, x2: the bottom comes to the top.', 'סובבו את כל הקובייה, x2: הפאה התחתונה עוברת למעלה.'],
  "holdz": ['Turn the whole cube, z: the left side goes to the top.', 'סובבו את כל הקובייה, z: הפאה השמאלית עוברת למעלה.'],
  "holdz'": ["Turn the whole cube, z': the right side goes to the top.", "סובבו את כל הקובייה, z': הפאה הימנית עוברת למעלה."],
  "holdz2": ['Turn the whole cube, z2: the bottom comes to the top.', 'סובבו את כל הקובייה, z2: הפאה התחתונה עוברת למעלה.'],
  // the headings
  centreName: ['The {colour} centre', 'המרכז ה{colour}'],
  rowName: ['A whole row', 'שורה שלמה'],
  oneName: ['One piece', 'חלק אחד'],
  openName: ['The next pair', 'הזוג הבא'],
  partnerName: ['The other piece', 'החלק השני'],
  flipName: ['Turn it round', 'הופכים אותו'],
  joinName: ['Join the pair', 'מחברים את הזוג'],
  againPairsName: ['Once more: edge pairs', 'עוד פעם: זוגות הצלעות'],
  againSidesName: ['Once more: the side colours', 'עוד פעם: צבעי הצדדים'],
  // the special cases
  noMistake: ['You made no mistake. A 4x4 can do this, a 3x3 can\'t.', 'לא טעיתם. בקובייה 4x4 זה יכול לקרות, בקובייה 3x3 לא.'],
  countUpOne: ['Count the yellow pairs that face up: one. So one pair is flipped.', 'סופרים את הזוגות שהצהוב שלהם למעלה: אחד. אז זוג אחד הפוך.'],
  countUpThree: ['Count the yellow pairs that face up: three. So one pair is flipped.', 'סופרים את הזוגות שהצהוב שלהם למעלה: שלושה. אז זוג אחד הפוך.'],
  flippedFront: ['A pair that doesn\'t face up comes to the top front.', 'זוג שהצהוב שלו לא למעלה בא לקדימה למעלה.'],
  flippedShort: ['The inner right layer and the top, four times, and the inner layer once more.', 'השכבה הפנימית הימנית והשכבה העליונה, ארבע פעמים, ועוד פעם אחת השכבה הפנימית.'],
  flippedLong: ['These moves turn only this pair over. Everything else stays.', 'המהלכים האלה הופכים רק את הזוג הזה. כל השאר נשאר.'],
  againPairs: ['Four pairs are apart now. We join them again, then we do step 3 once more.', 'עכשיו ארבעה זוגות נפרדו. מחברים אותם שוב, ואז חוזרים על שלב 3.'],
  countCorners: ['Count the yellow corners in their places: just two. So two corners must be swapped.', 'סופרים את הפינות הצהובות שבמקום שלהן: רק שתיים. אז צריך להחליף שתי פינות.'],
  swapMoves: ['Only half turns. The front and the back pair on top change places.', 'רק חצאי סיבוב. הזוג הקדמי והזוג האחורי למעלה מתחלפים.'],
  againSides: ['Back to the side colours of the cross. This time the corners come right.', 'חוזרים לצבעי הצד של הצלב. הפעם הפינות יסתדרו.'],
  // ready cubes and Scramble
  d01: ['One pair is flipped, one faces up', 'זוג אחד הפוך, אחד פונה למעלה'],
  d02: ['One pair is flipped, three face up', 'זוג אחד הפוך, שלושה פונים למעלה'],
  d03: ['Two corners to swap, side by side', 'שתי פינות להחלפה, זו ליד זו'],
  d04: ['Two corners to swap, diagonal', 'שתי פינות להחלפה, באלכסון'],
  d05: ['One pair is flipped, another cube', 'זוג אחד הפוך, קובייה אחרת'],
  d06: ['The last layer, no special case', 'השכבה האחרונה, בלי מקרה מיוחד'],
  d07: ['Like a 3x3', 'כמו קובייה 3x3'],
  d08: ['The last two pairs', 'שני הזוגות האחרונים'],
  d09: ['Three centres are done', 'שלושה מרכזים מוכנים'],
  d10: ['A whole cube', 'קובייה שלמה'],
  d11: ['A hard cube', 'קובייה קשה'],
  any: ['Any cube', 'כל קובייה'],
  none: ['No special case', 'בלי מקרה מיוחד'],
  A: ['One pair is flipped', 'זוג אחד הפוך'],
  B: ['Two corners to swap', 'שתי פינות להחלפה'],
  both: ['Both special cases', 'שני המקרים המיוחדים'],
};
/** English -> Hebrew, of all that was said so far: the steps keep the English, text.js looks here for the other one. */
export const SAID = new Map();
/** One sentence: say('row', {colour: 'B', n: 2}) -> {en, he} */
export function say(id, { colour, other, n } = {}) {
  if (!TEXT[id]) throw new Error('no such sentence: ' + id);
  const fill = (t, one, many = one) => t.replace(/\{(\w+)\}/g, (_, k) => { const v = { colour: colour && one(colour), colours: colour && many(colour), other: other && one(other), n, Colour: colour && one(colour)[0].toUpperCase() + one(colour).slice(1) }[k]; if (v === undefined) throw new Error(`${id}: {${k}} is not given`); return v; });
  const said = { en: fill(TEXT[id][0], c => EN[c]), he: fill(TEXT[id][1], c => HE[c][0], c => HE[c][1]) }; SAID.set(said.en, said.he); return said;
}
/** What the app says about one answer of engine.js, in the 4x4's own steps and special cases: the reason in a sentence, and no reason that the reader can't see. [] : a sentence of the 3x3 app. */
export function tell(step, hit) {
  const { colour } = hit, c = { colour };
  if (hit.do === 'again') return [say(hit.step === 'pairs' ? 'againPairs' : 'againSides')];
  if (step === 'centres') {
    if (hit.do === 'done') return [say('lastSide'), say('done1')];
    if (hit.do === 'hold') return [colour === 'W' ? say('firstSide', c) : colour === 'Y' ? say('opposite', { colour, other: 'W' }) : say(colour === 'B' ? 'blueSide' : 'nextSide', c)];
    if (hit.rule.case === 'centre-row') return [say('row', { colour, n: hit.brings })];
    return hit.behind ? [say('behind', c), say('behindHow')] : [...(hit.before.some(m => m[0] === 'z') ? [say('sideDown', c)] : []), say('one', c)];
  }
  if (step === 'pairs') {
    if (hit.do === 'done') return [say('done2')];
    if (hit.do !== 'case') return [hit.rule ? say('partner', { colour: hit.piece[0], other: hit.piece[1] }) : say('openLeft')];
    return [say(hit.rule.case === 'edge-flip' ? 'flip' : hit.open === 2 ? 'lastTwo' : 'join')];
  }
  if (hit.flipped) return [say(hit.up === 1 ? 'countUpOne' : 'countUpThree'), hit.do === 'case' ? say(hit.rule.long ? 'flippedLong' : 'flippedShort') : say('flippedFront')];
  if (hit.do === 'case' && hit.rule.case === 'corner-swap') return [say('countCorners'), say('swapMoves')];
  return [];
}
