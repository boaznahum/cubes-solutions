// The Hebrew of every sentence (SAY in guide.js, TELL in lesson.js, WHY in legal.js). The code keeps its English sentences; they are turned into Hebrew only when they are shown.
// The words of the cube are those of guides/redi-barrel/README.md: corner פינה, edge צלע, middle edge צלע אמצעית, the three layers השכבה הראשונה, האמצעית, האחרונה, flat side הצד השטוח, in front מלפנים. The reader is addressed in the plural.
import { WHY, WHY_HE } from './legal.js';
export const F = { blue: 'כחולה', yellow: 'צהובה', green: 'ירוקה', red: 'אדומה' }, MANY = { blue: 'כחולות', yellow: 'צהובות', green: 'ירוקות', red: 'אדומות' };      // corner and edge: she
const ALL = 'את כל החבית', GOAL = 'המטרה: ';

export const HE = {
  'This is your barrel.': 'זאת החבית שלכם.', 'This is the barrel you chose.': 'זאת החבית שבחרתם.', 'This is the scrambled barrel.': 'זאת החבית המעורבבת.',
  'Hold it like the one on the screen, with a small hole in front.': 'החזיקו אותה כמו זאת שעל המסך, עם חור קטן מלפנים.',
  'We solve it in three steps.': 'נפתור אותה בשלושה שלבים.', 'Press Next to start.': 'לחצו על הבא כדי להתחיל.', 'This barrel is solved already.': 'החבית הזאת כבר פתורה.',
  // the steps
  'Step 1: the first layer, at the top. We begin with its four corners.': 'שלב ראשון: השכבה הראשונה, למעלה. מתחילים עם ארבע הפינות שלה.',
  'Now the four edges of the first layer.': 'ועכשיו ארבע הצלעות של השכבה הראשונה.',
  'Step 2: the middle layer. We begin with the corners of the last layer, now at the top.': 'שלב שני: השכבה האמצעית. מתחילים עם הפינות של השכבה האחרונה, שעכשיו למעלה.',
  'Now the four middle edges. You know them by their shape: they look like an eye.': 'ועכשיו ארבע הצלעות האמצעיות. מזהים אותן לפי הצורה: הן נראות כמו עין.',
  'Step 3: the last layer. Only its four edges can still be wrong.': 'שלב שלישי: השכבה האחרונה. רק ארבע הצלעות שלה עוד יכולות להיות לא נכונות.',
  'The goal: each corner at the top has its flat side on top.': GOAL + 'לכל פינה למעלה הצד השטוח פונה למעלה.',
  'The goal: each edge at the top has the colour of the corner on its right.': GOAL + 'לכל צלע למעלה יש הצבע של הפינה שמימינה.',
  'The goal: each middle edge is between the two corners of its colour.': GOAL + 'כל צלע אמצעית נמצאת בין שתי הפינות בצבע שלה.',
  'The goal: the barrel is solved.': GOAL + 'החבית פתורה.',
  "Grey pieces don't matter yet.": 'החלקים האפורים עוד לא חשובים.', 'Each corner has one flat side. On the screen it is a little lighter.': 'לכל פינה יש צד שטוח אחד. על המסך הוא קצת יותר בהיר.',
  'The pieces with the small lock are finished.': 'החלקים עם המנעול הקטן מוכנים.', "Small signs: a tick means that the piece is in its place, a cross that it isn't yet.": 'סימנים קטנים: וי, החלק במקום. איקס, הוא עוד לא.',
  'They are all done already.': 'כולן כבר מוכנות.', 'They are all in their places already.': 'כולן כבר במקומות שלהן.',
  'The first layer is done.': 'השכבה הראשונה מוכנה.', 'All eight corners are done.': 'כל שמונה הפינות מוכנות.', 'All middle edges are in their places.': 'כל הצלעות האמצעיות במקומות שלהן.',
  'Now do the moves.': 'עכשיו עשו את הסיבובים.', 'You know these moves.': 'את הסיבובים האלה אתם מכירים.',
  // the whole barrel
  'Turn the whole barrel: the left side comes to the front.': `סובבו ${ALL}: הצד השמאלי עובר קדימה.`, 'Turn the whole barrel: the right side comes to the front.': `סובבו ${ALL}: הצד הימני עובר קדימה.`,
  'Turn the whole barrel halfway round: the back comes to the front.': `סובבו ${ALL} חצי סיבוב: הצד האחורי עובר קדימה.`, 'Turn the barrel over: the first layer goes down.': 'הפכו את החבית: השכבה הראשונה עוברת למטה.',
  // the corners
  "This corner, highlighted in pink, is twisted: its flat side isn't on top.": 'הפינה הזאת, שמסומנת בוורוד, מסובבת: הצד השטוח שלה לא למעלה.', 'Turn the corner until its flat side is on top.': 'סובבו את הפינה עד שהצד השטוח שלה למעלה.',
  "R' is one turn the other way. Two turns, R and R, do the same.": "R' הוא סיבוב אחד בכיוון ההפוך. שני סיבובים, R ועוד R, עושים אותו דבר.",
  'Clockwise, as you look straight at that corner.': 'עם כיוון השעון, כשמסתכלים ישר על הפינה הזאת.', 'Anticlockwise, as you look straight at that corner.': 'נגד כיוון השעון, כשמסתכלים ישר על הפינה הזאת.',
  // the edges of the first layer
  'There are two edges of this colour, and they are identical: take the easier one.': 'יש שתי צלעות בצבע הזה, והן זהות: קחו את הקלה יותר.', 'The moves take it up to the top front.': 'הסיבובים מעלים אותה אל המקום שלמעלה מלפנים.',
  'From here it takes two corners, one after the other.': 'מכאן צריך לסובב שתי פינות, אחת אחרי השנייה.', 'The same edge, highlighted in pink, goes on.': 'אותה צלע, שמסומנת בוורוד, ממשיכה.', 'Corners at the bottom never move the layer at the top.': 'פינות למטה אף פעם לא מזיזות את השכבה שלמעלה.',
  'The moves take it down to the middle layer.': 'הסיבובים מורידים אותה לשכבה האמצעית.', 'Now hold the place to fill, highlighted in cyan, at the top front again.': 'עכשיו החזיקו שוב למעלה מלפנים את המקום שממלאים, שמסומן בתכלת.',
  // the middle edges
  'Hold these two corners at the front left.': 'החזיקו את שתי הפינות האלה מלפנים משמאל.', 'Hold these two corners at the front right.': 'החזיקו את שתי הפינות האלה מלפנים מימין.',
  'The moves bring it down to the front left.': 'הסיבובים מורידים אותה אל המקום שמלפנים משמאל.', 'The moves bring it down to the front right.': 'הסיבובים מורידים אותה אל המקום שמלפנים מימין.',
  'The edge is at the top left.': 'הצלע נמצאת למעלה משמאל.', 'The edge is at the top right.': 'הצלע נמצאת למעלה מימין.', 'The edge is at the top front.': 'הצלע נמצאת למעלה מלפנים.',
  'This needs the same moves twice. The first time, they bring it to the top front.': 'כאן עושים את אותם סיבובים פעמיים. בפעם הראשונה הם מביאים אותה למעלה מלפנים.',
  'The same moves again bring it down to the front left.': 'אותם סיבובים שוב, והיא יורדת אל המקום שמלפנים משמאל.', 'The same moves again bring it down to the front right.': 'אותם סיבובים שוב, והיא יורדת אל המקום שמלפנים מימין.',
  'No middle edge is at the top, and this one, highlighted in pink, is in a wrong place.': 'אין אף צלע אמצעית למעלה, וזאת, שמסומנת בוורוד, במקום לא נכון.',
  'Its place, highlighted in cyan, is the next one to the left.': 'המקום שלה, שמסומן בתכלת, הוא הבא משמאל.', 'Its place, highlighted in cyan, is the next one to the right.': 'המקום שלה, שמסומן בתכלת, הוא הבא מימין.',
  'Its place is on the opposite side. The moves bring it to the top first.': 'המקום שלה בצד שממול. הסיבובים מביאים אותה קודם למעלה.',
  // the last layer
  'All four edges at the top have the wrong colour.': 'לכל ארבע הצלעות שלמעלה יש צבע לא נכון.', 'Do these moves once, from any side, and count again.': 'עשו את הסיבובים האלה פעם אחת, לא משנה מאיזה צד, וספרו שוב.', 'Still all four are wrong. Do the same moves once more.': 'עדיין כל הארבע לא נכונות. עשו את אותם סיבובים עוד פעם.',
  'Three have the wrong colour. The correct one, highlighted in cyan, must be at the back.': 'לשלוש יש צבע לא נכון. הנכונה, שמסומנת בתכלת, צריכה להיות מאחור.',
  'Look only at the colours: an edge is correct when the corner on its right has the same one.': 'הסתכלו רק על הצבעים: צלע היא נכונה כשלפינה שמימינה יש אותו צבע.',
  'The edge in front, highlighted in pink, has the colour of the corner at the back right: it goes to the right.': 'לצלע שמלפנים, שמסומנת בוורוד, יש הצבע של הפינה שמאחור מימין: היא עוברת ימינה.', 'The edge in front, highlighted in pink, has the colour of the corner at the front left: it goes to the left.': 'לצלע שמלפנים, שמסומנת בוורוד, יש הצבע של הפינה שמלפנים משמאל: היא עוברת שמאלה.',
  'The moves take the three round: then all are in their places.': 'הסיבובים מעבירים את השלוש במעגל: אז כולן במקומות שלהן.',
  'Two edges, highlighted in pink, are swapped.': 'שתי צלעות, שמסומנות בוורוד, מוחלפות.', 'They are neighbours: hold them at the top front and the top left.': 'הן שכנות: החזיקו אותן למעלה מלפנים ולמעלה משמאל.', 'They are opposite each other: hold them at the top left and the top right.': 'הן זו מול זו: החזיקו אותן למעלה משמאל ולמעלה מימין.',
  'These six moves put both in their places.': 'ששת הסיבובים האלה מביאים את שתיהן למקומות שלהן.', 'They also exchange two identical edges, one below and one above. Nobody sees that.': 'הם גם מחליפים בין שתי צלעות זהות, אחת למטה ואחת למעלה. את זה אף אחד לא רואה.',
  'The moves make them neighbours.': 'הסיבובים הופכים אותן לשכנות.', 'Now the two, highlighted in pink, are neighbours, at the top front and the top left. Keep this hold.': 'עכשיו השתיים, שמסומנות בוורוד, שכנות, למעלה מלפנים ולמעלה משמאל. המשיכו להחזיק כך.',
  'The barrel is solved. Well done!': 'החבית פתורה. כל הכבוד!', 'The guide has no answer for this barrel.': 'למדריך אין תשובה לחבית הזאת.',
  // the lessons of the Tutorial (lesson.js)
  'Step 1: the first layer.': 'שלב ראשון: השכבה הראשונה.', 'Step 2: the middle layer.': 'שלב שני: השכבה האמצעית.', 'Step 3: the last layer.': 'שלב שלישי: השכבה האחרונה.',
  'This is the solved barrel. It has 20 pieces, of three kinds.': 'זאת החבית הפתורה. יש בה 20 חלקים, משלושה סוגים.', 'A corner, highlighted in pink. There are eight.': 'פינה, מסומנת בוורוד. יש שמונה.',
  'An edge, highlighted in pink. There are eight: four in the first layer and four in the last.': 'צלע, מסומנת בוורוד. יש שמונה: ארבע בשכבה הראשונה וארבע באחרונה.', 'A middle edge, highlighted in pink: it looks like an eye. There are four.': 'צלע אמצעית, מסומנת בוורוד: היא נראית כמו עין. יש ארבע.',
  'Only corners turn, each by a third of a turn. The three edges round it go with it.': 'רק פינות מסתובבות, כל אחת שליש סיבוב. שלוש הצלעות שסביבה זזות איתה.', 'Corners never change their place. They only twist.': 'פינות אף פעם לא עוברות מקום. הן רק מסתובבות במקום.',
  'So the corners always show you where each colour belongs.': 'לכן הפינות תמיד מראות לכם לאן כל צבע שייך.', 'First layer, middle layer, last layer.': 'השכבה הראשונה, השכבה האמצעית, השכבה האחרונה.',
  'Hold the barrel upright, with a small hole towards you. Three of the corners round it have a letter.': 'החזיקו את החבית עומדת, עם חור קטן מולכם. לשלוש מהפינות שסביבו יש אות.',
  'Corner R is at the top right, highlighted in cyan.': 'פינה R נמצאת למעלה מימין, מסומנת בתכלת.', 'Corner L is at the top left, highlighted in cyan.': 'פינה L נמצאת למעלה משמאל, מסומנת בתכלת.', 'Corner D is at the bottom right, highlighted in cyan.': 'פינה D נמצאת למטה מימין, מסומנת בתכלת.',
  'The letter alone: clockwise, as you look straight at that corner.': 'האות לבד: עם כיוון השעון, כשמסתכלים ישר על הפינה הזאת.', 'With the small line: the same corner, the other way.': 'עם הקו הקטן: אותה פינה, בכיוון ההפוך.', 'A corner at the bottom turns clockwise too, as you look straight at it.': 'גם פינה למטה מסתובבת עם כיוון השעון, כשמסתכלים ישר עליה.',
  'The letters belong to the places. When you turn the whole barrel, other corners get them.': 'האותיות שייכות למקומות. כשמסובבים את כל החבית, פינות אחרות מקבלות אותן.', 'This is how you turn it over.': 'ככה הופכים אותה.',
  'A row of moves: one after the other, from left to right.': 'שורה של סיבובים: אחד אחרי השני, משמאל לימין.', 'The button Moves shows all moves with their letters.': 'הכפתור סיבובים מראה את כל הסיבובים עם האותיות שלהם.',
  'This corner, highlighted in pink, is done: its flat side is on top.': 'הפינה הזאת, שמסומנת בוורוד, מוכנה: הצד השטוח שלה למעלה.', 'This corner, highlighted in pink, is twisted: its flat side looks to the front.': 'הפינה הזאת, שמסומנת בוורוד, מסובבת: הצד השטוח שלה פונה קדימה.', 'Only corners have a flat side. Of an edge, look only at the colour.': 'רק לפינות יש צד שטוח. בצלע הסתכלו רק על הצבע.',
  'Each colour has five pieces: two corners, the middle edge between them, and two edges.': 'לכל צבע יש חמישה חלקים: שתי פינות, הצלע האמצעית שביניהן, ושתי צלעות.',
  'The blue edge, highlighted in pink, has the blue corner, highlighted in cyan, on its right.': 'מימין לצלע הכחולה, שמסומנת בוורוד, נמצאת הפינה הכחולה, שמסומנת בתכלת.', 'It is the same all round, in the first layer and in the last layer.': 'כך זה בכל ההיקף, בשכבה הראשונה ובשכבה האחרונה.',
  'The blue middle edge, highlighted in pink, is between the two blue corners, highlighted in cyan.': 'הצלע האמצעית הכחולה, שמסומנת בוורוד, נמצאת בין שתי הפינות הכחולות, שמסומנות בתכלת.',
  'The two red edges, highlighted in pink, are identical. Every colour has two.': 'שתי הצלעות האדומות, שמסומנות בוורוד, זהות. לכל צבע יש שתיים.', "One is in the first layer, one in the last. It doesn't matter which.": 'אחת בשכבה הראשונה, אחת באחרונה. לא משנה איזו.',
  'So at the end two edges, highlighted in pink, can look swapped.': 'לכן בסוף שתי צלעות, שמסומנות בוורוד, יכולות להיראות מוחלפות.', 'Step 3 has six moves for this.': 'בשלב 3 יש לזה שישה סיבובים.',
};
for (const l of 'RLD') for (const t of ['', "'"]) HE[`${l + t}.`] = `${l + t}.`;
for (const k in WHY) HE[WHY[k]] = WHY_HE[k];

