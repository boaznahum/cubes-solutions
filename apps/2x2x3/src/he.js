// The Hebrew of every sentence (SAY in guide.js). The code keeps its English sentences; they are turned into Hebrew only when they are shown or spoken.
// Written with vowel points, so that masculine and feminine are plain to whoever changes a text. The subtitle has none, and the voice gets only a few: ONLY below. Words as in the 3x3 app: corner פינה, face פאה, layer שכבה, move מהלך. The reader is addressed in the plural.
const HE_M = { white: 'לָבָן', yellow: 'צָהוֹב', blue: 'כָּחוֹל', red: 'אָדוֹם', green: 'יָרוֹק', orange: 'כָּתוֹם' };            // the colour: he
const and = c => 'וְ' + HE_M[c].replace(/^(כ\u05b8)\u05bc/, '$1');
const PINK = 'מְסוּמֶּנֶת בְּוָורוֹד', THEY = 'מְסוּמָּנוֹת בְּוָורוֹד', HER = 'בַּמָּקוֹם שֶׁלָּהּ', THEIRS = 'בַּמְּקוֹמוֹת שֶׁלָּהֶן', GOAL = 'הַמַּטָּרָה: ', THESE = 'הַמַּהֲלָכִים הָאֵלֶּה', ALL = 'אֶת כָּל הַקּוּבִּיָּה';

// the names of the layers, as in guide.js: the role first, then the colour
const FIRST = 'הַשִּׁכְבָה הָרִאשׁוֹנָה, הַלְּבָנָה', LAST = 'הַשִּׁכְבָה הָאַחֲרוֹנָה, הַצְּהוּבָּה';

