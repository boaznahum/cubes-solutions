// The Hebrew of every sentence (say.js). The code keeps its English sentences; they are turned into Hebrew only when they are shown or spoken.
// Words as in the other apps: corner פינה, centre מרכז, face פאה, move מהלך. The reader is addressed in the plural. The texts have no vowel points; the voice gets a few: ONLY below.
import { SAY } from './say.js';
import { TELL } from './tell.js';
const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' };
const all = l => l.split(/, | and /).map(c => M[c]).join('-'), row = l => l.replace(/\w+/g, w => M[w] || w).replace(/ and /, ' ו'), centre = c => `המרכז ה${M[c]}`;
export const HE = {
  'This is your Skewb.': 'זה הסקיוב שלכם.',
  'This is the Skewb you chose.': 'זה הסקיוב שבחרתם.',
  'This is the scrambled Skewb.': 'זה הסקיוב המעורבב.',
  [SAY.from.white]: 'הפאה הלבנה כבר גמורה. מתחילים משם.',
  [SAY.from.yellow]: 'כל הפינות כבר גמורות. מתחילים במרכזים.',
  [SAY.from.top]: 'הפינות והמרכז הצהוב כבר גמורים. מתחילים משם.',
  [SAY.plan]: 'נפתור אותו בארבעה שלבים: קודם הפינות, ואחר כך המרכזים.',
  [SAY.two]: 'רק שתי פינות מסתובבות: שתי הפינות העליונות של הפאה הקדמית, השמאלית והימנית.',
  [SAY.start]: 'לחצו על הבא כדי להתחיל.',
  [SAY.ready]: 'הסקיוב הזה כבר פתור.',
  [SAY.step.white]: 'שלב ראשון: הפאה הלבנה.', [SAY.step.yellow]: 'שלב שני: הפינות הצהובות.', [SAY.step.top]: 'שלב שלישי: המרכז הצהוב.', [SAY.step.sides]: 'שלב רביעי: המרכזים האחרונים.',
  [SAY.goal.white]: 'המטרה: ארבע פינות לבנות סביב המרכז הלבן, ובכל צד לשתי הפינות התחתונות יש אותו צבע.',
  [SAY.goal.yellow]: 'המטרה: בכל ארבע הפינות העליונות הצהוב פונה למעלה.',
  [SAY.goal.top]: 'המטרה: המרכז הצהוב למעלה.',
  [SAY.goal.sides]: 'המטרה: לכל מרכז יש הצבע של הפאה שלו. ואז הסקיוב פתור.',
  [SAY.grey]: 'החלקים האפורים עוד לא חשובים.',
  [SAY.inPlace]: 'הן כבר במקומות שלהן. ייתכן רק שהן מסובבות.',
  [SAY.over.white]: 'הפאה הלבנה גמורה.', [SAY.over.yellow]: 'כל הפינות גמורות.',
  [SAY.already.white]: 'הפאה הלבנה כבר גמורה.', [SAY.already.yellow]: 'בכל הארבע הצהוב כבר פונה למעלה.', [SAY.already.top]: 'המרכז הצהוב כבר למעלה.',
  [SAY.some(1)]: 'פינה לבנה אחת כבר גמורה.', [SAY.some(2)]: 'שתי פינות לבנות כבר גמורות.', [SAY.some(3)]: 'שלוש פינות לבנות כבר גמורות.',
  [SAY.turnTo.y]: 'סובבו שמאלה: הפאה הימנית עוברת קדימה.', [SAY.turnTo["y'"]]: 'סובבו ימינה: הפאה השמאלית עוברת קדימה.', [SAY.turnTo.y2]: 'סובבו חצי סיבוב: הפאה האחורית עוברת קדימה.',
  [SAY.turnTo.side]: 'השכיבו אותו על הצד: החלק העליון עובר ימינה, והתחתון שמאלה.',
  [SAY.stand]: 'העמידו אותו, לבן למטה: שוב החלק העליון עובר ימינה.',
  'Right down.': 'ימין למטה.', 'Right up.': 'ימין למעלה.', 'Left down.': 'שמאל למטה.', 'Left up.': 'שמאל למעלה.',
  // the lessons of the Tutorial (lesson.js)
  [TELL.kinds]: 'זה הסקיוב הפתור. יש בו שמונה פינות ושישה מרכזים.', [TELL.corner]: 'לפינה, שמסומנת בוורוד, יש שלושה צבעים.', [TELL.centre]: 'למרכז, שמסומן בוורוד, יש צבע אחד.',
  [TELL.whole]: 'סיבוב מזיז את כל החלק. הצבעים שלו תמיד נשארים יחד.', [TELL.half]: 'כל סיבוב מזיז חצי מהסקיוב.',
  [TELL.letter]: 'R מסובב את הפינה הימנית, L מסובב את הפינה השמאלית.', [TELL.alone]: 'האות לבד: שליש סיבוב עם כיוון השעון, כשמסתכלים על הפינה הזאת.', [TELL.line]: 'עם הגרש הקטן: אותה פינה, בכיוון ההפוך.', [TELL.left]: 'הפינה השמאלית, גם עם כיוון השעון: מקדימה היא יורדת.',
  [TELL.hands]: 'לפעמים מסובבים את כל הסקיוב. אז המילים והחץ אומרים איך.', [TELL.row]: 'שורה של סיבובים: אחד אחרי השני, משמאל לימין.', [TELL.button]: 'הכפתור סיבובים מראה את כל הסיבובים עם האותיות שלהם.',
  [TELL.back]: 'בשלב 3 המרכז הצהוב מתחיל מאחור.', [TELL.bottom]: 'בשלב 4 המרכז שמתאים מתחיל למטה.',
  [SAY.signs]: 'סימנים קטנים: וי, נכון. איקס, עוד לא נכון. מנעול, גמור.',
  [SAY.moves]: 'עכשיו עשו את המהלכים.', [SAY.same]: 'את המהלכים האלה אתם כבר מכירים.',
  [SAY.place]: 'המקום שלה למטה, מקדימה מימין: בתכלת.',
  [SAY.left]: 'הפינה הגמורה עוברת לפינה התחתונה הקדמית משמאל. המקום הריק הבא מגיע לקדמת הצד הימני.',
  [SAY.too]: 'גם הפינה שאחריה גמורה.',
  [SAY.bring.ULF]: 'היא למעלה, מקדימה משמאל: ימין למטה מביא אותה למקום שלה.', [SAY.bring.URB]: 'היא למעלה, מאחור מימין: ימין למעלה מביא אותה למקום שלה.',
  [SAY.back]: 'היא למטה, מאחור משמאל. קודם היא צריכה לעלות.',
  [SAY.there]: 'היא כבר במקום שלה.',
  [SAY.white.F]: 'הלבן פונה קדימה.', [SAY.white.R]: 'הלבן פונה ימינה.',
  [SAY.twist]: 'ארבעת המהלכים האלה מסובבים אותה, עד שהלבן פונה למטה.',
  [SAY.good]: 'הלבן פונה למטה: הפינה הזאת גמורה.',
  [SAY.many]: 'הסתכלו על ארבע הפינות העליונות. בכמה מהן הצהוב פונה למעלה?',
  [SAY.up[0]]: 'באף אחת הצהוב לא פונה למעלה.', [SAY.up[2]]: 'בשתיים הצהוב פונה למעלה.',
  [SAY.pair]: 'בשתי פינות סמוכות הצהוב פונה לאותו צד: בוורוד. הצד הזה צריך להיות מימין.',
  [SAY.twisted]: 'אחת משתי האחרות צריכה להיות למעלה, מקדימה מימין, כשהצהוב שלה פונה קדימה: בוורוד.',
  [SAY.sledge.first]: 'לארבעת המהלכים האלה קוראים הפטיש.', [SAY.sledge.again]: 'עשו את הפטיש.',
  [SAY.none]: 'עכשיו באף אחת הצהוב לא פונה למעלה. זה המצב הבא.', [SAY.all]: 'בכל הארבע הצהוב פונה למעלה.',
  [SAY.here]: 'המרכז הצהוב נמצא כאן: בוורוד.', [SAY.toBack]: 'הוא צריך להיות מאחור.',
  [SAY.star]: 'עשו את הפטיש, סובבו חצי סיבוב, ועשו שוב את הפטיש. זה אלגוריתם הכוכב.', [SAY.starAgain]: 'עשו את אלגוריתם הכוכב.',
  [SAY.three]: 'הוא מזיז שלושה מרכזים: מאחור למעלה, מלמעלה קדימה, ומקדימה לאחור. אף פינה לא זזה.',
  [SAY.half]: 'החלק השני: חצי סיבוב.', [SAY.second]: 'ושוב הפטיש.',
  [SAY.onTop]: 'המרכז הצהוב למעלה.',
  [SAY.match]: 'מרכז מתאים כשיש לו הצבע של הפינות שסביבו. הסתכלו על ארבעת המרכזים שבצדדים.',
  [SAY.fits[0]]: 'אף אחד לא מתאים.', [SAY.fits[1]]: 'אחד מתאים: בוורוד.',
  [SAY.once]: 'נעשה את אלגוריתם הכוכב פעם אחת, ואז אחד יתאים.', [SAY.right]: 'הוא צריך להיות מימין.',
  [SAY.rest]: 'עכשיו הלבן והצהוב בצדדים. שם הם נשארים.', [SAY.down]: 'המרכז שמתאים עובר למטה, ונשאר שם.',
  [SAY.look]: 'הסתכלו על המרכז העליון: בוורוד.', [SAY.front]: 'יש לו הצבע של הפאה הקדמית.',
  [SAY.behind]: 'יש לו הצבע של הפאה האחורית. אחרי חצי סיבוב יהיה לו הצבע של הפאה הקדמית.',
  [SAY.last]: 'עכשיו אלגוריתם הכוכב פותר אותו.',
  [SAY.solved]: 'הסקיוב פתור. כל הכבוד!', [SAY.no]: 'למדריך אין תשובה לסקיוב הזה.',
};
const LIKE = [
  [/^Hold it with the (\w+) centre at the bottom and the (\w+) centre in front\.$/, (_, d, f) => `החזיקו אותו כש${centre(d)} למטה ו${centre(f)} מקדימה.`],
  [/^We can take any white corner\. This one, highlighted in pink, is (.*)\.$/, (_, l) => `אפשר לקחת כל פינה לבנה. את זאת: ${row(l)}. המסגרת שלה ורודה.`],
  [/^Now the (.*) corner, highlighted in pink\.$/, (_, l) => `עכשיו הפינה ${all(l)}, עם המסגרת הוורודה.`],
  [/^The corner that goes there has white and (\w+), the front colour of the corner beside it\.$/, (_, c) => `בפינה ששייכת לשם יש לבן ו${M[c]}, הצבע הקדמי של הפינה שלידה.`],
];
/** The Hebrew of a sentence, or nothing: then it is no sentence of the guiding. */
export function he(t) { if (HE[t]) return HE[t]; for (const [like, make] of LIKE) if (like.test(t)) return t.replace(like, make); return null; }

