// "Which one is your cube?" says that the photos are read, and has a second button, "None of these", for a reader who doesn't find the cube: a page that says what to do (#145).
// The app has the section #which (h2, its text, the pictures, a .row with #whichBack) and passes in: screen(name), its way to show one section, 'none' is one of them;
// hold(), how to hold the cube for the question that is asked now, in the reader's language and the app's own words; fresh(), new photos from the start.
// words, only for a puzzle that isn't called a cube or has no layers: { en: { more, title, say }, he: { ... } }, what is other than in TEXT.
// It returns a function for after each question: does the page not fit on the screen? Then it makes the pictures smaller, down to LEAST, by --pic, the width of their canvas in the app's looks. true: it did, draw them again.
const TEXT = {
  en: { read: 'Your photos are read.', more: 'More than one cube fits them.', none: 'None of these', title: 'None of these is your cube?', again: 'Look again', fresh: 'New photos',
    say: hold => [['Hold it as in the pictures', ` and look once more: ${hold}.`], ['Was a layer turned', ' between the photos, or after them? Take all six again.'], ['Still none?', " Then a sticker or a piece is in a wrong place. The cube can't be solved until that is put right."]] },
  he: { read: 'התמונות נקראו.', more: 'יותר מקובייה אחת מתאימה להן.', none: 'אף אחת מהן', title: 'אף אחת מהן לא הקובייה שלכם?', again: 'להסתכל שוב', fresh: 'תמונות חדשות',
    say: hold => [['החזיקו אותה כמו בתמונות שעל המסך', ` והסתכלו שוב: ${hold}.`], ['סובבתם שכבה', ' בין התמונות, או אחריהן? צלמו שוב את כל השש.'], ['עדיין אף אחת?', ' אז יש מדבקה או חלק במקום לא נכון. אי אפשר לפתור את הקובייה עד שמתקנים את זה.']] },
};
const LEAST = 84, LOOKS = '#none h2 { border: 0; margin: .3rem 0; padding: 0; } #none ol { margin: .8rem 0; padding-inline-start: 1.4rem; } #none li { margin: 0 0 .8rem; line-height: 1.45; } #whichRead { margin: .3rem 0; } #which .row button { padding-inline: .3rem; white-space: nowrap; } main:has(#which:not([hidden])) .crumb, main:has(#none:not([hidden])) .crumb { margin: 0; } main:has(#which:not([hidden])) { padding-bottom: 0; } @media (max-width: 374px) { #which p { font-size: .93rem; line-height: 1.35; margin: .25rem 0; } }';
const make = (name, more = {}, ...inside) => { const e = Object.assign(document.createElement(name), more); e.append(...inside); return e; };

export function none({ screen, hold, fresh, words: own = {} }) {
  const root = document.documentElement, which = document.getElementById('which'), t = () => { const l = root.lang === 'he' ? 'he' : 'en'; return { ...TEXT[l], ...own[l] }; }, read = make('p', { id: 'whichRead' }), button = make('button', { id: 'whichNone', type: 'button' }), page = make('section', { id: 'none', hidden: true });
  document.head.append(make('style', { textContent: LOOKS })); which.querySelector('h2').after(read); document.getElementById('whichBack').after(button); which.after(page);
  const words = () => { read.replaceChildren(make('b', {}, t().read), ' ' + t().more); button.textContent = t().none; };
  button.onclick = () => {
    page.replaceChildren(make('h2', {}, t().title), make('ol', {}, ...t().say(hold()).map(([b, more]) => make('li', {}, make('b', {}, b), more))), make('div', { className: 'row' }, make('button', { id: 'noneBack', type: 'button', onclick: () => screen('which') }, t().again), make('button', { id: 'noneNew', type: 'button', className: 'go', onclick: fresh }, t().fresh)));
    screen('none');
  };
  new MutationObserver(words).observe(root, { attributes: true, attributeFilter: ['lang'] }); words();
  return () => {
    const all = [...which.querySelectorAll('canvas')], rows = new Set(all.map(c => Math.round(c.getBoundingClientRect().top))).size, over = () => root.scrollHeight - innerHeight; which.style.removeProperty('--pic'); let width = all[0].getBoundingClientRect().width, made = false;
    for (let k = 0; k < 9 && over() > 0 && width > LEAST; k++) { width = Math.max(LEAST, Math.floor(width - over() / rows)); which.style.setProperty('--pic', width + 'px'); made = true; }
    return made;
  };
}