export const HE = {
  'This is your cube.': 'זֹאת הַקּוּבִּיָּה שֶׁלָּכֶם.',
  'This is the cube you chose.': 'זֹאת הַקּוּבִּיָּה שֶׁבְּחַרְתֶּם.',
  'This is the scrambled cube.': 'זֹאת הַקּוּבִּיָּה הַמְּעוּרְבֶּבֶת.',
  'The first layer, the white one, is done already. We start from it.': FIRST + ', כְּבָר גְּמוּרָה. מַתְחִילִים מֵהַשִּׁכְבָה הַזֹּאת.',
  'Press Next to start.': 'לַחֲצוּ עַל הַבָּא כְּדֵי לְהַתְחִיל.',
  'This cube is solved already.': 'הַקּוּבִּיָּה הַזֹּאת כְּבָר פְּתוּרָה.',
  'Hold it like the one on the screen.': 'הַחְזִיקוּ אוֹתָהּ כְּמוֹ זֹאת שֶׁעַל הַמָּסָךְ.',
  'We solve it in three steps.': 'נִפְתּוֹר אוֹתָהּ בִּשְׁלוֹשָׁה שְׁלַבִּים.',
  // the steps
  'Step 1: the first layer, the white one.': 'שָׁלָב רִאשׁוֹן: ' + FIRST + '.',
  'Now the last layer, the yellow one. Step 2: the yellow corners go to their places.': 'וְעַכְשָׁיו ' + LAST + '. שָׁלָב שֵׁנִי: הַפִּינוֹת הַצְּהוּבּוֹת עוֹבְרוֹת לַמְּקוֹמוֹת שֶׁלָּהֶן.',
  'Step 3: turn the yellow corners.': 'שָׁלָב שְׁלִישִׁי: מְסוֹבְבִים אֶת הַפִּינוֹת הַצְּהוּבּוֹת.',
  'The goal: every yellow corner in its place. It may still be turned the wrong way.': GOAL + 'כָּל פִּינָה צְהוּבָּה ' + HER + '. הִיא עוֹד יְכוֹלָה לִהְיוֹת מְסוֹבֶבֶת לֹא נָכוֹן.',
  'The first layer, the white one, is done already.': FIRST + ', כְּבָר גְּמוּרָה.',
  'The goal: the whole first layer, the white one, with one colour in the top row of each face.': GOAL + 'כָּל ' + FIRST + ', עִם צֶבַע אֶחָד בַּשּׁוּרָה הָעֶלְיוֹנָה שֶׁל כָּל פֵּאָה.',
  'The goal: the cube is solved.': GOAL + 'הַקּוּבִּיָּה פְּתוּרָה.',
  "Grey pieces don't matter yet.": 'הַחֲלָקִים הָאֲפוֹרִים עוֹד לֹא חֲשׁוּבִים.',
  'The first layer, the white one, is done.': FIRST + ', גְּמוּרָה.',
  'All four corners are in their places.': 'כָּל אַרְבַּע הַפִּינוֹת ' + THEIRS + '.',
  'The corners are in their places already.': 'הַפִּינוֹת כְּבָר ' + THEIRS + '.',
  'The corners are right already.': 'הַפִּינוֹת כְּבָר מְסוּדָּרוֹת.',
  // the whole cube
  'Turn the whole cube, y: like U, so the right face comes to the front.': `סוֹבְבוּ ${ALL}, y: כְּמוֹ U, כָּךְ שֶׁהַפֵּאָה הַיְּמָנִית עוֹבֶרֶת קָדִימָה.`,
  'Turn the whole cube twice, y2: the back face comes to the front.': `סוֹבְבוּ ${ALL} פַּעֲמַיִים, y2: הַפֵּאָה הָאֲחוֹרִית עוֹבֶרֶת קָדִימָה.`,
  "Turn the whole cube the other way, y': the left face comes to the front.": `סוֹבְבוּ ${ALL} לַכִּיוּוּן הַשֵּׁנִי, y': הַפֵּאָה הַשְּׂמָאלִית עוֹבֶרֶת קָדִימָה.`,
  'Turn the whole cube over, x2: yellow comes to the top.': `הִפְכוּ ${ALL}, x2: הַצָּהוֹב עוֹבֵר לְמַעְלָה.`,
  'Turn the whole cube, x: like R, so the front face comes to the top.': `סוֹבְבוּ ${ALL}, x: כְּמוֹ R, כָּךְ שֶׁהַפֵּאָה הַקִּדְמִית עוֹבֶרֶת לְמַעְלָה.`,
  "Turn the whole cube the other way, x': the back face comes to the top.": `סוֹבְבוּ ${ALL} לַכִּיוּוּן הַשֵּׁנִי, x': הַפֵּאָה הָאֲחוֹרִית עוֹבֶרֶת לְמַעְלָה.`,
  'Turn the whole cube over, x2: the bottom face comes to the top.': `הִפְכוּ ${ALL}, x2: הַפֵּאָה הַתַּחְתּוֹנָה עוֹבֶרֶת לְמַעְלָה.`,
  'Turn the whole cube, z: like F, so the left face comes to the top.': `סוֹבְבוּ ${ALL}, z: כְּמוֹ F, כָּךְ שֶׁהַפֵּאָה הַשְּׂמָאלִית עוֹבֶרֶת לְמַעְלָה.`,
  "Turn the whole cube the other way, z': the right face comes to the top.": `סוֹבְבוּ ${ALL} לַכִּיוּוּן הַשֵּׁנִי, z': הַפֵּאָה הַיְּמָנִית עוֹבֶרֶת לְמַעְלָה.`,
  // step 1a: the first corner
  'Any corner with white can be the first one.': 'כָּל פִּינָה עִם לָבָן יְכוֹלָה לִהְיוֹת הָרִאשׁוֹנָה.',
  'We take this one, highlighted in pink.': `נִיקַּח אֶת הַפִּינָה הַזֹּאת, ${PINK}.`,
  'We start with these two, highlighted in pink, because they fit already.': `נַתְחִיל עִם שְׁתֵּי הַפִּינוֹת הָאֵלֶּה, כִּי הֵן כְּבָר מַתְאִימוֹת זוֹ לָזוֹ. הֵן ${THEY}.`,
  'We start with these three, highlighted in pink, because they fit already.': `נַתְחִיל עִם שָׁלוֹשׁ הַפִּינוֹת הָאֵלֶּה, כִּי הֵן כְּבָר מַתְאִימוֹת זוֹ לָזוֹ. הֵן ${THEY}.`,
  'White on top, and the corner at the front, on the left. It is done, without a turn.': 'הַלָּבָן לְמַעְלָה, וְהַפִּינָה מִקָּדִימָה, מִשְּׂמֹאל. הִיא גְּמוּרָה, בְּלִי אַף סִיבּוּב.',
  'White on top, and the first of them at the front, on the left.': 'הַלָּבָן לְמַעְלָה, וְהָרִאשׁוֹנָה מֵהֶן מִקָּדִימָה, מִשְּׂמֹאל.',
  'The two in front fit: they have the same colour there.': 'הַשְּׁתַּיִים שֶׁמִּקָּדִימָה מַתְאִימוֹת: יֵשׁ לָהֶן שָׁם אוֹתוֹ צֶבַע.',
  // step 1b: the next corner
  'Its place, highlighted in cyan, is at the top, in front, on the right.': 'הַמָּקוֹם שֶׁלָּהּ לְמַעְלָה, מִקָּדִימָה מִיָּמִין, מְסוּמָּן בִּתְכֵלֶת.',
  'Good, it is in its place.': 'יוֹפִי, הִיא ' + HER + '.',
  'Small signs: a tick is right, a cross is not right yet, a lock is finished.': 'סִימָנִים קְטַנִּים: וִי, נָכוֹן. אִיקְס, עוֹד לֹא נָכוֹן. מַנְעוּל, גָּמוּר.',
  'Now do the moves.': 'עַכְשָׁיו עֲשׂוּ אֶת הַמַּהֲלָכִים.',
  'You know these moves.': 'אֶת ' + THESE + ' אַתֶּם מַכִּירִים.',
  'It is on top, but not in its place.': 'הִיא לְמַעְלָה, אֲבָל לֹא ' + HER + '.',
  'It is in its place, but turned the wrong way.': 'הִיא ' + HER + ', אֲבָל מְסוֹבֶבֶת לֹא נָכוֹן.',
  'It must be at the front, on the right.': 'הִיא צְרִיכָה לִהְיוֹת מִקָּדִימָה, מִיָּמִין.',
  'First we take it down to the bottom.': 'קוֹדֶם מוֹרִידִים אוֹתָהּ לְמַטָּה.',
  'It is at the bottom.': 'הִיא לְמַטָּה.',
  'Turn D until it is right below its place.': 'סוֹבְבוּ D עַד שֶׁהִיא בְּדִיּוּק מִתַּחַת לַמָּקוֹם שֶׁלָּהּ.',
  'White faces down.': 'הַלָּבָן פּוֹנֶה לְמַטָּה.',
  'White faces the front.': 'הַלָּבָן פּוֹנֶה קָדִימָה.',
  'White faces the right.': 'הַלָּבָן פּוֹנֶה יָמִינָה.',
  "These moves turn it, so that white doesn't face down.": THESE + ' מְסוֹבְבִים אוֹתָהּ, כָּךְ שֶׁהַלָּבָן לֹא פּוֹנֶה לְמַטָּה.',
  'It is there already: white on top, and the two front stickers match.': 'הִיא כְּבָר שָׁם: הַלָּבָן לְמַעְלָה, וּשְׁתֵּי הַמַּדְבֵּקוֹת מִקָּדִימָה מַתְאִימוֹת.',
  'It goes to the left, and the next one comes beside it.': 'הִיא עוֹבֶרֶת שְׂמֹאלָה, וְהַבָּאָה תַּגִּיעַ לְיָדָהּ.',
  'Now a corner that is done must be at the front, on the left, with the open place beside it.': 'עַכְשָׁיו פִּינָה גְּמוּרָה צְרִיכָה לִהְיוֹת מִקָּדִימָה, מִשְּׂמֹאל, וְהַמָּקוֹם הַפָּנוּי לְיָדָהּ.',
  // step 2
  'Is a corner in its place? Compare it with the corner right below it.': `הַאִם פִּינָה ${HER}? הַשְׁווּ אוֹתָהּ לַפִּינָה שֶׁבְּדִיּוּק מִתַּחְתֶּיהָ.`,
  'The same two colours: it is in its place.': `אוֹתָם שְׁנֵי צְבָעִים: הִיא ${HER}.`,
  'Not the same two colours: it is not in its place.': `לֹא אוֹתָם שְׁנֵי צְבָעִים: הִיא לֹא ${HER}.`,
  'We look at the others like that too.': 'גַּם אֶת הָאֲחֵרוֹת בּוֹדְקִים כָּכָה.',
  'No corner is in its place: turn on.': `אַף פִּינָה לֹא ${HER}: מַמְשִׁיכִים לְסוֹבֵב.`,
  'The two corners highlighted in pink are in their places, side by side, and the other two are swapped.': `שְׁתֵּי פִּינוֹת, זוֹ לְיַד זוֹ, ${THEIRS}, ${THEY}. שְׁתֵּי הָאֲחֵרוֹת הִתְחַלְּפוּ בֵּינֵיהֶן.`,
  'The two corners highlighted in pink are in their places, across from each other, and the other two are swapped.': `שְׁתֵּי פִּינוֹת, זוֹ מוּל זוֹ בַּאֲלַכְסוֹן, ${THEIRS}, ${THEY}. שְׁתֵּי הָאֲחֵרוֹת הִתְחַלְּפוּ בֵּינֵיהֶן.`,
  'One corner is in its place. We need two side by side, so turn on.': `פִּינָה אַחַת ${HER}. צָרִיךְ שְׁתַּיִים, זוֹ לְיַד זוֹ, אָז מַמְשִׁיכִים לְסוֹבֵב.`,
  'This is called parity.': 'לָזֶה קוֹרְאִים פָּרִיטִי.',
  'A 3x3 never shows it alone: there, edges are swapped too.': 'בְּשָׁלוֹשׁ עַל שָׁלוֹשׁ זֶה אַף פַּעַם לֹא קוֹרֶה לְבַד: שָׁם גַּם צְלָעוֹת מִתְחַלְּפוֹת.',
  'Hold them at the back. The two swapped ones are in front.': 'הַחְזִיקוּ אוֹתָן מֵאָחוֹר. הַשְּׁתַּיִים שֶׁהִתְחַלְּפוּ נִמְצָאוֹת מִקָּדִימָה.',
  'Parity needs no new sequence.': 'לְפָּרִיטִי לֹא צָרִיךְ רֶצֶף חָדָשׁ.',
  "Do the three-corner cycle, then U2, then the same cycle again, and U' at the end.": "עוֹשִׂים אֶת הַמַּהֲלָכִים שֶׁמַּעֲבִירִים שָׁלוֹשׁ פִּינוֹת, אַחַר כָּךְ U2, שׁוּב אוֹתָם מַהֲלָכִים, וּבַסּוֹף U'.",
  'You use the same cycle next, when none of the three is in its place.': `בְּאוֹתָם מַהֲלָכִים מִשְׁתַּמְּשִׁים גַּם בַּהֶמְשֵׁךְ, כְּשֶׁאַף אַחַת מֵהַשָּׁלוֹשׁ לֹא ${HER}.`,
  'And if you know our 3x3 guide, you know it already. So there is nothing new to memorize.': 'וְאִם אַתֶּם מַכִּירִים אֶת הַמַּדְרִיךְ שֶׁלָּנוּ לְשָׁלוֹשׁ עַל שָׁלוֹשׁ, אַתֶּם כְּבָר מַכִּירִים אוֹתָם. אָז אֵין שׁוּם דָּבָר חָדָשׁ לִזְכּוֹר.',
  'Now the top.': 'עַכְשָׁיו הַשִּׁכְבָה הָעֶלְיוֹנָה.',
  'And the top once more.': 'וְשׁוּב הַשִּׁכְבָה הָעֶלְיוֹנָה.',
  'The moves swap the two in front, and nothing else.': 'הַמַּהֲלָכִים מַחְלִיפִים בֵּין הַשְּׁתַּיִים שֶׁמִּקָּדִימָה, וְשׁוּם דָּבָר אַחֵר לֹא מִשְׁתַּנֶּה.',
  'We do the moves once, from any side, and then count again.': 'עוֹשִׂים אֶת הַמַּהֲלָכִים פַּעַם אַחַת, מִכָּל צַד שֶׁרוֹצִים, וְאָז סוֹפְרִים שׁוּב.',
  'It must be at the front, on the right. There it stays.': 'הִיא צְרִיכָה לִהְיוֹת מִקָּדִימָה, מִיָּמִין. שָׁם הִיא נִשְׁאֶרֶת.',
  'No corner is in its place.': `אַף פִּינָה לֹא ${HER}.`,
  'Turn the top until a corner is in its place.': `סוֹבְבוּ אֶת הַשִּׁכְבָה הָעֶלְיוֹנָה עַד שֶׁפִּינָה ${HER}.`,
  'We need only one corner in its place.': `מַסְפִּיקָה פִּינָה אַחַת ${HER}.`,
  "From now on, until Step 3, don't turn the whole cube.": `מֵעַכְשָׁיו וְעַד שָׁלָב שָׁלוֹשׁ לֹא מְסוֹבְבִים ${ALL}.`,
  'Now count the other three.': 'עַכְשָׁיו סוֹפְרִים אֶת שָׁלוֹשׁ הָאֲחֵרוֹת.',
  'Count the other three again.': 'סוֹפְרִים שׁוּב אֶת שָׁלוֹשׁ הָאֲחֵרוֹת.',
  'None of them is in its place.': `אַף אַחַת מֵהֶן לֹא ${HER}.`,
  'Only the one highlighted in pink is in its place, and the other two are swapped.': `רַק אַחַת מֵהֶן ${HER}, ${PINK}. שְׁתֵּי הָאֲחֵרוֹת הִתְחַלְּפוּ בֵּינֵיהֶן.`,
  "It doesn't matter which corner is in its place: the moves swap the two on the left.": 'לֹא מְשַׁנֶּה אֵיזוֹ פִּינָה בַּמָּקוֹם שֶׁלָּהּ: הַמַּהֲלָכִים מַחְלִיפִים בֵּין הַשְּׁתַּיִים שֶׁמִּשְּׂמֹאל.',
  'The moves take the other three corners one place further.': 'הַמַּהֲלָכִים מְקַדְּמִים אֶת שָׁלוֹשׁ הַפִּינוֹת הָאֲחֵרוֹת מָקוֹם אֶחָד.',
  'They are not in their places yet. The same moves once more.': `הֵן עוֹד לֹא ${THEIRS}. אוֹתָם מַהֲלָכִים עוֹד פַּעַם.`,
  // step 3
  "From now on, don't turn the whole cube. The same face stays in front until the end.": `מֵעַכְשָׁיו לֹא מְסוֹבְבִים ${ALL}. אוֹתָהּ פֵּאָה נִשְׁאֶרֶת מִקָּדִימָה עַד הַסּוֹף.`,
  'While we do this, the first layer, the white one, looks broken. Keep going: it comes back at the end.': 'בַּדֶּרֶךְ, ' + FIRST + ', נִרְאֵית מְקוּלְקֶלֶת. הַמְשִׁיכוּ: הִיא חוֹזֶרֶת בַּסּוֹף.',
  "Turn U' until a corner without yellow on top is at the front, on the right.": "סוֹבְבוּ U' עַד שֶׁפִּינָה בְּלִי צָהוֹב לְמַעְלָה נִמְצֵאת מִקָּדִימָה, מִיָּמִין.",
  "Yellow is on top now. Turn U' to bring the next corner.": "הַצָּהוֹב עַכְשָׁיו לְמַעְלָה. סוֹבְבוּ U' כְּדֵי לְהָבִיא אֶת הַפִּינָה הַבָּאָה.",
  'Yellow is on the right. Do the four moves two times.': 'הַצָּהוֹב מִיָּמִין. עֲשׂוּ אֶת אַרְבַּעַת הַמַּהֲלָכִים פַּעֲמַיִים.',
  'Yellow is in front. Do the four moves four times.': 'הַצָּהוֹב מִקָּדִימָה. עֲשׂוּ אֶת אַרְבַּעַת הַמַּהֲלָכִים אַרְבַּע פְּעָמִים.',
  'The cube is solved. Well done!': 'הַקּוּבִּיָּה פְּתוּרָה. כָּל הַכָּבוֹד!',
  'The guide has no answer for this cube.': 'לַמַּדְרִיךְ אֵין תְּשׁוּבָה לַקּוּבִּיָּה הַזֹּאת.',
  'Every corner shows yellow on top. Turn U until the sides match.': 'בְּכָל הַפִּינוֹת הַצָּהוֹב לְמַעְלָה. סוֹבְבוּ U עַד שֶׁהַצְּדָדִים מַתְאִימִים.',
  // the lessons of the Tutorial (lesson.js); most are those of the 3x3 app, word for word
  'This is the solved cube. It has eight corners, and nothing else.': 'זֹאת הַקּוּבִּיָּה הַפְּתוּרָה. יֵשׁ בָּהּ שְׁמוֹנֶה פִּינוֹת, וְשׁוּם דָּבָר אַחֵר.',
  'A corner, highlighted in pink, has three colours.': 'לַפִּינָה, שֶׁמְּסוּמֶּנֶת בְּוָורוֹד, יֵשׁ שְׁלוֹשָׁה צְבָעִים.',
  'A turn moves the whole piece. Its colours always stay together.': 'סִיבּוּב מֵזִיז אֶת כָּל הַחֵלֶק. הַצְּבָעִים שֶׁלּוֹ תָּמִיד נִשְׁאָרִים יַחַד.',
  'It has no centres. So we compare a corner with the one beside it, or with the one below it.': 'אֵין לָהּ מֶרְכָּזִים. לָכֵן מַשְׁוִוים פִּינָה עִם הַפִּינָה שֶׁלְּיָדָהּ, אוֹ עִם הַפִּינָה שֶׁמִּתַּחְתֶּיהָ.',
  'First the white layer. Then the yellow corners go to their places. Then we turn them.': 'קוֹדֶם הַשִּׁכְבָה הַלְּבָנָה. אַחַר כָּךְ הַפִּינוֹת הַצְּהוּבּוֹת עוֹבְרוֹת לַמְּקוֹמוֹת שֶׁלָּהֶן. וְאָז מְסוֹבְבִים אֶת הַפִּינוֹת הָאֵלֶּה.',
  'Each letter is one side of the cube.': 'כָּל אוֹת הִיא צַד אֶחָד שֶׁל הַקּוּבִּיָּה.',
  'R is the right side, L is the left side.': 'R הוּא הַצַּד הַיְּמָנִי, L הוּא הַצַּד הַשְּׂמָאלִי.',
  'U is the top, D is the bottom.': 'U הוּא הַצַּד הָעֶלְיוֹן, D הוּא הַצַּד הַתַּחְתּוֹן.',
  'F is the front, B is the back.': 'F הוּא הַצַּד הַקִּדְמִי, B הוּא הַצַּד הָאֲחוֹרִי.',
  'The letter alone: a quarter turn clockwise, as you look at that side.': 'הָאוֹת לְבַד: רֶבַע סִיבּוּב עִם כִּיווּן הַשָּׁעוֹן, כְּשֶׁמִּסְתַּכְּלִים עַל הַצַּד הַזֶּה.',
  'With the small line: the same side, the other way.': 'עִם הַגֵּרֵשׁ הַקָּטָן: אוֹתוֹ צַד, בַּכִּיווּן הֶהָפוּךְ.',
  'With a 2: the same turn twice.': 'עִם הַמִּסְפָּר שְׁתַּיִים: אוֹתוֹ סִיבּוּב פַּעֲמַיִים.',
  'The left side, clockwise as you look from the left: in front it goes down.': 'הַצַּד הַשְּׂמָאלִי, עִם כִּיווּן הַשָּׁעוֹן כְּשֶׁמִּסְתַּכְּלִים מִשְּׂמֹאל: מִקָּדִימָה הוּא יוֹרֵד.',
  'The top, clockwise as you look from above: the front goes to the left.': 'הַצַּד הָעֶלְיוֹן, עִם כִּיווּן הַשָּׁעוֹן כְּשֶׁמִּסְתַּכְּלִים מִלְמַעְלָה: הַחֵלֶק הַקִּדְמִי עוֹבֵר שְׂמֹאלָה.',
  'A small letter turns the whole cube.': 'אוֹת קְטַנָּה מְסוֹבֶבֶת אֶת כָּל הַקּוּבִּיָּה.',
  'A row of moves: one after the other, from left to right.': 'שׁוּרָה שֶׁל סִיבּוּבִים: אֶחָד אַחֲרֵי הַשֵּׁנִי, מִשְּׂמֹאל לְיָמִין.',
  'The button Moves shows all moves with their letters.': 'הַכַּפְתּוֹר סִיבּוּבִים מַרְאֶה אֶת כָּל הַסִּיבּוּבִים עִם הָאוֹתִיּוֹת שֶׁלָּהֶם.',
  'It may still be turned the wrong way. Only its colours count.': 'הִיא עוֹד יְכוֹלָה לִהְיוֹת מְסוֹבֶבֶת לֹא נָכוֹן. רַק הַצְּבָעִים שֶׁלָּהּ חֲשׁוּבִים.',
  'Two corners, highlighted in pink, still have to be turned. All else is right.': 'שְׁתֵּי פִּינוֹת, שֶׁמְּסוּמָּנוֹת בְּוָורוֹד, עוֹד צְרִיכוֹת לְהִסְתּוֹבֵב. כָּל הַשְּׁאָר נָכוֹן.',
  'We turn the first corner.': 'מְסוֹבְבִים אֶת הַפִּינָה הָרִאשׁוֹנָה.',
  'The moves take some corners out of this layer. They come back with the last corner.': 'הַמַּהֲלָכִים מוֹצִיאִים כַּמָּה פִּינוֹת מֵהַשִּׁכְבָה הַזֹּאת. הֵן חוֹזְרוֹת עִם הַפִּינָה הָאַחֲרוֹנָה.',
  "Don't turn the whole cube. Only U' brings the next corner.": "לֹא מְסוֹבְבִים אֶת כָּל הַקּוּבִּיָּה. רַק U' מֵבִיא אֶת הַפִּינָה הַבָּאָה.",
  'Now the same moves, until this corner has yellow on top too.': 'עַכְשָׁיו אוֹתָם סִיבּוּבִים, עַד שֶׁגַּם בַּפִּינָה הַזֹּאת הַצָּהוֹב לְמַעְלָה.',
  'Yellow is not on top yet: the same moves once more.': 'הַצָּהוֹב עוֹד לֹא לְמַעְלָה: אוֹתָם סִיבּוּבִים עוֹד פַּעַם.',
  'The first layer is back.': 'הַשִּׁכְבָה הָרִאשׁוֹנָה חָזְרָה.',
  'One last turn of the top, and the cube is solved.': 'עוֹד סִיבּוּב אַחֲרוֹן שֶׁל הַשִּׁכְבָה הָעֶלְיוֹנָה, וְהַקּוּבִּיָּה פְּתוּרָה.',
};
for (const l of 'UDFBRL') for (const t of ['', "'", '2']) HE[`${l + t}.`] = `${l + t}.`;