// the sentences with a colour or a letter in them
const COL = '(blue|yellow|green|red)', AT = { 'top right': 'למעלה מימין', 'top left': 'למעלה משמאל', 'bottom right, below R': 'למטה מימין, מתחת ל-R', 'front right': 'מלפנים מימין', 'front left': 'מלפנים משמאל', 'back right': 'מאחור מימין', 'back left': 'מאחור משמאל' };
const LIKE = [
  [`Corner R is ${COL}, so a ${COL} edge belongs at the top front, highlighted in cyan.`, c => `פינה R ${F[c]}, ולכן צלע ${F[c]} שייכת למקום שלמעלה מלפנים, שמסומן בתכלת.`],
  ['Corner ([RLD]) is at the ([a-zR, ]+).', (n, at) => `פינה ${n} נמצאת ${AT[at]}.`], ["([RLD]) turns it clockwise, as you look straight at it. [RLD]': anticlockwise.", n => `${n} מסובב אותה עם כיוון השעון, כשמסתכלים ישר עליה. ${n}': נגד כיוון השעון.`],
  [`The ${COL} edge, highlighted in pink, is at the (front right|front left).`, (c, at) => `הצלע ה${F[c]}, שמסומנת בוורוד, נמצאת ${AT[at]}.`],
  [`The ${COL} edge, highlighted in pink, must come to the middle layer, to the front right or the front left.`, c => `הצלע ה${F[c]}, שמסומנת בוורוד, צריכה להגיע לשכבה האמצעית, מלפנים מימין או מלפנים משמאל.`],
  ['Turn corner ([RLD]), at the bottom.', n => `סובבו את פינה ${n}, למטה.`], ['Turn the bottom corner at the (front left|back right|back left).', at => `סובבו את הפינה התחתונה ${AT[at]}.`],
  [`Both ${COL} edges are at the top. This one, highlighted in pink, is in a wrong place.`, c => `שתי הצלעות ה${MANY[c]} למעלה. זאת, שמסומנת בוורוד, במקום לא נכון.`],
  [`The ${COL} middle edge, highlighted in pink, belongs between the two ${COL} corners, highlighted in cyan.`, c => `הצלע האמצעית ה${F[c]}, שמסומנת בוורוד, שייכת בין שתי הפינות ה${MANY[c]}, שמסומנות בתכלת.`],
].map(([t, make]) => [new RegExp(`^${t.replace(/\./g, '\\.')}$`), make]);
/** The Hebrew of a sentence; undefined: there is none. */
export function he(t) {
  if (HE[t]) return HE[t];
  for (const [like, make] of LIKE) { const m = like.exec(t); if (m) return make(...m.slice(1)); }
}
/** The subtitle: a move stays left to right (R', not 'R). */
export const shown = t => t.replace(/(?<![A-Za-z])[RLD]'?(?![A-Za-z])/g, m => `\u2066${m}\u2069`);
const LETTER = { R: 'אָר', L: 'אֶל', D: 'דִי' };
/** What the voice gets: only these points, on words that can be read in two ways (as in the 2x2's app; זהות: identical, not identity; הקלה: the easy one, not relief). */
const ONLY = { 'פונה': 'פונֶה', 'שלה': 'שלָהּ', 'אותה': 'אותָהּ', 'עליה': 'עליהָ', 'הפכו': 'הִפכו', 'סובבו': 'סובְבו', 'עשו': 'עֲשו', 'צלע': 'צֶלע', 'צבע': 'צֶבע', 'זהות': 'זֵהות', 'הקלה': 'הקַלה' };
/** As it is spoken: moves in Hebrew words, and the points of ONLY. */
export const spoken = t => t.replace(/(?<![א-ת])(וה|ש?ה|ו|ל|ב)?([א-ת]+)/g, (w, a = '', b) => (w === 'האלה' ? w : ONLY[w] || (ONLY[b] ? a + ONLY[b] : w))).replace(/-/g, ' ').replace(/(?<![A-Za-z])([RLD])('?)(?![A-Za-z])/g, (_, m, back) => LETTER[m] + (back ? ' גֵרֵש' : ''));
