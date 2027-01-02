// The seven recipes of the guide, each with the name of its case. test/solve.py looks that they are on the page and in CHECKS of its model.py.
export const RECIPES = {
  lift: '4i 2i 4 2',                                                 // 1b: from the long place at the front left up to the top left
  'left/UR': '2i 1i 2 1', 'left/UF': '1i 2i 1 2',                     // 2b: the goal is at the front left, the edge is there
  'right/UL': '1 2 1i 2i', 'right/UF': '2 1 2i 1i',                   //     ... at the front right
  'last right': '2 1i 2i 1', 'last left': '1i 2 1 2i',                // 3: the edge in front goes to the right; to the left
};
