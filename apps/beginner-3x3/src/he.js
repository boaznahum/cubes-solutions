// The Hebrew of every sentence (SAY in guide.js). The code keeps its English sentences; they are turned into Hebrew only when they are shown or spoken.
// Written with vowel points, so that masculine and feminine are plain to whoever changes a text. The subtitle has none, and the voice gets only a few: ONLY below. Words as in the videos: edge צלע, corner פינה, face פאה, layer שכבה, centre מרכז, move מהלך. The reader is addressed in the plural.
import { ORDER, table } from './colours.js';
import { NAMES } from './legal.js';
const HE_F = { white: 'לְּבָנָה', yellow: 'צְּהוּבָּה', blue: 'כְּחוּלָּה', red: 'אֲדוּמָּה', green: 'יְּרוּקָּה', orange: 'כְּתוּמָּה' };      // the face, the edge: she. After "the"
const HE_M = { white: 'לָבָן', yellow: 'צָהוֹב', blue: 'כָּחוֹל', red: 'אָדוֹם', green: 'יָרוֹק', orange: 'כָּתוֹם' };            // the colour, the centre: he
const THE_M = { white: 'הַלָּבָן', yellow: 'הַצָּהוֹב',  blue: 'הַכָּחוֹל', red: 'הָאָדוֹם', green: 'הַיָּרוֹק', orange: 'הַכָּתוֹם' };
const the = c => (c === 'red' ? 'הָ' : 'הַ') + HE_F[c], bare = c => ({ yellow: 'צְהוּבָּה', green: 'יְרוּקָּה', white: 'לְבָנָה' })[c] || HE_F[c], and = c => 'וְ' + HE_M[c].replace(/^(כ\u05b8)\u05bc/, '$1');
const PINK = 'מְסוּמֶּנֶת בְּוָורוֹד', TOP = 'אֶת הַשִּׁכְבָה הָעֶלְיוֹנָה', HER = 'בַּמָּקוֹם שֶׁלָּהּ', THEIRS = 'בַּמְּקוֹמוֹת שֶׁלָּהֶן', GOAL = 'הַמַּטָּרָה: ', THESE = 'הַמַּהֲלָכִים הָאֵלֶּה', ALL = 'אֶת כָּל הַקּוּבִּיָּה';

// the names of the layers, as in guide.js: the role first, then the colour
const FIRST = 'הַשִּׁכְבָה הָרִאשׁוֹנָה, הַלְּבָנָה', SECOND = 'שִּׁכְבָה הַשְּׁנִיָּה', LAST = 'הַשִּׁכְבָה הָאַחֲרוֹנָה, הַצְּהוּבָּה', TWO = 'שְׁתֵּי הַשְּׁכָבוֹת הָרִאשׁוֹנוֹת';

