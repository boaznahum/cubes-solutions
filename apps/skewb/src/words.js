// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { he } from './he.js';
export const page = { lang: 'en' };
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, ltr = t => `\u2066${t}\u2069`;
const UI = {
  // the first screen
  'Skewb: guided': 'סקיוב: פתרון מודרך', '← The guide': '→ המדריך', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'New Skewb': 'סקיוב חדש',
  'Solve a Skewb step by step: the app says each move and shows it on a Skewb that turns with you.': 'פותרים סקיוב צעד אחר צעד: האפליקציה אומרת כל מהלך ומראה אותו על סקיוב שמסתובב יחד אתכם.',
  'Free, nothing to install, no sign-up. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  'My Skewbs': 'הסקיובים שלי', 'Tap a Skewb to go on with it. The last five stay here, and all those with a name.': 'לחצו על סקיוב כדי להמשיך איתו. חמשת האחרונים נשמרים כאן, וגם כל אלה שיש להם שם.',
  'No Skewbs yet. A Skewb that you start is kept here, and you can give it a name.': 'אין עדיין סקיובים. סקיוב שמתחילים לפתור נשמר כאן, ואפשר לתת לו שם.',
  'This browser forgets your Skewbs when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הסקיובים שלכם כשסוגרים את הדף. כדי לשמור אותם, אפשרו נתוני אתר (קובצי Cookie) לאתר הזה.',
  'Last Skewb': 'הסקיוב האחרון', 'The Skewb from your photos': 'הסקיוב מהתמונות', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'Delete': 'מחיקה', 'A name for this Skewb': 'שם לסקיוב', 'OK': 'אישור', 'Cancel': 'ביטול',
  'Delete this Skewb?': 'למחוק את הסקיוב הזה?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Solved. Tap to start again.': 'פתור. לחצו כדי להתחיל שוב.', 'From the start': 'מההתחלה',
  'Scramble': 'ערבוב', 'Ready Skewb': 'סקיוב מוכן', 'Scramble a Skewb': 'לערבב סקיוב', 'Choose a ready Skewb': 'לבחור סקיוב מוכן',
  // a ready one, a scramble
  'Choose a Skewb': 'בחרו סקיוב', 'From the last step alone to a whole Skewb.': 'מהשלב האחרון בלבד ועד סקיוב שלם.', 'Back': 'חזרה', 'Another': 'ערבוב אחר', 'Start': 'התחלה',
  'With a solved Skewb in your hand: yellow on top, blue in front. Do these moves:': 'עם סקיוב פתור ביד: צהוב למעלה, כחול מקדימה. עשו את המהלכים האלה:', 'What the letters mean': 'מה אומרות האותיות',
  'then turn left': 'ואז סובבו שמאלה', 'then lay it on its side': 'ואז השכיבו אותו על הצד',
  'Now it looks like this. No Skewb in your hand? Just start and watch.': 'עכשיו הוא נראה כך. אין לכם סקיוב ביד? פשוט התחילו וצפו.',
  'One centre matches': 'מרכז אחד מתאים', 'No centre matches': 'אף מרכז לא מתאים', 'The last two steps': 'שני השלבים האחרונים', 'White face is done': 'הפאה הלבנה גמורה', 'A whole Skewb': 'סקיוב שלם', 'A long one': 'סקיוב ארוך', 'The longest one': 'הסקיוב הארוך ביותר',
  // lost
  'Does your Skewb look like this?': 'הסקיוב שלכם נראה כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your Skewb, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו בסקיוב, והשוו שוב.', 'Nothing fits: begin with another Skewb': 'שום דבר לא מתאים: להתחיל עם סקיוב אחר',
  // the guiding
  'Slow': 'לאט', 'Normal': 'רגיל', 'Fast': 'מהר', 'How fast': 'כמה מהר',
  'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Fast forward': 'קדימה מהר', 'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול',
  'White face': 'הפאה הלבנה', 'Yellow corners': 'הפינות הצהובות', 'Yellow centre': 'המרכז הצהוב', 'Last centres': 'המרכזים האחרונים',
  'Your Skewb': 'הסקיוב שלכם', 'The Skewb you chose': 'הסקיוב שבחרתם', 'The scrambled Skewb': 'הסקיוב המעורבב', 'The next corner': 'הפינה הבאה', 'Two with yellow on top': 'שתיים עם צהוב למעלה', 'No yellow on top': 'אין צהוב למעלה', 'The yellow centre': 'המרכז הצהוב', 'One matches': 'אחד מתאים', 'None matches': 'אף אחד לא מתאים',
  'Turn half round': 'חצי סיבוב', 'Lay it on its side': 'להשכיב על הצד', 'Stand it up': 'להעמיד', 'Solved!': 'פתור!', 'No answer': 'אין תשובה',
  'The voice is loading …': 'הקול נטען…', 'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Your Skewb must look like this now.': 'עכשיו הסקיוב שלכם צריך להיראות כך.', 'Your Skewb must look like this, or press New Skewb.': 'הסקיוב שלכם צריך להיראות כך, או לחצו על סקיוב חדש.',
  'Advanced starts after these moves.': 'עוברים למתקדמים אחרי המהלכים האלה.', 'Beginner starts after these moves.': 'עוברים למתחילים אחרי המהלכים האלה.', 'Advanced starts after this corner.': 'עוברים למתקדמים אחרי הפינה הזאת.', 'Beginner starts after this corner.': 'עוברים למתחילים אחרי הפינה הזאת.',
  'Skip to the solved Skewb': 'לדלג לסקיוב הפתור', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם',
  'The guide has changed. This page may not follow it yet.': 'המדריך השתנה. ייתכן שהדף עוד לא מתאים לו.', 'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.', 'The Skewbs could not be loaded. Check your connection and try again.': 'אי אפשר לטעון את הסקיובים. בדקו את החיבור ונסו שוב.',
  // for a screen reader
  'The scrambled Skewb, the hidden faces next to it': 'הסקיוב המעורבב, והפאות הנסתרות לידו', 'How to go': 'איך ללמוד',
  'How your Skewb should look, from the front and right, the hidden faces next to it': 'כך הסקיוב שלכם צריך להיראות, מקדימה ומימין, והפאות הנסתרות לידו', 'Your Skewb now, from the front and right, the hidden faces next to it': 'הסקיוב שלכם עכשיו, מקדימה ומימין, והפאות הנסתרות לידו',
  // the names of the hidden faces, on the picture
  left: 'שמאל', back: 'אחור', front: 'קדימה', right: 'ימין', bottom: 'למטה', ...M,
};
const turns = n => (+n === 1 ? 'סיבוב אחד' : `${n} סיבובים`), SAID = { "R'": 'ימין למטה', R: 'ימין למעלה', L: 'שמאל למטה', "L'": 'שמאל למעלה' };
const LIKE = [
  [/^the (\w+) centre at the bottom and the (\w+) centre in front$/, (_, a, b) => `המרכז ה${M[a]} למטה והמרכז ה${M[b]} מקדימה`],
  [/^Hold it with (.*)\.$/, (_, hold) => `החזיקו אותו כש${T(hold)}.`],
  [/^Step (\d) of 4: ([^·]+?)(?: · (\d) of 4 done)?$/, (_, n, name, done) => `שלב ${n} מתוך 4: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^Skip to step (\d)$/, (_, n) => `לדלג לשלב ${n}`], [/^(\d) of (\d)$/, (_, a, b) => `חלק ${a} מתוך ${b}`],
  [/^([A-Z]\w+(?:-\w+){2}) corner$/, (_, l) => `פינה ${l.toLowerCase().split('-').map(c => M[c]).join('-')}`],
  [/^(All four steps|Only step 4|Steps (\d) to 4) · (\d+) turns$/, (_, what, n, k) => `${n ? `שלבים ${n} עד 4` : what[0] === 'A' ? 'כל ארבעת השלבים' : 'רק שלב 4'} · ${turns(k)}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after ([^,]+?)|(, the Skewb you started with))?\.$/, (_, n, move, first) => `${n ? `${turns(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${WHOLE[move] || SAID[move] && `${SAID[move]} (${ltr(move)})` || move}` : first ? ', הסקיוב שהתחלתם איתו' : ''}.`],
  [/^Hold it with$/, () => 'החזיקו אותו כש'],
];
const WHOLE = { 'the turn to the left': 'הסיבוב שמאלה', 'the turn to the right': 'הסיבוב ימינה', 'half round': 'חצי הסיבוב', 'it was laid on its side': 'שהשכבתם אותו על הצד' };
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
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr'; doc.title = T('Skewb: guided');
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, .hold, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); e.setAttribute('aria-label', T(first.get(e))); }
}
