// For the tests of the photo reading: a photo as the points that the app gets from its canvas, and the 12 photos of tools/polaris-cube/photos with what a person sees on them.
import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';
export const DIR = fileURLToPath(new URL('../../../tools/polaris-cube/photos/', import.meta.url));
export const load = (name, w = 900, h = 1200) => ({ w, h, data: new Uint8ClampedArray(execFileSync('python3', ['-c', `import sys; from PIL import Image, ImageOps; sys.stdout.buffer.write(ImageOps.exif_transpose(Image.open(sys.argv[1])).convert("RGBA").resize((${w}, ${h})).tobytes())`, `${DIR}${name}.jpg`], { maxBuffer: 1e8 })) });
/** One mixed, closed cube, read by eye from the top left, row by row. */
export const MIXED = { green: 'YWBG OR G OG YWRW', red: 'GOWR RY R WY WBGR', white: 'BBWB OO W BY RWGY', yellow: 'OYGW YG Y BB GRRB', blue: 'OOGG YY B WO YRRB', orange: 'OGGO BY O WO RRBW' };
export const COLOURS = ['blue', 'green', 'orange', 'red', 'white', 'yellow'];
