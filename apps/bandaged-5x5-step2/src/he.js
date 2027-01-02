// The Hebrew of every text of the app: the English one -> the Hebrew one. Words as in the Hebrew videos (tools/bandaged-5x5/video/subtitles-he.txt):
// tile = אריח, slot = משבצת, case = מקרה, face = פאה, standing = עומד, flat = שוכב, across = לרוחב, opposite = ממול.
// The reader is spoken to in the plural (הסתכלו), so that it fits everyone and the voice can't choose a wrong form of "your".
// A new or changed English text needs its Hebrew here: test/hebrew.mjs finds what is missing.

import { EXACT1, PATTERNS1 } from './he1.js';
import { FIRST_HE } from './layers.js';
import { EXACT5, PATTERNS5 } from './he5.js';
import { EXACT6, PATTERNS6 } from './he6.js';
import { EXACT_L, PATTERNS_L } from './helesson.js';
import { EXACTHAND, PATTERNSHAND } from './hehand.js';
import { CALLED, calledHe } from '../../shared/photos.js';

const FACE = { blue: 'הכחולה', red: 'האדומה', green: 'הירוקה', orange: 'הכתומה', yellow: 'הצהובה', white: 'הלבנה' };
const CASES = { green: 'הירוקים', blue: 'הכחולים', grey: 'האפורים' }, CHIP = { green: 'ירוק', blue: 'כחול', grey: 'אפור' };
const N = [, 'אחד', 'שניים', 'שלושה', 'ארבעה', 'חמישה', 'שישה', 'שבעה', 'שמונה'], OF = n => (n === 2 ? 'שני' : N[n]);     // two tiles: שני אריחים
const WORD = { one: 1, two: 2, three: 3, four: 4, five: 5, six: 6, seven: 7, eight: 8 };
const NTH = { first: 'הראשון', second: 'השני', third: 'השלישי', fourth: 'הרביעי', fifth: 'החמישי', sixth: 'השישי' };
const TILES = { blue: 'כחולים', red: 'אדומים', green: 'ירוקים', orange: 'כתומים', yellow: 'צהובים', white: 'לבנים' };
const TILE = { blue: 'כחול', red: 'אדום', green: 'ירוק', orange: 'כתום' }, faces = list => list.split(' and ').map(f => FACE[f]).join(' ו');

/** The names of the guide's cases. */
const TITLES = {
  'Standing, both are free': 'עומד, שתי המשבצות פנויות',
  'Standing, the opposite is free or occupied': 'עומד, המשבצת ממול פנויה או תפוסה',
  'Flat on white, both are free': 'שוכב על הלבן, שתי המשבצות פנויות',
  'Flat on white, the opposite is free or occupied': 'שוכב על הלבן, המשבצת ממול פנויה או תפוסה',
  'Flat on white, another back slot is free': 'שוכב על הלבן, משבצת אחרת מאחור פנויה',
  'Lying across, the opposite is free or occupied': 'שוכב לרוחב, המשבצת ממול פנויה או תפוסה',
  'Lying across, the back slot is free': 'שוכב לרוחב, המשבצת מאחור פנויה',
  'Flat on yellow, the opposite is free': 'שוכב על הצהוב, המשבצת ממול פנויה',
  Standing: 'עומד',
  'Flat on yellow, the opposite is occupied': 'שוכב על הצהוב, המשבצת ממול תפוסה',
  'Lying across': 'שוכב לרוחב',
  // step 3
  'Two swaps at once': 'שתי החלפות בבת אחת',
  'Left of centre, front and back': 'משמאל למרכז, חזית ואחור',
  'Left of centre, front and left face': 'משמאל למרכז, חזית והפאה השמאלית',
  'Right of centre, front and back': 'מימין למרכז, חזית ואחור',
  'Right of centre, front and right face': 'מימין למרכז, חזית והפאה הימנית',
  // step 4
  'X-centre in row 4 of the front, right of centre': 'מרכז X בשורה 4 בחזית, מימין למרכז',
  'T-centre in row 4 of the front, in the middle': 'מרכז T בשורה 4 בחזית, באמצע',
  'X-centre on white, nearest the front-left corner': 'מרכז X על הלבן, הקרוב לפינה הקדמית השמאלית',
  'T-centre on white, next to the front edge': 'מרכז T על הלבן, ליד המקצוע הקדמי',
  'X-centre in row 4 of the front, left of centre': 'מרכז X בשורה 4 בחזית, משמאל למרכז',
  'T-centre in row 3 of the front, right of centre': 'מרכז T בשורה 3 בחזית, מימין למרכז',
  'T-centre in row 3 of the front, left of centre': 'מרכז T בשורה 3 בחזית, משמאל למרכז',
};

