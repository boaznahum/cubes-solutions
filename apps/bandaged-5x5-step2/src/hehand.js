// The Hebrew of "Enter your cube" (hand.js). A square is משבצת here, as in the shared page (apps/shared/byhand.js) that it stands on.
const F = { blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה', yellow: 'צהובה', white: 'לבנה' }, M = { blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום', yellow: 'צהוב', white: 'לבן' }, MANY = { blue: 'כחולות', red: 'אדומות', green: 'ירוקות', orange: 'כתומות', yellow: 'צהובות', white: 'לבנות' }, MEN = { blue: 'כחולים', red: 'אדומים', green: 'ירוקים', orange: 'כתומים', yellow: 'צהובים', white: 'לבנים' };
const KIND = { corner: 'פינה', 'edge middle': 'אמצע צלע', 'edge half': 'חצי צלע' }, cols = l => l.split('-').map(c => M[c]).join('-'), held = more => (more ? ' האם החזקתם כל פאה כמו בתמונה?' : ''), K = '(corner|edge middle|edge half)', HELD = '( Was each side held as in the picture\\?)?$';
const FAULT = { 'one corner is twisted': 'פינה אחת מסובבת במקום שלה', 'one edge middle is flipped': 'אמצע צלע אחד הפוך', 'two pieces are swapped': 'שני חלקים התחלפו' };
export const EXACTHAND = { 'By hand': 'ביד', 'Enter your cube by hand': 'להזין את הקובייה ביד' };
export const PATTERNSHAND = [
  [/^Hold your cube with the (\w+) middle square in front and the (\w+) one on top\. A long tile is two squares\.$/, (_, a, b) => `החזיקו את הקובייה כשהמשבצת האמצעית ה${F[a]} מקדימה וה${F[b]} למעלה. אריח ארוך הוא שתי משבצות.`],
  [/^(Turn the whole cube to the left|Tilt the whole cube away from you): the (\w+) middle square comes to the front\.$/, (_, how, c) => `${how[1] === 'u' ? 'סובבו את כל הקובייה שמאלה' : 'הטו את כל הקובייה מכם והלאה'}: המשבצת האמצעית ה${F[c]} עוברת קדימה.`],
  [new RegExp(`^There are (\\d+) (\\w+) squares\\. Each colour is there 25 times\\.${HELD}`), (_, n, c, more) => `יש ${n} משבצות ${MANY[c]}. כל צבע מופיע 25 פעמים.${held(more)}`],
  [new RegExp(`^There are (\\d+) (\\w+) ([XT])-centres\\. Each colour is there 4 times\\.${HELD}`), (_, n, c, t, more) => `יש ${n} מרכזי ${t} ${MEN[c]}. כל צבע מופיע 4 פעמים.${held(more)}`],
  [new RegExp(`^No ${K} has (\\w+) twice\\.${HELD}`), (_, k, c, more) => `אין ${KIND[k]} עם ${M[c]} פעמיים.${held(more)}`],
  [new RegExp(`^(\\w+) and (\\w+) are never on the same ${K}\\.${HELD}`), (_, a, b, k, more) => `${M[a.toLowerCase()]} ו${M[b]} אף פעם לא נמצאים על ${k === 'corner' ? 'אותה' : 'אותו'} ${KIND[k]}.${held(more)}`],
  [new RegExp(`^The (\\S+) corner is the wrong way round: two of its colours have changed places\\.${HELD}`), (_, l, more) => `פינה ${cols(l)} הפוכה: שניים מהצבעים שלה התחלפו.${held(more)}`],
  [new RegExp(`^The (\\S+) (corner|edge middle) is there twice\\.${HELD}`), (_, l, k, more) => `יש פעמיים ${KIND[k]} ${cols(l)}.${held(more)}`],
  [new RegExp(`^There are (\\d+) (\\S+) edge halves\\. The cube has only two\\.${HELD}`), (_, n, l, more) => `יש ${n} חצאי צלע ${cols(l)}. בקובייה יש רק שניים.${held(more)}`],
  [new RegExp(`^The two (\\S+) edge halves must mirror each other: one of them is the wrong way round\\.${HELD}`), (_, l, more) => `שני חצאי הצלע ${cols(l)} צריכים להיות תמונת מראה זה של זה: אחד מהם הפוך.${held(more)}`],
  [new RegExp(`^A long tile has one colour, but this one is (\\w+) and (\\w+)\\.${HELD}`), (_, a, b, more) => `לאריח ארוך יש צבע אחד, אבל האריח הזה ${M[a]} ו${M[b]}.${held(more)}`],
  [new RegExp(`^Two long tiles can't share a square\\.${HELD}`), (_, more) => `לשני אריחים ארוכים אין משבצת משותפת.${held(more)}`],
  [/^([^:]*): no turns can solve that\. Compare all squares\. Or was a piece once put in wrong\?$/, (_, l) => `${l.split(', and ').map(x => FAULT[x[0].toLowerCase() + x.slice(1)]).join(', וגם ')}: אי אפשר לפתור את זה בסיבובים. השוו את כל המשבצות. ואולי חלק הורכב פעם לא נכון?`],
];
