// Every sentence of the guiding, in English. The Hebrew ones: he.js. What the guide says in one sentence is taken from its page (GUIDE.says, build/from_guide.py), so it is the same here.
// Every sentence is one of a limited number, so that each can be a sound file.
import { GUIDE } from './guide.js';
const CLICK = { '': 'one click clockwise', "'": 'one click anticlockwise' };
export const NAMES = { W: 'white', Y: 'yellow', B: 'blue', G: 'green', R: 'red', O: 'orange' };
const says = GUIDE.says, c3 = c => 'BRGO'['BRGO'.indexOf(c) + 1] || 'B';      // the next side colour round the white side
export const SAY = {
  ...says, guide: Object.fromEntries(Object.entries(says).filter(([k]) => k !== 'goal')),
  goal: 'The goal of this step' + says.goal.replace(/^Goal of this step/, ''),
  cube: { bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.', hand: 'This is the cube you entered.' },
  hold: (top, front) => `Hold it with the ${NAMES[top]} star on top and the ${NAMES[front]} star in front.`,
  plan: 'We solve it in three steps: first the corners, then the stars, then the leaves.',
  start: 'Press Next to start.',
  way: 'Always anticlockwise, as you look straight at the corner.',
  grey: "Grey pieces don't matter yet.",
  step: { corners: 'Step 1: the corners.', stars: 'Step 2: the stars.', leaves: 'Step 3: the leaves.' },
  already: { corners: 'The corners are in their places already.', stars: 'Every star is in place already.', leaves: 'Every leaf is in its place already.' },
  // which side is the front, the names of the corners, the names of the moves (#217): in the guide's order
  intro: { puzzle: 'First the puzzle and its pieces. You know them already? The button at the bottom right goes on to the moves.', moves: 'Now the moves and their names. You know them already? The button at the bottom right goes straight to your cube.' },
  front: 'The front is the side that faces you. Keep it in front until I tell you to turn the whole puzzle.',
  small: 'Three sides are hidden. They float beside the puzzle, as if you saw through it: right, back and bottom.',
  star1: 'Now there are no flat sides. Look for the star.', star2: 'The front star faces you, with one arm up: the one highlighted in pink.',
  names: {
    four: 'The whole solve uses only five corners. Here are their names.', where: { L: 'One, Left: top front left.', R: 'Two, Right: top front right.', F: 'Three, Front: bottom front left.', T: 'Five, Top: top back left.', B: 'Six, Back: top back right.' }, place: 'A name is a place, not a piece. Whatever piece sits there now, that is the Right corner.',
    letter: 'The letter of a move is the first letter of its corner. R goes round the Right corner.', clock: 'Look straight at the corner. The letter alone is one click clockwise.', prime: "With a small stroke it is one click anticlockwise: R', say R prime.",
    capital: 'A capital letter is a turn: half the puzzle goes round.', small: 'A small letter is a twist: only that corner goes round, with its 3 leaves.', arrow: 'The straight arrow is what the move goes round. The ring shows the way.', pale: 'Full colour moves, pale stays.',
    half: 'Twist every corner half a click: now the puzzle can turn.', y2: 'y2: turn the whole puzzle half way round. The top stays on top.',
    read: 'Read from left to right, one move after the other.', swapped: 'After the four, the front star and the top star have changed places.', undo: 'To undo it, read it backwards and change every way round.',
    move: { URF: 'R: round the Right corner, clockwise. The front star goes up to the top.', "URF'": "R': the same corner, anticlockwise. The top star comes down to the front.", ULF: 'L: round the Left corner, clockwise. The top star comes down to the front.', "ULF'": "L': the same corner, anticlockwise. The front star goes up to the top.", ULB: 'T: round the Top corner, clockwise. The top star comes down to the left.', "ULB'": "T': the same corner, anticlockwise. The left star goes up to the top.", URB: 'B: round the Back corner, clockwise. The right star goes up to the top.', "URB'": "B': the same corner, anticlockwise. The top star comes down to the right.", ulf: 'Small l: twist only the Left corner, clockwise.', "ulf'": "l': the same corner, anticlockwise.", dlf: 'Small f: twist only the Front corner, clockwise.', "dlf'": "f': the same corner, anticlockwise.", urf: 'Small r: twist only the Right corner, clockwise.', "urf'": "r': the same corner, anticlockwise." },
    chart: 'A capital letter: half the puzzle. A small one: only the corner.', stroke: 'With a small stroke: anticlockwise.',
  },
  // Step 1: the simple cube is the map
  map: {
    two: 'Think of a simple cube, a 2x2. It has only corners, 8 of them.', hold: 'White is at the bottom, red in front.',
    same: 'The Polaris has the same 8 corners. Forget the stars and the leaves: they are grey now.', twist: "How a corner is twisted doesn't matter now.",
    one: 'The simple cube is your map. Say you have the corner with white, blue and red. It is number 1.', next: 'Its neighbour on the right is number 2: white, red and green. That is the corner to look for.', all: 'Nearly all cubes have their colours in this order.',
    other: 'Is yours different? Look straight at the corner you have.', other2: 'Start at its white and go anticlockwise: the next colour is on the next corner too.',
  },
  // the first corner
  any: 'We can take any corner with white.',
  take: { 2: 'This one is good: the next corner is at its right already.', 3: 'This one is good: the next two corners are in their places already.' },      // how many are in a row
  bring: 'Turn the whole puzzle: this corner goes to the bottom front right, the place Down.',
  here: 'It is at the bottom front right already, the place Down.',
  any2: "It doesn't matter which way its white looks.",
  // the next ones
  left: 'y: turn the whole puzzle a quarter to the left. The top stays on top.',
  colour: (a, b) => `Look at the map. Next to white, ${NAMES[a]} and ${NAMES[b]} comes white, ${NAMES[b]} and ${NAMES[c3(b)]}.`,
  piece: (a, b) => `Find the corner with white, ${NAMES[a]} and ${NAMES[b]}: the one highlighted in pink.`,
  now: c => `Now the corner with white and ${NAMES[c]}, highlighted in pink.`,
  there: 'It is at Down already. Do nothing.',
  come: { 'right-down': "It is at the Left corner. So the move is R'.", 'right-up': 'It is at the top back right. So the move is R.' },
  move: { "URF'": "R': round the Right corner, one click anticlockwise.", URF: 'R: round the Right corner, one click clockwise.' },
  twisted: "It may be twisted. That doesn't matter now.",
  // the stars, in the order of the guide's plan: the first star, the opposite star, the last four
  aim: 'The goal: every star on its own face.',
  plan2: 'The plan: first one star, then the star opposite it, then the last four.',
  twisted2: 'A corner may be twisted: any of its three sides can have the colour.', signs: 'A green tick: in place. A red cross: not in place.',
  firstIs: c => `The ${NAMES[c]} star is in place: all 4 corners round it have ${NAMES[c]}.`, firstStar: 'It is our first star.',
  noStar: 'No star is in place. So we bring the white star home.', facing: 'White is just opposite its home. So we hold it in front.',
  opposite: (a, b) => `Opposite ${NAMES[a]} is ${NAMES[b]}. So now the ${NAMES[b]} star, highlighted in pink.`, oppositeIs: c => `The opposite star, ${NAMES[c]}, is in place already.`,
  last4: 'Now the last four: the stars between those two.', none4: 'None of the four is in place.', one4: c => `Exactly one of the four is in place: the ${NAMES[c]} star.`,
  any4: "It doesn't matter which of the four is on top.", after4: 'After the star moves exactly one of the four is in place.', now4: 'Now exactly one of the four is in place.',
  back: c => `The ${NAMES[c]} star is at the back, highlighted in pink. Its home is on top, highlighted in cyan.`, other: 'Is another star at the back? Then first turn the puzzle half way round.',
  safe: { D: 'At the bottom the first star is safe.', LR: 'There they are safe.', D2: 'There it is safe.', all: 'The stars at the left, at the right and at the bottom are safe: they end where they were.' },
  goal2: 'We want this star to go there, along the arrow.',
  three: 'The star moves take three stars one place further.',
  trip: { B: 'Your star goes home: from the back to the top.', F: 'Your star goes home: from the front to the back.', all: 'From the back to the top, from the top to the front, from the front to the back.' },
  along: { on: 'The other two only move along: the broken arrows.', home: 'The other two come home too.' }, stay: 'All 8 corners stay in their places.',
  ten: 'Now the star moves: four moves, half way round, and the same again.',
  star: c => `Take the ${NAMES[c]} star, highlighted in pink.`,
  home: c => `All 4 corners here have ${NAMES[c]}: this is its home, highlighted in cyan.`,
  hidden: 'The small face beside the puzzle is a hidden one, as if you saw through the puzzle.',
  turnto: { B: 'Turn the whole puzzle: the star at the back, its home on top.', F: 'Turn the whole puzzle: the star in front, its home at the back.', D: 'Turn the whole puzzle: the first star at the bottom, this one at the back.', LR: 'Turn the whole puzzle: the two finished stars at the left and at the right.', D2: 'Turn the whole puzzle: this star at the bottom, the two finished ones at the left and at the right.' },
  held: { B: 'You hold it right: the star at the back, its home on top.', F: 'You hold it right: the star in front, its home at the back.', D: 'You hold it right: the first star at the bottom, this one at the back.', LR: 'You hold it right: the two finished stars at the left and at the right.', D2: 'You hold it right: this star at the bottom, the two finished ones at the left and at the right.' },
  go: { "URF'": "R': the top star comes to the front.", ULF: 'L: the top star comes to the front.', URF: 'R: the front star goes to the top.', "ULF'": "L': the front star goes to the top." },
  inPlace: c => `The ${NAMES[c]} star is in place.`, six: 'All six stars are in place.',
  // the leaves
  leaf: {
    aim: 'The goal: every corner has its own 3 leaves, each in its right place.', each: 'A leaf lies between two faces of its corner and shows their two colours.', still: 'The corners and the stars stay where they are.',
    corner: (a, b, c) => `Take the ${NAMES[a]}-${NAMES[b]}-${NAMES[c]} corner, highlighted in cyan.`, needs: (a, b) => `It still needs its ${NAMES[a]}-${NAMES[b]} leaf.`,
    twin: 'Two leaves have these colours. Yours is at the corner itself, or at the opposite corner of one of its stars.', gap: 'A gap is the space between two arms of a star. The star takes the leaves in its gaps with it.',
    home: (a, b) => `The ${NAMES[a]}-${NAMES[b]} leaf is in its place.`, more: { 1: 'One more leaf came to its place too.', 2: 'Two more leaves came to their places too.' }, left: 'Another leaf had to leave its place. You fix it later.',
    all: { 3: 'Now the three moves.', 4: 'Now the four moves.', 5: 'Now the five moves.', 7: 'Now the seven moves.' },
    elevator: {
      there: 'This leaf, highlighted in pink, is at an opposite corner.', goal: 'We want this leaf to go there, along the arrow.', why: ['The right star is a lift. It comes up, the leaf goes in, and it takes the leaf down to its corner.'],
      turnto: 'Turn the whole puzzle: the leaf at the top front left, its corner at the bottom front right.', held: 'You hold it right: the leaf at the top front left, its corner at the bottom front right.',
      twist: { source: way => `l${way}: the leaf must not sit in the gap of the top star.`, target: way => `d${way}: the place for the leaf goes into the gap of the right star.`, 'into the gap': way => `l${way}: the leaf goes into the gap of that star.` },
      Up: 'B: the right star comes to the top.', Down: "B': the star takes the leaf down to its corner.",
    },
    short: {
      there: 'This leaf, highlighted in pink, is at the corner itself, but in the wrong place.', goal: 'We want it to go one place round, along the arrow.', why: ['The leaf goes up, the corner twists under it, and the leaf comes down into the right place.', 'This mixes up one other corner, the one at the bottom back left. So hold an unfinished corner there.'],
      turnto: 'Turn the whole puzzle: the corner at the bottom front right.', held: 'You hold it right: the corner at the bottom front right.',
      twist: { 'the leaf into the gap': way => `d${way}: the leaf goes into the gap of the right star.`, 'its place into the gap': way => `d${way}: the right place goes into the gap of the right star.` },
      Up: 'B: the right star takes the leaf to the top.', Down: "B': the leaf comes down into its right place.",
    },
    // side version 5: Front (3) is the target, Right (2) the source, only the half round Top (5) turns; what each move does is from the model
    work: 'Three, Front, is the target. Each corner comes here and gets its 3 leaves.', store: 'Two, Right, is the source. The corner with the leaf that you need comes there.', shape: "The leaf goes from 2 to 3 always in the same way: T', r, T. Two and three stay where they are.", first4: 'First the four corners at the bottom.', last4: 'The first four corners are finished. They go to the back: now the last four, in front.',
    hold: 'Turn the whole puzzle: this corner comes to Front.', both: 'Turn the whole puzzle: this corner comes to Front, and the corner with its leaf to Right.', tilt: 'Turn the whole puzzle round Front, until the corner with the next leaf is at Right.', held: 'This corner is at Front already.', five: 'First get ready, then the same three moves.', same: 'The same three moves again.',
    store3: {
      there: 'This leaf, highlighted in pink, is at the source.', goal: 'We want this leaf to go to the target, along the arrow.', why: ["The left star is an elevator. T' brings it up to the source.", 'There r puts the leaf into it, and T takes it down to the target.'],
      pick: x => `${x}: the leaf comes to the front.`, open: x => `${x}: the place for it comes to the left side.`, Down: "T': the left star comes up to the source.", in: 'r: the leaf goes into it.', Up: 'T: the star goes back down, and brings the leaf to the target.',
    },
    away: {
      there: 'This leaf, highlighted in pink, is at the target, but in the wrong place.', other: 'This leaf, highlighted in pink, is at the target, but it belongs to another corner.', goal: 'First it goes to the source, along the arrow.', why: ['The same three moves also take a leaf up.'],
      pick: x => `${x}: the leaf comes to the front.`, open: x => `${x}: this leaf comes to the left side.`, Down: "T': the left star goes up, with the leaf.", in: 'r: the source takes the leaf.', Up: 'T: the star goes back down, without it.', home: 'The leaf is at the source.',
    },
    round3: { end: 'The end of Step 3. Every corner that is left has its own three leaves, but in the wrong order. For this there is one more sequence.',
      1: { hold: 'Turn the whole puzzle: this corner comes to Left. There we see all its three leaves.', held: 'This corner is at Left already. There we see all its three leaves.', why: "The same shape as always: turn, twist, turn back. We do it twice, with one more l between.", Down: 'B: the right star goes up to the top.', Up: "B': the star goes back down.", twist: way => `l${way}: twist only the Left corner, ${way ? 'anticlockwise' : 'clockwise'}.` },
      2: { hold: 'Turn the whole puzzle: this corner comes to Right.', held: 'This corner is at Right already.', why: "The move that you know: T', r, T. We do it twice, with one more r between.", Down: "T': the left star goes up.", Up: 'T: the star goes back down.', twist: way => `r${way}: twist only the Right corner, ${way ? 'anticlockwise' : 'clockwise'}.` } },
    round: {
      there: 'Its own three leaves, highlighted in pink, are all here, but each one place round.', goal: 'We want all three to go one place round, along the arrows.', why: ['No corner is left to carry them to. So all three go round here, at once.'],
      turnto: 'Turn the whole puzzle: this corner at the top front left.', held: 'You hold it right: this corner at the top front left.',
      against: ['The leaves must go anticlockwise. The twists go the other way: always clockwise.', 'The leaves must go clockwise. The twists go the other way: always anticlockwise.'],
      twist: { twist: way => `l${way}: twist only the Left corner, ${way ? 'anticlockwise' : 'clockwise'}.` },
      Up: 'B: the right star comes to the top.', Down: "B': the right star goes back down.", home: 'All three leaves are in their places.',
    },
  },
  end: { wrong: 'Now every corner goes back half a click. Some would close with the wrong colours: first one more click for each of them.', click: { 1: 'This corner: one click clockwise.', 2: 'This corner: one click anticlockwise.' }, back: 'Twist every corner half a click back, all clockwise.', solved: 'The cube is solved!' },
  over: { corners: 'Step 1 is done.', stars: 'Step 2 is done.', leaves: 'Step 3 is done.' },
  // the lessons (lesson.js), beside the guide's own sentences
  lesson: { third: 'The third click: everything is back in its place.', back: 'And back.', white: 'The white star is on the orange face, and the yellow star is on the white face.', orange: 'The orange star is on the yellow face.', home: 'Everything is back in its place, also the leaves.', close: 'To look at it, twist every corner back.', toStep: 'Press Next to go to Step 1.', toCube: 'Press Next to go back to your cube.' },
  no: 'The guide has no answer for this cube.',
};