// the sentences with colours in them
const COL = '(white|yellow|blue|red|green|orange)';
const LIKE = [
  [`Now the ${COL}, ${COL} and ${COL} corner, highlighted in pink.`, (a, b, c) => `עַכְשָׁיו הַפִּינָה שֶׁל ${HE_M[a]}, ${HE_M[b]} ${and(c)}, ${PINK}.`],
  [`The corner that is done has ${COL} in front. The next one is the other corner with white and ${COL}.`, c => `לַפִּינָה הַגְּמוּרָה יֵשׁ ${HE_M[c]} מִקָּדִימָה. הַבָּאָה הִיא הַפִּינָה הַשְּׁנִיָּה עִם לָבָן ${and(c)}.`],
  [`The one on top, without yellow: ${COL} and ${COL}.`, (a, b) => `הַפִּינָה לְמַעְלָה, בְּלִי הַצָּהוֹב: ${HE_M[a]} ${and(b)}.`],
  [`The one below it, without white: ${COL} and ${COL}.`, (a, b) => `הַפִּינָה שֶׁמִּתַּחְתֶּיהָ, בְּלִי הַלָּבָן: ${HE_M[a]} ${and(b)}.`],
].map(([t, make]) => [new RegExp(`^${t.replace(/\./g, '\\.')}$`), make]);
/** The Hebrew of a sentence, with all its points; undefined: there is none. */
export function he(t) {
  if (HE[t]) return HE[t];
  for (const [like, make] of LIKE) { const m = like.exec(t); if (m) return make(...m.slice(1)); }
}