export const HE = {
  // the Tutorial (lesson.js)
  "This is the solved cube. It has three kinds of pieces.": "זֹאת הַקּוּבִּיָּה הַפְּתוּרָה. יֵשׁ בָּהּ שְׁלוֹשָׁה סוּגִים שֶׁל חֲלָקִים.",
  "A centre, highlighted in cyan, has one colour: the colour of its face.": "לַמֶּרְכָּז, שֶׁמְּסוּמָּן בִּתְכֵלֶת, יֵשׁ צֶבַע אֶחָד: הַצֶּבַע שֶׁל הַפֵּאָה שֶׁלּוֹ.",
  "When a face turns, its centre stays in the middle.": "כְּשֶׁפֵּאָה מִסְתּוֹבֶבֶת, הַמֶּרְכָּז שֶׁלָּהּ נִשְׁאָר בָּאֶמְצַע.",
  "An edge, highlighted in pink, has two colours. There are twelve.": "לַצֶּלַע, שֶׁמְּסוּמֶּנֶת בְּוָורוֹד, יֵשׁ שְׁנֵי צְבָעִים. יֵשׁ שְׁתֵּים עֶשְׂרֵה צְלָעוֹת.",
  "A corner, highlighted in pink, has three colours. There are eight.": "לַפִּינָה, שֶׁמְּסוּמֶּנֶת בְּוָורוֹד, יֵשׁ שְׁלוֹשָׁה צְבָעִים. יֵשׁ שְׁמוֹנֶה פִּינוֹת.",
  "A turn moves the whole piece. Its colours always stay together.": "סִיבּוּב מֵזִיז אֶת כָּל הַחֵלֶק. הַצְּבָעִים שֶׁלּוֹ תָּמִיד נִשְׁאָרִים יַחַד.",
  "The place of a piece is between the centres of its colours.": "הַמָּקוֹם שֶׁל חֵלֶק הוּא בֵּין הַמֶּרְכָּזִים שֶׁל הַצְּבָעִים שֶׁלּוֹ.",
  "Now it is in its place.": "עַכְשָׁיו הִיא בַּמָּקוֹם שֶׁלָּהּ.",
  "Opposite colours: white and yellow, blue and green, red and orange.": "צְבָעִים מְנוּגָּדִים: לָבָן וְצָהוֹב, כָּחוֹל וְיָרוֹק, אָדוֹם וְכָתוֹם.",
  "Each letter is one side of the cube.": "כָּל אוֹת הִיא צַד אֶחָד שֶׁל הַקּוּבִּיָּה.",
  "R is the right side, L is the left side.": "R הוּא הַצַּד הַיְּמָנִי, L הוּא הַצַּד הַשְּׂמָאלִי.",
  "U is the top, D is the bottom.": "U הוּא הַצַּד הָעֶלְיוֹן, D הוּא הַצַּד הַתַּחְתּוֹן.",
  "F is the front, B is the back.": "F הוּא הַצַּד הַקִּדְמִי, B הוּא הַצַּד הָאֲחוֹרִי.",
  "The letter alone: a quarter turn clockwise, as you look at that side.": "הָאוֹת לְבַד: רֶבַע סִיבּוּב עִם כִּיווּן הַשָּׁעוֹן, כְּשֶׁמִּסְתַּכְּלִים עַל הַצַּד הַזֶּה.",
  "With the small line: the same side, the other way.": "עִם הַגֵּרֵשׁ הַקָּטָן: אוֹתוֹ צַד, בַּכִּיווּן הֶהָפוּךְ.",
  "With a 2: the same turn twice.": "עִם הַמִּסְפָּר שְׁתַּיִים: אוֹתוֹ סִיבּוּב פַּעֲמַיִים.",
  "The left side, clockwise as you look from the left: in front it goes down.": "הַצַּד הַשְּׂמָאלִי, עִם כִּיווּן הַשָּׁעוֹן כְּשֶׁמִּסְתַּכְּלִים מִשְּׂמֹאל: מִקָּדִימָה הוּא יוֹרֵד.",
  "The top, clockwise as you look from above: the front goes to the left.": "הַצַּד הָעֶלְיוֹן, עִם כִּיווּן הַשָּׁעוֹן כְּשֶׁמִּסְתַּכְּלִים מִלְמַעְלָה: הַחֵלֶק הַקִּדְמִי עוֹבֵר שְׂמֹאלָה.",
  "A small letter turns the whole cube.": "אוֹת קְטַנָּה מְסוֹבֶבֶת אֶת כָּל הַקּוּבִּיָּה.",
  "A row of moves: one after the other, from left to right.": "שׁוּרָה שֶׁל סִיבּוּבִים: אֶחָד אַחֲרֵי הַשֵּׁנִי, מִשְּׂמֹאל לְיָמִין.",
  "The button Moves shows all moves with their letters.": "הַכַּפְתּוֹר סִיבּוּבִים מַרְאֶה אֶת כָּל הַסִּיבּוּבִים עִם הָאוֹתִיּוֹת שֶׁלָּהֶם.",
  "Two corners, highlighted in pink, still have to be turned. All else is right.": "שְׁתֵּי פִּינוֹת, שֶׁמְּסוּמָּנוֹת בְּוָורוֹד, עוֹד צְרִיכוֹת לְהִסְתּוֹבֵב. כָּל הַשְּׁאָר נָכוֹן.",
  "We turn the first corner.": "מְסוֹבְבִים אֶת הַפִּינָה הָרִאשׁוֹנָה.",
  "Now the first two layers look broken. That is normal.": "עַכְשָׁיו שְׁתֵּי הַשְּׁכָבוֹת הָרִאשׁוֹנוֹת נִרְאוֹת מְקוּלְקָלוֹת. זֶה בְּסֵדֶר גָּמוּר.",
  "The moves take some pieces out of these layers. They come back with the last corner.": "הַסִּיבּוּבִים מוֹצִיאִים כַּמָּה חֲלָקִים מֵהַשְּׁכָבוֹת הָאֵלֶּה. הֵם חוֹזְרִים עִם הַפִּינָה הָאַחֲרוֹנָה.",
  "Don't turn the whole cube. Only U' brings the next corner.": "לֹא מְסוֹבְבִים אֶת כָּל הַקּוּבִּיָּה. רַק U' מֵבִיא אֶת הַפִּינָה הַבָּאָה.",
  "Now the same moves, until this corner has yellow on top too.": "עַכְשָׁיו אוֹתָם סִיבּוּבִים, עַד שֶׁגַּם בַּפִּינָה הַזֹּאת הַצָּהוֹב לְמַעְלָה.",
  "Yellow is not on top yet: the same moves once more.": "הַצָּהוֹב עוֹד לֹא לְמַעְלָה: אוֹתָם סִיבּוּבִים עוֹד פַּעַם.",
  "The first two layers are back.": "שְׁתֵּי הַשְּׁכָבוֹת הָרִאשׁוֹנוֹת חָזְרוּ.",
  "One last turn of the top, and the cube is solved.": "עוֹד סִיבּוּב אַחֲרוֹן שֶׁל הַשִּׁכְבָה הָעֶלְיוֹנָה, וְהַקּוּבִּיָּה פְּתוּרָה.",
  // the guiding
  'This is your cube.': 'זֹאת הַקּוּבִּיָּה שֶׁלָּכֶם.',
  'This is the cube you chose.': 'זֹאת הַקּוּבִּיָּה שֶׁבְּחַרְתֶּם.',
  'This is the scrambled cube.': 'זֹאת הַקּוּבִּיָּה הַמְּעוּרְבֶּבֶת.',
  'The first layer, the white one, is done already. We start from it.': FIRST + ', כְּבָר גְּמוּרָה. מַתְחִילִים מֵהַשִּׁכְבָה הַזֹּאת.',
  'The cross of the first layer, the white one, is done already. We start from it.': 'הַצְּלָב שֶׁל ' + FIRST + ', כְּבָר גָּמוּר. מַתְחִילִים מֵהַצְּלָב הַזֶּה.',
  'We solve it in six steps, layer by layer.': 'נִפְתּוֹר אוֹתָהּ בְּשִׁישָּׁה שְׁלַבִּים, שִׁכְבָה אַחֲרֵי שִׁכְבָה.',
  'Press Next to start.': 'לַחֲצוּ עַל הַבָּא כְּדֵי לְהַתְחִיל.',
  'You changed the cube. We go on with Step 1.': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. מַמְשִׁיכִים בַּשָּׁלָב הָרִאשׁוֹן.',
  'You changed the cube. Step 1 is done, we go on with Step 2.': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. הַשָּׁלָב הָרִאשׁוֹן גָּמוּר, מַמְשִׁיכִים בַּשָּׁלָב הַשֵּׁנִי.',
  'You changed the cube. Steps 1 and 2 are done, we go on with Step 3.': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. שְׁנֵי הַשְּׁלַבִּים הָרִאשׁוֹנִים גְּמוּרִים, מַמְשִׁיכִים בַּשָּׁלָב הַשְּׁלִישִׁי.',
  'You changed the cube. Steps 1 to 3 are done, we go on with Step 4.': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. שְׁלוֹשֶׁת הַשְּׁלַבִּים הָרִאשׁוֹנִים גְּמוּרִים, מַמְשִׁיכִים בַּשָּׁלָב הָרְבִיעִי.',
  'You changed the cube. Steps 1 to 4 are done, we go on with Step 5.': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. אַרְבַּעַת הַשְּׁלַבִּים הָרִאשׁוֹנִים גְּמוּרִים, מַמְשִׁיכִים בַּשָּׁלָב הַחֲמִישִׁי.',
  'You changed the cube. Steps 1 to 5 are done, we go on with Step 6.': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. חֲמֵשֶׁת הַשְּׁלַבִּים הָרִאשׁוֹנִים גְּמוּרִים, מַמְשִׁיכִים בַּשָּׁלָב הַשִּׁישִּׁי.',
  'You changed the cube. Now it is solved!': 'שִׁינִּיתֶם אֶת הַקּוּבִּיָּה. עַכְשָׁיו הִיא פְּתוּרָה!',
  'Does your cube look like this now?': 'כָּךְ נִרְאֵית הַקּוּבִּיָּה שֶׁלָּכֶם עַכְשָׁיו?',
  'This cube is solved already.': 'הַקּוּבִּיָּה הַזֹּאת כְּבָר פְּתוּרָה.',
  // the steps
  'Step 1: the white cross.': 'שָׁלָב רִאשׁוֹן: הַצְּלָב הַלָּבָן.',
  'Step 2: the white corners.': 'שָׁלָב שֵׁנִי: הַפִּינוֹת הַלְּבָנוֹת.',
  'Step 3: the second layer.': 'שָׁלָב שְׁלִישִׁי: הַ' + SECOND + '.',
  'Now the last layer, the yellow one. Step 4: the yellow cross.': 'וְעַכְשָׁיו ' + LAST + '. שָׁלָב רְבִיעִי: הַצְּלָב הַצָּהוֹב.',
  'Now the side colours of the yellow cross.': 'וְעַכְשָׁיו צִבְעֵי הַצְּדָדִים שֶׁל הַצְּלָב הַצָּהוֹב.',
  'Step 5: the yellow corners go to their places.': 'שָׁלָב חֲמִישִׁי: הַפִּינוֹת הַצְּהוּבּוֹת עוֹבְרוֹת לַמְּקוֹמוֹת שֶׁלָּהֶן.',
  'Step 6: turn the yellow corners.': 'שָׁלָב שִׁישִּׁי: מְסוֹבְבִים אֶת הַפִּינוֹת הַצְּהוּבּוֹת.',
  'The goal: a white cross on top, and each white edge also fits the centre below it.': GOAL + 'צְלָב לָבָן לְמַעְלָה, וְכָל צֶלַע לְבָנָה מַתְאִימָה גַּם לַמֶּרְכָּז שֶׁמִּתַּחְתֶּיהָ.',
  'The goal: the whole first layer, the white one, with one colour in the top row of each face.': GOAL + 'כָּל ' + FIRST + ', עִם צֶבַע אֶחָד בַּשּׁוּרָה הָעֶלְיוֹנָה שֶׁל כָּל פֵּאָה.',
  'The goal: the first two layers. Four edges are missing, the ones with no yellow.': GOAL + TWO + '. חֲסֵרוֹת אַרְבַּע צְלָעוֹת, אֵלֶּה שֶׁאֵין בָּהֶן צָהוֹב.',
  'The goal: a yellow cross on top.': GOAL + 'צְלָב צָהוֹב לְמַעְלָה.',
  'The goal: each edge of the cross also fits the centre below it.': GOAL + 'כָּל צֶלַע שֶׁל הַצְּלָב מַתְאִימָה גַּם לַמֶּרְכָּז שֶׁמִּתַּחְתֶּיהָ.',
  'The goal: each corner is between the centres of its three colours. It may still be turned.': GOAL + 'כָּל פִּינָה נִמְצֵאת בֵּין הַמֶּרְכָּזִים שֶׁל שְׁלוֹשֶׁת הַצְּבָעִים שֶׁלָּהּ. מוּתָּר שֶׁהִיא עוֹד תִּהְיֶה מְסוֹבֶבֶת.',
  'The goal: the cube is solved.': GOAL + 'הַקּוּבִּיָּה פְּתוּרָה.',
  "Grey pieces don't matter yet.": 'הַחֲלָקִים הָאֲפוֹרִים עוֹד לֹא חֲשׁוּבִים.',
  'The white cross is done.': 'הַצְּלָב הַלָּבָן גָּמוּר.',
  'The first layer, the white one, is done.': FIRST + ', גְּמוּרָה.',
  'The first two layers are done.': TWO + ' גְּמוּרוֹת.',
  'The yellow cross is there.': 'יֵשׁ צְלָב צָהוֹב.',
  'The yellow cross is done.': 'הַצְּלָב הַצָּהוֹב גָּמוּר.',
  'All four corners are in their places.': 'כָּל אַרְבַּע הַפִּינוֹת ' + THEIRS + '.',
  'The white cross is done already.': 'הַצְּלָב הַלָּבָן כְּבָר גָּמוּר.',
  'The white corners are done already.': 'הַפִּינוֹת הַלְּבָנוֹת כְּבָר גְּמוּרוֹת.',
  'The second layer is done already.': 'הַ' + SECOND + ' כְּבָר גְּמוּרָה.',
  'The yellow cross is there already.': 'כְּבָר יֵשׁ צְלָב צָהוֹב.',
  'The side colours fit already.': 'צִבְעֵי הַצְּדָדִים כְּבָר מַתְאִימִים.',
  'The corners are in their places already.': 'הַפִּינוֹת כְּבָר ' + THEIRS + '.',
  'The corners are right already.': 'הַפִּינוֹת כְּבָר מְסוּדָּרוֹת.',
  // the whole cube
  'Turn the whole cube, y: like U, so the right face comes to the front.': `סוֹבְבוּ ${ALL}, y: כְּמוֹ U, כָּךְ שֶׁהַפֵּאָה הַיְּמָנִית עוֹבֶרֶת קָדִימָה.`,
  'Turn the whole cube twice, y2: the back face comes to the front.': `סוֹבְבוּ ${ALL} פַּעֲמַיִים, y2: הַפֵּאָה הָאֲחוֹרִית עוֹבֶרֶת קָדִימָה.`,
  "Turn the whole cube the other way, y': the left face comes to the front.": `סוֹבְבוּ ${ALL} לַכִּיוּוּן הַשֵּׁנִי, y': הַפֵּאָה הַשְּׂמָאלִית עוֹבֶרֶת קָדִימָה.`,
  'Turn the whole cube over, x2: yellow comes to the top.': `הִפְכוּ ${ALL}, x2: הַצָּהוֹב עוֹבֵר לְמַעְלָה.`,
  // a piece
  'Its place, highlighted in cyan, is at the top, in front.': 'הַמָּקוֹם שֶׁלָּהּ לְמַעְלָה מִקָּדִימָה, מְסוּמָּן בִּתְכֵלֶת.',
  'Its place, highlighted in cyan, is at the top, in front, on the right.': 'הַמָּקוֹם שֶׁלָּהּ לְמַעְלָה, מִקָּדִימָה מִיָּמִין, מְסוּמָּן בִּתְכֵלֶת.',
  'Good, it is in its place.': 'יוֹפִי, הִיא ' + HER + '.',
  'Small signs: a tick is right, a cross is not right yet, a lock is finished.': 'סִימָנִים קְטַנִּים: וִי, נָכוֹן. אִיקְס, עוֹד לֹא נָכוֹן. מַנְעוּל, גָּמוּר.',
  'Now do the moves.': 'עַכְשָׁיו עֲשׂוּ אֶת הַמַּהֲלָכִים.',
  'You know these moves.': 'אֶת ' + THESE + ' אַתֶּם מַכִּירִים.',
  // step 1
  'It is on top, but not in its place.': 'הִיא לְמַעְלָה, אֲבָל לֹא ' + HER + '.',
  'It is in its place, but turned the wrong way.': 'הִיא ' + HER + ', אֲבָל מְסוֹבֶבֶת לֹא נָכוֹן.',
  'We turn the top until it is on the right.': `מְסוֹבְבִים ${TOP} עַד שֶׁהַצֶּלַע מִיָּמִין.`,
  'Now it goes down: to the front, on the right.': 'עַכְשָׁיו הִיא יוֹרֶדֶת: קָדִימָה, מִיָּמִין.',
  'We take it down and put it in again.': 'מוֹרִידִים אוֹתָהּ וּמַכְנִיסִים אוֹתָהּ מֵחָדָשׁ.',
  'We turn the top back.': `מַחְזִירִים ${TOP}.`,
  'We turn the top back, and the edge is home.': `מַחְזִירִים ${TOP}, וְהַצֶּלַע מַגִּיעָה לַמָּקוֹם.`,
  'We turn the top back. The other white edge comes home.': `מַחְזִירִים ${TOP}. הַצֶּלַע הַלְּבָנָה הַשְּׁנִיָּה חוֹזֶרֶת לַמָּקוֹם.`,
  'We turn the top back. The other white edges come home.': `מַחְזִירִים ${TOP}. שְׁאָר הַצְּלָעוֹת הַלְּבָנוֹת חוֹזְרוֹת לַמָּקוֹם.`,
  'It is in the second layer, in front.': 'הִיא בַּ' + SECOND + ', מִקָּדִימָה.',
  'It is in the second layer, at the back.': 'הִיא בַּ' + SECOND + ', מֵאָחוֹר.',
  'It must be at the front, on the left.': 'הִיא צְרִיכָה לִהְיוֹת מִקָּדִימָה, מִשְּׂמֹאל.',
  'It is at the bottom.': 'הִיא לְמַטָּה.',
  'Turn D until it is right below its place.': 'סוֹבְבוּ D עַד שֶׁהִיא בְּדִיּוּק מִתַּחַת לַמָּקוֹם שֶׁלָּהּ.',
  'White faces down.': 'הַלָּבָן פּוֹנֶה לְמַטָּה.',
  'White faces the front.': 'הַלָּבָן פּוֹנֶה קָדִימָה.',
  'White faces the right.': 'הַלָּבָן פּוֹנֶה יָמִינָה.',
  'White faces the left.': 'הַלָּבָן פּוֹנֶה שְׂמֹאלָה.',
  'White faces the back.': 'הַלָּבָן פּוֹנֶה אֲחוֹרָה.',
  'Its colour fits the front: one turn puts it in.': 'הַצֶּבַע שֶׁלָּהּ מַתְאִים לַפֵּאָה הַקִּדְמִית: סִיבּוּב אֶחָד מַכְנִיס אוֹתָהּ.',
  'We turn the top, so that its place comes to it.': `מְסוֹבְבִים ${TOP}, כְּדֵי שֶׁהַמָּקוֹם שֶׁלָּהּ יָבוֹא אֵלֶיהָ.`,
  'We turn the top twice, so that its place comes to it, at the back.': `מְסוֹבְבִים ${TOP} פַּעֲמַיִים, כְּדֵי שֶׁהַמָּקוֹם שֶׁלָּהּ יָבוֹא אֵלֶיהָ, מֵאָחוֹר.`,
  'Now the edge goes up into its place.': 'עַכְשָׁיו הַצֶּלַע עוֹלָה לַמָּקוֹם שֶׁלָּהּ.',
  'Now the back face, up on the right: the edge goes into its place.': 'עַכְשָׁיו הַפֵּאָה הָאֲחוֹרִית, כְּלַפֵּי מַעְלָה בְּצַד יָמִין: הַצֶּלַע נִכְנֶסֶת לַמָּקוֹם שֶׁלָּהּ.',
  'Now the back face, up on the left: the edge goes into its place.': 'עַכְשָׁיו הַפֵּאָה הָאֲחוֹרִית, כְּלַפֵּי מַעְלָה בְּצַד שְׂמֹאל: הַצֶּלַע נִכְנֶסֶת לַמָּקוֹם שֶׁלָּהּ.',
  'Half a turn of the front takes it straight up.': 'חֲצִי סִיבּוּב שֶׁל הַפֵּאָה הַקִּדְמִית מַעֲלֶה אוֹתָהּ יָשָׁר לַמָּקוֹם.',
  'One turn takes it to the second layer, on the right.': 'סִיבּוּב אֶחָד מֵבִיא אוֹתָהּ לַ' + SECOND + ', מִיָּמִין.',
  'This is a case that you know.': 'אֶת הַמִּקְרֶה הַזֶּה אַתֶּם מַכִּירִים.',
  // step 2
  'First we take it down to the bottom.': 'קוֹדֶם מוֹרִידִים אוֹתָהּ לְמַטָּה.',
  "These moves turn it, so that white doesn't face down.": THESE + ' מְסוֹבְבִים אוֹתָהּ, כָּךְ שֶׁהַלָּבָן לֹא פּוֹנֶה לְמַטָּה.',
  // step 3
  'We look for an edge on top with no yellow.': 'מְחַפְּשִׂים לְמַעְלָה צֶלַע בְּלִי צָהוֹב.',
  'Turn U until it is above that centre.': 'סוֹבְבוּ U עַד שֶׁהִיא מֵעַל הַמֶּרְכָּז הַזֶּה.',
  'Its top colour fits the right centre: it goes down to the right.': 'הַצֶּבַע הָעֶלְיוֹן שֶׁלָּהּ מַתְאִים לַמֶּרְכָּז הַיְּמָנִי: הִיא יוֹרֶדֶת יָמִינָה.',
  'Its top colour fits the left centre: it goes down to the left.': 'הַצֶּבַע הָעֶלְיוֹן שֶׁלָּהּ מַתְאִים לַמֶּרְכָּז הַשְּׂמָאלִי: הִיא יוֹרֶדֶת שְׂמֹאלָה.',
  'Every edge on top has yellow. So one is stuck in a wrong place.': 'לְכָל הַצְּלָעוֹת לְמַעְלָה יֵשׁ צָהוֹב. אָז אַחַת תְּקוּעָה בְּמָקוֹם לֹא נָכוֹן.',
  'It must be at the front, on the right.': 'הִיא צְרִיכָה לִהְיוֹת מִקָּדִימָה, מִיָּמִין.',
  'These moves lift it to the top.': THESE + ' מַעֲלִים אוֹתָהּ לְמַעְלָה.',
  // step 4
  'Look only at the four edges on top. How many show yellow?': 'הִסְתַּכְּלוּ רַק עַל אַרְבַּע הַצְּלָעוֹת לְמַעְלָה. בְּכַמָּה מֵהֶן הַצָּהוֹב לְמַעְלָה?',
  'None: only a dot.': 'בְּאַף אַחַת: רַק נְקוּדָּה.',
  'Two, next to each other: an L.': 'בִּשְׁתַּיִים, זוֹ לְיַד זוֹ: צוּרַת L.',
  'Two, opposite each other: a line.': 'בִּשְׁתַּיִים, זוֹ מוּל זוֹ: קַו.',
  'Turn U until the L is at the left and at the back.': 'סוֹבְבוּ U עַד שֶׁצּוּרַת L נִמְצֵאת מִשְּׂמֹאל וּמֵאָחוֹר.',
  'Turn U, so that the line goes from left to right.': 'סוֹבְבוּ U, כָּךְ שֶׁהַקַּו עוֹבֵר מִשְּׂמֹאל לְיָמִין.',
  'The same moves make a line of the dot.': 'אוֹתָם מַהֲלָכִים הוֹפְכִים אֶת הַנְּקוּדָּה לְקַו.',
  'The same moves make an L of the line.': 'אוֹתָם מַהֲלָכִים הוֹפְכִים אֶת הַקַּו לְצוּרַת L.',
  'The same moves make the cross of the L.': 'אוֹתָם מַהֲלָכִים הוֹפְכִים אֶת צוּרַת L לִצְלָב.',
  'These moves make a line of the dot.': THESE + ' הוֹפְכִים אֶת הַנְּקוּדָּה לְקַו.',
  'These moves make an L of the line.': THESE + ' הוֹפְכִים אֶת הַקַּו לְצוּרַת L.',
  'These moves make the cross of the L.': THESE + ' הוֹפְכִים אֶת צוּרַת L לִצְלָב.',
  'These moves make the cross.': THESE + ' יוֹצְרִים אֶת הַצְּלָב.',
  'Turn U until the right edge fits the right centre.': 'סוֹבְבוּ U עַד שֶׁהַצֶּלַע הַיְּמָנִית מַתְאִימָה לַמֶּרְכָּז הַיְּמָנִי.',
  'The edge for the back, highlighted in pink, is on the left.': `הַצֶּלַע שֶׁל הַפֵּאָה הָאֲחוֹרִית נִמְצֵאת מִשְּׂמֹאל, ${PINK}.`,
  'The edge for the back, highlighted in pink, is in front.': `הַצֶּלַע שֶׁל הַפֵּאָה הָאֲחוֹרִית נִמְצֵאת מִקָּדִימָה, ${PINK}.`,
  'The right and the back fit. The left and the front must be swapped.': 'הַיְּמָנִית וְהָאֲחוֹרִית מַתְאִימוֹת. צָרִיךְ לְהַחְלִיף בֵּין הַשְּׂמָאלִית לַקִּדְמִית.',
  'This is the swap: the left and the front edge change places.': 'זֹאת הַהַחְלָפָה: הַצֶּלַע הַשְּׂמָאלִית וְהַצֶּלַע הַקִּדְמִית מִתְחַלְּפוֹת.',
  'It is the same swap: the left and the front edge change places.': 'זֹאת אוֹתָהּ הַחְלָפָה: הַצֶּלַע הַשְּׂמָאלִית וְהַצֶּלַע הַקִּדְמִית מִתְחַלְּפוֹת.',
  'We turn the top, so that the two edges are in front and on the left.': `מְסוֹבְבִים ${TOP}, כְּדֵי שֶׁשְּׁתֵּי הַצְּלָעוֹת יִהְיוּ מִקָּדִימָה וּמִשְּׂמֹאל.`,
  'Turn U back.': 'מַחְזִירִים אֶת U.',
  // step 5
  'The corner highlighted in pink is already in its place, between the centres of its three colours.': `פִּינָה אַחַת ${HER}, בֵּין הַמֶּרְכָּזִים שֶׁל שְׁלוֹשֶׁת הַצְּבָעִים שֶׁלָּהּ, ${PINK}.`,
  'No corner is in its place. We do the moves once, then one is.': `אַף פִּינָה לֹא ${HER}. עוֹשִׂים אֶת הַמַּהֲלָכִים פַּעַם אַחַת, וְאָז אַחַת תִּהְיֶה בַּמָּקוֹם.`,
  'It must be at the front, on the right. There it stays.': 'הִיא צְרִיכָה לִהְיוֹת מִקָּדִימָה, מִיָּמִין. שָׁם הִיא נִשְׁאֶרֶת.',
  'The moves take the other three corners one place further.': 'הַמַּהֲלָכִים מְקַדְּמִים אֶת שָׁלוֹשׁ הַפִּינוֹת הָאֲחֵרוֹת מָקוֹם אֶחָד.',
  'They are not in their places yet. The same moves once more.': `הֵן עוֹד לֹא ${THEIRS}. אוֹתָם מַהֲלָכִים עוֹד פַּעַם.`,
  // step 6
  'While we do this, the first two layers look broken. Keep going: they come back at the end.': 'בַּדֶּרֶךְ, ' + TWO + ' נִרְאוֹת מְקוּלְקָלוֹת. הַמְשִׁיכוּ: הֵן חוֹזְרוֹת בַּסּוֹף.',
  "Turn U' until a corner without yellow on top is at the front, on the right.": "סוֹבְבוּ U' עַד שֶׁפִּינָה בְּלִי צָהוֹב לְמַעְלָה נִמְצֵאת מִקָּדִימָה, מִיָּמִין.",
  "Yellow is on top now. Turn U' to bring the next corner.": "הַצָּהוֹב עַכְשָׁיו לְמַעְלָה. סוֹבְבוּ U' כְּדֵי לְהָבִיא אֶת הַפִּינָה הַבָּאָה.",
  'Yellow is on the right. Do the four moves two times.': 'הַצָּהוֹב מִיָּמִין. עֲשׂוּ אֶת אַרְבַּעַת הַמַּהֲלָכִים פַּעֲמַיִים.',
  'Yellow is in front. Do the four moves four times.': 'הַצָּהוֹב מִקָּדִימָה. עֲשׂוּ אֶת אַרְבַּעַת הַמַּהֲלָכִים אַרְבַּע פְּעָמִים.',
  'Every corner shows yellow on top. Turn U until the faces fit.': 'בְּכָל הַפִּינוֹת הַצָּהוֹב לְמַעְלָה. סוֹבְבוּ U עַד שֶׁהַפֵּאוֹת מַתְאִימוֹת.',
  'The cube is solved. Well done!': 'הַקּוּבִּיָּה פְּתוּרָה. כָּל הַכָּבוֹד!',
  'The guide has no answer for this cube.': 'לַמַּדְרִיךְ אֵין תְּשׁוּבָה לַקּוּבִּיָּה הַזֹּאת.',
};
// the sentences with a number in them; those with colours: he() below
for (const [en, one, many] of [['white edge', 'צֶלַע לְבָנָה', 'צְלָעוֹת לְבָנוֹת'], ['white corner', 'פִּינָה לְבָנָה', 'פִּינוֹת לְבָנוֹת'], ['middle edge', 'צֶלַע אֶמְצָעִית', 'צְלָעוֹת אֶמְצָעִיּוֹת']]) {
  HE[`One ${en} is in its place already.`] = `${one} אַחַת כְּבָר ${HER}.`;
  HE[`Two ${en}s are in their places already.`] = `שְׁתֵּי ${many} כְּבָר ${THEIRS}.`;
  HE[`Three ${en}s are in their places already.`] = `שָׁלוֹשׁ ${many} כְּבָר ${THEIRS}.`;
}
for (const l of 'UDFBRL') for (const t of ['', "'", '2']) HE[`${l + t}.`] = `${l + t}.`;

