// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { M, he } from './he.js';
export const page = { lang: 'en' };
const MOVE = { 'Right down': 'ימין למטה', 'Right up': 'ימין למעלה', 'Left down': 'שמאל למטה', 'Left up': 'שמאל למעלה' };
const UI = {
  'Polaris Cube': 'פולאריס קיוב', 'Under construction': 'בבנייה', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'New cube': 'קובייה חדשה', 'Back': 'חזרה',
  'The app shows you each move of Step 1, the corners. The stars and the leaves come later.': 'האפליקציה מראה לכם כל מהלך של שלב 1, הפינות. הכוכבים והעלים יבואו אחר כך.',
  'Free, nothing to install, no sign-up. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  'Scramble': 'ערבוב', 'Ready one': 'קובייה מוכנה', 'Turn it': 'לשחק', 'Scramble a cube': 'לערבב קובייה', 'Choose a ready cube': 'לבחור קובייה מוכנה', 'Turn a live cube': 'לסובב קובייה חיה', 'My cubes': 'הקוביות שלי',
  'Tap a cube to go on with it. The last five stay here, and all those with a name.': 'לחצו על קובייה כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.',
  'No cubes yet. A cube that you start is kept here, and you can give it a name.': 'אין עדיין קוביות. קובייה שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.',
  'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו נתוני אתר (קובצי Cookie) לאתר הזה.',
  'Last cube': 'הקובייה האחרונה', 'The scrambled cube': 'הקובייה המעורבבת', 'The cube you chose': 'הקובייה שבחרתם', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'Delete': 'מחיקה', 'A name for this cube': 'שם לקובייה', 'OK': 'אישור', 'Cancel': 'ביטול',
  'Delete this cube?': 'למחוק את הקובייה הזאת?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Done. Tap to start again.': 'גמורה. לחצו כדי להתחיל שוב.', 'From the start': 'מההתחלה',
  'Choose a cube': 'בחרו קובייה', 'From one missing corner to a mixed cube.': 'מפינה אחת חסרה ועד קובייה מעורבבת.', 'One corner is missing': 'חסרה פינה אחת', 'One corner, the other way': 'פינה אחת, בכיוון השני', 'Two corners are missing': 'חסרות שתי פינות', 'Another mixed cube': 'עוד קובייה מעורבבת',
  'The cubes could not be loaded. Check your connection and try again.': 'אי אפשר היה לטעון את הקוביות. בדקו את החיבור ונסו שוב.', "This browser can't draw the cube.": 'הדפדפן הזה לא יכול לצייר את הקובייה.',
  'Another': 'ערבוב אחר', 'Start': 'התחלה', 'With a solved cube in your hand, orange on top, yellow in front: twist every corner half a click anticlockwise. Then do these moves:': 'עם קובייה פתורה ביד: כתום למעלה, צהוב מקדימה. פתלו כל פינה חצי נקישה נגד כיוון השעון. אחר כך עשו את המהלכים האלה:',
  'Right, Left: the two top corners in front. Down: its top goes to the front, one click.': 'ימין, שמאל: שתי הפינות העליונות מקדימה. למטה: החלק העליון עובר קדימה, נקישה אחת.',
  'then turn the whole cube left': 'ואז סובבו את כל הקובייה שמאלה', 'then tip it back: the front goes to the top': 'ואז הטו אותה לאחור: הצד הקדמי עובר למעלה', 'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם קובייה ביד? פשוט התחילו וצפו.',
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one move back': 'לא, מהלך אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which move went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה מהלך השתבש? בטלו אותו בקובייה, והשוו שוב.',
  'Slow': 'לאט', 'Normal': 'רגיל', 'Fast': 'מהר', 'How fast': 'כמה מהר', 'How to go': 'איך ללמוד', 'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Fast forward': 'קדימה מהר',
  'The corners': 'הפינות', 'The stars': 'הכוכבים', 'The leaves': 'העלים', 'Half a click': 'חצי נקישה', 'The first corner': 'הפינה הראשונה', 'Turn left': 'סובבו שמאלה', 'Which corner is next?': 'איזו פינה הבאה?', 'The corners are done': 'הפינות גמורות', 'No answer': 'אין תשובה', 'straight on': 'מבט ישר',
  'Skip to the end of Step 1': 'לדלג לסוף שלב 1', 'Back to the start of the step. Twice: the previous step': 'לתחילת השלב. פעמיים: השלב הקודם',
  'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Your cube must look like this now.': 'עכשיו הקובייה שלכם צריכה להיראות כך.', 'Your cube must look like this, or press New cube.': 'הקובייה שלכם צריכה להיראות כך, או לחצו על קובייה חדשה.',
  'Advanced starts after this corner.': 'עוברים למתקדמים אחרי הפינה הזאת.', 'Beginner starts after this corner.': 'עוברים למתחילים אחרי הפינה הזאת.',
  'Your cube now, from the front, the top and the right': 'הקובייה שלכם עכשיו, מקדימה, מלמעלה ומימין', 'The scrambled cube, from the front, the top and the right': 'הקובייה המעורבבת, מקדימה, מלמעלה ומימין', 'How your cube should look, from the front, the top and the right': 'כך הקובייה שלכם צריכה להיראות, מקדימה, מלמעלה ומימין',
  // the live cube
  'Twist every corner half a click': 'לפתל כל פינה חצי נקישה', 'Twist every corner back half a click': 'לפתל כל פינה חצי נקישה חזרה', 'Undo': 'ביטול מהלך', 'Reset': 'איפוס',
  'Tap a corner, then turn or twist it.\nSwipe the cube to see all its sides.': 'לחצו על פינה, ואז סובבו או פתלו אותה.\nהחליקו על הקובייה כדי לראות את כל הצדדים.', 'In the cube shape nothing turns. First twist every corner half a click.': 'כשהצורה היא קובייה, שום דבר לא מסתובב. קודם פתלו כל פינה חצי נקישה.',
  'Turn': 'סיבוב', 'Twist': 'פיתול', ': half the puzzle': ': חצי מהפאזל', ': one corner': ': פינה אחת', 'The Polaris Cube. Tap a corner to choose it.': 'הפולאריס קיוב. לחצו על פינה כדי לבחור אותה.', 'Turn the whole cube to the left': 'לסובב את כל הקובייה שמאלה', 'Turn the whole cube to the right': 'לסובב את כל הקובייה ימינה',
  'Half the puzzle moves, the rest stays': 'חצי מהפאזל זז, השאר נשאר', 'One corner moves, the rest stays': 'פינה אחת זזה, השאר נשאר', 'Turn anticlockwise': 'לסובב נגד כיוון השעון', 'Turn clockwise': 'לסובב עם כיוון השעון', 'Twist anticlockwise': 'לפתל נגד כיוון השעון', 'Twist clockwise': 'לפתל עם כיוון השעון',
  ...MOVE,
};
const moves = n => (+n === 1 ? 'מהלך אחד' : `${n} מהלכים`), AFTER = { 'the turn to the left': 'הסיבוב שמאלה', 'the whole puzzle was turned': 'שסובבתם את כל הפאזל', 'every corner was twisted half a click': 'שפיתלתם כל פינה חצי נקישה' };
const LIKE = [
  [/^Step (\d) of 3: ([^·]+?)(?: · (\d) of 4 done)?$/, (_, n, name, done) => `שלב ${n} מתוך 3: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^White-(\w+) corner$/, (_, c) => `פינה לבן-${M[c]}`], [/^Step (\d) · (\d+) turns?$/, (_, n, k) => `שלב ${n} · ${k === '1' ? 'סיבוב אחד' : `${k} סיבובים`}`],
  [/^(?:Now|(\d+) moves? back)(?:, just after ([^,]+?)|(, the cube you started with))?\.$/, (_, n, move, first) => `${n ? `${moves(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${AFTER[move] || MOVE[move] || move}` : first ? ', הקובייה שהתחלתם איתה' : ''}.`],
];
/** A text of the page in its language. A text without a Hebrew one stays English: test/hebrew.mjs finds it. */
export function T(t) {
  if (page.lang === 'en' || !t) return t;
  if (UI[t]) return UI[t];
  const said = he(t); if (said) return said;
  for (const [like, make] of LIKE) if (like.test(t)) return t.replace(like, make);
  return t;
}
const first = new WeakMap();                                       // what stands in index.html, in English
/** Turns the page itself: its texts, its direction. What the code writes goes through T(). */
export function turnPage(lang, doc = document) {
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr';
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); e.setAttribute('aria-label', T(first.get(e))); }
}
