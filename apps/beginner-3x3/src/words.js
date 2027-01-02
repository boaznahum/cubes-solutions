// The language of the page. The code keeps its English texts; T() turns one into Hebrew when it is shown. The sentences of the guiding are in he.js.
import { he, shown } from './he.js';
export const page = { lang: 'en' };
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, F = { white: 'לבנה', yellow: 'צהובה', blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה' };      // he: colour, square is written with it; she: face, edge
const MANY = { white: 'לבנות', yellow: 'צהובות', blue: 'כחולות', red: 'אדומות', green: 'ירוקות', orange: 'כתומות' };
const ltr = t => `\u2066${t}\u2069`;
const UI = {
  After: 'אחרי',
  // play with the cube (#279); the words of its page are in play.js
  'Turn it': 'לשחק', 'Play with the cube': 'לשחק עם הקובייה', 'Play on': 'להמשיך לשחק', 'Does your cube look like this now?': 'כך נראית הקובייה שלכם עכשיו?', 'No, as it was before': 'לא, כמו שהייתה', 'Yes, go on': 'כן, ממשיכים',
  // the Tutorial (lesson.js)
  "Skip intro": "לדלג על ההיכרות", "Tutorial": "הדרכה", "Introduction": "היכרות", "Read the moves": "לקרוא את הסיבובים", "The six steps": "ששת השלבים", "The cube looks broken": "הקובייה נראית מקולקלת", "Looks broken?": "נראית מקולקלת?", "The centres": "המרכזים", "An edge": "צלע", "A corner": "פינה", "The place of a piece": "המקום של חלק", "Opposite colours": "צבעים מנוגדים", "Six steps": "שישה שלבים", "The letters": "האותיות", "Two corners are left": "נשארו שתי פינות", "Keep going": "ממשיכים", "It comes back": "היא חוזרת", "The pieces and the colours": "החלקים והצבעים", "What R, U and R' mean": "מה זה \u2066R\u2069, \u2066U\u2069 ו-\u2066R'\u2069", "The goal of each step": "המטרה של כל שלב", "Why that is normal in Step 6": "למה זה בסדר בשלב 6", "Try it": "לנסות", "To your step": "לשלב שלכם", "Skip to the next lesson": "לדלג לשיעור הבא", "Back to your step": "חזרה לשלב שלכם",
  // the first screen
  'Beginner 3x3: guided': 'קובייה 3x3 למתחילים: פתרון מודרך', "I'm lost": 'התבלבלתי', 'Start again': 'מההתחלה', 'Home': 'דף הבית',
  'Take six photos, one of each face, in any order and any way round. Then follow the voice.': 'צלמו שש תמונות, אחת של כל פאה, בכל סדר ובכל כיוון. אחר כך פשוט הקשיבו לקול.',
  'Free, nothing to install, no sign-up. Your photos stay on your phone. This is a plain web page on GitHub, and everyone can read': 'בחינם, בלי התקנה ובלי הרשמה. התמונות נשארות בטלפון שלכם. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא', 'its code': 'את הקוד שלו',
  "Hold the phone straight above each face, and don't turn any layer between the photos.": 'החזיקו את הטלפון ישר מעל כל פאה, ואל תסובבו שום שכבה בין התמונות.',
  // by hand; the words of the page itself are in ../../shared/byhand.js
  'By hand': 'ביד', 'Enter your cube by hand': 'להזין את הקובייה ביד', 'The cube you entered': 'הקובייה שהזנתם',
  'Hold your cube with the white middle square on top and the blue one in front.': 'החזיקו את הקובייה כשהמשבצת האמצעית הלבנה למעלה, והכחולה מקדימה.',
  'Take a photo': 'לצלם', 'Add photos': 'הוספת תמונות', 'My cubes': 'הקוביות שלי',
  'Tap a cube to go on with it. The last five stay here, and all those with a name.': 'לחצו על קובייה כדי להמשיך איתה. חמש האחרונות נשמרות כאן, וגם כל אלה שיש להן שם.', 'No cubes yet. A cube that you start is kept here, and you can give it a name.': 'אין עדיין קוביות. קובייה שמתחילים לפתור נשמרת כאן, ואפשר לתת לה שם.', 'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו לאתר לשמור נתונים (עוגיות).',
  'Last cube': 'הקובייה האחרונה', 'The cube from your photos': 'הקובייה מהתמונות', 'Name it': 'לתת שם', 'Edit': 'עריכה', 'A name for this cube': 'שם לקובייה', 'Save': 'שמירה', 'Saved': 'נשמרה', 'OK': 'אישור', 'Change the name': 'שינוי השם', 'Waiting for your photos…': 'מחכים לתמונות שלכם…', 'Analyzing your cube…': 'בודקים את הקובייה שלכם…', 'Cancel': 'ביטול', 'Delete': 'מחיקה', 'Delete this cube?': 'למחוק את הקובייה?', 'Yes, delete': 'כן, למחוק', 'No': 'לא', 'Solved. Tap to start again.': 'פתורה. לחצו כדי להתחיל מחדש.', 'From the start': 'מההתחלה',
  'Camera': 'מצלמה', 'Gallery': 'גלריה', 'Scramble': 'ערבוב', 'Ready cube': 'קובייה מוכנה', 'Scramble a cube': 'לערבב קובייה', 'Choose a ready cube': 'לבחור קובייה מוכנה',
  // a ready cube, a scramble
  'Choose a cube': 'בחרו קובייה', 'From the last step alone to a whole cube.': 'מהשלב האחרון בלבד ועד קובייה שלמה.', 'Back': 'חזרה', 'Another': 'ערבוב אחר', 'Start': 'התחלה',
  'With a solved cube in your hand: white face on top, blue face in front. Do these moves:': 'עם קובייה פתורה ביד: הפאה הלבנה למעלה, הפאה הכחולה מקדימה. עשו את המהלכים האלה:',
  'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית כך. אין לכם קובייה ביד? פשוט התחילו וצפו.',
  'Turn the last corners': 'סיבוב הפינות האחרונות', 'The last corners': 'הפינות האחרונות', 'The last layer': 'השכבה האחרונה', 'Second and last layer': 'השכבה השנייה והאחרונה', 'White cross is done': 'הצלב הלבן גמור',
  'A whole cube': 'קובייה שלמה', 'A hard cube': 'קובייה קשה', 'The hardest cube': 'הקובייה הקשה ביותר',
  // the photos
  'Put the four dots on the corners of the face': 'שימו את ארבע הנקודות על פינות הפאה', 'Remove photo': 'להסיר את התמונה', 'Done': 'סיימתי',
  'Tap: show the corners': 'לחצו: סמנו את הפינות', 'Take it again': 'צלמו שוב', 'Found': 'נמצאה',
  'The same face?': 'אותה פאה?', 'There are more than six photos. Remove the extra ones with the trash icon.': 'יש יותר משש תמונות. הסירו את המיותרות עם סמל הפח.',
  'Which one is your cube?': 'איזו מהן הקובייה שלכם?', 
  // the question about a cube entered by hand
  'All squares are there.': 'כל המשבצות מלאות.', 'Back to the squares': 'חזרה למשבצות', 'Hold it as in the pictures': 'החזיקו אותה כמו בתמונות שעל המסך', 'and look once more': 'והסתכלו שוב', 'Is a square wrong?': 'יש משבצת לא נכונה?', 'Go back and compare all six sides.': 'חזרו והשוו את כל שש הפאות.',
  'Still none?': 'עדיין אף אחת?', "Then a sticker or a piece is in a wrong place. The cube can't be solved until that is put right.": 'אז יש מדבקה או חלק במקום לא נכון. אי אפשר לפתור את הקובייה עד שמתקנים את זה.',
  'Is this your cube?': 'זאת הקובייה שלכם?', 'Hold it with': 'החזיקו אותה כש', ', and compare. Is a square wrong? Tap it.': ', והשוו. יש משבצת לא נכונה? לחצו עליה.', 'Yes, start': 'כן, להתחיל',
  'The squares with a pink frame were hard to read. Compare them well.': 'היה קשה לקרוא את המשבצות עם המסגרת הוורודה. השוו אותן היטב.',
  "Some stickers seem to be in wrong places. Then this cube can't be solved until they are put right. Or was a layer turned between the photos, or was the light very different? Then take all six again, in the same light.": 'כנראה יש מדבקות שלא במקום שלהן. ככה אי אפשר לפתור את הקובייה עד שמחזירים אותן למקום. או שאולי סובבתם שכבה בין התמונות, או שהאור היה שונה מאוד? אז צלמו שוב את כל השש, באותו אור.',
  'Are several squares different? The light may be the reason: take the photos again, all in the same light.': 'כמה משבצות שונות? אולי האור הוא הסיבה: צלמו שוב את כל התמונות, באותו אור.',
  "The stickers with a pink frame seem to be in wrong places. Like this, the cube can't be solved. Is one of them different on your cube? Tap it.": 'המדבקות עם המסגרת הוורודה כנראה לא במקום שלהן. ככה אי אפשר לפתור את הקובייה. אחת מהן נראית אחרת בקובייה שלכם? לחצו עליה.',
  // lost
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, להמשיך מכאן', 'You know which turn went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה סיבוב השתבש? בטלו אותו בקובייה, והשוו שוב.', 'Nothing fits: take new photos': 'שום דבר לא מתאים: לצלם שוב',
  // the guiding
  'Beginner': 'מתחילים', 'Advanced': 'מתקדמים', 'Pause': 'עצירה', 'Go on': 'להמשיך', 'Repeat': 'שוב', 'Next': 'הבא', 'Turn the voice off': 'לכבות את הקול', 'Turn the voice on': 'להפעיל את הקול',
  'White cross': 'הצלב הלבן', 'White corners': 'הפינות הלבנות', 'Second layer': 'השכבה השנייה', 'Yellow cross': 'הצלב הצהוב', 'Corners to their places': 'הפינות למקומות שלהן', 'Turn the corners': 'סיבוב הפינות',
  'Your cube': 'הקובייה שלכם', 'The cube you chose': 'הקובייה שבחרתם', 'The scrambled cube': 'הקובייה המעורבבת', 'A dot': 'נקודה', 'An L': 'צורת L', 'A line': 'קו', 'The side colours': 'צבעי הצדדים', 'The last turn': 'הסיבוב האחרון', 'The next corner': 'הפינה הבאה', 'Turn the corner': 'סיבוב הפינה', 'Solved!': 'פתורה!', 'No answer': 'אין תשובה',
  'The voice is loading …': 'הקול נטען…', 'Press Next to go on.': 'לחצו על הבא כדי להמשיך.', 'Advanced starts after these moves.': 'עוברים למתקדמים אחרי המהלכים האלה.', 'Beginner starts after these moves.': 'עוברים למתחילים אחרי המהלכים האלה.', 'Advanced starts after this piece.': 'עוברים למתקדמים אחרי החלק הזה.', 'Beginner starts after this piece.': 'עוברים למתחילים אחרי החלק הזה.', 'This is an example.': 'זו דוגמה.', 'Your cube must look like this now.': 'כך הקובייה צריכה להיראות עכשיו.', 'Fast forward': 'קדימה מהר', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם', 'Skip to the solved cube': 'לדלג לקובייה הפתורה', 'Your cube must look like this, or press Home.': 'כך הקובייה צריכה להיראות. אם לא, לחצו על דף הבית.',
  'The guide has changed. This page may not follow it yet.': 'המדריך השתנה. ייתכן שהדף עוד לא מתאים לו.', 'The guide could not be read. Check your connection and open the page again.': 'אי אפשר לקרוא את המדריך. בדקו את החיבור ופתחו את הדף שוב.', 'The cubes could not be loaded. Check your connection and try again.': 'אי אפשר לטעון את הקוביות. בדקו את החיבור ונסו שוב.',
  // for a screen reader
  'The scrambled cube, the hidden faces next to it': 'הקובייה המעורבבת, והפאות הנסתרות לידה', 'Your cube from the front and right, the hidden faces next to it': 'הקובייה שלכם מקדימה ומימין, והפאות הנסתרות לידה', 'The right colour': 'הצבע הנכון', 'How to go': 'איך ללמוד',
  'How your cube should look, from the front and right, the hidden faces next to it': 'כך הקובייה שלכם צריכה להיראות, מקדימה ומימין, והפאות הנסתרות לידה', 'Your cube now, from the front and right, the hidden faces next to it': 'הקובייה שלכם עכשיו, מקדימה ומימין, והפאות הנסתרות לידה',
  // the names of the hidden faces, on the picture
  left: 'שמאל', back: 'אחור', front: 'קדימה', right: 'ימין', bottom: 'למטה',
  ...M,
};
const turns = n => (+n === 1 ? 'סיבוב אחד' : `${n} סיבובים`), kind = { corner: 'פינה', edge: 'צלע' };
/** White-blue edge -> צלע לבנה-כחולה; a corner has three colours, so they are colours of their own: פינה לבן-כחול-אדום */
const piece = (cols, k) => `${kind[k]} ${cols.toLowerCase().split('-').map(c => (k === 'edge' ? F : M)[c]).join('-')}`;
/** "2 and 5" -> the photos with these numbers */
const numbered = l => (/and/.test(l) ? `תמונות ${l.replace(' and ', ' ו-')}` : `תמונה ${l}`);
/** "red", "red, blue and white" -> the faces of these colours */
const faces = l => { const c = l.split(/, | and /).map(x => F[x]); return c.length === 1 ? `הפאה ה${c[0]}` : `הפאות ה${c.slice(0, -1).join(', ה')} וה${c[c.length - 1]}`; };
const PIECE = '([A-Za-z]+(?:-[a-z]+){1,2}) (corner|edge)';
const LIKE = [
  [/^(\w+) cross$/, (_, c) => `הצלב ה${M[c.toLowerCase()]}`], [/^(\w+) corners$/, (_, c) => `הפינות ה${MANY[c.toLowerCase()]}`],
  [/^(Hold|Now hold) the cube with the (\w+) middle square on top and the (\w+) middle square in front\. Which one is yours\?$/, (_, w, a, b) => `${w === 'Hold' ? '' : 'עכשיו '}החזיקו את הקובייה כשהמשבצת האמצעית ה${F[a]} למעלה והמשבצת האמצעית ה${F[b]} מקדימה. איזו מהן שלכם?`],
  [/^the (\w+) middle square on top, the (\w+) one in front$/, (_, a, b) => `המשבצת האמצעית ה${F[a]} למעלה, וה${F[b]} מקדימה`],
  [/^the (\w+) face on top and the (\w+) face in front$/, (_, a, b) => `הפאה ה${F[a]} למעלה והפאה ה${F[b]} מקדימה`],
  [/^Turn the whole cube to the left: the (\w+) middle square comes to the front\.$/, (_, c) => `סובבו את כל הקובייה שמאלה: המשבצת האמצעית ה${F[c]} עוברת קדימה.`],
  [/^Tilt (the whole cube towards you|it towards you twice more): the (\w+) middle square comes to the front\.$/, (_, how, c) => `${how[0] === 't' ? 'הטו את כל הקובייה אליכם' : 'הטו אותה אליכם עוד פעמיים'}: המשבצת האמצעית ה${F[c]} עוברת קדימה.`],
  [/^Hold it with (.*)\.$/, (_, hold) => `החזיקו אותה כש${T(hold)}.`],
  [/^Step (\d) of 6: ([^·]+)(?: · (\d) of 4 done)?$/, (_, n, name, done) => `שלב ${n} מתוך 6: ${T(name)}${done ? ` · ${done} מתוך 4` : ''}`],
  [/^Step (\d)$/, (_, n) => `שלב ${n}`],
  [/^Page (\d+) of (\d+)$/, (_, a, b) => `עמוד ${a} מתוך ${b}`],
  [/^Step (\d) in the guide$/, (_, n) => `שלב ${n} במדריך`], [/^Skip to step (\d)$/, (_, n) => `לדלג לשלב ${n}`],
  [/^(\d) of (\d)$/, (_, a, b) => `חלק ${a} מתוך ${b}`],
  [new RegExp(`^${PIECE}$`), (_, cols, k) => piece(cols, k)],
  [/^(All six steps|Only step 6|Steps (\d) to 6) · (\d+) turns$/, (_, what, n, k) => `${n ? `שלבים ${n} עד 6` : what[0] === 'A' ? 'כל ששת השלבים' : 'רק שלב 6'} · ${turns(k)}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after (\S+?)|(, the cube you started with))?\.$/, (_, n, move, first) => `${n ? `${turns(n)} אחורה` : 'עכשיו'}${move ? `, מיד אחרי ${ltr(move)}` : first ? ', הקובייה שהתחלתם איתה' : ''}.`],
  [/^(\d) more to go\.$/, (_, n) => (n === '1' ? 'נשארה עוד תמונה אחת.' : `נשארו עוד ${n} תמונות.`)],
  [/^Reading photo (\d+) of (\d+)…$/, (_, a, b) => `קוראים תמונה ${a} מתוך ${b}…`],
  [/^Photo (\d+): (.*)$/, (_, n, t) => `תמונה ${n}: ${T(t)}`], [/^Remove photo (\d+)$/, (_, n) => `להסיר את תמונה ${n}`],
  [/^Tap photos? ([\d, and]+) and show me the corners\.$/, (_, l) => `לחצו על ${numbered(l)} וסמנו את הפינות.`], [/^Cube (\d+)$/, (_, n) => `קובייה ${n}`],
  [/^(.*): this browser can't open the photo\. Use a JPG or PNG\.$/, (_, name) => `${ltr(name)}: הדפדפן לא יכול לפתוח את התמונה. השתמשו ב-JPG או PNG.`],
  [/^Photos ([\d, and]+) show the (.*) faces?, and the (.*) (face is|faces are) missing\..*$/, (_, l, twice, miss, one) => `${numbered(l)} מראות את ${faces(twice)}, ${/is/.test(one) ? 'וחסרה' : 'וחסרות'} ${faces(miss)}. המשבצת האמצעית קובעת איזו פאה זאת. ${/is/.test(one) ? 'הסירו אחת והוסיפו את החסרה' : 'הסירו את המיותרות והוסיפו את החסרות'}.`],
  [/^The six photos don't fit together\.(?: Photos? ([\d, and]+) fits? least.*?again\.)? Look.*$/, (_, l) => `שש התמונות לא מתאימות זו לזו.${l ? ` ${numbered(l)} ${/and/.test(l) ? 'מתאימות הכי פחות: הסירו אותן וצלמו אותן שוב' : 'מתאימה הכי פחות: הסירו אותה וצלמו אותה שוב'}.` : ''} בדקו שמנורה או חלון לא משתקפים בפאה, ושלא סובבתם שום שכבה בין התמונות.`],
  [/^There (?:is|are) (\d+) (\w+) squares and only (\d+) (\w+) ones\. Each colour must be there 9 times\.(.*)$/, (_, a, x, b, y, more) => `יש ${a} משבצות ${MANY[x]} ורק ${b} ${MANY[y]}. כל צבע צריך להופיע 9 פעמים.${compare(more)}`],
  [new RegExp(`^No cube has a ${PIECE}\\.(.*)$`), (_, cols, k, more) => `אין בשום קובייה ${piece(cols, k)}.${compare(more)}`],
  [new RegExp(`^The ${PIECE} is there twice\\.(.*)$`), (_, cols, k, more) => `יש פעמיים ${piece(cols, k)}.${/held/.test(more) ? asHeld(more) : compare(more)}`],
  [/^There are (\d+) (\w+) squares\. Each colour is there 9 times\.(.*)$/, (_, n, x, more) => `יש ${n} משבצות ${MANY[x]}. כל צבע מופיע 9 פעמים.${asHeld(more)}`],
  [/^No (corner|edge) has (\w+) twice\.(.*)$/, (_, k, x, more) => `אין ${kind[k]} עם ${M[x]} פעמיים.${asHeld(more)}`],
  [/^(\w+) and (\w+) are never on the same (corner|edge)\.(.*)$/, (_, a, b, k, more) => `${M[a.toLowerCase()]} ו${M[b]} אף פעם לא נמצאים על אותה ${kind[k]}.${asHeld(more)}`],
  [/^The (\S+) corner is the wrong way round: two of its colours have changed places\.(.*)$/, (_, cols, more) => `${piece(cols, 'corner')} הפוכה: שניים מהצבעים שלה התחלפו.${asHeld(more)}`],
  [/^((?:One|Two) .*?): no turns can solve that\..*$/, (_, why) => `${unsolved(why[0].toLowerCase() + why.slice(1))}: אי אפשר לפתור את זה בסיבובים. השוו את כל המשבצות. ואולי חלק הורכב פעם לא נכון?`],
  [/^Every piece is there, but this cube can't be solved by turning: (.*?)\. If all.*$/, (_, why) => `כל החלקים נמצאים, אבל אי אפשר לפתור את הקובייה הזאת בסיבובים: ${unsolved(why)}. אם כל המשבצות כמו בקובייה שלכם, חלק הורכב פעם לא נכון: הוציאו אותו והרכיבו אותו נכון.`],
];
const unsolved = why => why.replace('one corner is twisted in its place', 'פינה אחת מסובבת במקום שלה').replace('one edge is flipped', 'צלע אחת הפוכה').replace('two pieces are swapped', 'שני חלקים הוחלפו').replace(/, and /g, ', ');
const asHeld = more => (more ? ' האם החזקתם כל פאה כמו בתמונה?' : '');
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
  page.lang = lang; doc.documentElement.lang = lang; doc.documentElement.dir = lang === 'he' ? 'rtl' : 'ltr'; doc.title = T('Beginner 3x3: guided');
  const walk = doc.createTreeWalker(doc.body, 4);
  for (let n; (n = walk.nextNode());) { if (n.parentElement.closest('script, .hold, [data-own]')) continue; if (!first.has(n)) first.set(n, n.data); const t = first.get(n), key = t.trim(); if (UI[key]) n.data = lang === 'he' && key.endsWith('with') ? T(key) : t.replace(key, () => T(key)); }
  for (const e of doc.querySelectorAll('[aria-label]')) { if (!first.has(e)) first.set(e, e.getAttribute('aria-label')); e.setAttribute('aria-label', T(first.get(e))); }
}
