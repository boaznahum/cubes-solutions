// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { he } from './he.js';
import { CALLED, calledHe } from '../../shared/photos.js';
export const page = { lang: 'en' };
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, ltr = t => `\u2066${t}\u2069`;
const UI = {
  // the first screen
  'Skewb: guided': 'סקיוב: פתרון מודרך', '← The guide': '→ המדריך', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Home': 'דף הבית',
  'Free, nothing to install, no sign-up. Your photos stay on your phone. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. התמונות נשארות בטלפון שלכם. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  'My Skewbs': 'הסקיובים שלי', 'Tap a Skewb to go on with it. The last five stay here, and all those with a name.': 'לחצו על סקיוב כדי להמשיך איתו. חמשת האחרונים נשמרים כאן, וגם כל אלה שיש להם שם.',
  'No Skewbs yet. A Skewb that you start is kept here, and you can give it a name.': 'אין עדיין סקיובים. סקיוב שמתחילים לפתור נשמר כאן, ואפשר לתת לו שם.',
  'This browser forgets your Skewbs when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הסקיובים שלכם כשסוגרים את הדף. כדי לשמור אותם, אפשרו נתוני אתר (קובצי Cookie) לאתר הזה.',
  'Last Skewb': 'הסקיוב האחרון', 'The Skewb from your photos': 'הסקיוב מהתמונות', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'Delete': 'מחיקה', 'A name for this Skewb': 'שם לסקיוב', 'OK': 'אישור', 'Cancel': 'ביטול',
  'Delete this Skewb?': 'למחוק את הסקיוב הזה?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Solved. Tap to start again.': 'פתור. לחצו כדי להתחיל שוב.', 'From the start': 'מההתחלה',
  'Scramble': 'ערבוב', 'Ready one': 'סקיוב מוכן', 'Scramble a Skewb': 'לערבב סקיוב', 'Choose a ready Skewb': 'לבחור סקיוב מוכן',
  // by hand; the words of the page itself are in ../../shared/byhand.js
  'By hand': 'ביד', 'Enter your Skewb by hand': 'להזין את הסקיוב ביד', 'The Skewb you entered': 'הסקיוב שהזנתם',
  'Hold your Skewb any way you like. This is the side in front.': 'החזיקו את הסקיוב איך שנוח לכם. זאת הפאה שמקדימה.',
  'Turn the whole Skewb to the left: the side on the right comes to the front.': 'סובבו את כל הסקיוב שמאלה: הפאה שמימין עוברת קדימה.',
  'Tilt the whole Skewb towards you: the top comes to the front.': 'הטו את כל הסקיוב אליכם: הפאה העליונה עוברת קדימה.',
  'Tilt it towards you twice more: the back comes to the front.': 'הטו אותו אליכם עוד פעמיים: הפאה שמאחור עוברת קדימה.',
  // the photos
  'Take six photos, one of each face, in any order and any way round. Then the app shows you each move.': 'צלמו שש תמונות, אחת של כל פאה, בכל סדר ובכל כיוון. אחר כך האפליקציה מראה לכם כל מהלך.', "Hold the phone straight above each face, and don't turn anything between the photos.": 'החזיקו את הטלפון ישר מעל כל פאה, ואל תסובבו כלום בין התמונות.',
  'Camera': 'מצלמה', 'Gallery': 'גלריה', 'Take a photo': 'לצלם', 'Add photos': 'הוספת תמונות', 'Waiting for your photos…': 'מחכים לתמונות שלכם…', 'Analyzing your Skewb…': 'בודקים את הסקיוב שלכם…', 'Save': 'שמירה', 'Saved': 'נשמר', 'Change the name': 'שינוי השם',
  'Put the four dots on the corners of the face': 'שימו את ארבע הנקודות על פינות הפאה', 'Remove photo': 'להסיר את התמונה', 'Done': 'סיימתי', 'Tap: show the corners': 'לחצו: סמנו את הפינות', 'Take it again': 'צלמו שוב', 'Found': 'נמצאה', 'The same face': 'אותה פאה',
  'There are more than six photos. Remove the extra ones with the trash icon.': 'יש יותר משש תמונות. הסירו את המיותרות עם סמל הפח.',
  'Which one is your Skewb?': 'איזה מהם הסקיוב שלכם?', 'Hold your Skewb with the white centre at the bottom. Which one is yours?': 'החזיקו את הסקיוב כשהמרכז הלבן למטה. איזה מהם שלכם?', 'the white centre at the bottom': 'המרכז הלבן למטה',
  'Is this your Skewb?': 'זה הסקיוב שלכם?', 'Hold it with': 'החזיקו אותו כאשר', ', and compare. Is a field wrong? Tap it.': ', והשוו. יש שדה לא נכון? לחצו עליו.', 'Yes, start': 'כן, להתחיל', 'The right colour': 'הצבע הנכון', 'Your Skewb from the front and right, the hidden faces next to it': 'הסקיוב שלכם מקדימה ומימין, והפאות הנסתרות לידו',
  'The fields with a pink frame were hard to read. Compare them well.': 'היה קשה לקרוא את השדות עם המסגרת הוורודה. השוו אותם היטב.', 'Are several fields different? The light may be the reason: take the photos again, all in the same light.': 'כמה שדות שונים? אולי האור הוא הסיבה: צלמו שוב את כל התמונות, באותו אור.',
  "The pieces with a pink frame don't exist like this, or twice. Tap the wrong field.": 'אין חלקים כאלה כמו אלה עם המסגרת הוורודה, או שהם מופיעים פעמיים. לחצו על השדה הלא נכון.',
  "Every piece is there, but this Skewb can't be solved by turning. Compare every field. Is all as on your Skewb? Then a piece was put in wrongly once.": 'כל החלקים נמצאים, אבל אי אפשר לפתור את הסקיוב הזה בסיבובים. השוו כל שדה. הכול כמו בסקיוב שלכם? אז חלק הורכב פעם לא נכון.',
  // a ready one, a scramble
  // the Tutorial (lesson.js)
  "Skip intro": "לדלג על ההיכרות", "Tutorial": "הדרכה", "Introduction": "היכרות", "Read the moves": "לקרוא את הסיבובים", "The letters": "האותיות", "The pieces and the turns": "החלקים והסיבובים", "What R and R' mean": "מה זה \u2066R\u2069 ו-\u2066R'\u2069", "Try it": "לנסות", "To your step": "לשלב שלכם", "Skip to the next lesson": "לדלג לשיעור הבא", "The four steps": "ארבעת השלבים", "Four steps": "ארבעה שלבים",
  "Which way to hold it?": "איך להחזיק אותו?", "The star algorithm": "אלגוריתם הכוכב", "Before the sledgehammer, in Step 2": "לפני הפטיש, בשלב 2", "For Steps 3 and 4": "לשלבים 3 ו-4", "The pieces": "החלקים", "Two corners turn": "שתי פינות מסתובבות", "The whole Skewb": "כל הסקיוב", "Where it starts": "איפה מתחילים",
  'Choose a Skewb': 'בחרו סקיוב', 'From the last step alone to a whole Skewb.': 'מהשלב האחרון בלבד ועד סקיוב שלם.', 'Back': 'חזרה', 'Another': 'ערבוב אחר', 'Start': 'התחלה',
  'With a solved Skewb in your hand: yellow on top, blue in front. Do these moves:': 'עם סקיוב פתור ביד: צהוב למעלה, כחול מקדימה. עשו את המהלכים האלה:', 'What the letters mean': 'מה אומרות האותיות',
  'then turn left': 'ואז סובבו שמאלה', 'then lay it on its side': 'ואז השכיבו אותו על הצד',
  'Now it looks like this. No Skewb in your hand? Just start and watch.': 'עכשיו הוא נראה כך. אין לכם סקיוב ביד? פשוט התחילו וצפו.',
  'One centre matches': 'מרכז אחד מתאים', 'No centre matches': 'אף מרכז לא מתאים', 'The last two steps': 'שני השלבים האחרונים', 'White face is done': 'הפאה הלבנה גמורה', 'A whole Skewb': 'סקיוב שלם', 'A long one': 'סקיוב ארוך', 'The longest one': 'הסקיוב הארוך ביותר',
  // lost
  'Does your Skewb look like this?': 'הסקיוב שלכם נראה כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your Skewb, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו בסקיוב, והשוו שוב.', 'Nothing fits: take new photos': 'שום דבר לא מתאים: לצלם שוב',
  // the guiding
  'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Fast forward': 'קדימה מהר', 'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול',
  'White face': 'הפאה הלבנה', 'Yellow corners': 'הפינות הצהובות', 'Yellow centre': 'המרכז הצהוב', 'Last centres': 'המרכזים האחרונים',
  'Your Skewb': 'הסקיוב שלכם', 'The Skewb you chose': 'הסקיוב שבחרתם', 'The scrambled Skewb': 'הסקיוב המעורבב', 'The next corner': 'הפינה הבאה', 'Two with yellow on top': 'שתיים עם צהוב למעלה', 'No yellow on top': 'אין צהוב למעלה', 'The yellow centre': 'המרכז הצהוב', 'One matches': 'אחד מתאים', 'None matches': 'אף אחד לא מתאים',
  'Turn left': 'לסובב שמאלה', 'Turn half round': 'חצי סיבוב', 'Lay it on its side': 'להשכיב על הצד', 'Stand it up': 'להעמיד', 'Solved!': 'פתור!', 'No answer': 'אין תשובה',
  'The voice is loading …': 'הקול נטען…', 'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'This is an example.': 'זו דוגמה.', 'Your Skewb must look like this now.': 'עכשיו הסקיוב שלכם צריך להיראות כך.', 'Your Skewb must look like this, or press Home.': 'הסקיוב שלכם צריך להיראות כך, או לחצו על דף הבית.',
  'Advanced starts after these moves.': 'עוברים למתקדמים אחרי המהלכים האלה.', 'Beginner starts after these moves.': 'עוברים למתחילים אחרי המהלכים האלה.', 'Advanced starts after this corner.': 'עוברים למתקדמים אחרי הפינה הזאת.', 'Beginner starts after this corner.': 'עוברים למתחילים אחרי הפינה הזאת.',
  'Skip to the solved Skewb': 'לדלג לסקיוב הפתור', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם',
  'The guide has changed. This page may not follow it yet.': 'המדריך השתנה. ייתכן שהדף עוד לא מתאים לו.', 'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.', 'The Skewbs could not be loaded. Check your connection and try again.': 'אי אפשר לטעון את הסקיובים. בדקו את החיבור ונסו שוב.',
  'No Skewb has these six sides. Compare all fields once more.': 'אין סקיוב עם שש הפאות האלה. השוו שוב את כל השדות.',
  // for a screen reader
  'The scrambled Skewb, the hidden faces next to it': 'הסקיוב המעורבב, והפאות הנסתרות לידו', 'How to go': 'איך ללמוד',
  'How your Skewb should look, from the front and right, the hidden faces next to it': 'כך הסקיוב שלכם צריך להיראות, מקדימה ומימין, והפאות הנסתרות לידו', 'Your Skewb now, from the front and right, the hidden faces next to it': 'הסקיוב שלכם עכשיו, מקדימה ומימין, והפאות הנסתרות לידו',
  // the names of the hidden faces, on the picture
  left: 'שמאל', back: 'אחור', front: 'קדימה', right: 'ימין', bottom: 'למטה', ...M,
};
const turns = n => (+n === 1 ? 'סיבוב אחד' : `${n} סיבובים`), SAID = { "R'": 'ימין למטה', R: 'ימין למעלה', L: 'שמאל למטה', "L'": 'שמאל למעלה' };
const MANY = { white: 'לבנים', yellow: 'צהובים', blue: 'כחולים', red: 'אדומים', green: 'ירוקים', orange: 'כתומים' }, corner = l => `הפינה ${l.split('-').map(c => M[c]).join('-')}`;
const FULL = { 'Two corners have': 'שתי פינות התחלפו', 'Some of these corners have': 'כמה מהפינות האלה התחלפו', 'Two of these corners have': 'שתיים מהפינות האלה התחלפו', 'Two centres have': 'שני מרכזים התחלפו' };
const LIKE = [
  [/^There are (\d+) (\w+) fields\. Each colour is there 5 times\.$/, (_, n, x) => `יש ${n} שדות ${MANY[x]}. כל צבע מופיע 5 פעמים.`],
  [/^(\d) centres are (\w+)\. Each centre has its own colour\.$/, (_, n, x) => `יש ${n} מרכזים בצבע ${M[x]}. לכל מרכז צבע משלו.`],
  [/^No corner has (\w+) twice\.$/, (_, x) => `אין פינה עם ${M[x]} פעמיים.`],
  [/^(\w+) and (\w+) are never on the same corner\.$/, (_, a, b) => `${M[a.toLowerCase()]} ו${M[b]} אף פעם לא נמצאים על אותה פינה.`],
  [/^The ([\w-]+) corner is the wrong way round: two of its colours have changed places\.$/, (_, l) => `${corner(l)} הפוכה: שניים מהצבעים שלה התחלפו.`],
  [/^The ([\w-]+) corner is there twice\.$/, (_, l) => `${corner(l)} מופיעה פעמיים.`],
  [/^(?:(.* have) changed places|One of these corners is twisted in its place): no turns can solve that\..*$/, (_, who) => `${who ? FULL[who] : 'אחת מהפינות האלה מסובבת במקום שלה'}: אי אפשר לפתור את זה בסיבובים. השוו את כל השדות. ואולי חלק הורכב פעם לא נכון?`],
  [/^the (\w+) centre at the bottom and the (\w+) centre in front$/, (_, a, b) => `המרכז ה${M[a]} למטה והמרכז ה${M[b]} מקדימה`],
  [/^Hold it with (.*)\.$/, (_, hold) => `החזיקו אותו כש${T(hold)}.`],
  [/^Step (\d) of 4: ([^·]+?)(?: · (\d) of 4 done)?$/, (_, n, name, done) => `שלב ${n} מתוך 4: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^Page (\d+) of (\d+)$/, (_, a, b) => `עמוד ${a} מתוך ${b}`], [/^Step (\d)$/, (_, n) => `שלב ${n}`],
  [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^Skip to step (\d)$/, (_, n) => `לדלג לשלב ${n}`], [/^(\d) of (\d)$/, (_, a, b) => `חלק ${a} מתוך ${b}`],
  [/^([A-Z]\w+(?:-\w+){2}) corner$/, (_, l) => `פינה ${l.toLowerCase().split('-').map(c => M[c]).join('-')}`],
  [/^(All four steps|Only step 4|Steps (\d) to 4) · (\d+) turns$/, (_, what, n, k) => `${n ? `שלבים ${n} עד 4` : what[0] === 'A' ? 'כל ארבעת השלבים' : 'רק שלב 4'} · ${turns(k)}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after ([^,]+?)|(, the Skewb you started with))?\.$/, (_, n, move, first) => `${n ? `${turns(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${WHOLE[move] || SAID[move] && `${SAID[move]} (${ltr(move)})` || move}` : first ? ', הסקיוב שהתחלתם איתו' : ''}.`],
  [/^(\d) more to go\.$/, (_, n) => (n === '1' ? 'חסרה עוד תמונה אחת.' : `חסרות עוד ${n} תמונות.`)], [/^Reading photo (\d+) of (\d+)…$/, (_, a, b) => `קוראים תמונה ${a} מתוך ${b}…`],
  [/^Photo (\d+): (.*)$/, (_, n, t) => `תמונה ${n}: ${T(t)}`], [/^Skewb (\d+)$/, (_, n) => `סקיוב ${n}`], [/^(.*): this browser can't open the photo\. Use a JPG or PNG\.$/, (_, name) => `${ltr(name)}: הדפדפן לא יכול לפתוח את התמונה. השתמשו ב-JPG או PNG.`],
  [new RegExp(`^Tap ${CALLED} and show me the corners\\.$`), (_, l) => `לחצו על ${calledHe(l)} וסמנו את הפינות.`], [/^Remove photo (\d+)$/, (_, n) => `להסיר את תמונה ${n}`],
  [new RegExp(`^${CALLED} show the same face\\. Remove one of them and add the face that is missing\\.$`), (_, l) => `${calledHe(l)} מראות את אותה פאה. הסירו אחת מהן והוסיפו את הפאה שחסרה.`],
  [new RegExp(`^The six photos don't fit together\\.(?: ${CALLED} fits? least.*?again\\.)? Look.*$`), (_, l) => `שש התמונות לא מתאימות זו לזו.${l ? ` ${calledHe(l)} ${/and/.test(l) ? 'מתאימות הכי פחות: הסירו אותן וצלמו אותן שוב' : 'מתאימה הכי פחות: הסירו אותה וצלמו אותה שוב'}.` : ''} בדקו שמנורה או חלון לא משתקפים בפאה, ושלא סובבתם כלום בין התמונות.`],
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

/** The page "By hand" in the words of the Skewb: its fields are triangles and a diamond, no squares (#201). */
export const FIELD = {
  en: { title: 'Enter your Skewb', first: 'Tap a colour, then its fields.', more: n => (n === 1 ? '1 field to go.' : `${n} fields to go.`), good: 'All fields are there, and they fit.', as: 'Hold your Skewb as in the picture.', square: (n, c) => `Field ${n}: ${c}`, picture: 'Your Skewb, held for this side' },
  he: { title: 'הזינו את הסקיוב', first: 'לחצו על צבע, ואחר כך על השדות שלו.', more: n => (n === 1 ? 'נשאר שדה אחד.' : `נשארו ${n} שדות.`), good: 'כל השדות מלאים, והכול מתאים.', as: 'החזיקו את הסקיוב כמו בתמונה.', empty: 'ריק', square: (n, c) => `שדה ${n}: ${c}`, small: (n, k, all) => `פאה ${n}: ${k} מתוך ${all} מלאים`, picture: 'הסקיוב שלכם, מוחזק לפאה הזאת' },
};

/** The page "None of these" in the words of the Skewb: apps/shared/none.js says "cube" and "layer". */
export const NONE = {
  en: { more: 'More than one Skewb fits them.', title: 'None of these is your Skewb?',
    say: hold => [['Hold it as in the pictures', ` and look once more: ${hold}.`], ['Was anything turned', ' between the photos, or after them? Take all six again.'], ['Still none?', " Then a piece is in a wrong place. The Skewb can't be solved until that is put right."]] },
  he: { more: 'יותר מסקיוב אחד מתאים להן.', title: 'אף אחד מהם לא הסקיוב שלכם?', none: 'אף אחד מהם',
    say: hold => [['החזיקו אותו כמו בתמונות שעל המסך', ` והסתכלו שוב: ${hold}.`], ['סובבתם משהו', ' בין התמונות, או אחריהן? צלמו שוב את כל השש.'], ['עדיין אף אחד?', ' אז יש חלק במקום לא נכון. אי אפשר לפתור את הסקיוב עד שמתקנים את זה.']] },
};
/** The same for a Skewb that was entered by hand: no word of photos (#203). */
NONE.enHand = { ...NONE.en, read: 'Everything is filled in.', more: 'More than one Skewb fits.', fresh: 'Back to the sides', say: hold => [NONE.en.say(hold)[0], ['Is a colour wrong?', ' Go back and compare all six sides.'], NONE.en.say(hold)[2]] };
NONE.heHand = { ...NONE.he, read: 'הכול מלא.', more: 'יותר מסקיוב אחד מתאים.', fresh: 'חזרה לפאות', say: hold => [NONE.he.say(hold)[0], ['יש צבע לא נכון?', ' חזרו והשוו את כל שש הפאות.'], NONE.he.say(hold)[2]] };
