// A second place for the last Skewb, only on the private Claude page: what its browser keeps can be gone after a new version or when the page is closed.
// Its own store (window.claude, "db") stays. On the site there is no window.claude: then nothing happens here, and nothing leaves the phone.
let store = null;
const waiting = {}, busy = {};
async function send(key) {
  if (!store || busy[key] || !waiting[key]) return;
  const text = waiting[key]; delete waiting[key]; busy[key] = true;
  try { await store.doc('kept/' + key).set({ text }); } catch { /* the browser has it still */ }
  setTimeout(() => { busy[key] = false; send(key); }, 1000);      // one at a time, the newest
}
export const keepLasting = (key, text) => { waiting[key] = text; send(key); };
/** Reads what is stored there: got(key, text) for each. */
export async function openLasting(keys, got) {
  try {
    store = window.claude && window.claude.use ? await window.claude.use('db') : null; if (!store) return;
    await Promise.all(keys.map(async key => { const s = await store.doc('kept/' + key).get(); if (s.exists) got(key, s.data().text); send(key); }));
  } catch { /* then only the browser's own place */ }
}
