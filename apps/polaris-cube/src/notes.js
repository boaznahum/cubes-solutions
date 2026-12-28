// What the menu says about this app (../../shared/menu.js, #141). A new version gets one line here, the newest first: what the reader gets, so short that it stays one line on a 320 px phone.
export const NOTES = [      // [version, English, Hebrew]
  ['0.10', 'The outline is pink, easy to see', 'המסגרת ורודה, קל לראות אותה'],
  ['0.9', 'Enter your own cube by hand', 'מזינים קובייה משלכם ידנית'],
  ['0.8', 'Step 3: the leaves. The cube is solved!', 'שלב 3: העלים. הקובייה פתורה!'],
  ['0.7', 'Step 1: a wrong sentence is right now', 'שלב 1: תוקן משפט שגוי'],
  ['0.6', 'Step 2: the stars, move by move', 'שלב 2: הכוכבים, מהלך אחר מהלך'],
  ['0.5', 'Step 1: the corners, move by move', 'שלב 1: הפינות, מהלך אחר מהלך'],
  ['0.4', 'A reload keeps your cube', 'טעינה מחדש שומרת את הקובייה'],
  ['0.3', 'Moves better on a slow phone', 'זז טוב יותר בטלפון איטי'],
  ['0.2', 'Small improvements inside', 'שיפורים קטנים מבפנים'],
  ['0.1', 'Turn a live Polaris Cube', 'מסובבים פולאריס קיוב חי'],
];
export const ABOUT = {
  guide: '../../guides/polaris-cube/', code: 'https://github.com/boaznahum/cubes-solutions/tree/main/apps/polaris-cube',
  photos: false,      // it takes none: "About" doesn't speak of them (#180)
  does: { en: 'It guides you through a Polaris Cube, move by move. So far Steps 1 and 2, the corners and the stars: the app is still being built.', he: 'האפליקציה מלווה אתכם בפתרון של פולאריס קיוב, מהלך אחר מהלך. בינתיים שלבים 1 ו-2, הפינות והכוכבים: היא עוד בבנייה.' },
};
