// The Hebrew of every sentence (SAY in guide.js, TELL in lesson.js, WHY in legal.js). The code keeps its English sentences; they are turned into Hebrew only when they are shown.
// The words of the cube are those of guides/redi-barrel/README.md: corner פינה, edge צלע, long edge צלע ארוכה, end edge צלע קצה, an end of the barrel קצה, flat side הצד השטוח, launch position עמדת זינוק. An edge is never called קצה alone. The reader is addressed in the plural.
import { WHY, WHY_HE } from './legal.js';
export const F = { blue: 'כחולה', yellow: 'צהובה', green: 'ירוקה', red: 'אדומה' }, MANY = { blue: 'כחולות', yellow: 'צהובות', green: 'ירוקות', red: 'אדומות' };      // corner and edge: she
const ALL = 'את כל החבית', GOAL = 'המטרה: ';

export const HE = {
  'This is your barrel.': 'זאת החבית שלכם.', 'This is the barrel you chose.': 'זאת החבית שבחרתם.', 'This is the scrambled barrel.': 'זאת החבית המעורבבת.',
  'Hold it like the one on the screen, with a small hole in front.': 'החזיקו אותה כמו זאת שעל המסך, עם חור קטן מקדימה.',
  'We solve it in three steps.': 'נפתור אותה בשלושה שלבים.', 'Press Next to start.': 'לחצו על הבא כדי להתחיל.', 'This barrel is solved already.': 'החבית הזאת כבר פתורה.',
  // the steps
  'Step 1: the first end.': 'שלב ראשון: הקצה הראשון.', 'Step 2: the long edges.': 'שלב שני: הצלעות הארוכות.',
  'Step 1: the first end. We begin with its four corners.': 'שלב ראשון: הקצה הראשון. מתחילים עם ארבע הפינות שלו.',
  'Now the four end edges of this end.': 'ועכשיו ארבע צלעות הקצה שלו.',
  'Step 2: the long edges. We begin with the corners of the last end.': 'שלב שני: הצלעות הארוכות. מתחילים עם הפינות של הקצה האחרון.',
  'Now the four long edges.': 'ועכשיו ארבע הצלעות הארוכות.', 'Step 3: the last end.': 'שלב שלישי: הקצה האחרון.',
  'The goal: the four corners at the top lie flat.': GOAL + 'ארבע הפינות למעלה שוכבות שטוח.',
  'The goal: next to each corner, clockwise, the end edge of its colour.': GOAL + 'ליד כל פינה, עם כיוון השעון, צלע הקצה בצבע שלה.',
  'The goal: each long edge is between the two corners of its colour.': GOAL + 'כל צלע ארוכה נמצאת בין שתי הפינות בצבע שלה.',
  'The goal: the barrel is solved.': GOAL + 'החבית פתורה.',
  "Grey pieces don't matter yet.": 'החלקים האפורים עוד לא חשובים.',
  'Each corner and each end edge has one flat side. On the screen it is lighter.': 'לכל פינה ולכל צלע קצה יש צד שטוח אחד. על המסך הוא בהיר יותר.',
  'The pieces with the small lock are finished.': 'החלקים עם המנעול הקטן גמורים.',
  "Small signs: a tick means that the piece is in its place, a cross that it isn't yet.": 'סימנים קטנים: וי, החלק במקום. איקס, הוא עוד לא.',
  'They all lie flat already.': 'כולן כבר שוכבות שטוח.', 'They are all in their places already.': 'כולן כבר במקומות שלהן.',
  'The first end is done.': 'הקצה הראשון גמור.', 'All eight corners are done.': 'כל שמונה הפינות גמורות.', 'All long edges are in place.': 'כל הצלעות הארוכות במקום.',
  'Now do the moves.': 'עכשיו עשו את המהלכים.', 'You know these moves.': 'את המהלכים האלה אתם מכירים.',
  // the whole barrel
  'Turn the whole barrel: the left side comes to the front.': `סובבו ${ALL}: הצד השמאלי עובר קדימה.`, 'Turn the whole barrel: the right side comes to the front.': `סובבו ${ALL}: הצד הימני עובר קדימה.`,
  'Turn the whole barrel halfway round: the back comes to the front.': `סובבו ${ALL} חצי סיבוב: הצד האחורי עובר קדימה.`, 'Turn the barrel over: the first end goes down.': 'הפכו את החבית: הקצה הראשון עובר למטה.',
  // the corners
  "This corner, highlighted in pink, doesn't lie flat.": 'הפינה הזאת, שמסומנת בוורוד, לא שוכבת שטוח.', 'Turn the corner until its flat side is on top.': 'סובבו את הפינה עד שהצד השטוח שלה למעלה.',
  '1i is one turn the other way. Two turns, 1 and 1, do the same.': '1i הוא סיבוב אחד בכיוון ההפוך. שני סיבובים, 1 ועוד 1, עושים אותו דבר.',
  // the end edges of the first end
  'The edge, highlighted in pink, is in the launch position, and its flat side looks to the left: this one fits.': 'הצלע, שמסומנת בוורוד, נמצאת בעמדת הזינוק, והצד השטוח שלה פונה שמאלה: היא מתאימה.',
  'Corner 4 takes the edge away, corner 2 opens the place, 4 brings the edge back, and 2 takes it up.': 'פינה 4 מרחיקה את הצלע, פינה 2 פותחת את המקום, 4 מחזירה את הצלע, ו-2 מעלה אותה.',
  'There are two of this colour. The one at the front left has its flat side to the front: the wrong one.': 'יש שתיים בצבע הזה. לזאת שמקדימה משמאל הצד השטוח פונה קדימה: היא לא הנכונה.',
  'First bring it to the next corner.': 'קודם מביאים אותה אל הפינה הבאה.', 'The same edge, highlighted in pink, goes on.': 'אותה צלע, שמסומנת בוורוד, ממשיכה.',
  'Corners at the bottom never move the end at the top.': 'פינות למטה אף פעם לא מזיזות את הקצה שלמעלה.',
  "The edge here has the correct colour, but it doesn't lie flat: it is the wrong one of the two.": 'לצלע שכאן יש את הצבע הנכון, אבל היא לא שוכבת שטוח: מבין השתיים היא לא הנכונה.',
  'The same four turns take it out.': 'אותם ארבעה סיבובים מוציאים אותה.',
  // the long edges
  'Hold these two corners at the front left.': 'החזיקו את שתי הפינות האלה מקדימה משמאל.', 'Hold these two corners at the front right.': 'החזיקו את שתי הפינות האלה מקדימה מימין.',
  'The moves bring it down to the front left.': 'המהלכים מורידים אותה אל המקום שמקדימה משמאל.', 'The moves bring it down to the front right.': 'המהלכים מורידים אותה אל המקום שמקדימה מימין.',
  'The edge is at the top left.': 'הצלע נמצאת למעלה משמאל.', 'The edge is at the top right.': 'הצלע נמצאת למעלה מימין.', 'The edge is at the top in front.': 'הצלע נמצאת למעלה מקדימה.',
  'No long edge is at the top, but this one, highlighted in pink, is between the wrong corners.': 'אין אף צלע ארוכה למעלה, אבל זאת, שמסומנת בוורוד, נמצאת בין הפינות הלא נכונות.', 'These moves bring it to the top.': 'המהלכים האלה מביאים אותה למעלה.',
  // the last end
  'All four end edges at the top have the wrong colour.': 'לכל ארבע צלעות הקצה שלמעלה יש צבע לא נכון.', 'Do these moves once, from any side. Then three are wrong.': 'עשו את המהלכים האלה פעם אחת, מכל צד שתרצו. אז שלוש לא נכונות.',
  'Three have the wrong colour. The correct one, highlighted in cyan, must be at the back.': 'לשלוש יש צבע לא נכון. הנכונה, שמסומנת בתכלת, צריכה להיות מאחור.',
  'The correct colour is that of the corner before it, clockwise. Only the colour counts here.': 'הצבע הנכון הוא הצבע של הפינה שלפניה, עם כיוון השעון. כאן רק הצבע חשוב.',
  'The edge in front, highlighted in pink, has the colour of the corner at the back right: it goes to the right.': 'לצלע שמקדימה, שמסומנת בוורוד, יש הצבע של הפינה שמאחור מימין: היא עוברת ימינה.', 'The edge in front, highlighted in pink, has the colour of the corner at the front left: it goes to the left.': 'לצלע שמקדימה, שמסומנת בוורוד, יש הצבע של הפינה שמקדימה משמאל: היא עוברת שמאלה.',
  'The moves take the three round: then all are in place.': 'המהלכים מעבירים את השלוש במעגל: אז כולן במקום.',
  'The barrel is solved. Well done!': 'החבית פתורה. כל הכבוד!', 'The guide has no answer for this barrel.': 'למדריך אין תשובה לחבית הזאת.',
  // the lessons of the Tutorial (lesson.js)
  'This is the solved barrel. It has 20 pieces, of three kinds.': 'זאת החבית הפתורה. יש בה 20 חלקים, משלושה סוגים.', 'A corner, highlighted in pink. There are eight.': 'פינה, מסומנת בוורוד. יש שמונה.',
  'An end edge, highlighted in pink. There are eight, four at each end.': 'צלע קצה, מסומנת בוורוד. יש שמונה, ארבע בכל קצה.', 'A long edge, highlighted in pink. There are four, all on the side.': 'צלע ארוכה, מסומנת בוורוד. יש ארבע, כולן על הדופן.',
  'Only corners turn, each by a third of a turn. The three edges round it go with it.': 'רק פינות מסתובבות, כל אחת שליש סיבוב. שלוש הצלעות שסביבה זזות איתה.', 'Corners never change their place. They only twist.': 'פינות אף פעם לא עוברות מקום. הן רק מסתובבות במקום.',
  'So the corners always show you where each colour belongs.': 'לכן הפינות תמיד מראות לכם לאן כל צבע שייך.', 'First one end. Then the long edges. Then the last end.': 'קודם קצה אחד. אחר כך הצלעות הארוכות. ואז הקצה האחרון.',
  'Hold the barrel upright, with a small hole towards you. The four corners round it have numbers.': 'החזיקו את החבית עומדת, עם חור קטן מולכם. לארבע הפינות שסביבו יש מספרים.',
  'Corner 1 is at the top right, highlighted in cyan.': 'פינה 1 נמצאת למעלה מימין, מסומנת בתכלת.', 'Corner 2 is at the top left, highlighted in cyan.': 'פינה 2 נמצאת למעלה משמאל, מסומנת בתכלת.', 'Corner 3 is at the bottom right, highlighted in cyan.': 'פינה 3 נמצאת למטה מימין, מסומנת בתכלת.', 'Corner 4 is at the bottom left, highlighted in cyan.': 'פינה 4 נמצאת למטה משמאל, מסומנת בתכלת.',
  'The number alone: clockwise, as you look straight at that corner.': 'המספר לבד: עם כיוון השעון, כשמסתכלים ישר על הפינה הזאת.', 'With an i: the same corner, the other way.': 'עם i: אותה פינה, בכיוון ההפוך.', 'A corner at the bottom turns clockwise too, as you look straight at it.': 'גם פינה למטה מסתובבת עם כיוון השעון, כשמסתכלים ישר עליה.',
  'The numbers belong to the places. When you turn the whole barrel, other corners get them.': 'המספרים שייכים למקומות. כשמסובבים את כל החבית, פינות אחרות מקבלות אותם.', 'This is how you turn it over.': 'ככה הופכים אותה.',
  'A row of moves: one after the other, from left to right.': 'שורה של סיבובים: אחד אחרי השני, משמאל לימין.', 'The button Moves shows all moves with their numbers.': 'הכפתור סיבובים מראה את כל הסיבובים עם המספרים שלהם.',
  'This corner, highlighted in pink, lies flat: its flat side is part of the end of the barrel.': 'הפינה הזאת, שמסומנת בוורוד, שוכבת שטוח: הצד השטוח שלה הוא חלק מהקצה של החבית.', "This corner, highlighted in pink, doesn't lie flat: its flat side looks to the front.": 'הפינה הזאת, שמסומנת בוורוד, לא שוכבת שטוח: הצד השטוח שלה פונה קדימה.',
  "This end edge, highlighted in pink, doesn't lie flat either.": 'גם צלע הקצה הזאת, שמסומנת בוורוד, לא שוכבת שטוח.', 'A mixed barrel has bumps and gaps. That is normal.': 'בחבית מעורבבת יש בליטות ורווחים. זה בסדר.',
  'Each colour has five pieces: two corners, the long edge between them, and two end edges.': 'לכל צבע יש חמישה חלקים: שתי פינות, הצלע הארוכה שביניהן, ושתי צלעות קצה.',
  'The blue end edge, highlighted in pink, comes after the blue corner, highlighted in cyan, clockwise.': 'צלע הקצה הכחולה, שמסומנת בוורוד, באה אחרי הפינה הכחולה, שמסומנת בתכלת, עם כיוון השעון.', 'The blue long edge, highlighted in pink, is between the two blue corners, highlighted in cyan.': 'הצלע הארוכה הכחולה, שמסומנת בוורוד, נמצאת בין שתי הפינות הכחולות, שמסומנות בתכלת.',
  'The launch position is the long place at the front left, highlighted in cyan.': 'עמדת הזינוק היא המקום הארוך שמקדימה משמאל, שמסומן בתכלת.', 'From there four moves take an end edge up to the top left.': 'משם ארבעה מהלכים מעלים צלע קצה אל המקום שלמעלה משמאל.', 'Flat side to the left: this one fits.': 'הצד השטוח פונה שמאלה: היא מתאימה.',
};
for (const l of '1234') for (const t of ['', 'i']) HE[`${l + t}.`] = `${l + t}.`;
for (const k in WHY) if (typeof WHY[k] === 'string') HE[WHY[k]] = WHY_HE[k];

