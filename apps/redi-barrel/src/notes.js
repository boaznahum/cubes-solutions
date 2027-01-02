// What the menu says about this app (../../shared/menu.js, #141). A new version gets one line here, the newest first: what the reader gets, so short that it stays one line on a 320 px phone.
export const NOTES = [      // [version, English, Hebrew]
  ['1.3', 'The app speaks', 'האפליקציה מדברת'],
  ['1.2', 'New switch: hidden faces', 'מתג חדש: הפאות הנסתרות'],
  ['1.1', 'The new method: R, L, D', 'השיטה החדשה: R, L, D'],
  ['1.0', 'From your barrel to a solved one', 'מהחבית שלכם עד חבית פתורה'],
];
export const ABOUT = {
  help: true, photos: false,      // the "?" beside the menu (#226); this app takes no photos yet
  guide: '../../guides/redi-barrel/', code: 'https://github.com/boaznahum/cubes-solutions/tree/main/apps/redi-barrel',
  does: { en: 'Enter your Redi Barrel, and the app guides you to a solved one, move by move, with pictures and text.', he: 'מזינים את חבית הרדי, והאפליקציה מובילה אתכם מהלך אחר מהלך עד חבית פתורה, עם תמונות וטקסט.' },
};
