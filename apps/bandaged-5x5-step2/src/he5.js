// The Hebrew of step 5 (guide5.js). Words as in the beginner 3x3 app: edge = צלע, corner = פינה, centre = מרכז.
const FACE = { blue: 'הכחולה', red: 'האדומה', green: 'הירוקה', orange: 'הכתומה', yellow: 'הצהובה', white: 'הלבנה' }, SHE = { blue: 'כחולה', red: 'אדומה', green: 'ירוקה', orange: 'כתומה' }, HE = { blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' };
const PINK = 'במסגרת ורודה', STAGE = { 'the second layer': 'השכבה השנייה', 'the white cross': 'הצלב הלבן', 'the side colours': 'צבעי הצדדים', 'corner places': 'מקומות הפינות', 'turn the corners': 'סיבוב הפינות' };

export const EXACT5 = {
  'Step 5: finish the 3x3.': 'שלב 5: מסיימים את ה-3x3.', 'Step 5: finish the 3x3': 'שלב 5: מסיימים את ה-3x3',
  'The big 3x3 is solved. Step 5 is done.': 'ה-3x3 הגדולה פתורה. שלב 5 הסתיים.', 'Nine squares of each face are right.': 'תשעה ריבועים בכל פאה נכונים.',
  'Step 5: back to the 3x3': 'שלב 5: חוזרים ל-3x3',
  'This cube has a 3x3: the corners, edge middles and centres.': 'בקובייה הזאת יש 3x3: הפינות, אמצעי הצלעות והמרכזים.', 'Back to the 3x3: the corners, the edge middles and the centres.': 'חוזרים ל-3x3: הפינות, אמצעי הצלעות והמרכזים.',
  "The pale squares don't matter now. They just turn along.": 'הריבועים החיוורים לא חשובים עכשיו. הם רק מסתובבים יחד.',
  'We do the moves of the 3x3, but each turn takes two layers.': 'עושים את המהלכים של ה-3x3, אבל בכל סיבוב מסובבים שתי שכבות.', 'R becomes Rw, U becomes Uw.': 'R נהיה Rw, ‏U נהיה Uw.',
  'Turn the whole cube over, z2: like a steering wheel.': 'הופכים את כל הקובייה, z2: כמו הגה של מכונית.', 'White is on top now.': 'עכשיו הלבן למעלה.', 'Turn z2': 'מסובבים z2',
  'Now the second layer.': 'עכשיו השכבה השנייה.', 'Now a white cross on top.': 'עכשיו צלב לבן למעלה.', 'Now the side colours of the white cross.': 'עכשיו צבעי הצדדים של הצלב הלבן.',
  'Now the white corners go to their places.': 'עכשיו הפינות הלבנות עוברות למקומות שלהן.', 'Now we turn the white corners.': 'עכשיו מסובבים את הפינות הלבנות.',
  'Four edges go between the side centres: the ones with no white.': 'ארבע צלעות עוברות למקומות שבין מרכזי הצדדים: אלה שאין בהן לבן.',
  'The goal: each edge of the cross also fits the centre below it.': 'המטרה: כל צלע של הצלב מתאימה גם למרכז שמתחתיה.',
  'The goal: each corner is between the centres of its three colours.': 'המטרה: כל פינה נמצאת בין המרכזים של שלושת הצבעים שלה.', 'It may still be turned.': 'מותר שהיא עוד תהיה מסובבת.',
  'The goal: every corner shows white on top.': 'המטרה: בכל הפינות הלבן למעלה.',
  'The second layer is done already.': 'השכבה השנייה כבר גמורה.', 'The white cross is there already.': 'כבר יש צלב לבן.', 'The side colours fit already.': 'צבעי הצדדים כבר מתאימים.', 'The corners are in their places already.': 'הפינות כבר במקומות שלהן.', 'The corners are right already.': 'הפינות כבר מסודרות.',
  'One edge is in place already.': 'צלע אחת כבר במקום.', 'Two edges are in place already.': 'שתי צלעות כבר במקום.', 'Three edges are in place already.': 'שלוש צלעות כבר במקום.',
  'We look for an edge on top with no white.': 'מחפשים למעלה צלע בלי לבן.', 'Turn Uw until it is above that centre.': 'מסובבים Uw עד שהיא מעל המרכז הזה.',
  'Its top colour fits the right centre: it goes down to the right.': 'הצבע העליון שלה מתאים למרכז הימני: היא יורדת ימינה.', 'Its top colour fits the left centre: it goes down to the left.': 'הצבע העליון שלה מתאים למרכז השמאלי: היא יורדת שמאלה.',
  'Good, it is in its place.': 'יפה, היא במקום שלה.', 'Every edge on top has white. So one is stuck in a wrong place.': 'לכל הצלעות למעלה יש לבן. אז אחת תקועה במקום לא נכון.', 'It must be at the front, on the right.': 'היא צריכה להיות מלפנים, מימין.', 'These moves lift it to the top.': 'המהלכים האלה מעלים אותה למעלה.',
  'Look only at the four edges on top. How many show white?': 'הסתכלו רק על ארבע הצלעות למעלה. בכמה מהן הלבן למעלה?', 'None: only a dot.': 'באף אחת: רק נקודה.', 'Two, next to each other: an L.': 'בשתיים, זו ליד זו: צורת L.', 'Two, opposite each other: a line.': 'בשתיים, זו מול זו: קו.',
  'Turn Uw until the L is at the left and at the back.': 'מסובבים Uw עד שצורת L נמצאת משמאל ומאחור.', 'Turn Uw, so that the line goes from left to right.': 'מסובבים Uw, כך שהקו עובר משמאל לימין.',
  'The same moves make an L of the dot.': 'אותם מהלכים הופכים את הנקודה לצורת L.', 'The same moves make a line of the L.': 'אותם מהלכים הופכים את צורת L לקו.', 'The same moves make the cross of the line.': 'אותם מהלכים הופכים את הקו לצלב.',
  'These moves make an L of the dot.': 'המהלכים האלה הופכים את הנקודה לצורת L.', 'These moves make a line of the L.': 'המהלכים האלה הופכים את צורת L לקו.', 'These moves make the cross of the line.': 'המהלכים האלה הופכים את הקו לצלב.', 'These moves make the cross.': 'המהלכים האלה יוצרים את הצלב.',
  'Turn Uw until the right edge fits the right centre.': 'מסובבים Uw עד שהצלע הימנית מתאימה למרכז הימני.', 'The edge for the back, highlighted in pink, is on the left.': `הצלע של הפאה האחורית נמצאת משמאל, ${PINK}.`, 'The edge for the back, highlighted in pink, is in front.': `הצלע של הפאה האחורית נמצאת מלפנים, ${PINK}.`,
  'The right and the back fit. The left and the front must be swapped.': 'הימנית והאחורית מתאימות. צריך להחליף בין השמאלית לקדמית.', 'This is the swap: the left and the front edge change places.': 'זאת ההחלפה: הצלע השמאלית והצלע הקדמית מתחלפות.', 'It is the same swap: the left and the front edge change places.': 'זאת אותה החלפה: הצלע השמאלית והצלע הקדמית מתחלפות.',
  'We turn the top, so that the two edges are in front and on the left.': 'מסובבים את החלק העליון, כדי ששתי הצלעות יהיו מלפנים ומשמאל.', 'Turn Uw back.': 'מחזירים את Uw.',
  'The corner highlighted in pink is already in its place.': `פינה אחת במקום שלה, ${PINK}.`,
  'The first two layers are done.': 'שתי השכבות הראשונות גמורות.', 'The white cross is there.': 'יש צלב לבן.', 'The white cross is done.': 'הצלב הלבן גמור.', 'All four corners are in their places.': 'כל ארבע הפינות במקומות שלהן.',
  'No corner is in its place. We do the moves once, then one is.': 'אף פינה לא במקום. עושים את המהלכים פעם אחת, ואחת תהיה במקום.',
  'It must be at the front, on the right. There it stays.': 'היא צריכה להיות מלפנים, מימין. שם היא נשארת.', 'The moves take the other three corners one place further.': 'המהלכים מקדמים את שלוש הפינות האחרות מקום אחד.', 'They are not in their places yet. The same moves once more.': 'הן עוד לא במקומות שלהן. אותם מהלכים עוד פעם.',
  'While we do this, the yellow side looks broken.': 'בדרך, הצד הצהוב נראה מקולקל.', 'Keep going: it comes back at the end.': 'ממשיכים: הוא חוזר בסוף.', "Turn Uw' until a corner without white on top is at the front, on the right.": "מסובבים Uw' עד שפינה בלי לבן למעלה נמצאת מלפנים, מימין.", "White is on top now. Turn Uw' to bring the next corner.": "הלבן עכשיו למעלה. מסובבים Uw' כדי להביא את הפינה הבאה.",
  'White is on the right. Do the four moves two times.': 'הלבן מימין. עושים את ארבעת המהלכים פעמיים.', 'White is in front. Do the four moves four times.': 'הלבן מלפנים. עושים את ארבעת המהלכים ארבע פעמים.', 'Every corner shows white on top. Turn Uw until the faces fit.': 'בכל הפינות הלבן למעלה. מסובבים Uw עד שהפאות מתאימות.',
  "These corners and edges don't fit together. Press Put the colours right.": 'הפינות והצלעות האלה לא מתאימות זו לזו. לחצו על לתקן את הצבעים.', 'Step 5 could not be read from the guide. This page stops after step 4.': 'אי אפשר לקרוא את שלב 5 מהמדריך. הדף הזה נעצר אחרי שלב 4.',
  // the headings
  'What is left': 'מה נשאר', 'The first layer is done: the yellow one.': 'השכבה הראשונה גמורה: הצהובה.', 'Still to do: the second layer, four edges.': 'נשאר לעשות: השכבה השנייה, ארבע צלעות.', 'The second layer is done too.': 'גם השכבה השנייה גמורה.', 'Still to do: the last layer, the white one. First its cross.': 'נשאר לעשות: השכבה האחרונה, הלבנה. קודם הצלב שלה.', 'The white cross is done too.': 'גם הצלב הלבן גמור.', 'And then its corners.': 'ואחר כך הפינות שלה.', 'Still to do: the white corners.': 'נשאר לעשות: הפינות הלבנות.',
  'Small signs: a tick is right, a cross is not right yet, a lock is finished.': 'סימנים קטנים: וי, נכון. איקס, עוד לא נכון. מנעול, גמור.',
  'The second layer': 'השכבה השנייה', 'The white cross': 'הצלב הלבן', 'The side colours': 'צבעי הצדדים', 'Corners to their places': 'הפינות למקומות שלהן', 'Turn the corners': 'מסובבים את הפינות', 'A dot': 'נקודה', 'An L': 'צורת L', 'A line': 'קו',
};
const C = '(blue|red|green|orange)';
export const PATTERNS5 = [
  [new RegExp(`^Now the ${C} and ${C} edge, highlighted in pink\\.$`), (_, a, b) => `עכשיו הצלע ${FACE[a]}-${SHE[b]}, ${PINK}.`], [new RegExp(`^The ${C}-${C} edge$`), (_, a, b) => `הצלע ${FACE[a]}-${SHE[b]}`],
  [new RegExp(`^Its side colour is ${C}: the \\w+ centre must be in front\\.$`), (_, c) => `הצבע שלה בצד הוא ${HE[c]}: המרכז ה${HE[c]} צריך להיות מלפנים.`],
  [new RegExp(`^From now on, don't turn the whole cube\\. The ${C} face stays in front\\.$`), (_, c) => `מעכשיו לא מסובבים את כל הקובייה. הפאה ${FACE[c]} נשארת מלפנים.`],
  [/^Part (\d) of (\d)$/, (_, k, n) => `חלק ${k} מתוך ${n}`], [/^Step 5, 3x3: ([a-z ]+)$/, (_, s) => `שלב 5, 3x3: ${STAGE[s]}`],
];
