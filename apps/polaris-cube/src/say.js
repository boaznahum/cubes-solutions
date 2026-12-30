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
  already: { corners: 'The corners are in their places already.', stars: 'Every star is at home already.', leaves: 'Every leaf is in its place already.' },
  // which side is the front, the names of the corners, the names of the moves (#217): in the guide's order
  front: 'The front is the side that faces you. Keep it in front until I tell you to turn the whole puzzle.',
  small: 'Three sides are hidden. They float beside the puzzle, as if you saw through it: right, back and bottom.',
  star1: 'Now there are no flat sides. Look for the star.', star2: 'The front star faces you, with one arm up: the one highlighted in pink.',
  names: {
    four: 'The whole solve uses only four corners. Here are their names.', where: { R: 'Right: top front right.', L: 'Left: top front left.', B: 'Back: top back right.', D: 'Down: bottom front right, below Right.' }, place: 'A name is a place, not a piece. Whatever piece sits there now, that is the Right corner.',
    letter: 'The letter of a move is the first letter of its corner. R goes round the Right corner.', clock: 'Look straight at the corner. The letter alone is one click clockwise.', prime: "With a small stroke it is one click anticlockwise: R', say R prime.",
    capital: 'A capital letter is a turn: half the puzzle goes round.', small: 'A small letter is a twist: only that corner goes round, with its 3 leaves.', arrow: 'The straight arrow is what the move goes round. The ring shows the way.', pale: 'Full colour moves, pale stays.',
    half: 'Twist every corner half a click: now the puzzle can turn.', y2: 'y2: turn the whole puzzle half way round. The top stays on top.',
    read: 'Read from left to right, one move after the other.', swapped: 'After the four, the front star and the top star have changed places.', undo: 'To undo it, read it backwards and change every way round.',
    move: { URF: 'R: round the Right corner, clockwise. The front star goes up to the top.', "URF'": "R': the same corner, anticlockwise. The top star comes down to the front.", ULF: 'L: round the Left corner, clockwise. The top star comes down to the front.', "ULF'": "L': the same corner, anticlockwise. The front star goes up to the top.", URB: 'B: round the Back corner, clockwise. The right star goes up to the top.', "URB'": "B': the same corner, anticlockwise. The top star comes down to the right.",
      ulf: 'Small l: twist only the Left corner, clockwise.', "ulf'": "l': the same corner, anticlockwise.", drf: 'Small d: twist only the Down corner, clockwise.', "drf'": "d': the same corner, anticlockwise." },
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
  come: { 'right-down': "It is at the Left corner. So the move is R'.", 'right-up': 'It is at the Back corner. So the move is R.' },
  move: { "URF'": "R': round the Right corner, one click anticlockwise.", URF: 'R: round the Right corner, one click clockwise.' },
  twisted: "It may be twisted. That doesn't matter now.",
  // the stars
  aim: 'The goal: every star on its own face.',
  face: 'The face of a star is the one whose 4 corners all have its colour.',
  goal2: 'We want this star to go there, along the arrow.',
  three: 'One run of nine moves takes three stars one place further.',
  trip: { B: 'Your star goes home: from the back to the top.', U: 'Your star goes home: from the top to the front.', F: 'Your star goes home: from the front to the back.' },
  along: { on: 'The other two only move along: the broken arrows.', home: 'The other two come home too.' }, stay: 'All 8 corners stay in their places.',
  nine: 'Now the nine moves. Four, half way round, and the same four again.',
  wrong: { 3: 'Three stars are not at home.', 4: 'Four stars are not at home.', 5: 'Five stars are not at home.', 6: 'No star is at home.' },
  opposite: 'Two of them are on opposite faces. So one run brings all three home.',
  meet: 'Their faces meet at a corner. That takes two runs.',
  star: c => `Take the ${NAMES[c]} star, highlighted in pink.`,
  home: c => `All 4 corners here have ${NAMES[c]}: this is its home, highlighted in cyan.`,
  hidden: 'The small face beside the puzzle is a hidden one, as if you saw through the puzzle.',
  turnto: { 'beside-top': 'Turn the whole puzzle: its home on top, the star at the back.', 'at-a-corner': 'Turn the whole puzzle: its home on top, the star at the back.', 'beside-front': 'Turn the whole puzzle: its home in front, the star on top.', 'two-opposite': 'Turn the whole puzzle: its home in front, the star on top.', opposite: 'Turn the whole puzzle: the star in front, its home at the back.' },
  held: { 'beside-top': 'You hold it right: its home on top, the star at the back.', 'at-a-corner': 'You hold it right: its home on top, the star at the back.', 'beside-front': 'You hold it right: its home in front, the star on top.', 'two-opposite': 'You hold it right: its home in front, the star on top.', opposite: 'You hold it right: the star in front, its home at the back.' },
  go: { "URF'": "R': the top star comes to the front.", ULF: 'L: the top star comes to the front.', URF: 'R: the front star goes to the top.', "ULF'": "L': the front star goes to the top." },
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
