// The Hebrew of step 1 (guide1.js). Words as in the beginner 3x3 app: edge = צלע, corner = פינה, layer = שכבה. An edge and a corner are both "she".
const THE = { blue: 'הכחולה', red: 'האדומה', green: 'הירוקה', orange: 'הכתומה' }, SHE = { blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה' };
const ORANGE = 'במסגרת כתומה', NUMBER = { Two: 'שתי', Three: 'שלוש' };

export const EXACT1 = {
  'Step 1: the yellow layer.': 'שלב 1: השכבה הצהובה.', 'Step 1: the yellow layer': 'שלב 1: השכבה הצהובה', 'Step 1: the yellow cross': 'שלב 1: הצלב הצהוב', 'Step 1: the yellow corners': 'שלב 1: הפינות הצהובות',
  'The yellow layer is done. Step 1 is done.': 'השכבה הצהובה גמורה. שלב 1 הסתיים.', 'The yellow layer is done.': 'השכבה הצהובה גמורה.', 'Step 1 is done': 'שלב 1 הסתיים', 'Step 1': 'שלב 1', 'Step 2': 'שלב 2',
  'Step 2: the long tiles up.': 'שלב 2: האריחים הארוכים למעלה.',
  'Eight long tiles must stand at the top, next to the yellow face.': 'שמונה אריחים ארוכים צריכים לעמוד למעלה, ליד הפאה הצהובה.', 'On which side face is not important yet.': 'עוד לא חשוב על איזו פאה בצד.',
  "The yellow layer isn't done yet, so we begin with step 1.": 'השכבה הצהובה עוד לא גמורה, לכן מתחילים בשלב 1.',
  'Step 1, 3x3: the first layer': 'שלב 1, 3x3: השכבה הראשונה', 'Now its first layer, the yellow one.': 'עכשיו השכבה הראשונה שלה, הצהובה.', 'First its cross.': 'קודם הצלב שלה.', 'Then its corners.': 'אחר כך הפינות שלה.',
  'First a yellow cross on top.': 'קודם צלב צהוב למעלה.', 'Now the yellow corners.': 'עכשיו הפינות הצהובות.', 'The yellow cross': 'הצלב הצהוב', 'The yellow corners': 'הפינות הצהובות',
  'The goal: four yellow edges on top, and each also fits the centre below it.': 'המטרה: ארבע צלעות צהובות למעלה, וכל אחת מתאימה גם למרכז שמתחתיה.',
  'The goal: yellow on top, and both sides fit their centres.': 'המטרה: הצהוב למעלה, ושני הצדדים מתאימים למרכזים שלהם.',
  'The yellow cross is done already.': 'הצלב הצהוב כבר גמור.', 'The yellow corners are done already.': 'הפינות הצהובות כבר גמורות.',
  'One yellow edge is in its place already.': 'צלע צהובה אחת כבר במקום שלה.', 'One yellow corner is in its place already.': 'פינה צהובה אחת כבר במקום שלה.',
  'Its place is on top, in front: cyan.': 'המקום שלה למעלה, מלפנים, במסגרת תכלת.', 'Its place is on top, in front, on the right: cyan.': 'המקום שלה למעלה, מלפנים, מימין, במסגרת תכלת.',
  'It is on top, but not in its place.': 'היא למעלה, אבל לא במקום שלה.', 'It is in its place, but turned the wrong way.': 'היא במקום שלה, אבל מסובבת לא נכון.',
  'First it must be in front, on the right.': 'קודם היא צריכה להיות מלפנים, מימין.',
  'We turn the top until it is on the right.': 'מסובבים את החלק העליון עד שהיא מימין.', 'Now it goes down: to the front, on the right.': 'עכשיו היא יורדת: לחזית, מימין.', 'We take it down and put it in again.': 'מורידים אותה ומכניסים אותה שוב.',
  'We turn the top back.': 'מחזירים את החלק העליון.', 'We turn the top back, and the edge is home.': 'מחזירים את החלק העליון, והצלע במקום שלה.',
  'We turn the top back. The other yellow edge comes home.': 'מחזירים את החלק העליון. הצלע הצהובה האחרת חוזרת למקום.', 'We turn the top back. The other yellow edges come home.': 'מחזירים את החלק העליון. הצלעות הצהובות האחרות חוזרות למקום.',
  'It is in the middle layer, in front.': 'היא בשכבה האמצעית, מלפנים.', 'It is in the middle layer, at the back.': 'היא בשכבה האמצעית, מאחור.', 'It is at the bottom.': 'היא למטה.',
  'Turn Dw until it is right below its place.': 'מסובבים Dw עד שהיא בדיוק מתחת למקום שלה.',
  'Yellow faces down.': 'הצהוב פונה למטה.', 'Yellow faces the front.': 'הצהוב פונה קדימה.', 'Yellow faces the right.': 'הצהוב פונה ימינה.', 'Yellow faces the left.': 'הצהוב פונה שמאלה.', 'Yellow faces the back.': 'הצהוב פונה אחורה.',
  'Its other colour fits the front: one turn puts it in.': 'הצבע השני שלה מתאים לחזית: סיבוב אחד מכניס אותה.',
  'We turn the top, so that its place comes to it.': 'מסובבים את החלק העליון, כדי שהמקום שלה יגיע אליה.', 'We turn the top twice, so that its place comes to it, at the back.': 'מסובבים את החלק העליון פעמיים, כדי שהמקום שלה יגיע אליה, מאחור.',
  'Now the edge goes up into its place.': 'עכשיו הצלע עולה למקום שלה.', 'Now the back, up on the right: the edge goes into its place.': 'עכשיו הצד האחורי, מימין למעלה: הצלע נכנסת למקום שלה.', 'Now the back, up on the left: the edge goes into its place.': 'עכשיו הצד האחורי, משמאל למעלה: הצלע נכנסת למקום שלה.',
  'Half a turn of the front takes it straight up.': 'חצי סיבוב של החזית מעלה אותה ישר למעלה.', 'One turn takes it to the middle layer, on the right.': 'סיבוב אחד מביא אותה לשכבה האמצעית, מימין.',
  'This is a case that you know.': 'את המקרה הזה אתם כבר מכירים.', 'We take it down to the bottom.': 'מורידים אותה למטה.', "These moves turn it, so that yellow doesn't face down.": 'המהלכים האלה מסובבים אותה, כדי שהצהוב לא יפנה למטה.',
  // the page "Is this your cube?"
  'Some squares were hard to read. Tap the wrong ones, then we can start.': 'היה קשה לקרוא כמה ריבועים. געו בריבועים הלא נכונים, ואז אפשר להתחיל.',
  "The yellow layer isn't done yet, so we begin with step 1. Some small squares were hard to read, and later they matter. Compare, and tap the wrong ones.": 'השכבה הצהובה עוד לא גמורה, לכן מתחילים בשלב 1. היה קשה לקרוא כמה ריבועים קטנים, ובהמשך הם חשובים. השוו, וגעו בריבועים הלא נכונים.',
  'Step 1 could not be read from the guide. This page starts with step 2.': 'לא ניתן לקרוא את שלב 1 במדריך. הדף הזה מתחיל בשלב 2.',
  // the ready cubes
  'From the start: a full scramble': 'מההתחלה: קובייה מעורבבת לגמרי', 'From the start: a long first step': 'מההתחלה: שלב ראשון ארוך',
};
const C = '(blue|red|green|orange)';
export const PATTERNS1 = [
  [new RegExp(`^Now the yellow and ${C} edge: orange\\.$`), (_, a) => `עכשיו הצלע הצהובה-${SHE[a]}, ${ORANGE}.`], [new RegExp(`^The yellow-${C} edge$`), (_, a) => `הצלע הצהובה-${SHE[a]}`],
  [new RegExp(`^Now the yellow, ${C} and ${C} corner: orange\\.$`), (_, a, b) => `עכשיו הפינה הצהובה, ${THE[a]} ו${THE[b]}, ${ORANGE}.`], [new RegExp(`^The yellow-${C}-${C} corner$`), (_, a, b) => `הפינה הצהובה-${SHE[a]}-${SHE[b]}`],
  [/^(Two|Three) yellow (edge|corner)s are in their places already\.$/, (_, n, k) => `${NUMBER[n]} ${k === 'edge' ? 'צלעות צהובות' : 'פינות צהובות'} כבר במקומות שלהן.`],
];
