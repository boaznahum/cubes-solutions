// The real scrambled cube of the six photos (tools/2x2/photos/new-2026-12-27-1526-1 to -6.jpg): what each shows, row by row, which side it is, and by how many quarters clockwise the photo is turned.
const PHOTOS = [['BYBG', 'U', 0], ['WRBG', 'D', 2], ['GWOW', 'L', 3], ['WROO', 'F', 3], ['YYRB', 'R', 3], ['GRYO', 'B', 3]];
/** {square: colour}. */
exports.real = () => { const ring = ['11', '12', '22', '21'], at = [0, 1, 3, 2], c = {}; for (const [read, side, k] of PHOTOS) ring.forEach((name, i) => { c[side + name] = read[at[(i - k + 4) % 4]]; }); return c; };