export const EXACT = {
  'The voice is loading …': 'הקול נטען …',
  // said, and shown as the subtitle
  'This is your cube.': 'זו הקובייה שלכם.',
  'This is the cube you chose.': 'זו הקובייה שבחרתם.',
  'One long tile is not in place yet.': 'אריח ארוך אחד עוד לא במקום.',
  'We go over the cases one by one, until one fits. Green cases first.': 'עוברים על המקרים אחד אחד, עד שאחד מתאים. קודם המקרים הירוקים.',
  'We go straight to the case that fits.': 'עוברים ישר למקרה שמתאים.',
  'We look only at the cases for the tiles in front, and skip the others.': 'בודקים רק את המקרים של האריחים שבחזית, ומדלגים על האחרים.',
  'Press Next to start.': 'כדי להתחיל, לחצו על הבא.',
  'Turn Dw: the bottom two layers.': 'מסובבים Dw: שתי השכבות התחתונות.',
  'Turn Dw once more: the bottom is back where it was.': 'מסובבים Dw עוד פעם: החלק התחתון חזר למקומו.',
  'Then turn the whole cube, y: like U, so the right face comes to the front.': 'עכשיו מסובבים את כל הקובייה, y: כמו U, והפאה הימנית עוברת לחזית.',
  'No tile to check in front.': 'אין בחזית אריח לבדוק.',
  'There is one tile to check in front, highlighted in pink.': 'בחזית יש אריח אחד לבדוק, במסגרת ורודה.',
  'A tile stands in the cyan slot.': 'אריח עומד במשבצת התכלת.',
  'A tile stands in the purple slot.': 'אריח עומד במשבצת הסגולה.',
  'The purple slot is empty.': 'המשבצת הסגולה ריקה.',
  'A tile lies in a red outline.': 'אריח שוכב במסגרת אדומה.',
  'Turn the whole cube, y: like U, so the right face comes to the front.': 'מסובבים את כל הקובייה, y: כמו U, והפאה הימנית עוברת לחזית.',
  'Turn the whole cube twice, y2: the back face comes to the front.': 'מסובבים את כל הקובייה פעמיים, y2: הפאה האחורית עוברת לחזית.',
  "Turn the whole cube the other way, y': the left face comes to the front.": "מסובבים את כל הקובייה לצד השני, y': הפאה השמאלית עוברת לחזית.",
  'Turn Dw2: the bottom two layers, twice.': 'מסובבים Dw2: שתי השכבות התחתונות, פעמיים.',
  "Turn Dw': the bottom two layers, the other way.": "מסובבים Dw': שתי השכבות התחתונות, לצד השני.",
  'The cube is held right already.': 'הקובייה כבר מוחזקת נכון.',
  'Now do the moves.': 'עכשיו עושים את המהלכים.',
  'Good. Start again with green.': 'יפה. מתחילים שוב בירוק.',
  'All eight long tiles are up. Step 2 is done.': 'כל שמונת האריחים הארוכים למעלה. שלב 2 הסתיים.',
  'The guide has no case for this cube.': 'אין במדריך מקרה לקובייה הזאת.',
  // steps 3 and 4
  'Step 3: the long tiles home': 'שלב 3: האריחים הארוכים לבית', 'Step 4: the yellow centres': 'שלב 4: המרכזים הצהובים', 'Step 3: the long tiles home.': 'שלב 3: האריחים הארוכים לבית.', 'Step 4: the yellow centres.': 'שלב 4: המרכזים הצהובים.',
  'Each long tile goes to the face of its colour.': 'כל אריח ארוך עובר לפאה בצבע שלו.', 'A tile left of the centre stays left, a tile right of the centre stays right.': 'אריח שמשמאל למרכז נשאר משמאל, ואריח שמימין למרכז נשאר מימין.',
  'The small pieces inside the yellow face must all be yellow.': 'כל החלקים הקטנים בתוך הפאה הצהובה צריכים להיות צהובים.',
  "Compare your cube with the picture. If it isn't the same, press I'm lost.": 'השוו את הקובייה שלכם לציור. אם היא לא נראית אותו דבר, לחצו על הלכתי לאיבוד.',
  'From here every small square matters.': 'מכאן כל ריבוע קטן חשוב.', 'Good.': 'יפה.',
  'One yellow piece is not on top yet.': 'חלק צהוב אחד עוד לא למעלה.', '1 yellow piece not on top yet': 'חלק צהוב אחד עוד לא למעלה',
  'The first layer, the yellow one, must match the centres of the sides.': FIRST_HE + ', צריכה להתאים למרכזים של הפאות.',
  'Two swaps at once: these two tiles go home.': 'שתי החלפות בבת אחת: שני האריחים האלה עוברים לבית.',
  'One of the two places must be in front.': 'אחד משני המקומות צריך להיות בחזית.',
  'This yellow piece goes to the top.': 'החלק הצהוב הזה עולה למעלה.', 'First it must be in front.': 'קודם הוא צריך להיות בחזית.', 'It goes to the cyan outline.': 'הוא עובר למסגרת התכלת.', 'That place is yellow already.': 'המקום הזה כבר צהוב.',
  'No case starts here': 'אין מקרה שמתחיל כאן', 'No case starts from this place.': 'אין מקרה שמתחיל מהמקום הזה.', 'But one turn of the front takes the piece to a place that has a case.': 'אבל סיבוב אחד של החזית מביא את החלק למקום שיש לו מקרה.',
  'Always one quarter turn, never F2.': 'תמיד רבע סיבוב, אף פעם לא F2.', 'F2 puts long tiles at the bottom, and they block D.': 'F2 שם אריחים ארוכים למטה, והם חוסמים את D.', 'M is the middle layer between left and right. It turns like L.': 'M היא השכבה האמצעית שבין שמאל לימין. היא מסתובבת כמו L.',
  Scramble: 'ערבוב', 'Scrambling…': 'מערבבים…', 'Scramble a cube': 'לערבב קובייה', 'With a solved cube in your hand: yellow face on top, blue face in front. Do these moves. Rw = the two right layers together.': 'עם קובייה פתורה ביד: הפאה הצהובה למעלה, הפאה הכחולה בחזית. עשו את הסיבובים האלה. Rw = שתי השכבות הימניות ביחד.', 'The scrambled cube, the hidden faces next to it': 'הקובייה המעורבבת, והפאות הנסתרות לידה', 'Now it looks like this. No cube in your hand? Just start and watch.': 'עכשיו היא נראית ככה. אין לכם קובייה ביד? פשוט התחילו וצפו.', Another: 'אחר', Start: 'להתחיל', 'This is the scrambled cube.': 'זו הקובייה המעורבבת.', 'The scrambled cube': 'הקובייה המעורבבת',
  Setup: 'הכנה', Undo: 'ביטול', 'First the setup.': 'קודם ההכנה.', 'Now the case.': 'עכשיו המקרה.', 'Here f turns the other way.': 'כאן f מסתובב לכיוון השני.', 'And the undo: the front turns back.': 'ועכשיו הביטול: החזית חוזרת.',
  'The f of the case and the undo F together are one turn, Fw.': 'ה-f של המקרה והביטול F הם יחד סיבוב אחד, Fw.', "The f' of the case and the undo F' together are one turn, Fw'.": "ה-f' של המקרה והביטול F' הם יחד סיבוב אחד, Fw'.",
  'Turn Uw: the top two layers.': 'מסובבים Uw: שתי השכבות העליונות.', 'Turn Uw2: the top two layers, twice.': 'מסובבים Uw2: שתי השכבות העליונות, פעמיים.', "Turn Uw': the top two layers, the other way.": "מסובבים Uw': שתי השכבות העליונות, לצד השני.",
  'All long tiles are home. Step 3 is done.': 'כל האריחים הארוכים בבית. שלב 3 הסתיים.', 'The whole yellow side is done. Step 4 is done.': 'כל הצד הצהוב גמור. שלב 4 הסתיים.',
  'Some small squares were not read right. Press Put the colours right.': 'כמה ריבועים קטנים לא נקראו נכון. לחצו על לתקן את הצבעים.',
  'Some squares are not right': 'כמה ריבועים לא נכונים',
  'Step 3 is done': 'שלב 3 הסתיים', 'Step 4 is done': 'שלב 4 הסתיים', 'Step 5 is done': 'שלב 5 הסתיים', 'Step 6 is done': 'שלב 6 הסתיים', 'All 8 long tiles are home.': 'כל 8 האריחים הארוכים בבית.', 'The yellow side is done.': 'הצד הצהוב גמור.', 'Pink: the piece. Cyan: where it goes.': 'ורוד: החלק. תכלת: לאן הוא עובר.',
  // headings and the list
  'Your cube': 'הקובייה שלכם', 'The cube you chose': 'הקובייה שבחרתם', 'No case fits': 'שום מקרה לא מתאים',
  '1 tile not in place yet': 'אריח אחד עוד לא במקום',
  'Check the photos: is every long tile where it is on your cube?': 'בדקו את התמונות: האם כל אריח ארוך נמצא במקום שלו בקובייה שלכם?',
  'Look at the front': 'מסתכלים על החזית', 'Hold it as it is': 'ממשיכים להחזיק כך', 'Step 2 is done': 'שלב 2 הסתיים', 'All 8 long tiles are up.': 'כל 8 האריחים הארוכים למעלה.',
  'The cyan slot is free': 'משבצת התכלת פנויה', 'The purple slot is free': 'המשבצת הסגולה פנויה', 'A tile stands in the purple slot': 'אריח עומד במשבצת הסגולה', 'Every red outline is empty': 'כל המסגרות האדומות ריקות',
  // buttons, links and notices
  "I'm lost": 'הלכתי לאיבוד', 'Start again': 'מההתחלה', 'Home': 'דף הבית', 'Step by step': 'צעד אחר צעד', Advanced: 'מתקדמים',
  Back: 'אחורה', After: 'אחרי', Pause: 'הפסקה', 'Go on': 'המשך', Repeat: 'שוב', Slow: 'לאט', Normal: 'רגיל', Fast: 'מהר', 'How fast': 'כמה מהר', Next: 'הבא', 'Fast forward': 'קדימה מהר', 'Back to the start of the step. Twice: the previous step': 'חזרה לתחילת השלב. פעמיים: לשלב הקודם', 'Turn the voice off': 'כיבוי הקול', 'Turn the voice on': 'הפעלת הקול',
  'This is an example.': 'זו דוגמה.', 'Your cube must look like this now.': 'כך הקובייה צריכה להיראות עכשיו.', 'Skip to the end': 'לדלג לסוף',
  'Your cube must look like this, or press Home.': 'הקובייה שלכם צריכה להיראות כך.', 'Press Next to go on.': 'כדי להמשיך, לחצו על הבא.',
  'The recipe in the guide has changed. This page may not follow it yet.': 'המתכון במדריך השתנה. ייתכן שהדף הזה עוד לא תואם לו.',
  'Steps 3 and 4 could not be read from the guide. This page stops after step 2.': 'לא ניתן לקרוא את שלבים 3 ו-4 במדריך. הדף הזה מסתיים אחרי שלב 2.',
  'The guide could not be read. Check your connection and open the page again.': 'לא ניתן לקרוא את המדריך. בדקו את החיבור לאינטרנט ופתחו את הדף שוב.',
  'The cubes could not be loaded. Check your connection and try again.': 'לא ניתן לטעון את הקוביות. בדקו את החיבור לאינטרנט ונסו שוב.',
  // the first screen
  'Bandaged 5x5: guided': 'קוביית 5x5 חסומה: הדרכה',
  'Photograph your bandaged 5x5 and be guided from a full scramble to the solved cube, move by move, with voice and pictures.': 'מצלמים את קוביית ה-5x5 החסומה ומקבלים הדרכה מקובייה מעורבבת עד לקובייה פתורה, מהלך אחר מהלך, בקול ובציורים.',
  'Take six photos, one of each face, in any order and any way round. Then follow the voice.': 'צלמו שש תמונות, אחת לכל פאה, בכל סדר ובכל כיוון. אחר כך עקבו אחרי הקול.',
  'Your cube can be fully scrambled. Hold the phone straight above each face.': 'הקובייה יכולה להיות מעורבבת לגמרי. החזיקו את הטלפון ישר מעל כל פאה.',
  'Free, nothing to install, no sign-up. Your photos stay on your phone. This is a plain web page on GitHub, and everyone can read': 'חינם, בלי התקנה ובלי הרשמה. התמונות נשארות בטלפון שלכם. זה דף אינטרנט פשוט ב-GitHub, וכל אחד יכול לקרוא את', 'its code': 'הקוד שלו', '.': '.',
  'Take a photo': 'לצלם', 'Add photos': 'הוספת תמונות', 'My cubes': 'הקוביות שלי', 'Tap a cube to go on with it. Of the ready cubes without a name, the last five stay here.': 'לחצו על קובייה כדי להמשיך איתה. מהקוביות המוכנות בלי שם נשארות כאן חמש האחרונות.', 'No cubes yet. A cube that you start is kept here, on this phone, and you can give it a name.': 'אין עדיין קוביות. קובייה שתתחילו נשמרת כאן, בטלפון הזה, ואפשר לתת לה שם.',
  Camera: 'מצלמה', Gallery: 'גלריה', 'Ready cube': 'קובייה מוכנה', 'Choose a ready cube': 'לבחור קובייה מוכנה',
  'This browser forgets your cubes when you close the page. Allow site data (cookies) for this site to keep them.': 'הדפדפן הזה שוכח את הקוביות שלכם כשסוגרים את הדף. כדי לשמור אותן, אפשרו לאתר לשמור נתונים (עוגיות).',
  Edit: 'עריכה', 'A name for this cube': 'שם לקובייה', Save: 'שמירה', Saved: 'נשמרה', OK: 'אישור', 'Change the name': 'שינוי השם', Cancel: 'ביטול', Delete: 'מחיקה', 'Delete this cube?': 'למחוק את הקובייה?', 'Yes, delete': 'כן, למחוק', No: 'לא', 'Done. Tap to start again.': 'גמורה. לחצו כדי להתחיל מחדש.', 'From the start': 'מההתחלה', 'Step 2: the long tiles up': 'שלב 2: האריחים הארוכים למעלה',
  'Choose a cube': 'בחירת קובייה',
  'Real cubes. The numbers are the cases of the guide that each one needs. Blue and grey cases are the harder ones.': 'קוביות אמיתיות. המספרים הם המקרים במדריך שכל קובייה צריכה. המקרים הכחולים והאפורים קשים יותר.',
  // photos
  'Put the four dots on the corners of the face': 'שימו את ארבע הנקודות על פינות הפאה', 'Remove photo': 'הסרת התמונה', Done: 'סיום', Found: 'נמצאה', 'Tap: show the corners': 'לחצו וסמנו את הפינות',
  'Waiting for your photos…': 'ממתינים לתמונות שלכם…',
  'There are more than six photos. Remove the extra ones with the trash icon.': 'יש יותר משש תמונות. הסירו את המיותרות עם סמל הפח.', 'The same face?': 'אותה פאה?',
  "The six photos don't fit together. Take them again: straight above, sharp, without a strong shadow or reflection. Don't turn any layer between photos.": 'שש התמונות לא מתאימות זו לזו. צלמו אותן שוב: ישר מלמעלה, חד, בלי צל חזק או השתקפות. אל תסובבו שום שכבה בין התמונות.',
  "In these photos the first layer, the yellow one, isn't done yet: the picture shows what I read. Finish step 1 first, then take new photos. If the picture is wrong, tap the wrong squares.": 'בתמונות האלה ' + FIRST_HE + ', עוד לא גמורה: הציור מראה מה נקרא מהן. סיימו קודם את שלב 1, ואז צלמו שוב. אם הציור לא נכון, געו בריבועים הלא נכונים.',
  'Some small squares were hard to read, also in the first layer, the yellow one. If yours is done and the long tiles match, go on.': 'היה קשה לקרוא כמה ריבועים קטנים, גם בשכבה הראשונה, הצהובה. אם היא גמורה אצלכם והאריחים הארוכים תואמים, המשיכו.',
  'Some small squares were hard to read, and from step 3 on they matter. Compare, and tap the wrong ones.': 'היה קשה לקרוא כמה ריבועים קטנים, ומשלב 3 הם חשובים. השוו, וגעו בריבועים הלא נכונים.',
  'Some small squares were hard to read. Step 2 needs only the long tiles, but step 4 needs every square: compare, and tap the wrong ones.': 'היה קשה לקרוא כמה ריבועים קטנים. שלב 2 צריך רק את האריחים הארוכים, אבל שלב 4 צריך כל ריבוע: השוו, וגעו בריבועים הלא נכונים.',
  "Some stickers seem to be in wrong places. Like this, the cube can't be solved.": 'כנראה יש מדבקות שלא במקום שלהן. ככה אי אפשר לפתור את הקובייה.', "Pink frames: at least one of these stickers is in a wrong place. Is one of them different on your cube? Tap it.": 'מסגרות ורודות: לפחות אחת מהמדבקות האלה לא במקום שלה. אחת מהן נראית אחרת בקובייה שלכם? געו בה.', 'Is a sticker different on your cube? Tap it.': 'מדבקה נראית אחרת בקובייה שלכם? געו בה.',
  'Analyzing your cube…': 'מנתחים את הקובייה…', "This cube can't be solved: at least one square is wrong. Compare, and tap the wrong ones.": 'אי אפשר לפתור את הקובייה הזאת: לפחות ריבוע אחד לא נכון. השוו, וגעו בריבועים הלא נכונים.', 'Is every square right? Then a piece of your cube was twisted or put in wrongly.': 'כל הריבועים נכונים? אז חלק בקובייה סובב במקום או הורכב לא נכון.',
  'Which one is your cube?': 'איזו היא הקובייה שלכם?', 'Some squares were hard to read: you can put them right on the next page.': 'היה קשה לקרוא כמה ריבועים: אפשר לתקן אותם בעמוד הבא.',
  'Pink frames: at least one of these squares is wrong.': 'מסגרות ורודות: לפחות אחד מהריבועים האלה לא נכון.', 'Now all squares fit together.': 'עכשיו כל הריבועים מתאימים.',
  'Compare it with the picture. Is a square wrong? Tap it.': 'השוו אותה לציור. ריבוע לא נכון? געו בו.', 'The right colour': 'הצבע הנכון', 'Put the colours right': 'לתקן את הצבעים', 'Put the colours right, or take new photos.': 'תקנו את הצבעים, או צלמו שוב.',
  'Is this your cube?': 'זו הקובייה שלכם?',
  'Yes, start': 'כן, מתחילים',
  // lost
  'Does your cube look like this?': 'הקובייה שלכם נראית כך?', 'No, go one turn back': 'לא, סיבוב אחד אחורה', 'Yes, go on from here': 'כן, ממשיכים מכאן',
  'You know which turn went wrong? Undo it on your cube, then compare again.': 'אתם יודעים איזה סיבוב היה שגוי? בטלו אותו בקובייה והשוו שוב.', 'Nothing fits: take new photos': 'שום דבר לא מתאים: מצלמים מחדש',
  // for a screen reader, and the words around the drawn cube
  'Your cube from the front and right, the hidden faces next to it': 'הקובייה מלפנים ומימין, והפאות הנסתרות לידה', 'How your cube should look, from the front and right, the hidden faces next to it': 'כך הקובייה צריכה להיראות, מלפנים ומימין, והפאות הנסתרות לידה',
  'Your cube now, from the front and right': 'הקובייה עכשיו, מלפנים ומימין', 'How to go': 'איך להתקדם',
  left: 'שמאל', back: 'אחור', front: 'חזית', right: 'ימין', bottom: 'תחתית', green: CHIP.green, blue: CHIP.blue, grey: CHIP.grey, red: 'אדום', orange: 'כתום', yellow: 'צהוב', white: 'לבן',
  // the ready cubes (cubes.json)
  'An easy one to start': 'קלה, להתחלה', 'Blue first': 'קודם כחול', 'Blue first, then a tile that lies across': 'קודם כחול, ואז אריח ששוכב לרוחב', 'Blue three times': 'כחול, שלוש פעמים', 'Grey: one up, one down': 'אפור: אחד עולה, אחד יורד',
  'Two up at once, then grey': 'שניים עולים יחד, ואז אפור', 'All three colours: green, blue and grey': 'כל שלושת הצבעים: ירוק, כחול ואפור', 'Six tiles to place, seven different cases': 'שישה אריחים, שבעה מקרים שונים',
  'All eight tiles to place': 'כל שמונת האריחים', 'All eight tiles, the long way': 'כל שמונת האריחים, הדרך הארוכה', 'The rarest: case 11': 'הנדירה ביותר: מקרה 11', 'All eight tiles, and case 11': 'כל שמונת האריחים, וגם מקרה 11',
  'The hardest: ten cases, three of them blue': 'הקשה ביותר: עשרה מקרים, שלושה מהם כחולים',
  'Step 3: one swap, then step 4': 'שלב 3: החלפה אחת, ואז שלב 4', 'Step 3: two swaps at once, then two more': 'שלב 3: שתי החלפות בבת אחת, ואז עוד שתיים', 'Step 3: four times': 'שלב 3: ארבע פעמים', 'Step 4: only three pieces': 'שלב 4: רק שלושה חלקים', 'Step 5: a short one': 'שלב 5: קצרה', 'Step 5: nearly every case': 'שלב 5: כמעט כל המקרים', 'Step 4: all seven cases': 'שלב 4: כל שבעת המקרים',
  ...EXACT1, ...EXACT5, ...EXACT6, ...EXACT_L, ...EXACTHAND, ...TITLES, ...Object.fromEntries(Object.entries(TITLES).map(([a, b]) => [a + '.', b + '.'])),
};