/** What the voice gets: only these points, each on a word that can be read in two ways. All points sound awful in this voice, a few are the best (2026-12-25, the 3x3 app). */
const ONLY = { 'פונה': 'פונֶה', 'שלה': 'שלָהּ', 'אותה': 'אותָהּ', 'סובבו': 'סובְבו', 'עשו': 'עֲשו', 'צבע': 'צֶבע', 'שם': 'שָם', 'אלה': 'אֵלה', 'מהן': 'מֵהן' };
// Said in the same words by another app: with all its points, so that it is the same clip.
const SAID = Object.fromEntries([
  'סִימָנִים קְטַנִּים: וִי, נָכוֹן. אִיקְס, עוֹד לֹא נָכוֹן. מַנְעוּל, גָּמוּר.',
  'לַפִּינָה, שֶׁמְּסוּמֶּנֶת בְּוָורוֹד, יֵשׁ שְׁלוֹשָׁה צְבָעִים.',
  'סִיבּוּב מֵזִיז אֶת כָּל הַחֵלֶק. הַצְּבָעִים שֶׁלּוֹ תָּמִיד נִשְׁאָרִים יַחַד.',
  'שׁוּרָה שֶׁל סִיבּוּבִים: אֶחָד אַחֲרֵי הַשֵּׁנִי, מִשְּׂמֹאל לְיָמִין.',
  'הַכַּפְתּוֹר סִיבּוּבִים מַרְאֶה אֶת כָּל הַסִּיבּוּבִים עִם הָאוֹתִיּוֹת שֶׁלָּהֶם.',
].map(t => [t.replace(/[\u0591-\u05c7]/g, ''), t]));
/** As it is spoken: the points of ONLY, also after "and", "the", "to"; no hyphens. */
export const spoken = t => SAID[t] || t.replace(/(?<![א-ת])(וה|ש?ה|ו|ל|מ)?([א-ת]+)/g, (w, a = '', b) => (w === 'האלה' ? w : ONLY[w] || (ONLY[b] ? a + ONLY[b] : w))).replace(/-/g, ' ');
