// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in words.js (the 4x4's own) and he3.js (the 3x3 steps).
import { he, shown } from './he3.js';
import { SAID, TEXT } from './words.js';
export const page = { lang: 'en' };
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, F = { white: 'לבנה', yellow: 'צהובה', blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה' };      // he: colour; she: face, edge
const ltr = t => `\u2066${t}\u2069`;
const UI = {
  // the first screen
  '4x4: guided': 'קובייה 4x4: פתרון מודרך', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Home': 'דף הבית', 'Back': 'חזרה',
  'Scramble a 4x4, or choose a ready one. Then follow, move by move, to the solved cube.': 'ערבבו קובייה 4x4, או בחרו קובייה מוכנה. אחר כך עקבו, מהלך אחר מהלך, עד הקובייה הפתורה.',
  'Free, nothing to install, no sign-up. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  'Scramble': 'ערבוב', 'Ready cube': 'קובייה מוכנה', 'Scramble a cube': 'לערבב קובייה', 'Choose a ready cube': 'לבחור קובייה מוכנה', 'My cubes': 'הקוביות שלי',
  // my cubes
  'Tap a cube to go on with it. The last five stay here, and all those with a name.': 'לחצו על קובייה כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.', 'No cubes yet. A cube that you start is kept here, and you can give it a name.': 'אין עדיין קוביות. קובייה שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.', 'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו לאתר לשמור נתונים (עוגיות).',
  'Last cube': 'הקובייה האחרונה', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'A name for this cube': 'שם לקובייה', 'OK': 'אישור', 'Cancel': 'ביטול', 'Delete': 'מחיקה', 'Delete this cube?': 'למחוק את הקובייה?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Solved. Tap to start again.': 'פתורה. לחצו כדי להתחיל מחדש.', 'From the start': 'מההתחלה',
  // a ready cube, a scramble
  'Choose a cube': 'בחרו קובייה', 'From the last layer alone to a whole cube.': 'מהשכבה האחרונה בלבד ועד קובייה שלמה.', 'Another': 'ערבוב אחר', 'Start': 'התחלה', 'What comes up on the way': 'מה יקרה בדרך',
  'With a solved cube in your hand: white face on top, blue face in front. Do these moves:': 'עם קובייה פתורה ביד: הפאה הלבנה למעלה, הפאה הכחולה מקדימה. עשו את המהלכים האלה:',
  'R: the outer layer. Rw: two layers together.': '\u2066R\u2069: השכבה החיצונית. \u2066Rw\u2069: שתי שכבות יחד.',
  'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם קובייה ביד? פשוט התחילו וצפו.',
  'special case A': 'מקרה מיוחד A', 'special case B': 'מקרה מיוחד B', 'special cases A and B': 'מקרים מיוחדים A ו-B', 'no special case': 'בלי מקרה מיוחד',
  // lost
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו בקובייה, והשוו שוב.', 'Hold it as in the picture.': 'החזיקו אותה כמו בתמונה.',
  // the guiding
  'After': 'אחרי', 'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא',
  'Centres': 'מרכזים', 'Edge pairs': 'זוגות צלעות', 'White cross': 'הצלב הלבן', 'White corners': 'הפינות הלבנות', 'Second layer': 'השכבה השנייה', 'Yellow cross': 'הצלב הצהוב', 'Corners to their places': 'הפינות למקומות שלהן', 'Turn the corners': 'סיבוב הפינות',
  'Your cube': 'הקובייה שלכם', 'The cube you chose': 'הקובייה שבחרתם', 'The scrambled cube': 'הקובייה המעורבבת', 'A dot': 'נקודה', 'An L': 'צורת L', 'A line': 'קו', 'The side colours': 'צבעי הצדדים', 'The last turn': 'הסיבוב האחרון', 'The next corner': 'הפינה הבאה', 'Turn the corner': 'סיבוב הפינה', 'Solved!': 'פתורה!', 'No answer': 'אין תשובה',
  'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Advanced starts after these moves.': 'עוברים למתקדמים אחרי המהלכים האלה.', 'Beginner starts after these moves.': 'עוברים למתחילים אחרי המהלכים האלה.', 'Advanced starts after this piece.': 'עוברים למתקדמים אחרי החלק הזה.', 'Beginner starts after this piece.': 'עוברים למתחילים אחרי החלק הזה.', 'This is an example.': 'זו דוגמה.', 'Your cube must look like this now.': 'כך הקובייה צריכה להיראות עכשיו.', 'Fast forward': 'קדימה מהר', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם', 'Skip to the solved cube': 'לדלג לקובייה הפתורה', 'Your cube must look like this, or press Home.': 'כך הקובייה צריכה להיראות. אם לא, לחצו על דף הבית.',
  'The guide has changed. This page may not follow it yet.': 'המדריך השתנה. ייתכן שהדף עוד לא מתאים לו.', 'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.', 'The cubes could not be loaded. Check your connection and try again.': 'אי אפשר לטעון את הקוביות. בדקו את החיבור ונסו שוב.',
  // for a screen reader
  'The scrambled cube, the hidden faces next to it': 'הקובייה המעורבבת, והפאות הנסתרות לידה', 'How to go': 'איך ללמוד', 'How your cube should look, from the front and right, the hidden faces next to it': 'כך הקובייה שלכם צריכה להיראות, מקדימה ומימין, והפאות הנסתרות לידה', 'Your cube now, from the front and right, the hidden faces next to it': 'הקובייה שלכם עכשיו, מקדימה ומימין, והפאות הנסתרות לידה',
  // the names of the hidden faces, on the picture
  left: 'שמאל', back: 'אחור', front: 'קדימה', right: 'ימין', bottom: 'למטה',
  ...M,
};
const turns = n => (+n === 1 ? 'סיבוב אחד' : `${n} סיבובים`), kind = { corner: 'פינה', edge: 'צלע' };
/** White-blue edge -> צלע לבנה-כחולה; a corner has three colours, so they are colours of their own: פינה לבן-כחול-אדום */
const piece = (cols, k) => `${kind[k]} ${cols.toLowerCase().split('-').map(c => (k === 'edge' ? F : M)[c]).join('-')}`;
const LIKE = [
  [/^the (\w+) face on top and the (\w+) face in front$/, (_, a, b) => `הפאה ה${F[a]} למעלה והפאה ה${F[b]} מקדימה`],
  [/^Hold it with (.*)\.$/, (_, hold) => `החזיקו אותה כש${T(hold)}.`],
  [/^Step (\d) of 3: ([^·]+)(?: · (\d+) of (\d+) done)?$/, (_, n, name, done, all) => `שלב ${n} מתוך 3: ${T(name)}${done ? ` · ${done} מתוך ${all}` : ''}`],
  [/^3x3 step (\d) of 6: ([^·]+)(?: · (\d) of 4 done)?$/, (_, n, name, done) => `3x3, שלב ${n} מתוך 6: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^(3x3 step|Step) (\d) in the guide$/, (_, w, n) => `${w === 'Step' ? '' : '3x3, '}שלב ${n} במדריך`], [/^Skip to: (.*)$/, (_, name) => `לדלג אל: ${T(name)}`],
  [/^(\d) of (\d)$/, (_, a, b) => `חלק ${a} מתוך ${b}`],
  [/^([A-Za-z]+(?:-[a-z]+){1,2}) (corner|edge)$/, (_, cols, k) => piece(cols, k)],
  [/^(.*) · (\d+) turns$/, (_, what, k) => `${T(what)} · ${turns(k)}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after (\S+?)|(, the cube you started with))?\.$/, (_, n, move, first) => `${n ? `${turns(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${ltr(move)}` : first ? ', הקובייה שהתחלתם איתה' : ''}.`],
];
const OWN = new Map(Object.values(TEXT).filter(([en]) => !en.includes('{')));
/** A text of the page in its language. A text without a Hebrew one stays English: test/guide.mjs finds it. */
export function T(t) {
  if (page.lang === 'en' || !t) return t;
  if (UI[t]) return UI[t];
  const said = SAID.get(t) || OWN.get(t) || he(t); if (said) return shown(said);
  for (const [like, make] of LIKE) if (like.test(t)) return t.replace(like, make);
  return t;
}
const first = new WeakMap();                                       // what stands in index.html, in English
/** Turns the page itself: its texts, its direction. What the code writes goes through T(). */
export function turnPage(lang, doc = document) {
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr'; doc.title = T('4x4: guided');
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); e.setAttribute('aria-label', T(first.get(e))); }
}