// the sentences with a colour or a number in them
const COL = '(blue|yellow|green|red)';
const LIKE = [
  [`Corner 2 is ${COL}, so a ${COL} end edge belongs at the top left, highlighted in cyan.`, c => `פינה 2 ${F[c]}, ולכן צלע קצה ${F[c]} שייכת למקום שלמעלה משמאל, שמסומן בתכלת.`],
  [`The other ${COL} end edge, highlighted in pink, must come to the launch position, below its place.`, c => `צלע הקצה ה${F[c]} השנייה, שמסומנת בוורוד, צריכה להגיע לעמדת הזינוק, מתחת למקום שלה.`],
  [`The other ${COL} end edge, highlighted in pink, is in a wrong place of this end.`, c => `צלע הקצה ה${F[c]} השנייה, שמסומנת בוורוד, נמצאת במקום לא נכון בקצה הזה.`],
  ['Corner (\\d) is at the (top|bottom) (left|right).', (n, v, h) => `פינה ${n} נמצאת ${v === 'top' ? 'למעלה' : 'למטה'} ${h === 'left' ? 'משמאל' : 'מימין'}.`], ['(\\d) turns it clockwise, as you look at it. \\di: anticlockwise.', n => `${n} מסובב אותה עם כיוון השעון, כשמסתכלים עליה. ${n}i: נגד כיוון השעון.`],
  [`The ${COL} end edge, highlighted in pink, must come to the launch position, below its place.`, c => `צלע הקצה ה${F[c]}, שמסומנת בוורוד, צריכה להגיע לעמדת הזינוק, מתחת למקום שלה.`],
  ['Turn corner (\\d), at the bottom.', n => `סובבו את פינה ${n}, למטה.`],
  [`A ${COL} end edge, highlighted in pink, is in a wrong place of this end.`, c => `צלע קצה ${F[c]}, שמסומנת בוורוד, נמצאת במקום לא נכון בקצה הזה.`],
  [`The ${COL} long edge, highlighted in pink, belongs between the two ${COL} corners, highlighted in cyan.`, c => `הצלע הארוכה ה${F[c]}, שמסומנת בוורוד, שייכת בין שתי הפינות ה${MANY[c]}, שמסומנות בתכלת.`],
  [WHY.edge(COL), c => WHY_HE.edge(c)],
].map(([t, make]) => [new RegExp(`^${t.replace(/\./g, '\\.')}$`), make]);
/** The Hebrew of a sentence; undefined: there is none. */
export function he(t) {
  if (HE[t]) return HE[t];
  for (const [like, make] of LIKE) { const m = like.exec(t); if (m) return make(...m.slice(1)); }
}
/** The subtitle: a move stays left to right (1i, not i1). */
export const shown = t => t.replace(/(?<![A-Za-z0-9])\d?i(?![A-Za-z])/g, m => `\u2066${m}\u2069`);
