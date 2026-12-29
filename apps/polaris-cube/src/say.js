// Every sentence of the guiding, in English. The Hebrew ones: he.js. What the guide says in one sentence is taken from its page (GUIDE.says, build/from_guide.py), so it is the same here.
// Every sentence is one of a limited number, so that each can be a sound file.
import { GUIDE } from './guide.js';
const CLICK = { '': 'one click clockwise', "'": 'one click anticlockwise' };
export const NAMES = { W: 'white', Y: 'yellow', B: 'blue', G: 'green', R: 'red', O: 'orange' };
const says = GUIDE.says, c3 = c => 'BRGO'['BRGO'.indexOf(c) + 1] || 'B';      // the next side colour round the white side
export const SAY = {
  ...says, guide: Object.fromEntries(Object.entries(says).filter(([k]) => k !== 'goal')),
  goal: 'The goal: ' + says.goal.replace(/^Goal: /, ''),
  cube: { bank: 'This is the cube you chose.', scramble: 'This is the scrambled cube.', hand: 'This is the cube you entered.' },
  hold: (top, front) => `Hold it with the ${NAMES[top]} star on top and the ${NAMES[front]} star in front.`,
  plan: 'We solve it in three steps: first the corners, then the stars, then the leaves.',
  start: 'Press Next to start.',
  way: 'Always anticlockwise, as you look straight at the corner.',
  grey: "Grey pieces don't matter yet.",
  step: { corners: 'Step 1: the corners.', stars: 'Step 2: the stars.', leaves: 'Step 3: the leaves.' },
  already: { corners: 'The corners are in their places already.', stars: 'Every star is at home already.', leaves: 'Every leaf is in its place already.' },
  // the names of the moves (#217): first all of them as small pictures, then each one
  names: {
    all: 'Each letter is a corner, as you hold the puzzle. It goes one click clockwise.', prime: 'With a small stroke it goes anticlockwise.', size: 'A capital letter turns half the puzzle. A small letter twists only that corner.',
    try: 'Do them with me, or just watch. Each move is followed by its way back.',
    move: { URF: 'R, Right up: turn at the top front right corner, clockwise.', "URF'": "R', Right down: the same corner, anticlockwise.", ULF: 'L, Left down: turn at the top front left corner, clockwise.', "ULF'": "L', Left up: the same corner, anticlockwise.", URB: 'B, Up: turn at the top back right corner, clockwise.', "URB'": "B', Down: the same corner, anticlockwise.",
      ulf: 'Small l: twist only the top front left corner, clockwise.', "ulf'": "l': the same corner, anticlockwise.", drf: 'Small d: twist only the bottom front right corner, clockwise.', "drf'": "d': the same corner, anticlockwise." },
    chart: 'A capital letter: half the puzzle. A small one: only the corner.',
  },
  front: 'The front is the side with the word Front below it. Hold your cube the same way.',
  small: 'The three small faces are the hidden ones, as if you saw through the puzzle: left, bottom and back.',
  // the goal of Step 1
  boy: { goal: 'This is the goal, not your cube: white at the bottom, and every corner in its place.', order: 'Look from above. The sides always go round like this: blue, red, green, orange.', same: 'It is the same order on every Polaris, the BOY colours. So you know which corner comes next.' },
  // the first corner
  any: 'We can take any corner with white.',
  take: { 2: 'This one is good: the next corner is at its right already.', 3: 'This one is good: the next two corners are in their places already.' },      // how many are in a row
  bring: 'Turn the whole puzzle: this corner goes to the bottom front right.',
  here: 'It is at the bottom front right already.',
  into: 'Every white corner goes in there: the place highlighted in cyan.',
  // the next ones
  left: 'Turn the whole puzzle left: the right side comes to the front.',
  colour: (a, b) => `The corner you just did has ${NAMES[a]} and ${NAMES[b]}. After ${NAMES[b]} comes ${NAMES[c3(b)]}.`,
  piece: (a, b) => `So the next corner is white, ${NAMES[a]} and ${NAMES[b]}: the one highlighted in pink.`,
  now: c => `Now the corner with white and ${NAMES[c]}, highlighted in pink.`,
  there: 'It is in its place already.',
  come: { 'right-down': 'It is on top, at the front left. Right down brings it to its place.', 'right-up': 'It is on top, at the back right. Right up brings it to its place.' },
  move: { "URF'": 'Right down: one click anticlockwise.', URF: 'Right up: one click clockwise.' },
  twisted: "It may be twisted. That doesn't matter now.",
  // the stars
  aim: 'The goal: every star on its own face.',
  face: 'The face of a star is the one whose 4 corners all have its colour.',
  four1: 'One run of moves brings a star home. It uses only two corners.',
  two: 'Right and Left: always the two top corners in front.',
  places: 'They are places, not pieces. Other corners come there while you turn.',
  down: 'Down: the top star goes to the front. Up: the front star goes to the top.',
  wrong: { 3: 'Three stars are not at home.', 4: 'Four stars are not at home.', 5: 'Five stars are not at home.', 6: 'No star is at home.' },
  opposite: 'Two of them are on opposite faces. So one run brings all three home.',
  meet: 'Their faces meet at a corner. That takes two runs.',
  star: c => `Take the ${NAMES[c]} star, highlighted in pink.`,
  home: c => `All 4 corners here have ${NAMES[c]}: this is its home, highlighted in cyan.`,
  hidden: 'The small face beside the puzzle is a hidden one, as if you saw through the puzzle.',
  turnto: { 'beside-top': 'Turn the whole puzzle: its home on top, the star at the back.', 'at-a-corner': 'Turn the whole puzzle: its home on top, the star at the back.', 'beside-front': 'Turn the whole puzzle: its home in front, the star on top.', 'two-opposite': 'Turn the whole puzzle: its home in front, the star on top.', opposite: 'Turn the whole puzzle: the star in front, its home at the back.' },
  held: { 'beside-top': 'You hold it right: its home on top, the star at the back.', 'at-a-corner': 'You hold it right: its home on top, the star at the back.', 'beside-front': 'You hold it right: its home in front, the star on top.', 'two-opposite': 'You hold it right: its home in front, the star on top.', opposite: 'You hold it right: the star in front, its home at the back.' },
  go: { "URF'": 'Right down.', ULF: 'Left down.', URF: 'Right up.', "ULF'": 'Left up.' },
  halfround: 'Turn the whole puzzle half way round. The top stays on top.',
  again: 'Now the same four moves again.',
  athome: c => `The ${NAMES[c]} star is at home.`, all3: 'All three are at home.', leftHome: 'Another star had to leave its home. The next run brings it back too.',
  // the leaves
  leaf: {
    aim: 'The goal: every corner has its own 3 leaves, each in its right place.', each: 'A leaf lies between two faces of its corner and shows their two colours.', still: 'The corners and the stars stay where they are.',
    corner: (a, b, c) => `Take the ${NAMES[a]}-${NAMES[b]}-${NAMES[c]} corner, highlighted in cyan.`, needs: (a, b) => `It still needs its ${NAMES[a]}-${NAMES[b]} leaf.`,
    twin: 'Two leaves have these colours. Yours is at the corner itself, or at the opposite corner of one of its stars.', gap: 'A gap is the space between two arms of a star. The star takes the leaves in its gaps with it.',
    home: (a, b) => `The ${NAMES[a]}-${NAMES[b]} leaf is in its place.`, more: { 1: 'One more leaf came to its place too.', 2: 'Two more leaves came to their places too.' }, left: 'Another leaf had to leave its place. You fix it later.',
    elevator: {
      there: 'This leaf, highlighted in pink, is at an opposite corner.', why: [],
      turnto: 'Turn the whole puzzle: the leaf at the top front left, its corner at the bottom front right.', held: 'You hold it right: the leaf at the top front left, its corner at the bottom front right.',
      twist: { source: way => `Twist the top front left corner, ${CLICK[way]}: the leaf must not sit in the gap of the top star.`, target: way => `Twist the bottom front right corner, ${CLICK[way]}: the place for the leaf goes into the gap of the right star.`, 'into the gap': way => `Twist the top front left corner, ${CLICK[way]}: the leaf goes into the gap of that star.` },
      short: { source: way => `Twist the top front left corner, ${CLICK[way]}.`, target: way => `Twist the bottom front right corner, ${CLICK[way]}.`, 'into the gap': way => `Twist the top front left corner, ${CLICK[way]}.` },
      is: { source: 'The leaf is not in the gap of the top star. So it stays there in the next turn.', target: 'The place for the leaf is in the gap of the right star. So it moves in the next turn.' },
      Up: 'Up: turn the top back right corner, one click clockwise. The right star comes to the top.', Down: 'Down: turn it back. The star takes the leaf to its corner.',
    },
    short: {
      there: 'This leaf, highlighted in pink, is at the corner itself, but in the wrong place.', why: ['The leaf goes up, the corner twists under it, and the leaf comes down into the right place.', 'This mixes up one other corner, the one at the bottom back left. So hold an unfinished corner there.'],
      turnto: 'Turn the whole puzzle: the corner at the bottom front right.', held: 'You hold it right: the corner at the bottom front right.',
      twist: { 'the leaf into the gap': way => `Twist the bottom front right corner, ${CLICK[way]}: the leaf goes into the gap of the right star.`, 'its place into the gap': way => `Twist the bottom front right corner, ${CLICK[way]}: the right place goes into the gap of the right star.` },
      short: { 'the leaf into the gap': way => `Twist the bottom front right corner, ${CLICK[way]}.`, 'its place into the gap': way => `Twist the bottom front right corner, ${CLICK[way]}.` },
      is: { 'the leaf into the gap': 'The leaf is in the gap of the right star. So it moves in the next turn.' },
      Up: 'Up: turn the top back right corner, one click clockwise. The right star takes the leaf to the top.', Down: 'Down: turn it back. The leaf comes down into its right place.',
    },
    round: {
      there: 'Its own three leaves, highlighted in pink, are all here, but each one place round.', why: ['No corner is left to carry them to. So all three go round here, at once.'],
      turnto: 'Turn the whole puzzle: this corner at the top front left.', held: 'You hold it right: this corner at the top front left.',
      against: ['The leaves must go anticlockwise. The twists go the other way: always clockwise.', 'The leaves must go clockwise. The twists go the other way: always anticlockwise.'],
      twist: { twist: way => `Twist the top front left corner, ${CLICK[way]}.` }, short: { twist: way => `Twist the top front left corner, ${CLICK[way]}.` }, is: {},
      Up: 'Up: turn the top back right corner, one click clockwise.', Down: 'Down: turn the top back right corner back.', home: 'All three leaves are in their places.',
    },
  },
  end: { wrong: 'Now every corner goes back half a click. Some would close with the wrong colours: first one more click for each of them.', click: { 1: 'This corner: one click clockwise.', 2: 'This corner: one click anticlockwise.' }, back: 'Twist every corner half a click back, all clockwise.', solved: 'The cube is solved!' },
  over: { corners: 'Step 1 is done.', stars: 'Step 2 is done.', leaves: 'Step 3 is done.' },
  // the lessons (lesson.js), beside the guide's own sentences
  lesson: { third: 'The third click: everything is back in its place.', back: 'And back.', white: 'The white star is on the orange face, and the yellow star is on the white face.', orange: 'The orange star is on the yellow face.', home: 'Every star is at home again. Some leaves are not: Step 3 puts them right.', toStep: 'Press Next to go to Step 1.', toCube: 'Press Next to go back to your cube.' },
  no: 'The guide has no answer for this cube.',
};
