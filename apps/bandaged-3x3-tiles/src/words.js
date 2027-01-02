// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. A sentence of the shared parts (by hand, the menu) is in ../../shared.
export const page = { lang: 'en' };
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, F = { white: 'לבנה', yellow: 'צהובה', blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה' };      // he: a colour; she: a square
const MANY = { white: 'לבנות', yellow: 'צהובות', blue: 'כחולות', red: 'אדומות', green: 'ירוקות', orange: 'כתומות' };
const ltr = t => `\u2066${t}\u2069`;
const UI = {
  'Take six photos, one of each face, in any order and any way round. Then solve it step by step, one turn at a time.': 'צלמו שש תמונות, אחת של כל פאה, בכל סדר ובכל כיוון. אחר כך פותרים צעד אחר צעד, מהלך אחד בכל פעם.',
  'Hold the phone straight above each face, and don\'t turn any layer between the photos.': 'החזיקו את הטלפון ישר מעל כל פאה, ואל תסובבו שום שכבה בין התמונות.',
  'Camera': 'מצלמה',
  'Gallery': 'גלריה',
  'Scramble': 'ערבוב',
  'Ready cube': 'קובייה מוכנה',
  'By hand': 'ביד',
  'My cubes': 'הקוביות שלי',
  'Go on': 'להמשיך',
  'Free, nothing to install, no sign-up. Your photos stay on your phone. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. התמונות נשארות בטלפון שלכם. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא',
  'its code': 'את הקוד שלו',
  'Back': 'חזרה',
  'Tap a cube to go on with it. The last five stay here, and all those with a name.': 'לחצו על קובייה כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.',
  'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו לאתר לשמור נתונים (עוגיות).',
  'No cubes yet. A cube that you start is kept here, and you can give it a name.': 'אין עדיין קוביות. קובייה שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.',
  'Introduction': 'הקדמה', 'The puzzle and how it turns': 'הקובייה ואיך היא מסתובבת', 'Step 1': 'שלב 1', 'Step 2': 'שלב 2', 'Step 3': 'שלב 3', 'The shape': 'הצורה', 'The bottom layer': 'השכבה התחתונה', 'The top layer': 'השכבה העליונה',
  'A face doesn\'t turn': 'פאה שלא מסתובבת', 'Blue can\'t be freed': 'אי אפשר לשחרר את הכחולה', 'Orange and green don\'t turn': 'הכתומה והירוקה לא מסתובבות', 'The last moves': 'המהלכים האחרונים',
  'The first corner': 'הפינה הראשונה', 'It isn\'t in the loop': 'היא לא בתוך הלולאה', 'The second corner': 'הפינה השנייה', 'The third corner': 'הפינה השלישית', 'The fourth corner': 'הפינה הרביעית', 'Once': 'פעם אחת', 'Twice': 'פעמיים', 'Every corner straight home': 'כל פינה ישר הביתה',
  'Next page': 'לדף הבא', 'Back to the start of the page. Twice: the previous page': 'לתחילת הדף. פעמיים: לדף הקודם',
  'Choose a cube': 'בחרו קובייה',
  'One cube for each case, from the last step alone to a whole cube.': 'קובייה אחת לכל מקרה, מהשלב האחרון בלבד ועד קובייה שלמה.',
  'Scramble a cube': 'לערבב קובייה',
  'With a solved cube in your hand: white on top, blue in front. Do these moves:': 'עם קובייה פתורה ביד: לבן למעלה, כחול מקדימה. עשו את המהלכים האלה:',
  'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם קובייה ביד? פשוט התחילו וצפו.',
  'Another': 'ערבוב אחר',
  'Start': 'התחלה',
  'Put the four dots on the corners of the face': 'שימו את ארבע הנקודות על פינות הפאה',
  'Remove photo': 'להסיר את התמונה',
  'Done': 'סיימתי',
  'Is this your cube?': 'זאת הקובייה שלכם?',
  'Save': 'שמירה',
  'Yes, start': 'כן, להתחיל',
  'Take a photo': 'לצלם',
  'Add photos': 'הוספת תמונות',
  'Choose a ready cube': 'לבחור קובייה מוכנה',
  'Enter your cube by hand': 'להזין את הקובייה ביד',
  'The scrambled cube, the hidden faces next to it': 'הקובייה המעורבבת, והפאות הנסתרות לידה',
  'Your cube from the front and right, the hidden faces next to it': 'הקובייה שלכם מקדימה ומימין, והפאות הנסתרות לידה',
  'The right colour': 'הצבע הנכון',
  'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.',
  'Tap: show the corners': 'לחצו: סמנו את הפינות',
  'Found': 'נמצאה',
  'There are more than six photos. Remove the extra ones with the trash icon.': 'יש יותר משש תמונות. הסירו את המיותרות עם סמל הפח.',
  'Analyzing your cube…': 'בודקים את הקובייה שלכם…',
  'The same face?': 'אותה פאה?',
  'The squares with a pink frame were hard to read. Compare them well.': 'היה קשה לקרוא את המשבצות עם המסגרת הוורודה. השוו אותן היטב.',
  'Saved': 'נשמרה',
  'Change the name': 'שינוי השם',
  'Last cube': 'הקובייה האחרונה',
  'The cube from your photos': 'הקובייה מהתמונות',
  'The cube you entered': 'הקובייה שהזנתם',
  'The cube you chose': 'הקובייה שבחרתם',
  'From the start': 'מההתחלה',
  'Bicube (bandaged) 3x3: guided': '\u2066Bicube (bandaged) 3x3\u2069: פתרון מודרך',
  'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול', 'The voice is loading …': 'הקול נטען…',
  'Tutorial': 'מדריך קצר', 'The shape': 'הצורה', 'The loop': 'הלולאה', 'The top loop': 'הלולאה העליונה', 'To your step': 'לשלב שלכם', 'Skip intro': 'לדלג על ההיכרות',
  'White centre on top, blue in front. Compare. Is a square wrong? Tap it.': 'המרכז הלבן למעלה, הכחול מקדימה. השוו. יש משבצת לא נכונה? לחצו עליה.',
  'The six photos don\'t fit together. Was a layer turned between them? Then take all six again. Or does a lamp or window shine on a face? Then take that one again.': 'שש התמונות לא מתאימות זו לזו. סובבתם שכבה בין התמונות? אז צלמו שוב את כל השש. או שמנורה או חלון משתקפים באחת הפאות? אז צלמו אותה שוב.',
  'No cube has this colour there. Compare the other squares first.': 'אין קובייה עם הצבע הזה במקום הזה. השוו קודם את המשבצות האחרות.',
  'These photos were hard to read. Compare every square. Many are different? Take the photos again, without a lamp on the cube.': 'היה קשה לקרוא את התמונות האלה. השוו כל משבצת. הרבה מהן שונות? צלמו שוב, בלי מנורה שמאירה על הקובייה.',
  'No cube has these colours. Compare all six sides.': 'אין קובייה עם הצבעים האלה. השוו את כל שש הפאות.',
  'No cube has these colours. Compare the squares with a pink frame first.': 'אין קובייה עם הצבעים האלה. השוו קודם את המשבצות עם המסגרת הוורודה.',
  'Edit': 'עריכה',
  'Name it': 'לתת שם',
  'A name for this cube': 'שם לקובייה',
  'OK': 'אישור',
  'Cancel': 'ביטול',
  'Delete': 'מחיקה',
  'Delete this cube?': 'למחוק את הקובייה?',
  'Yes, delete': 'כן, למחוק',
  'No': 'לא',
  'Waiting for your photos…': 'מחכים לתמונות שלכם…',
  'left': 'שמאל',
  'back': 'אחור',
  'front': 'קדימה',
  'right': 'ימין',
  'bottom': 'למטה',
  'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'How to go': 'איך להמשיך',
  'A ready cube': 'קובייה מוכנה', 'Where you left it': 'מהמקום שבו עצרתם', Next: 'הלאה', Home: 'דף הבית', 'Your cube now, from the front and right, the hidden faces next to it': 'הקובייה שלכם עכשיו, מלפנים ומימין, והפאות הנסתרות לידה',
  "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Pause': 'עצירה', 'Repeat': 'שוב', 'Fast forward': 'מהר קדימה', 'Back to the start of the step. Twice: the previous step': 'לתחילת השלב. פעמיים: לשלב הקודם', 'Skip to the solved cube': 'לדלג לקובייה הפתורה', 'This is an example.': 'זאת דוגמה.', 'Your cube must look like this now.': 'הקובייה שלכם צריכה להיראות כך עכשיו.',
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו על הקובייה שלכם, והשוו שוב.', 'Nothing fits: take new photos': 'שום דבר לא מתאים: לצלם תמונות חדשות', 'How your cube should look, from the front and right, the hidden faces next to it': 'איך הקובייה שלכם צריכה להיראות, מלפנים ומימין, והפאות הנסתרות לידה',
  ...M,
};
/** "2 and 5" -> the photos with these numbers */
const numbered = l => (/and/.test(l) ? `תמונות ${l.replace(' and ', ' ו-')}` : `תמונה ${l}`), low = t => t.toLowerCase();
const LIKE = [
  [/^Skip to step (\d)$/, (_, n) => `לדלג לשלב ${n}`], [/^Turn the whole cube until (\w+) is on top and (\w+) in front\.$/, (_, a, b) => `סובבו את כל הקובייה עד ש${M[low(a)]} למעלה ו${M[low(b)]} מקדימה.`],
  [/^(?:Now|(\d+) turns? back)(?:, just after (\S+?)|(, the cube you started with))?\.$/, (_, n, move, first) => `${n ? (n === '1' ? 'סיבוב אחד אחורה' : `${n} סיבובים אחורה`) : 'עכשיו'}${move ? `, מיד אחרי ${ltr(move)}` : first ? ', הקובייה שהתחלתם איתה' : ''}.`],
  [/^(\d) of 4( corners)? home$/, (_, n, all) => `${n} מתוך 4${all ? ' פינות' : ''} בבית`], [/^Page (\d+) of (\d+)$/, (_, a, b) => `דף ${a} מתוך ${b}`], [/^Turn (\d+) of (\d+)$/, (_, a, b) => `סיבוב ${a} מתוך ${b}`],
  [/^(\d) more to go\.$/, (_, n) => (n === '1' ? 'נשארה עוד תמונה אחת.' : `נשארו עוד ${n} תמונות.`)],
  [/^Reading photo (\d+) of (\d+)…$/, (_, a, b) => `קוראים תמונה ${a} מתוך ${b}…`],
  [/^Photo (\d+): (.*)$/, (_, n, t) => `תמונה ${n}: ${T(t)}`], [/^Remove photo (\d+)$/, (_, n) => `להסיר את תמונה ${n}`],
  [/^Tap photos? ([\d, and]+) and show me the corners\.$/, (_, l) => `לחצו על ${numbered(l)} וסמנו את הפינות.`],
  [/^Photos ([\d, and]+) seem to show the same face\. .*$/, (_, l) => `נראה ש${numbered(l)} מראות את אותה פאה. אם כן, הסירו אחת מהן והוסיפו את הפאה שחסרה. אם לא, צלמו את שתיהן שוב.`],
  [/^Cube (\d+)$/, (_, n) => `קובייה ${n}`],
  [/^(.*): this browser can't open the photo\. Use a JPG or PNG\.$/, (_, name) => `${ltr(name)}: הדפדפן לא יכול לפתוח את התמונה. השתמשו ב-JPG או PNG.`],
  [/^There are (\d+) (\w+) squares\. Each colour is there 9 times\.$/, (_, n, x) => `יש ${n} משבצות ${MANY[x]}. כל צבע מופיע 9 פעמים.`],
  [/^(\w+) centre in front, (\w+) on top\. A long tile is two squares\.$/, (_, a, b) => `המרכז ה${M[low(a)]} מקדימה, ה${M[b]} למעלה. אריח ארוך הוא שתי משבצות.`],
  [/^Turn the whole cube to the left: (\w+) centre in front\.$/, (_, a) => `סובבו את כל הקובייה שמאלה: המרכז ה${M[a]} מקדימה.`],
  [/^Tilt the whole cube away from you: (\w+) centre in front\.$/, (_, a) => `הטו את כל הקובייה הרחק מכם: המרכז ה${M[a]} מקדימה.`],
];
export const missing = new Set();                                  // texts without Hebrew: they stay English; the tests look here
/** A text of the page in its language. */
export function T(t) {
  if (page.lang === 'en' || !t) return t;
  if (UI[t]) return UI[t];
  for (const [like, make] of LIKE) if (like.test(t)) return t.replace(like, make);
  missing.add(t); return t;
}
const first = new WeakMap();                                       // what stands in index.html, in English
/** Turns the page itself: its texts, its direction. What the code writes goes through T(). */
export function turnPage(lang, doc = document) {
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr'; doc.title = T('Bicube (bandaged) 3x3: guided');
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); if (UI[first.get(e)]) e.setAttribute('aria-label', T(first.get(e))); }
}