// Another start colour (colours.js): the sentence of white and yellow with the other colours in it, he, she or many as there
const MANY = { white: 'לְבָנוֹת', yellow: 'צְהוּבּוֹת', blue: 'כְּחוּלּוֹת', red: 'אֲדוּמּוֹת', green: 'יְרוּקּוֹת', orange: 'כְּתוּמּוֹת' }, BEFORE = { '': '', 'ה': 'הַ', 'שה': 'שֶׁהַ', 'וה': 'וְהַ', 'ל': 'לְ' };
const bald = t => t.replace(/[\u0591-\u05c7]/g, ''), FORM = Object.fromEntries(Object.keys(HE_M).flatMap(c => [[bald(HE_M[c]), c, HE_M], [bald(HE_F[c]), c, HE_F], [bald(MANY[c]), c, MANY]].map(([w, ...f]) => [w, f])));
const other = (t, change) => t.replace(/[\u0591-\u05ea]+/g, w => { const b = bald(w), m = FORM[b] ? [b, '', b] : /^(ה|שה|וה|ל)?(.+)$/.exec(b), f = m && FORM[m[2]]; return f ? BEFORE[m[1] || ''] + (f[1] === HE_F ? bare(change[f[0]]) : f[1][change[f[0]]]) : w; });
const LETTERS = Object.fromEntries(Object.entries(NAMES).map(([k, v]) => [v, k])), COL = '(white|yellow|blue|red|green|orange)';
const LIKE = [
  [`Now the ${COL} and ${COL} edge, highlighted in pink.`, (a, b) => `עַכְשָׁיו הַצֶּלַע ${the(a)}-${bare(b)}, ${PINK}.`],
  [`Now the ${COL}, ${COL} and ${COL} corner, highlighted in pink.`, (a, b, c) => `עַכְשָׁיו הַפִּינָה שֶׁל ${HE_M[a]}, ${HE_M[b]} ${and(c)}, ${PINK}.`],
  [`The ${COL} face is on top, the ${COL} face is in front.`, (a, b) => `הַפֵּאָה ${the(a)} לְמַעְלָה, וְהַפֵּאָה ${the(b)} מִקָּדִימָה.`],
  [`Its side colour is ${COL}: the ${COL} centre must be in front.`, c => `צֶבַע הַצַּד שֶׁלָּהּ ${HE_M[c]}: הַמֶּרְכָּז ${THE_M[c]} צָרִיךְ לִהְיוֹת מִקָּדִימָה.`],
  [`From now on, don't turn the whole cube. The ${COL} face stays in front.`, c => `מֵעַכְשָׁיו לֹא מְסוֹבְבִים ${ALL}. הַפֵּאָה ${the(c)} נִשְׁאֶרֶת מִקָּדִימָה.`],
].map(([t, make]) => [new RegExp(`^${t.replace(/\./g, '\\.')}$`), make]);
/** The Hebrew of a sentence, with all its points; undefined: there is none. */
export function he(t) {
  if (HE[t]) return HE[t];
  for (const [like, make] of LIKE) { const m = like.exec(t); if (m) return make(...m.slice(1)); }
  for (const base of ORDER.slice(1)) {
    const { to, back } = table(base), en = t.replace(new RegExp(`\\b${COL}\\b`, 'gi'), w => { const n = NAMES[to[LETTERS[w.toLowerCase()]]]; return w[0] < 'a' ? n[0].toUpperCase() + n.slice(1) : n; });
    if (HE[en]) return other(HE[en], Object.fromEntries(Object.keys(to).map(c => [NAMES[c], NAMES[back[c]]])));
  }
}