const POINTS = /[\u0591-\u05bd\u05bf\u05c1\u05c2\u05c4\u05c5\u05c7]/g, MOVE = /(?<![A-Za-z])[UDFBRLxyz](?:['2](?![A-Za-z0-9]))?/g;
/** The subtitle: without points; a move stays left to right (U', not 'U). */
export const shown = t => t.replace(POINTS, '').replace(/קוביה/g, 'קובייה').replace(/השניה/g, 'השנייה').replace(MOVE, m => `\u2066${m}\u2069`);
const LETTER = { U: 'יוּ', D: 'דִי', F: 'אֶף', B: 'בִּי', L: 'אֶל', R: 'אָר', x: 'אֶקס', y: 'וואי', z: 'זֶד' }, AFTER = { "'": ' גֵרֵש', 2: ' שתיים' };
/** What the voice gets: only these points. All of them sound awful in this voice, a few are the best (Boaz, 2026-12-25). Each is on a word that can be read in
 *  two ways: he or she (פונה), or another word (עשו: do, not Esau). */
const ONLY = { 'פריטי': 'פָּרִיטִי', 'פונה': 'פונֶה', 'עולה': 'עולָה', 'מעלה': 'מעלֶה', 'שלה': 'שלָהּ', 'אותה': 'אותָהּ', 'אליה': 'אליהָ', 'הפכו': 'הִפכו', 'סובבו': 'סובְבו', 'עשו': 'עֲשו', 'צלע': 'צֶלע', 'צבע': 'צֶבע', 'קו': 'קַו', 'שם': 'שָם', 'אלה': 'אֵלה', 'מהן': 'מֵהן', 'מחדש': 'מֵחדש', 'מכניס': 'מַכניס' };
/** As it is spoken: moves in Hebrew words, and only the points of ONLY. */
export function spoken(t) {
  const plain = t.replace(POINTS, '').replace(/קוביה/g, 'קובייה').replace(/השניה/g, 'השנייה');
  return plain.replace(/(?<!כלפי )(?<![א-ת])(וה|ש?ה|ו|ל)?([א-ת]+)/g, (w, a = '', b) => (w === 'למעלה' || w === 'האלה' ? w : ONLY[w] || (ONLY[b] ? a + ONLY[b] : w))).replace(/-/g, ' ').replace(MOVE, m => LETTER[m[0]] + (AFTER[m[1]] || ''));
}
