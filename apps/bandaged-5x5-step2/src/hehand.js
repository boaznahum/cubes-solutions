// The Hebrew of "Enter your cube" (hand.js). A square is משבצת here, as in the shared page (apps/shared/byhand.js) that it stands on.
const F = { blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה', yellow: 'צהובה', white: 'לבנה' }, M = { blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום', yellow: 'צהוב', white: 'לבן' }, MANY = { blue: 'כחולות', red: 'אדומות', green: 'ירוקות', orange: 'כתומות', yellow: 'צהובות', white: 'לבנות' }, MEN = { blue: 'כחולים', red: 'אדומים', green: 'ירוקים', orange: 'כתומים', yellow: 'צהובים', white: 'לבנים' };
const KIND = { corner: 'פינה', 'edge middle': 'אמצע צלע', 'edge half': 'חצי צלע' }, cols = l => l.split('-').map(c => M[c]).join('-'), K = '(corner|edge middle|edge half)';
const FAULT = { 'one corner is twisted': 'פינה אחת מסובבת במקום שלה', 'one edge middle is flipped': 'אמצע צלע אחד הפוך', 'two pieces are swapped': 'שני חלקים התחלפו' };
export const EXACTHAND = { 'By hand': 'ביד', 'Enter your cube by hand': 'להזין את הקובייה ביד' };
export const PATTERNSHAND = [
  [/^(\w+) middle square in front, (\w+) on top\. A long tile is two squares\.$/, (_, a, b) => `המשבצת האמצעית ה${F[a.toLowerCase()]} מקדימה, ה${F[b]} למעלה. אריח ארוך הוא שתי משבצות.`],
  [/^(Turn the whole cube to the left|Tilt the whole cube away from you): (\w+) middle square in front\.$/, (_, how, c) => `${how[1] === 'u' ? 'סובבו את כל הקובייה שמאלה' : 'הטו את כל הקובייה מכם והלאה'}: המשבצת האמצעית ה${F[c]} עוברת קדימה.`],
  [new RegExp(`^There are (\\d+) (\\w+) squares\\. Each colour is there 25 times\\.$`), (_, n, c) => `יש ${n} משבצות ${MANY[c]}. כל צבע מופיע 25 פעמים.`],
  [new RegExp(`^There are (\\d+) (\\w+) ([XT])-centres\\. Each colour is there 4 times\\.$`), (_, n, c, t) => `יש ${n} מרכזי ${t} ${MEN[c]}. כל צבע מופיע 4 פעמים.`],
  [new RegExp(`^No ${K} has (\\w+) twice\\.$`), (_, k, c) => `אין ${KIND[k]} עם ${M[c]} פעמיים.`],
  [new RegExp(`^(\\w+) and (\\w+) are never on the same ${K}\\.$`), (_, a, b, k) => `${M[a.toLowerCase()]} ו${M[b]} אף פעם לא נמצאים על ${k === 'corner' ? 'אותה' : 'אותו'} ${KIND[k]}.`],
  [new RegExp(`^The (\\S+) corner is the wrong way round: two of its colours have changed places\\.$`), (_, l) => `פינה ${cols(l)} הפוכה: שניים מהצבעים שלה התחלפו.`],
  [new RegExp(`^The (\\S+) (corner|edge middle) is there twice\\.$`), (_, l, k) => `יש פעמיים ${KIND[k]} ${cols(l)}.`],
  [new RegExp(`^There are (\\d+) (\\S+) edge halves\\. The cube has only two\\.$`), (_, n, l) => `יש ${n} חצאי צלע ${cols(l)}. בקובייה יש רק שניים.`],
  [new RegExp(`^The two (\\S+) edge halves must mirror each other: one of them is the wrong way round\\.$`), (_, l) => `שני חצאי הצלע ${cols(l)} צריכים להיות תמונת מראה זה של זה: אחד מהם הפוך.`],
  [new RegExp(`^A long tile has one colour, but this one is (\\w+) and (\\w+)\\.$`), (_, a, b) => `לאריח ארוך יש צבע אחד, אבל האריח הזה ${M[a]} ו${M[b]}.`],
  [new RegExp(`^Two long tiles can't share a square\\.$`), (_) => `לשני אריחים ארוכים אין משבצת משותפת.`],
  [/^([^:]*): no turns can solve that\. Compare all squares\. Or was a piece once put in wrong\?$/, (_, l) => `${l.split(', and ').map(x => FAULT[x[0].toLowerCase() + x.slice(1)]).join(', וגם ')}: אי אפשר לפתור את זה בסיבובים. השוו את כל המשבצות. ואולי חלק הורכב פעם לא נכון?`],
];
// "Which one is your cube?" for a cube that was entered by hand (#203), in both languages, as apps/shared/none.js wants it
export const HAND_WORDS = {
  en: { read: 'All squares are there.', fresh: 'Back to the squares', say: hold => [['Hold it as in the pictures', ` and look once more: ${hold}.`], ['Is a square wrong?', ' Go back and compare all six sides.'], ['Still none?', " Then a sticker or a piece is in a wrong place. The cube can't be solved until that is put right."]] },
  he: { read: 'כל המשבצות מלאות.', fresh: 'חזרה למשבצות', say: hold => [['החזיקו אותה כמו בתמונות שעל המסך', ` והסתכלו שוב: ${hold}.`], ['יש משבצת לא נכונה?', ' חזרו והשוו את כל שש הפאות.'], ['עדיין אף אחת?', ' אז יש מדבקה או חלק במקום לא נכון. אי אפשר לפתור את הקובייה עד שמתקנים את זה.']] },
};