const WHERE = { top: 'למעלה', bottom: 'למטה' };
/** Texts with a number, a colour or a move in them. t: the Hebrew of a part. */
export const PATTERNS = [
  [/^This cube can't be solved: ((?:one corner is twisted|one edge middle is flipped|two pieces are swapped|, and )+)\.$/, (_, l) => `אי אפשר לפתור את הקובייה הזאת: ${l.split(', and ').map(x => ({ 'one corner is twisted': 'פינה אחת מסובבת במקום שלה', 'one edge middle is flipped': 'אמצע צלע אחד הפוך', 'two pieces are swapped': 'שני חלקים התחלפו' }[x])).join(', וגם ')}.`],
  [/^Is every square as on your cube\? Then (.*), and (take new photos|enter it again)\.$/, (_, what, then) => `כל הריבועים כמו בקובייה שלכם? אז ${{ 'twist one corner that has no long tile a third of a turn, clockwise': 'סובבו פינה אחת בלי אריח ארוך, במקום שלה, שליש סיבוב, עם כיוון השעון', 'twist one corner that has no long tile a third of a turn, against the clock': 'סובבו פינה אחת בלי אריח ארוך, במקום שלה, שליש סיבוב, נגד כיוון השעון', 'take out one edge middle that has no long tile, and put it back turned round': 'הוציאו אמצע צלע אחד בלי אריח ארוך, והחזירו אותו הפוך', 'take out two edge middles that have no long tile, and swap them': 'הוציאו שני אמצעי צלעות בלי אריח ארוך, והחליפו ביניהם' }[what]}, ${then[0] === 't' ? 'וצלמו שוב' : 'והזינו אותה שוב'}.`],
  ...PATTERNS1, ...PATTERNS5, ...PATTERNS6, ...PATTERNS_L, ...PATTERNSHAND,
  [/^The yellow face is on top, the (\w+) face is in front\.$/, (_, c) => `הפאה הצהובה למעלה, והפאה ${FACE[c]} מלפנים.`],
  [/^The (yellow|white) face on top, the (\w+) face in front\.$/, (_, u, c) => `הפאה ${FACE[u]} למעלה, והפאה ${FACE[c]} מלפנים.`],
  [/^(\d) long tiles are not in place yet\.$/, (_, n) => `${OF(+n)} אריחים ארוכים עוד לא במקום.`],
  [/^(\d) tiles not in place yet$/, (_, n) => `${OF(+n)} אריחים עוד לא במקום`],
  [/^It is at the (top|bottom)\.$/, (_, w) => `הוא ${WHERE[w]}.`],
  [/^All of them are at the (top|bottom)\.$/, (_, w) => `כולם ${WHERE[w]}.`],
  [/^(\w+) at the (top|bottom)\.$/, (_, n, w) => `${N[WORD[n.toLowerCase()]]} ${WHERE[w]}.`],
  [/^Pink: (?:(\d) at the top)?(?:, )?(?:(\d) at the bottom)?\.$/, (_, a, b) => `במסגרת ורודה: ${[a && `${N[a]} למעלה`, b && `${N[b]} למטה`].filter(Boolean).join(', ')}.`],
  [/^Now only the (\w+) cases\.$/, (_, c) => `עכשיו רק המקרים ${CASES[c]}.`],
  [/^The (\w+) face is in front now\.$/, (_, c) => `עכשיו הפאה ${FACE[c]} מלפנים.`],
  [/^No tile in front is one for the (\w+) cases\.$/, (_, c) => `אף אריח בחזית לא מתאים למקרים ${CASES[c]}.`],
  [/^There are (\w+) tiles to check in front\. We take them one by one\.$/, (_, n) => `בחזית יש ${OF(WORD[n])} אריחים לבדוק. בודקים אותם אחד אחד.`],
  [/^The first tile, highlighted in pink\.$/, () => 'האריח הראשון, במסגרת ורודה.'],
  [/^Now the (\w+) tile, highlighted in pink\.$/, (_, n) => `עכשיו האריח ${NTH[n]}, במסגרת ורודה.`],
  [/^Look at case (\d+)\.$/, (_, n) => `הסתכלו על מקרה ${n}.`],
  [/^Case (\d+) doesn't fit\.$/, (_, n) => `מקרה ${n} לא מתאים.`],
  [/^Case (\d+) fits(\.?)$/, (_, n, dot) => `מקרה ${n} מתאים${dot}`],
  [/^Case (\d+) in the guide$/, (_, n) => `מקרה ${n} במדריך`],
  [/^(\d) long tiles are on the wrong face\.$/, (_, n) => `${OF(+n)} אריחים ארוכים נמצאים בפאה הלא נכונה.`],
  [/^(\d) tiles on the wrong face$/, (_, n) => `${OF(+n)} אריחים בפאה הלא נכונה`],
  [/^(\d) yellow pieces are not on top yet\.$/, (_, n) => `${OF(+n)} חלקים צהובים עוד לא למעלה.`],
  [/^(\d) yellow pieces not on top yet$/, (_, n) => `${OF(+n)} חלקים צהובים עוד לא למעלה`],
  [/^This tile is (\w+)\. It belongs on the \w+ face, in the cyan outline\.$/, (_, c) => `האריח הזה ${TILE[c]}. המקום שלו בפאה ${FACE[c]}, במסגרת התכלת.`],
  [/^Step (\d)$/, (_, n) => `שלב ${n}`], [/^Skip to step (\d[abc]?)$/, (_, n) => `לדלג לשלב ${n}`],
  [/^Step (\d[abc]?) in the guide$/, (_, n) => `שלב ${n} במדריך`],
  [/^Go on with step (\d) in the guide$/, (_, n) => `ממשיכים לשלב ${n} במדריך`],
  [/^Starts with step (\d) · (\d+) cases? to play$/, (_, n, k) => `מתחילה בשלב ${n} · ${k === '1' ? 'מקרה אחד' : `${k} מקרים`}`],
  [/^Step (\d): (.*)$/, (t, _, n, rest) => `שלב ${n}: ${t(rest)}`],
  [/^Case (\d+): (.*)$/, (t, _, n, rest) => `מקרה ${n}: ${t(rest)}`],
  [/^There must be 25 squares of each colour\. Now: (.*)\.$/, (_, l) => `מכל צבע צריכים להיות 25 ריבועים. עכשיו: ${l.replace(/[a-z]+/g, c => ({ blue: 'כחולים', red: 'אדומים', green: 'ירוקים', orange: 'כתומים', yellow: 'צהובים', white: 'לבנים' })[c])}.`],
  [/^Cube (\d+)$/, (_, n) => `קובייה ${n}`],
  [/^Tile (\d)$/, (_, n) => `אריח ${n}`],
  [/^Tile (\d) of (\d) in front$/, (_, k, n) => `אריח ${k} מתוך ${n} בחזית`],
  [/^Face (\d) of 4 · Dw (\d) of 4$/, (_, a, b) => `פאה ${a} מתוך 4 · Dw ${b} מתוך 4`], [/^Case (\d+)$/, (_, n) => `מקרה ${n}`],
  [/^Turn ((?:[DU]w|y|U)['2]?(?: (?:[DU]w|y)['2]?)*)$/, (_, m) => `מסובבים ${m}`],
  [/^(?:[UDFBLR]w?|[MESudfblry])['2]?\.?$/, m => m],                                 // a move
  [/^(\d+) tiles not in place · (\d+) cases to play$/, (_, a, b) => `${OF(+a)} אריחים לא במקום · ${b} מקרים`],
  [/^(green|blue|grey) ([\d, ]+)$/, (_, c, n) => `${CHIP[c]} ${n}`],
  // photos and lost
  [/^(.*): this browser can't open the photo\. Use a JPG or PNG\.$/s, (_, f) => `${f}: הדפדפן לא יכול לפתוח את התמונה. השתמשו ב-JPG או ב-PNG.`],
  [/^(\d) more to go\.$/, (_, n) => (n === '1' ? 'עוד תמונה אחת.' : `נשארו עוד ${n} תמונות.`)],
  [/^Reading photo (\d+) of (\d+)…$/, (_, a, b) => `קוראים תמונה ${a} מתוך ${b}…`],
  [/^Photo (\d+): (.*)$/, (t, _, n, rest) => `תמונה ${n}: ${t(rest)}`],
  [/^the (\w+) face towards you, the (\w+) middle square at the bottom$/, (_, a, b) => `הפאה ${FACE[a]} מולכם, והריבוע האמצעי ה${TILE[b]} למטה`],
  [/^Look straight at the (\w+) face, and keep the face with the (\w+) middle square at the bottom\. Tap the picture that looks the same\.$/, (_, a, b) => `הסתכלו ישר על הפאה ${FACE[a]}, והחזיקו למטה את הפאה עם הריבוע האמצעי ה${TILE[b]}. לחצו על התמונה שנראית אותו דבר.`],
  [/^Careful: the layers at the (\w+) face are turned\. Go by the middle squares, not by the tiles\.$/, (_, a) => `שימו לב: השכבות שליד הפאה ${FACE[a]} מסובבות. מתאימים לפי הריבועים האמצעיים, לא לפי האריחים.`],
  [/^The yellow face on top\. In front the (\w+) middle square, with (\w+) tiles above it\.$/, (_, a, b) => `הפאה הצהובה למעלה. מלפנים הריבוע האמצעי ה${TILE[a]}, ומעליו אריחים ${TILES[b]}.`],
  [/^Picture (\d)$/, (_, n) => `תמונה ${n}`],
  [/^(Advanced|Step by step): after this case$/, (_, w) => `${w === 'Advanced' ? 'מתקדמים' : 'צעד אחר צעד'}: אחרי המקרה הזה`],
  [new RegExp(`^${CALLED} show the (.*?) faces?, and the (.*?) (face is|faces are) missing\\. The middle square tells which face it is\\..*$`), (_, l, a, b, one) => `${calledHe(l)} מראות את הפאה ${faces(a)}, וחסרה הפאה ${faces(b)}. הריבוע האמצעי מראה איזו פאה זו. ${/is/.test(one) ? 'הסירו תמונה אחת והוסיפו את החסרה' : 'הסירו את המיותרות והוסיפו את החסרות'}.`],
  [new RegExp(`^Tap ${CALLED} and show me the corners\\.$`), (_, l) => `לחצו על ${calledHe(l)} וסמנו את הפינות.`], [/^Remove photo (\d+)$/, (_, n) => `הסרת תמונה ${n}`],
  [/^(?:Now|(\d+) turns? back)(?:, just after (\S+)|(, the cube you started with))?\.$/, (_, n, m, start) => `${!n ? 'עכשיו' : n === '1' ? 'סיבוב אחד אחורה' : `${n} סיבובים אחורה`}${m ? `, מיד אחרי ${m}` : start ? ', הקובייה שהתחלתם איתה' : ''}.`],
];

const LETTER = { U: 'יוּ', D: 'דִי', F: 'אֶף', B: 'בִּי', L: 'אֶל', R: 'אָר', M: 'אֶם', E: 'אִי', S: 'אֶס', Y: 'וואי', Z: 'זֶד' }, AFTER = { "'": ' גֵרֵש', 2: ' שתיים', '': '' };
// Only a few vowel points, on words that can be read in two ways: Boaz heard none, a few and all of them, "little is the best". The list of the beginner 3x3 app, as far as the words come here.
const ONLY = { 'פונה': 'פונֶה', 'עולה': 'עולָה', 'מעלה': 'מעלֶה', 'שלה': 'שלָהּ', 'אותה': 'אותָהּ', 'אליה': 'אליהָ', 'צלע': 'צֶלע', 'צבע': 'צֶבע', 'קו': 'קַו', 'שם': 'שָם', 'אלה': 'אֵלה', 'מהן': 'מֵהן', 'מכניס': 'מַכניס' };
const pointed = text => text.replace(/F2 שם /g, 'F2 שָׂם ').replace(/(?<![א-ת])(וה|ש?ה|ו|ל)?([א-ת]+)(?![\u05b0-\u05c7])/g, (w, a = '', b) => (w === 'למעלה' || w === 'האלה' ? w : ONLY[w] || (ONLY[b] ? a + ONLY[b] : w)));
/** Written -> spoken, as in the Hebrew videos (voice_he.py): Fw' -> אף דאבל יו גרש, r2 -> אר קטנה שתיים; "ה-3x3" is said as one word. */
export const spokenHe = text => pointed(text).replace(/(?<![א-ת])(וה|[והבלכמש])-(?=[A-Za-z\d])/g, '$1').replace(/(?<![A-Za-z])(?:([UDFBLRMES])(w?)|([udfblr])|([yz]))(['2]?)(?![A-Za-z0-9])/g, (_, big, w, small, y, t) => (y ? LETTER[y.toUpperCase()] : small ? LETTER[small.toUpperCase()] + ' קטנה' : LETTER[big] + (w ? ' דאבל יוּ' : '')) + AFTER[t]).replace(/3x3/g, 'שלוש על שלוש').replace(/(?<![A-Za-z])w(?![A-Za-z])/g, 'דאבל יוּ').replace(/מרכז X/g, 'מרכז אֶקְס').replace(/מרכז T/g, 'מרכז טִי').replace(/(?<=[א-ת])-(?=[א-ת])/g, ' ').replace(/^אִי\.$/, 'אִי!');      // ("E." alone comes out silent)