const POINTS = /[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]/g, MOVE = /(?<![A-Za-z])[UDFBRLxy](?:['2](?![A-Za-z0-9]))?/g;
/** The subtitle: without points; a move stays left to right (U', not 'U). */
export const shown = t => t.replace(POINTS, '').replace(/קוביה/g, 'קובייה').replace(/השניה/g, 'השנייה').replace(MOVE, m => `\u2066${m}\u2069`);
const LETTER = { U: 'יוּ', D: 'דִי', F: 'אֶף', B: 'בִּי', L: 'אֶל', R: 'אָר', x: 'אֶקס', y: 'וואי' }, AFTER = { "'": ' גֵרֵש', 2: ' שתיים' };
/** What the voice gets: only these points. All of them sound awful in this voice, a few are the best (Boaz, 2026-12-25). Each is on a word that can be read in
 *  two ways: he or she (פונה), or another word (עשו: do, not Esau). */
const ONLY = { 'פונה': 'פונֶה', 'עולה': 'עולָה', 'מעלה': 'מעלֶה', 'שלה': 'שלָהּ', 'אותה': 'אותָהּ', 'אליה': 'אליהָ', 'הפכו': 'הִפכו', 'סובבו': 'סובְבו', 'עשו': 'עֲשו', 'צלע': 'צֶלע', 'צבע': 'צֶבע', 'קו': 'קַו', 'שם': 'שָם', 'אלה': 'אֵלה', 'מהן': 'מֵהן', 'מחדש': 'מֵחדש', 'מכניס': 'מַכניס' };
/** As it is spoken: moves in Hebrew words, and only the points of ONLY. */
export function spoken(t) {
  const plain = t.replace(POINTS, '').replace(/קוביה/g, 'קובייה').replace(/השניה/g, 'השנייה');
  return plain.replace(/(?<!כלפי )(?<![א-ת])(וה|ש?ה|ו|ל)?([א-ת]+)/g, (w, a = '', b) => (w === 'למעלה' || w === 'האלה' ? w : ONLY[w] || (ONLY[b] ? a + ONLY[b] : w))).replace(/-/g, ' ').replace(MOVE, m => LETTER[m[0]] + (AFTER[m[1]] || ''));
}
