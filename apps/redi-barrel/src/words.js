// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { F, he, shown } from './he.js';
export const page = { lang: 'en' };
const ltr = t => `\u2066${t}\u2069`;
const UI = {
  // the first screen
  'Redi Barrel: guided': 'חבית רדי: פתרון מודרך', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Home': 'דף הבית',
  'Enter your barrel, piece by piece. Then follow the pictures and the text to the solved barrel.': 'הזינו את החבית שלכם, חלק אחרי חלק. אחר כך עקבו אחרי התמונות והטקסט עד לחבית פתורה.',
  'No barrel in your hand? Take a ready one, or scramble one, and watch.': 'אין לכם חבית ביד? קחו חבית מוכנה, או ערבבו אחת, וצפו.',
  'Free, nothing to install, no sign-up. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  'By hand': 'ביד', 'Enter your barrel by hand': 'להזין את החבית ביד', 'Scramble': 'ערבוב', 'Ready barrel': 'חבית מוכנה', 'Scramble a barrel': 'לערבב חבית', 'Choose a ready barrel': 'לבחור חבית מוכנה',
  // the Tutorial (lesson.js)
  'Skip intro': 'לדלג על ההיכרות', 'Tutorial': 'הדרכה', 'Introduction': 'היכרות', 'Read the moves': 'לקרוא את הסיבובים', 'The three steps': 'שלושת השלבים', 'Three steps': 'שלושה שלבים', 'The flat side': 'הצד השטוח', 'Where is its flat side?': 'איפה הצד השטוח?', 'Where does it belong?': 'לאן היא שייכת?', 'Two identical edges': 'שתי צלעות זהות', 'Two are swapped?': 'שתיים מוחלפות?',
  'The pieces': 'החלקים', 'How it turns': 'איך היא מסתובבת', 'The letters': 'האותיות', 'The whole barrel': 'כל החבית', 'Turn it over': 'הופכים אותה', 'The first layer': 'השכבה הראשונה', 'The middle layer': 'השכבה האמצעית', 'A corner that is done': 'פינה מוכנה', 'A twisted corner': 'פינה מסובבת', 'An edge': 'צלע', 'A middle edge': 'צלע אמצעית', 'Which one is it?': 'איזו מהן זאת?',
  'The pieces, and what turns': 'החלקים, ומה מסתובב', "What R, L' and D mean": "מה זה \u2066R\u2069, \u2066L'\u2069 ו-\u2066D\u2069", 'The light side of a corner': 'הצד הבהיר של פינה', 'The place of each colour': 'המקום של כל צבע', 'For the end of Step 3': 'לסוף של שלב 3', 'Try it': 'לנסות', 'To your step': 'לשלב שלכם', 'Skip to the next lesson': 'לדלג לשיעור הבא',
  // by hand; the words of the page itself are in hand.js and ../../shared/byhand.js
  'Blue corners front left, red ones front right. Look down at the upper end.': 'פינות כחולות מלפנים משמאל, אדומות מלפנים מימין. הסתכלו מלמעלה על הקצה העליון.',
  'Now the middle layer: the two places in front of you.': 'עכשיו השכבה האמצעית: שני המקומות שמולכם.',
  'Turn the whole barrel halfway round: now the two places at the back.': 'סובבו את כל החבית חצי סיבוב: עכשיו שני המקומות שמאחור.',
  'Turn the barrel over, sideways: the other end comes to the top. Look down at it.': 'הפכו את החבית הצידה: הקצה השני עובר למעלה. הסתכלו עליו מלמעלה.',
  'My barrels': 'החביות שלי', 'Tap a barrel to go on with it. The last five stay here, and all those with a name.': 'לחצו על חבית כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.', 'No barrels yet. A barrel that you start is kept here, and you can give it a name.': 'אין עדיין חביות. חבית שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.', 'This browser forgets your barrels when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את החביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו לאתר לשמור נתונים (עוגיות).',
  'Last barrel': 'החבית האחרונה', 'The barrel you entered': 'החבית שהזנתם', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'A name for this barrel': 'שם לחבית', 'Save': 'שמירה', 'Saved': 'נשמרה', 'OK': 'אישור', 'Change the name': 'שינוי השם', 'Cancel': 'ביטול', 'Delete': 'מחיקה', 'Delete this barrel?': 'למחוק את החבית?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Solved. Tap to start again.': 'פתורה. לחצו כדי להתחיל מחדש.', 'From the start': 'מההתחלה',
  // a ready barrel, a scramble
  'Choose a barrel': 'בחרו חבית', 'From the last step alone to a whole barrel.': 'מהשלב האחרון בלבד ועד חבית שלמה.', 'Back': 'חזרה', 'Another': 'ערבוב אחר', 'Start': 'התחלה',
  'Hold a solved barrel, blue at the front left, red at the front right. After each four moves turn the whole barrel: the left side comes to the front.': 'החזיקו חבית פתורה, כחול מלפנים משמאל, אדום מלפנים מימין. אחרי כל ארבעה סיבובים סובבו את כל החבית: הצד השמאלי עובר קדימה.',
  'Now it looks like this. No barrel in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם חבית ביד? פשוט התחילו וצפו.',
  'Three edges are wrong': 'שלוש צלעות לא נכונות', 'Three edges, the other way': 'שלוש צלעות, בכיוון ההפוך', 'Four edges are wrong': 'ארבע צלעות לא נכונות', 'Two edges are swapped': 'שתי צלעות מוחלפות', 'One middle edge at the top': 'צלע אמצעית אחת למעלה', 'No middle edge at the top': 'אין צלע אמצעית למעלה', 'The middle edges and the last layer': 'הצלעות האמצעיות והשכבה האחרונה', 'The first layer is done': 'השכבה הראשונה מוכנה', 'A whole barrel': 'חבית שלמה', 'Another whole barrel': 'עוד חבית שלמה', 'A hard barrel': 'חבית קשה', 'The hardest barrel': 'החבית הקשה ביותר',
  'Is this your barrel?': 'זאת החבית שלכם?', 'Hold your barrel like this one, and compare. Is a piece wrong? Go back and put it right.': 'החזיקו את החבית שלכם כמו זאת, והשוו. יש חלק לא נכון? חזרו ותקנו אותו.', 'Yes, start': 'כן, להתחיל',
  // lost
  'Does your barrel look like this?': 'החבית שלכם נראית כך?', 'Turn the whole barrel until you see it from the same side.': 'סובבו את כל החבית עד שתראו אותה מאותו צד.', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your barrel, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו בחבית, והשוו שוב.', 'Nothing fits: enter it again': 'שום דבר לא מתאים: להזין מחדש',
  // the guiding
  'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול', 'Turn the sound off': 'לכבות את הצליל', 'Turn the sound on': 'להפעיל את הצליל',
  'The corners of the first layer': 'הפינות של השכבה הראשונה', 'The edges of the first layer': 'הצלעות של השכבה הראשונה', 'The corners of the last layer': 'הפינות של השכבה האחרונה', 'The middle edges': 'הצלעות האמצעיות', 'The last layer': 'השכבה האחרונה',
  'first layer, corners': 'שכבה ראשונה, פינות', 'first layer, edges': 'שכבה ראשונה, צלעות', 'last corners': 'פינות אחרונות', 'middle edges': 'צלעות אמצעיות', 'last layer': 'שכבה אחרונה',
  'the bottom corner at the front left': 'הפינה התחתונה מלפנים משמאל', 'the bottom corner at the back right': 'הפינה התחתונה מאחור מימין', 'the bottom corner at the back left': 'הפינה התחתונה מאחור משמאל',
  'Bottom corner, front left': 'פינה תחתונה, מלפנים משמאל', 'Bottom corner, back right': 'פינה תחתונה, מאחור מימין', 'Bottom corner, back left': 'פינה תחתונה, מאחור משמאל',
  'The place to fill': 'המקום שממלאים', 'Hold its corners in front': 'הפינות שלה מלפנים', 'Three are wrong': 'שלוש לא נכונות', 'Two are swapped': 'שתיים מוחלפות',
  'Your barrel': 'החבית שלכם', 'The barrel you chose': 'החבית שבחרתם', 'The scrambled barrel': 'החבית המעורבבת', 'Solved!': 'פתורה!', 'No answer': 'אין תשובה',
  'The voice is loading …': 'הקול נטען…', 'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Advanced starts after these moves.': 'עוברים למתקדמים אחרי הסיבובים האלה.', 'Beginner starts after these moves.': 'עוברים למתחילים אחרי הסיבובים האלה.', 'This is an example.': 'זו דוגמה.', 'Your barrel must look like this now.': 'כך החבית צריכה להיראות עכשיו.', 'Your cube must look like this now.': 'כך החבית צריכה להיראות עכשיו.', 'Fast forward': 'קדימה מהר', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם', 'Skip to the solved barrel': 'לדלג לחבית הפתורה', 'Your barrel must look like this, or press Home.': 'כך החבית צריכה להיראות. אם לא, לחצו על דף הבית.',
  'The barrels could not be loaded. Check your connection and try again.': 'אי אפשר לטעון את החביות. בדקו את החיבור ונסו שוב.',
  // at the pictures of the list "Moves"
  'left to front': 'שמאל קדימה', 'halfway round': 'חצי סיבוב', 'turn it over': 'הופכים',
  'The guide has changed. This page may not follow it yet.': 'המדריך השתנה. ייתכן שהדף הזה עוד לא מתאים לו.', 'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.',
  // for a screen reader
  'The scrambled barrel, the back and the bottom next to it': 'החבית המעורבבת, והצד האחורי והתחתון לידה', 'Your barrel from the front, the back and the bottom next to it': 'החבית שלכם מלפנים, והצד האחורי והתחתון לידה', 'How to go': 'איך ללמוד', 'How your barrel should look, from the front, the back and the bottom next to it': 'כך החבית שלכם צריכה להיראות מלפנים, והצד האחורי והתחתון לידה', 'Your barrel now, from the front': 'החבית שלכם עכשיו, מלפנים',
  // on the picture
  back: 'אחור', bottom: 'למטה',
  blue: 'כחול', yellow: 'צהוב', green: 'ירוק', red: 'אדום',
};
const turns = n => (+n === 1 ? 'סיבוב אחד' : `${n} סיבובים`), SIDE = { top: 'למעלה', front: 'קדימה', back: 'אחורה', left: 'שמאלה', right: 'ימינה' };
const LIKE = [
  [/^Step (\d) of 3: ([^·]+?)(?: · (\d) of 4)?$/, (_, n, name, done) => `שלב ${n} מתוך 3: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^Step (\d)$/, (_, n) => `שלב ${n}`], [/^Skip to step (\d)$/, (_, n) => `לדלג לשלב ${n}`],
  [/^Page (\d+) of (\d+)$/, (_, a, b) => `עמוד ${a} מתוך ${b}`], [/^Barrel (\d+)$/, (_, n) => `חבית ${n}`],
  [/^(All three steps|Steps 2 and 3|Only step 3) · (\d+) turns$/, (_, what, k) => `${{ A: 'כל שלושת השלבים', S: 'שלבים 2 ו-3', O: 'רק שלב 3' }[what[0]]} · ${turns(k)}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after ([^,]+?)|(, the barrel you started with)|(, after the turn of the whole barrel))?\.$/, (_, n, move, first, whole) => `${n ? `${turns(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${T(move) === move ? ltr(move) : T(move)}` : first ? ', החבית שהתחלתם איתה' : whole ? ', אחרי הסיבוב של כל החבית' : ''}.`],
  // a piece that is entered by hand, for a screen reader
  [/^(\w+) corner, flat side to the (\w+)$/, (_, c, way) => `פינה ${F[c]}, הצד השטוח ${SIDE[way]}`], [/^(\w+) middle edge$/, (_, c) => `צלע אמצעית ${F[c]}`], [/^(\w+) edge$/, (_, c) => `צלע ${F[c]}`], [/^(\w+) corner$/, (_, c) => `פינה ${F[c]}`],
];
/** A text of the page in its language. A text without a Hebrew one stays English: test/hebrew.mjs finds it. */
export function T(t) {
  if (page.lang === 'en' || !t) return t;
  if (UI[t]) return UI[t];
  const said = he(t); if (said) return shown(said);
  for (const [like, make] of LIKE) if (like.test(t)) return t.replace(like, make);
  return t;
}
const first = new WeakMap();                                       // what stands in index.html, in English
/** Turns the page itself: its texts, its direction. What the code writes goes through T(). */
export function turnPage(lang, doc = document) {
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr'; doc.title = T('Redi Barrel: guided');
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); e.setAttribute('aria-label', T(first.get(e))); }
}
