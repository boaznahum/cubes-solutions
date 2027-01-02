// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { he, shown } from './he.js';
export const page = { lang: 'en' };
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, F = { white: 'לבנה', yellow: 'צהובה', blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה' };      // he: colour, square is written with it; she: face, edge
const MANY = { white: 'לבנות', yellow: 'צהובות', blue: 'כחולות', red: 'אדומות', green: 'ירוקות', orange: 'כתומות' };
const ltr = t => `\u2066${t}\u2069`;
const UI = {
  // the first screen
  'Beginner 2x2x3: guided': 'קובייה 2x2x3 למתחילים: פתרון מודרך', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Home': 'דף הבית',
  'Take six photos, one of each face, in any order and any way round. Then follow the pictures and the text.': 'צלמו שש תמונות, אחת של כל פאה, בכל סדר ובכל כיוון. אחר כך עקבו אחרי התמונות והטקסט.',
  'Free, nothing to install, no sign-up. Your photos stay on your phone. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. התמונות נשארות בטלפון שלכם. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  "Hold the phone straight above each face, and don't turn any layer between the photos.": 'החזיקו את הטלפון ישר מעל כל פאה, ואל תסובבו שום שכבה בין התמונות.',
  // the Tutorial (lesson.js)
  "Skip intro": "לדלג על ההיכרות", "Tutorial": "הדרכה", "Introduction": "היכרות", "Read the moves": "לקרוא את הסיבובים", "The cube looks broken": "הקובייה נראית מקולקלת", "Looks broken?": "נראית מקולקלת?", "The letters": "האותיות", "The pieces": "החלקים", "How it turns": "איך היא מסתובבת", "Two are left": "נשארו שניים",
  "The pieces and the colours": "החלקים והצבעים", "What U, R2 and U' mean": "מה זה \u2066U\u2069, \u2066R2\u2069 ו-\u2066U'\u2069", "Try it": "לנסות", "To your step": "לשלב שלכם", "Skip to the next lesson": "לדלג לשיעור הבא", "The three steps": "שלושת השלבים", "Three steps": "שלושה שלבים",
  "What is a pair?": "מה זה זוג?", "A pair": "זוג", "No pair": "לא זוג", "Does it fit?": "הוא מתאים?", "It fits": "הוא מתאים", "It doesn't fit": "הוא לא מתאים", "How you see it in Step 2": "איך רואים את זה בשלב 2", "How you see it in Step 3": "איך רואים את זה בשלב 3", "Why that is normal in Step 3": "למה זה בסדר בשלב 3",
  // by hand; the words of the page itself are in ../../shared/byhand.js
  'By hand': 'ביד', 'Enter your cube by hand': 'להזין את הקובייה ביד', 'The cube you entered': 'הקובייה שהזנתם',
  'Hold your cube upright, any way you like. This is the side in front.': 'החזיקו את הקובייה עומדת, איך שנוח לכם. זאת הפאה שמקדימה.',
  'Turn the whole cube to the left: the side on the right comes to the front.': 'סובבו את כל הקובייה שמאלה: הפאה שמימין עוברת קדימה.',
  'Turn it to the left once more. Now look down on it: this is the small face on top.': 'סובבו אותה שמאלה עוד פעם. עכשיו הסתכלו עליה מלמעלה: זאת הפאה הקטנה העליונה.',
  'Turn the whole cube over, sideways: the bottom comes to the top. Look down on it again.': 'הפכו את כל הקובייה, הצידה: הפאה התחתונה עוברת למעלה. הסתכלו עליה שוב מלמעלה.',
  'the side beside the question in front, just as you entered it': 'הפאה שליד השאלה מקדימה, בדיוק כמו שהזנתם אותה', 'The side as you entered it': 'הפאה כפי שהזנתם אותה',
  'Hold the cube with this side in front, just as you entered it. Which one is yours?': 'החזיקו את הקובייה כך שהפאה הזאת מקדימה, בדיוק כמו שהזנתם אותה. איזו מהן שלכם?',
  'You can hold this side in more than one way. If none fits, turn the cube until it looks like this again.': 'אפשר להחזיק את הפאה הזאת ביותר מדרך אחת. אם אף אחת לא מתאימה, סובבו את הקובייה עד שהיא שוב נראית כך.',
  'Take a photo': 'לצלם', 'Add photos': 'הוספת תמונות', 'My cubes': 'הקוביות שלי',
  'Tap a cube to go on with it. The last five stay here, and all those with a name.': 'לחצו על קובייה כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.', 'No cubes yet. A cube that you start is kept here, and you can give it a name.': 'אין עדיין קוביות. קובייה שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.', 'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו לאתר לשמור נתונים (עוגיות).',
  'Last cube': 'הקובייה האחרונה', 'The cube from your photos': 'הקובייה מהתמונות', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'A name for this cube': 'שם לקובייה', 'Save': 'שמירה', 'Saved': 'נשמרה', 'OK': 'אישור', 'Change the name': 'שינוי השם', 'Waiting for your photos…': 'מחכים לתמונות שלכם…', 'Analyzing your cube…': 'בודקים את הקובייה שלכם…', 'Cancel': 'ביטול', 'Delete': 'מחיקה', 'Delete this cube?': 'למחוק את הקובייה?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Solved. Tap to start again.': 'פתורה. לחצו כדי להתחיל מחדש.', 'From the start': 'מההתחלה',
  'Camera': 'מצלמה', 'Gallery': 'גלריה', 'Scramble': 'ערבוב', 'Ready cube': 'קובייה מוכנה', 'Scramble a cube': 'לערבב קובייה', 'Choose a ready cube': 'לבחור קובייה מוכנה',
  // a ready cube, a scramble
  'Choose a cube': 'בחרו קובייה', 'From the last step alone to a whole cube.': 'מהשלב האחרון בלבד ועד קובייה שלמה.', 'Back': 'חזרה', 'Another': 'ערבוב אחר', 'Start': 'התחלה',
  'With a solved cube in your hand: white on top, blue in front. Do these moves:': 'עם קובייה פתורה ביד: לבן למעלה, כחול מקדימה. עשו את המהלכים האלה:',
  'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם קובייה ביד? פשוט התחילו וצפו.',
  'Only the middle layer': 'רק השכבה האמצעית', 'Two middle pieces, side by side': 'שני חלקים אמצעיים, זה ליד זה', 'Two middle pieces, across': 'שני חלקים אמצעיים, זה מול זה', 'One middle piece fits': 'חלק אמצעי אחד מתאים', 'No middle piece fits': 'אף חלק אמצעי לא מתאים', 'One pair': 'זוג אחד', 'Two whites on top': 'שתי מדבקות לבנות למעלה', 'A whole cube': 'קובייה שלמה', 'A hard cube': 'קובייה קשה', 'The hardest cube': 'הקובייה הקשה ביותר',
  // the photos
  'Put the four dots on the corners of the face': 'שימו את ארבע הנקודות על פינות הפאה', 'Remove photo': 'להסיר את התמונה', 'Done': 'סיימתי',
  'Tap: show the corners': 'לחצו: סמנו את הפינות', 'Take it again': 'צלמו שוב', 'Found': 'נמצאה',
  'There are more than six photos. Remove the extra ones with the trash icon.': 'יש יותר משש תמונות. הסירו את המיותרות עם סמל הפח.',
  'Which one is your cube?': 'איזו מהן הקובייה שלכם?', 
  'The same face?': 'אותה פאה?',
  'Hold the cube with this face in front, just as in this picture. Which one is yours?': 'החזיקו את הקובייה כך שהפאה הזאת מקדימה, בדיוק כמו בתמונה הזאת. איזו מהן שלכם?', 'Hold it as before, with this face in front. Which one is yours?': 'החזיקו אותה כמו קודם, הפאה הזאת מקדימה. איזו מהן שלכם?', 'the face of your photo in front, just as in the picture': 'הפאה שבתמונה שלכם מקדימה, בדיוק כמו בתמונה', 'The face in your photo': 'הפאה שבתמונה שלכם',
  'This face looks the same when you turn it. If none fits, turn the cube half round.': 'הפאה הזאת נראית אותו דבר גם כשמסובבים אותה. אם אף אחת לא מתאימה, סובבו את הקובייה חצי סיבוב.', 'You can hold this face in more than one way. If none fits, turn the cube until it looks like the picture again.': 'אפשר להחזיק את הפאה הזאת ביותר מדרך אחת. אם אף אחת לא מתאימה, סובבו את הקובייה עד שהיא שוב נראית כמו בתמונה.',
  'Is this your cube?': 'זאת הקובייה שלכם?', 'Hold your cube like this one, and compare. Is a square wrong? Tap it.': 'החזיקו את הקובייה שלכם כמו זאת, והשוו. יש משבצת לא נכונה? לחצו עליה.', 'Turn the whole cube until you see it from the same side.': 'סובבו את כל הקובייה עד שתראו אותה מאותו צד.', 'Yes, start': 'כן, להתחיל',
  'The squares with a pink frame were hard to read. Compare them well.': 'היה קשה לקרוא את המשבצות עם המסגרת הוורודה. השוו אותן היטב.',
  "Some stickers seem to be in wrong places. Then this cube can't be solved until they are put right. Or was a layer turned between the photos, or was the light very different? Then take all six again, in the same light.": 'כנראה יש מדבקות שלא במקום שלהן. ככה אי אפשר לפתור את הקובייה עד שמחזירים אותן למקום. או שאולי סובבתם שכבה בין התמונות, או שהאור היה שונה מאוד? אז צלמו שוב את כל השש, באותו אור.',
  'Are several squares different? The light may be the reason: take the photos again, all in the same light.': 'כמה משבצות שונות? אולי האור הוא הסיבה: צלמו שוב את כל התמונות, באותו אור.',
  "The stickers with a pink frame seem to be in wrong places. Like this, the cube can't be solved. Is one of them different on your cube? Tap it.": 'המדבקות עם המסגרת הוורודה כנראה לא במקום שלהן. ככה אי אפשר לפתור את הקובייה. אחת מהן נראית אחרת בקובייה שלכם? לחצו עליה.',
  // lost
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו בקובייה, והשוו שוב.', 'Nothing fits: take new photos': 'שום דבר לא מתאים: לצלם שוב',
  // the guiding
  'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול', 'Turn the sound off': 'לכבות את הצליל', 'Turn the sound on': 'להפעיל את הצליל',
  'White on top': 'לבן למעלה', 'The corners in order': 'הפינות בסדר', 'The middle layer': 'השכבה האמצעית', 'Count the whites': 'סופרים את הלבנות', 'Count the pairs': 'סופרים את הזוגות', 'Which pieces fit?': 'אילו חלקים מתאימים?', 'The layers match': 'השכבות מתאימות',
  'Your cube': 'הקובייה שלכם', 'The cube you chose': 'הקובייה שבחרתם', 'The scrambled cube': 'הקובייה המעורבבת', 'Solved!': 'פתורה!', 'No answer': 'אין תשובה',
  'The voice is loading …': 'הקול נטען…', 'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Advanced starts after these moves.': 'עוברים למתקדמים אחרי המהלכים האלה.', 'Beginner starts after these moves.': 'עוברים למתחילים אחרי המהלכים האלה.', 'This is an example.': 'זו דוגמה.', 'Your cube must look like this now.': 'כך הקובייה צריכה להיראות עכשיו.', 'Fast forward': 'קדימה מהר', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם', 'Skip to the solved cube': 'לדלג לקובייה הפתורה', 'Your cube must look like this, or press Home.': 'כך הקובייה צריכה להיראות. אם לא, לחצו על דף הבית.',
  'The guide has changed. This page may not follow it yet.': 'המדריך השתנה. ייתכן שהדף עוד לא מתאים לו.', 'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.', 'The cubes could not be loaded. Check your connection and try again.': 'אי אפשר לטעון את הקוביות. בדקו את החיבור ונסו שוב.',
  // for a screen reader
  'The scrambled cube, the hidden faces next to it': 'הקובייה המעורבבת, והפאות הנסתרות לידה', 'Your cube from the front and right, the hidden faces next to it': 'הקובייה שלכם מקדימה ומימין, והפאות הנסתרות לידה', 'The right colour': 'הצבע הנכון', 'How to go': 'איך ללמוד',
  'How your cube should look, from the front and right, the hidden faces next to it': 'כך הקובייה שלכם צריכה להיראות, מקדימה ומימין, והפאות הנסתרות לידה', 'Your cube now, from the front and right, the hidden faces next to it': 'הקובייה שלכם עכשיו, מקדימה ומימין, והפאות הנסתרות לידה',
  // the names of the hidden faces, on the picture
  left: 'שמאל', back: 'אחור', front: 'קדימה', right: 'ימין', bottom: 'למטה',
  ...M,
};
const turns = n => (+n === 1 ? 'סיבוב אחד' : `${n} סיבובים`);
/** White-blue-red corner -> פינה לבן-כחול-אדום */
const piece = (cols, mid) => `${mid ? 'חלק אמצעי' : 'פינה'} ${cols.toLowerCase().split('-').map(c => M[c]).join('-')}`;
const and = l => l.split(' and ').map(c => 'ה' + F[c]).join(' וה').replace(/והה/g, 'וה');
/** "2 and 5" -> the photos with these numbers */
const numbered = l => (/and/.test(l) ? `תמונות ${l.replace(' and ', ' ו-')}` : `תמונה ${l}`);
const PIECE = '([A-Za-z]+(?:-[a-z]+){1,2}) (?:corner|(middle piece))';
const LIKE = [
  [/^Step (\d) of 3: ([^·]+)(?: · (\d) of 4 done)?$/, (_, n, name, done) => `שלב ${n} מתוך 3: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^Step (\d)$/, (_, n) => `שלב ${n}`], [/^Skip to step (\d)$/, (_, n) => `לדלג לשלב ${n}`],
  [/^Page (\d+) of (\d+)$/, (_, a, b) => `עמוד ${a} מתוך ${b}`],
  [/^(\d) of (\d)$/, (_, a, b) => `חלק ${a} מתוך ${b}`],
  [new RegExp(`^${PIECE}$`), (_, cols, mid) => piece(cols, mid)],
  [/^(All three steps|Steps 2 and 3|Only step 3) · (\d+) turns$/, (_, what, k) => `${{ A: 'כל שלושת השלבים', S: 'שלבים 2 ו-3', O: 'רק שלב 3' }[what[0]]} · ${turns(k)}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after (\S+?)|(, the cube you started with))?\.$/, (_, n, move, first) => `${n ? `${turns(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${ltr(move)}` : first ? ', הקובייה שהתחלתם איתה' : ''}.`],
  [/^(\d) more to go\.$/, (_, n) => (n === '1' ? 'נשארה עוד תמונה אחת.' : `נשארו עוד ${n} תמונות.`)],
  [/^Reading photo (\d+) of (\d+)…$/, (_, a, b) => `קוראים תמונה ${a} מתוך ${b}…`],
  [/^Photo (\d+): (.*)$/, (_, n, t) => `תמונה ${n}: ${T(t)}`], [/^Remove photo (\d+)$/, (_, n) => `להסיר את תמונה ${n}`],
  [/^Tap photos? ([\d, and]+) and show me the corners\.$/, (_, l) => `לחצו על ${numbered(l)} וסמנו את הפינות.`],
  [/^Photos ([\d, and]+) seem to show the same face\. .*$/, (_, l) => `נראה ש${numbered(l)} מראות את אותה פאה. אם כן, הסירו אחת מהן והוסיפו את הפאה שחסרה. אם לא, צלמו את שתיהן שוב.`],
  [/^Cube (\d+)$/, (_, n) => `קובייה ${n}`],
  [/^(.*): this browser can't open the photo\. Use a JPG or PNG\.$/, (_, name) => `${ltr(name)}: הדפדפן לא יכול לפתוח את התמונה. השתמשו ב-JPG או PNG.`],
  [/^Your photos show (\d) small faces? and (\d) sides?\..*$/, (_, a, b) => `בתמונות שלכם יש ${+a === 1 ? 'פאה קטנה אחת' : `${a} פאות קטנות`} ו${+b === 1 ? 'צד אחד' : `-${b} צדדים`}. בקובייה יש 2 פאות קטנות ו-4 צדדים. הסתכלו על הקווים הירוקים: יש תמונה עם מספר לא נכון של משבצות? לחצו עליה ושימו את הנקודות על הפינות של כל הפאה.`],
  [/^The six photos don't fit together\.(?: Photos? ([\d, and]+) fits? least.*?again\.)? Look.*$/, (_, l) => `שש התמונות לא מתאימות זו לזו.${l ? ` ${numbered(l)} ${/and/.test(l) ? 'מתאימות הכי פחות: הסירו אותן וצלמו אותן שוב' : 'מתאימה הכי פחות: הסירו אותה וצלמו אותה שוב'}.` : ''} בדקו שמנורה או חלון לא משתקפים בפאה, ושלא סובבתם שום שכבה בין התמונות.`],
  [/^There are (\d+) (\w+) squares and only (\d+) (\w+) ones\. White and yellow must be there 4 times, each other colour 6 times\.(.*)$/, (_, a, x, b, y, more) => `יש ${a} משבצות ${MANY[x]} ורק ${b} ${MANY[y]}. לבן וצהוב צריכים להופיע 4 פעמים, וכל צבע אחר 6 פעמים.${compare(more)}`],
  [/^White and yellow are only on the two small faces, never on a side\.(.*)$/, (_, more) => `לבן וצהוב נמצאים רק על שתי הפאות הקטנות, אף פעם לא בצד.${compare(more)}`],
  [new RegExp(`^No cube has a ${PIECE}\\.(.*)$`), (_, cols, mid, more) => `אין בשום קובייה ${piece(cols, mid)}.${compare(more)}`],
  [new RegExp(`^The ${PIECE} is there twice\\.(.*)$`), (_, cols, mid, more) => `יש פעמיים ${piece(cols, mid)}.${compare(more)}`],
  [/^There are (\d+) (\w+) squares\. This colour is there (\d) times\.$/, (_, n, x, k) => `יש ${n} משבצות ${MANY[x]}. הצבע הזה מופיע ${k} פעמים.`],
  [/^No (corner|middle piece) has (\w+) twice\.$/, (_, what, x) => `אין ${what === 'corner' ? 'פינה' : 'חלק אמצעי'} עם ${M[x]} פעמיים.`],
  [/^(\w+) and (\w+) are never on the same (corner|middle piece)\.$/, (_, a, b, what) => `${M[a.toLowerCase()]} ו${M[b]} אף פעם לא נמצאים על ${what === 'corner' ? 'אותה פינה' : 'אותו חלק אמצעי'}.`],
  [new RegExp(`^The ${PIECE} is the wrong way round: two of its colours have changed places\\.$`), (_, cols) => `${piece(cols)} הפוכה: שניים מהצבעים שלה התחלפו.`],
  [/^Every piece is there, but this cube can't be solved by turning: one middle piece.*$/, () => 'כל החלקים נמצאים, אבל אי אפשר לפתור את הקובייה הזאת בסיבובים: חלק אמצעי אחד הפוך. אם כל המשבצות כמו בקובייה שלכם, פעם הרכיבו אותו לא נכון: הוציאו אותו והחזירו אותו בכיוון השני.'],
  [/^Every piece is there, but this cube can't be solved by turning: two middle pieces.*$/, () => 'כל החלקים נמצאים, אבל אי אפשר לפתור את הקובייה הזאת בסיבובים: שני חלקים אמצעיים הפוכים. אם כל המשבצות כמו בקובייה שלכם, פעם הרכיבו אותם לא נכון: הוציאו אותם והחזירו אותם בכיוון השני.'],
];
const compare = more => (more ? ' השוו, ולחצו על המשבצות הלא נכונות.' : '');
/** A text of the page in its language. A text without a Hebrew one stays English: test/hebrew.* finds it. */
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
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr'; doc.title = T('Beginner 2x2x3: guided');
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); e.setAttribute('aria-label', T(first.get(e))); }
}
