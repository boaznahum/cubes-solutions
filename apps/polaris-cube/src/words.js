// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { M, he } from './he.js';
export const page = { lang: 'en' };
const MOVE = { 'Right down': 'ימין למטה', 'Right up': 'ימין למעלה', 'Left down': 'שמאל למטה', 'Left up': 'שמאל למעלה' };
const UI = {
  'Polaris Cube': 'פולאריס קיוב', 'Under construction': 'בבנייה', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Home': 'דף הבית', 'Back': 'חזרה',
  'The app shows you each move.': 'האפליקציה מראה לכם כל מהלך.',
  'Free, nothing to install, no sign-up. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  'Scramble': 'ערבוב', 'Ready one': 'קובייה מוכנה', 'Turn it': 'לשחק', 'Scramble a cube': 'לערבב קובייה', 'Choose a ready cube': 'לבחור קובייה מוכנה', 'Turn a live cube': 'לסובב קובייה חיה', 'My cubes': 'הקוביות שלי',
  'Tap a cube to go on with it. The last five stay here, and all those with a name.': 'לחצו על קובייה כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.',
  'No cubes yet. A cube that you start is kept here, and you can give it a name.': 'אין עדיין קוביות. קובייה שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.',
  'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו נתוני אתר (קובצי Cookie) לאתר הזה.',
  'Last cube': 'הקובייה האחרונה', 'The scrambled cube': 'הקובייה המעורבבת', 'The cube you chose': 'הקובייה שבחרתם', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'Delete': 'מחיקה', 'A name for this cube': 'שם לקובייה', 'OK': 'אישור', 'Cancel': 'ביטול',
  'Delete this cube?': 'למחוק את הקובייה הזאת?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Done. Tap to start again.': 'גמורה. לחצו כדי להתחיל שוב.', 'From the start': 'מההתחלה',
  'Choose a cube': 'בחרו קובייה', 'The first five go through all three steps.': 'חמש הראשונות עוברות את כל שלושת השלבים.', 'All three steps': 'כל שלושת השלבים', 'Tutorial': 'הדרכה', 'Introduction': 'היכרות', 'The three steps': 'שלושת השלבים', 'Tap a step to see it on a ready cube.': 'לחצו על שלב כדי לראות אותו על קובייה מוכנה.', 'Step 1': 'שלב 1', 'Step 2': 'שלב 2', 'Step 3': 'שלב 3', 'One corner is missing': 'חסרה פינה אחת', 'One corner, the other way': 'פינה אחת, בכיוון השני', 'Two corners are missing': 'חסרות שתי פינות', 'Another mixed cube': 'עוד קובייה מעורבבת', 'Two opposite stars are in place': 'שני כוכבים נגדיים במקום', 'White is opposite its home': 'הלבן מול הבית שלו', 'The star moves once': 'מהלכי הכוכבים פעם אחת', 'The star moves twice': 'מהלכי הכוכבים פעמיים', 'The star moves four times': 'מהלכי הכוכבים ארבע פעמים',
  'The cubes could not be loaded. Check your connection and try again.': 'אי אפשר היה לטעון את הקוביות. בדקו את החיבור ונסו שוב.', "This browser can't draw the cube.": 'הדפדפן הזה לא יכול לצייר את הקובייה.',
  'Another': 'ערבוב אחר', 'Start': 'התחלה', 'With a solved cube in your hand, orange on top, yellow in front: twist every corner half a click anticlockwise. Then do these moves:': 'עם קובייה פתורה ביד: כתום למעלה, צהוב מקדימה. פתלו כל פינה חצי נקישה נגד כיוון השעון. אחר כך עשו את המהלכים האלה:',
  'Right, Left: the two top corners in front. Down: its top goes to the front, one click.': 'ימין, שמאל: שתי הפינות העליונות מקדימה. למטה: החלק העליון עובר קדימה, נקישה אחת.',
  'then turn the whole cube left': 'ואז סובבו את כל הקובייה שמאלה', 'then tip it back: the front goes to the top': 'ואז הטו אותה לאחור: הצד הקדמי עובר למעלה', 'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם קובייה ביד? פשוט התחילו וצפו.',
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one move back': 'לא, מהלך אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which move went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה מהלך השתבש? בטלו אותו בקובייה, והשוו שוב.',
  'How to go': 'איך ללמוד', 'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Fast forward': 'קדימה מהר',
  'The corners': 'הפינות', 'The stars': 'הכוכבים', 'The leaves': 'העלים', 'Half a click': 'חצי נקישה', 'The first corner': 'הפינה הראשונה', 'Turn left': 'סובבו שמאלה', 'Which corner is next?': 'איזו פינה הבאה?', 'The corners are done': 'הפינות גמורות', 'The stars are done': 'הכוכבים גמורים', 'Right and Left': 'ימין ושמאל', 'Right': 'ימין', 'Left': 'שמאל', 'The first star': 'הכוכב הראשון', 'The opposite star': 'הכוכב הנגדי', 'The last four': 'ארבעת האחרונים', 'Is a star in place?': 'האם כוכב נמצא במקום?', 'What the star moves do': 'מה מהלכי הכוכבים עושים', 'No answer': 'אין תשובה', 'straight on': 'מבט ישר', 'left': 'שמאל', 'right': 'ימין', 'back': 'מאחור', 'bottom': 'למטה',
  'Which leaf?': 'איזה עלה?', 'The last three leaves': 'שלושת העלים האחרונים', 'The last corner: wrong order': 'הפינה האחרונה: סדר לא נכון', 'Front is the target, Right is the source': 'קדימה היא המטרה, ימין היא המקור', 'One more click': 'עוד נקישה אחת', 'The cube is solved': 'הקובייה פתורה', 'Up': 'למעלה', 'Down': 'למטה', 'twist': 'פיתול', 'a twist': 'פיתול',
  'Skip to the end': 'לדלג לסוף', 'Skip to your cube': 'לדלג לקובייה שלכם', 'Skip to the moves': 'לדלג למהלכים', 'Skip to Step 3': 'לדלג לשלב 3', 'Advanced starts after this leaf.': 'עוברים למתקדמים אחרי העלה הזה.', 'Beginner starts after this leaf.': 'עוברים למתחילים אחרי העלה הזה.', 'The last few leaves': 'כמה עלים אחרונים', 'Only the leaves': 'רק העלים', 'Skip to Step 1': 'לדלג לשלב 1', 'Skip to Step 2': 'לדלג לשלב 2', 'Back to the start of the step. Twice: the previous step': 'לתחילת השלב. פעמיים: השלב הקודם',
  'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול', 'The voice is loading …': 'הקול נטען…',
  'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Your cube must look like this now.': 'עכשיו הקובייה שלכם צריכה להיראות כך.', 'Your cube must look like this, or press Home.': 'הקובייה שלכם צריכה להיראות כך, או לחצו על דף הבית.',
  'Advanced starts after this corner.': 'עוברים למתקדמים אחרי הפינה הזאת.', 'Beginner starts after this corner.': 'עוברים למתחילים אחרי הפינה הזאת.', 'Advanced starts after this star.': 'עוברים למתקדמים אחרי הכוכב הזה.', 'Beginner starts after this star.': 'עוברים למתחילים אחרי הכוכב הזה.',
  'Your cube now, from the front, the top and the left': 'הקובייה שלכם עכשיו, מקדימה, מלמעלה ומשמאל', 'The scrambled cube, from the front, the top and the left': 'הקובייה המעורבבת, מקדימה, מלמעלה ומשמאל', 'How your cube should look, from the front, the top and the left': 'כך הקובייה שלכם צריכה להיראות, מקדימה, מלמעלה ומשמאל',
  // the live cube
  'Twist every corner half a click': 'לפתל כל פינה חצי נקישה', 'Twist every corner back half a click': 'לפתל כל פינה חצי נקישה חזרה', 'Undo': 'ביטול מהלך', 'Reset': 'איפוס',
  'Tap a corner, then turn or twist it.\nSwipe the cube to see all its sides.': 'לחצו על פינה, ואז סובבו או פתלו אותה.\nהחליקו על הקובייה כדי לראות את כל הצדדים.', 'In the cube shape nothing turns. First twist every corner half a click.': 'כשהצורה היא קובייה, שום דבר לא מסתובב. קודם פתלו כל פינה חצי נקישה.',
  'Turn': 'סיבוב', 'Twist': 'פיתול', ': half the puzzle': ': חצי מהפאזל', ': one corner': ': פינה אחת', 'The Polaris Cube. Tap a corner to choose it.': 'הפולאריס קיוב. לחצו על פינה כדי לבחור אותה.', 'Turn the whole cube to the left': 'לסובב את כל הקובייה שמאלה', 'Turn the whole cube to the right': 'לסובב את כל הקובייה ימינה',
  'Half the puzzle moves, the rest stays': 'חצי מהפאזל זז, השאר נשאר', 'One corner moves, the rest stays': 'פינה אחת זזה, השאר נשאר', 'Turn anticlockwise': 'לסובב נגד כיוון השעון', 'Turn clockwise': 'לסובב עם כיוון השעון', 'Twist anticlockwise': 'לפתל נגד כיוון השעון', 'Twist clockwise': 'לפתל עם כיוון השעון',
  // the lessons
  'The puzzle and how it moves': 'הפאזל ואיך הוא זז', 'See it on a solved cube': 'לראות על קובייה פתורה', 'If you lose your place': 'אם איבדתם את המקום', 'Solved cube': 'קובייה פתורה', 'Lost your place?': 'איבדתם מקום?', 'Check your puzzle': 'בדקו את הפאזל', 'The names': 'השמות', 'The turning position': 'מצב הסיבוב', 'A turn': 'סיבוב', 'What turns, what stays': 'מה מסתובב, מה נשאר', 'A twist': 'פיתול', 'Three steps': 'שלושה שלבים', 'Three stars moved': 'שלושה כוכבים זזו', 'Put the stars back': 'להחזיר את הכוכבים', 'The stars are home': 'הכוכבים בבית', 'After the four moves': 'אחרי ארבעת המהלכים', 
  // the cube by hand
  'By hand': 'ידנית', 'Enter your cube by hand': 'להזין את הקובייה ידנית', 'The cube you entered': 'הקובייה שהזנתם', 'Is this your cube?': 'זאת הקובייה שלכם?', 'As you hold it now: the front, the top and the left.': 'כמו שאתם מחזיקים אותה עכשיו: מקדימה, מלמעלה ומשמאל.', 'The other three sides: upside down, the left side in front.': 'שלוש הפאות האחרות: הפוכה, והפאה השמאלית מקדימה.', 'Your cube, from the front, the top and the left': 'הקובייה שלכם, מקדימה, מלמעלה ומשמאל', 'Your cube upside down, the left side in front': 'הקובייה שלכם הפוכה, הפאה השמאלית מקדימה', 'No, change it': 'לא, לתקן', 'No, another one': 'לא, אחרת', 'Yes, start': 'כן, להתחיל', 'white': 'לבן', 'yellow': 'צהוב', 'orange': 'כתום', 'red': 'אדום', 'green': 'ירוק', 'blue': 'כחול',
  'Hold your cube any way you like. This is the side in front.': 'החזיקו את הקובייה איך שנוח לכם. זאת הפאה הקדמית.', 'Turn the whole cube to the left: the side on the right comes to the front.': 'סובבו את כל הקובייה שמאלה: הפאה הימנית עוברת קדימה.', 'Tilt the whole cube towards you: the top comes to the front.': 'הטו את כל הקובייה אליכם: הפאה העליונה עוברת קדימה.', 'Tilt it towards you twice more: the back comes to the front.': 'הטו אותה אליכם עוד פעמיים: הפאה האחורית עוברת קדימה.',
  'These pieces are never together like this. Look at them again.': 'החלקים האלה אף פעם לא ביחד ככה. בדקו אותם שוב.',
  // the names of the moves (#217)
  'Moves': 'מהלכים', 'Close': 'סגירה', 'Front': 'חזית', 'front': 'חזית', 'The names of the moves': 'השמות של המהלכים', 'Which side is the front?': 'איזה צד הוא החזית?', 'Four corners have a name': 'לארבע פינות יש שם', 'Capital or small letter': 'אות גדולה או קטנה', 'A simple cube': 'קובייה פשוטה', 'Which corner comes next?': 'איזו פינה באה אחריה?', 'What the moves do': 'מה המהלכים עושים', 'The moves and their names': 'המהלכים והשמות שלהם', 'A turn: half the puzzle': 'סיבוב: חצי מהפאזל', 'A twist: one corner': 'פיתול: פינה אחת', 'The whole puzzle': 'כל הפאזל', 'Read a sequence': 'קריאת רצף', 'before': 'לפני', 'The goal of Step 1': 'המטרה של שלב 1',
  ...MOVE,
};
const moves = n => (+n === 1 ? 'מהלך אחד' : `${n} מהלכים`), AFTER = { 'the turn to the left': 'הסיבוב שמאלה', 'the whole puzzle was turned': 'שסובבתם את כל הפאזל', 'every corner was twisted half a click': 'שפיתלתם כל פינה חצי נקישה', 'every corner was twisted back half a click': 'שפיתלתם כל פינה חצי נקישה חזרה' };
const both = t => t.toLowerCase().split('-').map(c => M[c]).join('-');
const SWAPPED = { 'Two stars are swapped.': 'שני כוכבים התחלפו.', 'Two of these corners are swapped.': 'שתיים מהפינות האלה התחלפו.', 'Two of these leaves are swapped.': 'שניים מהעלים האלה התחלפו.' };
const LIKE = [
  [/^(\w+) is there (\d+) times\. Each colour is there 13 times\.$/, (_, c, n) => `הצבע ${both(c)} מופיע ${n} פעמים. כל צבע מופיע 13 פעמים.`], [/^No (leaf|corner) has (\w+) twice\.$/, (_, k, c) => `אין ${k === 'leaf' ? 'עלה' : 'פינה'} עם ${M[c]} פעמיים.`], [/^(\w+) and (\w+) are never on the same (leaf|corner)\.$/, (_, a, b, k) => `${both(a)} ו${both(b)} אף פעם לא על ${k === 'leaf' ? 'אותו עלה' : 'אותה פינה'}.`],
  [/^The ([\w-]+) corner: two of its colours are swapped\.$/, (_, c) => `הפינה ${both(c)}: שניים מהצבעים שלה התחלפו.`], [/^The ([\w-]+) leaf: its two colours are swapped\.$/, (_, c) => `העלה ${both(c)}: שני הצבעים שלו התחלפו.`],
  [/^There are two (\w+) stars\.$/, (_, c) => `יש שני כוכבים בצבע ${M[c]}.`], [/^The same ([\w-]+) (leaf|corner) is there twice\.$/, (_, c, k) => (k === 'leaf' ? `העלה ${both(c)} מופיע פעמיים.` : `הפינה ${both(c)} מופיעה פעמיים.`)], [/^The ([\w-]+) corner can't be here\. Is it swapped with another one\?$/, (_, c) => `הפינה ${both(c)} לא יכולה להיות כאן. אולי היא התחלפה עם אחרת?`],
  [/^(Two .* are swapped\.) Is it so on your cube\? .*$/, (_, t) => `${SWAPPED[t]} ככה גם בקובייה שלכם? אז פעם פירקו אותה.`],
  [/^Step (\d) of 3: ([^·]+?)(?: · (\d+) of (\d+) done)?$/, (_, n, name, done, all) => `שלב ${n} מתוך 3: ${T(name)}${done ? ` · ${done} מתוך ${all}` : ''}`],
  [/^Introduction (\d) of 2: The (pieces|moves) · (\d+) of (\d+)$/, (_, k, what, n, all) => `היכרות ${k} מתוך 2: ${what === 'moves' ? 'המהלכים' : 'החלקים'} · ${n} מתוך ${all}`], [/^Page (\d+) of (\d+)$/, (_, n, all) => `עמוד ${n} מתוך ${all}`], [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^White-(\w+) corner$/, (_, c) => `פינה לבן-${M[c]}`], [/^(\w+)-(\w+) leaf$/, (_, a, b) => `העלה ה${M[a.toLowerCase()]}-${M[b]}`], [/^(\w+) star$/, (_, c) => `הכוכב ה${M[c.toLowerCase()]}`], [/^Steps? (\d)(?: (and|to) (\d))?: ([a-z, ]+) · (\d+) turns?$/, (_, n, to, m, names, k) => `${m ? `שלבים ${n} ${to === 'to' ? 'עד ' : 'ו-'}${m}` : `שלב ${n}`}: ${names.split(', ').map(x => ({ corners: 'פינות', stars: 'כוכבים', leaves: 'עלים' }[x])).join(', ')} · ${k === '1' ? 'סיבוב אחד' : `${k} סיבובים`}`],
  [/^(?:Now|(\d+) moves? back)(?:, just after ([^,]+?)|(, the cube you started with))?\.$/, (_, n, move, first) => `${n ? `${moves(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${AFTER[move] || MOVE[move] || T(move)}` : first ? ', הקובייה שהתחלתם איתה' : ''}.`],
];
/** A text of the page in its language. A text without a Hebrew one stays English: test/hebrew.mjs finds it. */
/** The name of a corner on the drawing. Not T(): the button "Back" and the move "Down" have the same English words and other Hebrew ones. */
const CORNERS = { Right: 'ימין', Left: 'שמאל', Back: 'אחור', Front: 'קדימה', Down: 'מטה' };
export const cornerName = n => (page.lang === 'he' && CORNERS[n]) || T(n);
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

/** "Enter your cube" in the words of the Polaris: apps/shared/byhand.js says "squares", here they are stars, leaves and corners (#201). */
export const FIELD = {
  en: { first: 'Tap a colour, then its fields.', more: n => (n === 1 ? '1 field to go.' : `${n} fields to go.`), good: 'All fields are there, and they fit.', square: (n, c) => `Field ${n}: ${c}` },
  he: { first: 'לחצו על צבע, ואחר כך על השדות שלו.', more: n => (n === 1 ? 'נשאר שדה אחד.' : `נשארו ${n} שדות.`), good: 'כל השדות מלאים, והכול מתאים.', empty: 'ריק', square: (n, c) => `שדה ${n}: ${c}`, small: (n, k, all) => `פאה ${n}: ${k} מתוך ${all} מלאים` },
};
