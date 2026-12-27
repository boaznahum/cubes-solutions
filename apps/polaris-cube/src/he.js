// The Hebrew of every sentence of the guiding (say.js). turn = סיבוב, twist = פיתול, click = נקישה. The reader is addressed in the plural.
import { SAY } from './say.js';
export const M = { white: 'לבן', yellow: 'צהוב', blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' };
const HE = {
  [SAY.cube.bank]: 'זאת הקובייה שבחרתם.', [SAY.cube.scramble]: 'זאת הקובייה המעורבבת.',
  [SAY.plan]: 'פותרים אותה בשלושה שלבים: קודם הפינות, אחר כך הכוכבים, ולבסוף העלים.', [SAY.start]: 'לחצו על הבא כדי להתחיל.',
  [SAY.nothing]: 'כשהצורה היא קובייה, שום דבר לא מסתובב.', [SAY.half]: 'קודם פתלו כל פינה חצי נקישה.', [SAY.way]: 'תמיד נגד כיוון השעון, כשמסתכלים ישר על הפינה.', [SAY.can]: 'עכשיו אפשר לסובב.',
  [SAY.step.corners]: 'שלב ראשון: הפינות.', [SAY.goal]: 'המטרה: כל שמונה הפינות במקומות שלהן.', [SAY.common]: 'פינה עדיין יכולה להיות מפותלת במקומה: סביב כל פאה, לארבע הפינות יש צבע אחד משותף.', [SAY.grey]: 'החלקים האפורים עוד לא חשובים.',
  [SAY.already.corners]: 'הפינות כבר במקומות שלהן.',
  [SAY.any]: 'אפשר לקחת כל פינה שיש בה לבן.', [SAY.take[2]]: 'הפינה הזאת טובה: הפינה הבאה כבר נמצאת מימינה.', [SAY.take[3]]: 'הפינה הזאת טובה: שתי הפינות הבאות כבר במקומות שלהן.',
  [SAY.bring]: 'סובבו את כל הפאזל: הפינה הזאת עוברת למטה, מקדימה מימין.', [SAY.here]: 'היא כבר למטה, מקדימה מימין.', [SAY.into]: 'לשם נכנסת כל פינה לבנה: המקום עם המסגרת בתכלת.',
  [SAY.left]: 'סובבו את כל הפאזל שמאלה: הצד הימני עובר קדימה.', [SAY.goes]: 'הפינה שסיימתם עוברת למטה, מקדימה משמאל.',
  [SAY.look]: 'הסתכלו ישר על הפינה שסיימתם.', [SAY.round]: 'התחילו בלבן שלה והתקדמו נגד כיוון השעון: הצבע הבא הוא הצבע שאתם צריכים.',
  [SAY.there]: 'היא כבר במקום שלה.', [SAY.come['right-down']]: 'היא למעלה, מקדימה משמאל. ימין למטה מביא אותה למקום שלה.', [SAY.come['right-up']]: 'היא למעלה, מאחור מימין. ימין למעלה מביא אותה למקום שלה.',
  [SAY.right]: 'ימין היא הפינה העליונה, מקדימה מימין.', [SAY.move["URF'"]]: 'ימין למטה: נקישה אחת נגד כיוון השעון.', [SAY.move.URF]: 'ימין למעלה: נקישה אחת עם כיוון השעון.',
  [SAY.twisted]: 'ייתכן שהיא מפותלת. זה לא חשוב עכשיו.', [SAY.four]: 'כשארבע הפינות הלבנות במקום, גם ארבע האחרות במקומות שלהן.', [SAY.over.corners]: 'השלב הראשון גמור.',
  [SAY.soon]: 'עכשיו באים הכוכבים. האפליקציה עוד לא מוכנה לזה: המשיכו עם שלב 2 במדריך.', [SAY.no]: 'למדריך אין תשובה לקובייה הזאת.',
};
const LIKE = [
  [/^Hold it with the (\w+) star on top and the (\w+) star in front\.$/, (_, u, f) => `החזיקו אותה כשהכוכב ה${M[u]} למעלה והכוכב ה${M[f]} מקדימה.`],
  [/^After white comes (\w+)\.$/, (_, c) => `אחרי הלבן בא ${M[c]}.`],
  [/^So the next corner has white and (\w+): the one with the orange outline\.$/, (_, c) => `אז בפינה הבאה יש לבן ו${M[c]}: זאת עם המסגרת הכתומה.`],
  [/^Now the corner with white and (\w+), with the orange outline\.$/, (_, c) => `עכשיו הפינה עם לבן ו${M[c]}, עם המסגרת הכתומה.`],
];
/** The Hebrew of a sentence, or nothing: then it is no sentence of the guiding. */
export function he(t) { if (HE[t]) return HE[t]; for (const [like, make] of LIKE) if (like.test(t)) return t.replace(like, make); return null; }
