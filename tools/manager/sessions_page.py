"""The page "Cube sessions" for Boaz: every session, its state and what it does now (Boaz, 2026-12-27).

    python3 tools/manager/sessions_page.py OUT.html

Change ROWS, OTHERS, OLD and TODO, run it (the time is written by itself; tools/manager/page_timer.sh wakes you), publish OUT.html again on the same artifact (its address is in the
manager's memory, never in git). States: work; wait, on the page "Idle" (its work is done, or it waits for another session or a
review); you: only when Boaz must answer IN that chat (Boaz opened a "For you" and found an idle session, 2026-12-27);
archived, "Archived": ended, its work and memory are pushed; it opens the chat, where Boaz deletes it (only Boaz can;
Boaz, 2026-12-27); closed: no session is left. A page to review stands in TODO, and its session is idle.
"""
import html
import json
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

STAMP = datetime.now(ZoneInfo("Asia/Jerusalem")).strftime("%-d %B, %H:%M")
CHAT = "https://claude.ai/code/"
SITE = "https://boaznahum.github.io/cubes-solutions/"

# cube: (QA, Guide, App, Video), each one (state, what it does now, session id); A page to review can
# follow as a fourth value. "For you" looks like a link and opens the chat of the session (Boaz, 2026-12-27); the page has its own link
ROWS = {
    "3x3": [
        ("work", "New: the 3x3 gets the look of your GAN, from your twelve photos. First you get a sample.", "session_01YRgLpbh2ePmjaH8UeBr5mY"),
        ("work", "Measures your GAN on the photos and draws one sample; the QA checks it, then it comes to your queue.", "session_01YRgLpZT2UrnBF4vGQwUu5m"),
        ("archived", "1.15 is live and tested: with the voice off, a second tap on Next goes straight to the next move.", "session_01YRgLpYqVZ5taXYG2Uxn1SP"),
        ("archived", "The videos are finished and wait in your queue.", "session_01YRgLpZeW2vCDHyhh8pAnHw"),
    ],
    "2x2": [
        ("work", "The parity is approved in the guide. It goes live with app 1.4, which this session checks next.", "session_01YRgLpbRkszsPoFGJZN8u3C"),
        ("wait", "The parity is written and approved, on the page and on both cheat sheets. It goes live with app 1.4.", "session_01YRgLpba9A4G7evyEXbtxem"),
        ("work", "1.3 is live: your way in Step 2, and two swapped-corner examples. Now 1.4: it names the parity, and the English voice is louder.", "session_01YRgLpb8tcwdaoJKCmiY4Gq"),
        ("wait", "The sample is ready, English and Hebrew: it is the first question in your queue. The parity is in the text of the videos. The four parts are made after your yes.", "session_01YRgLpavZiEwDeyjpSEXBTu"),
    ],
    "Skewb": [
        ("archived", "App 1.12 and the guide are live and tested. Starts again when you have comments.", "session_01YRgLpYZcpupFi5uwpVvawu"),
        ("archived", "The guide is live. Nothing in work.", "session_01YRgLpbo5HT5tRpeePLPpnu"),
        ("archived", "App 1.12 is live. Nothing in work.", "session_01YRgLpbgPhsMND2dTyuJ5kH"),
        ("archived", "No videos ordered yet.", "session_01YRgLpbXzRTWkqpMs2xYCZJ"),
    ],
    "Polaris": [
        ("work", "The elevator and the star algorithm are checked: they are in your queue. Next: tests app 0.4.", "session_01YRgLpcv7ihbiaZByZL9Cso"),
        ("archived", "The guide is live. Starts again when you have comments: write them to the manager.", "session_01YRgLpaUSqRiSHyaQmkB3qr", SITE + "guides/polaris-cube/"),
        ("work", "0.3 is live: it moves better on a slow phone. Now 0.4 is tested: a reload keeps your cube. The steps come when you have approved the guide.", "session_01YRgLpaQUTXwZbFHiVovnL7", SITE + "guides/polaris-cube/"),
        ("archived", "All three clips are finished; the last two are in your queue.", "session_01YRgLpYPgXftdrJrR2X3yyb"),
    ],
    "Bandaged 5x5": [
        ("archived", "App 2.16 and the guide are live and tested. Starts again when you have comments.", "session_01YRgLpbDZumUfWytRPKunMB"),
        ("archived", "The guide is live, with new parts for your review.", "session_01YRgLpZXKSLdtdiTm8LkeK8"),
        ("archived", "App 2.16 is live and finished. Starts again when you have comments: write them to the manager.", "session_01YRgLpYUVFd5ExuJeF22k3a", SITE + "apps/bandaged-5x5-step2/"),
        ("closed", "Nothing in work.", ""),
    ],
}

OTHERS = [
    ("Manager", "work", "This is me. Brings your answers to the sessions, and their news to you.", "session_01YRgLpYDGDf9wvbULmxCJH7"),
    ("Home computer", "wait", "All three Polaris clips are drawn. The 3x3 videos and the 2x2 sample are ready.", "session_01YRgLpYm78de65kZ4M4DSwV"),
    ("Google (reserve)", "archived", "Closed, nothing runs there. Starts again if the home computer fails, and draws nothing without your yes.", "session_01YRgLpaVqup5FTN9TLM6KXj"),
    ("Shared code", "archived", "The code that all the apps use. Nothing in work.", "session_01YRgLpaL7n9fNo2UDYEXmrz"),
]

# ended sessions of roles that have a newer one, and tests; each is pushed: (title, what it was, session id)
NOT_ARCHIVED = [("bandaged guide", "Made on 22 December, nothing in work. Only you can archive it: open the chat, then the menu (⋯), Archive.", "session_01YRgLpcSus17HDidjBPZrBE")]
OLD = [
    ("3x3 guide", "The guide with the black cube.", "session_01YRgLpYHANPGAhNpedyx2gF"),
    ("3x3 QA", "The videos checked, English and Hebrew.", "session_01YRgLpaH7TAdm3pLwUrN9jp"),
    ("Test cube QA", "Today, 14:49. A test.", "session_01YRgLpckcUXiDZWd38gXyeZ"),
    ("Test cube app", "Today, 14:50. A test.", "session_01YRgLpb3SCNHgc2M99uPRVq"),
    ("Test cube guide", "Today, 14:50. A test.", "session_01YRgLpcbxpiQao2JW83dPx8"),
    ("Test cube video", "Today, 14:50. A test.", "session_01YRgLpbxnSKkwk7tNeUT13w"),
    ("2x2 guide", "Today, 14:35.", "session_01YRgLpbmjumjrw4KQyu5vRa"),
    ("2x2 guide", "Today, 11:06.", "session_01YRgLpbKvPYVHeYk3qozvUD"),
    ("2x2 video", "Today, 11:06. Never started.", "session_01YRgLpYiVd62Zdhxjvorwao"),
    ("3x3 video", "Today, 10:49.", "session_01YRgLpZfX3y51Rz3AShQ6Xs"),
    ("3x3 app", "Today, 10:47.", "session_01YRgLpZfS6hML9gyv3f4FJc"),
    ("3x3 app", "25 December.", "session_01YRgLpbNWQr4z6Zsu1irjhz"),
    ("3x3 app QA", "25 December.", "session_01YRgLpbyoxFz7qngWg39jeT"),
    ("3x3 cube guide simplification", "25 December.", "session_01YRgLpcQWVsczHfaTHvu4tW"),
    ("Polaris app", "26 December.", "session_01YRgLpbKueNb8zUhE9i343F"),
    ("Polaris video", "26 December.", "session_01YRgLpbQ8torXB76HBqX8BR"),
    ("Polaris Guide", "6 December.", "session_01YRgLpbxmSUQ3CEbY4diqQ7"),
    ("Test QA", "Today, 10:35. A test.", "session_01YRgLpcnGSsmzTz3iPzpqUL"),
    ("Test QA", "Today, 10:32. A test.", "session_01YRgLpbybJEtSmH3ekdtFN6"),
    ("Test role QA", "Today, 10:23. A test.", "session_01YRgLpcFtLDnD53Bfp2UjKQ"),
    ("Rehearsal 2", "Today, 10:34. A test.", "session_01YRgLpYNKRiWkvfLgFwbVMS"),
    ("Rehearsal 3", "Today, 10:35. A test.", "session_01YRgLpcGT4fyLZpM9YuiA1W"),
    ("Test cube app QA", "26 December. A test.", "session_01YRgLpc1BYPkaKYnkh8aaC5"),
    ("Test cube guide", "26 December. A test.", "session_01YRgLpbso3WqAN2m9hh1r1S"),
    ("Test cube app", "26 December. A test.", "session_01YRgLpYt74RDokcTHyhLsaJ"),
    ("Test cube video", "26 December. A test.", "session_01YRgLpYoK5eNTstcSD1bCHc"),
]

TODO = [
    ("Review the Polaris guide", "Best: solve the corners once by hand, only from the text of Step 1. Then the app gets its steps.", SITE + "guides/polaris-cube/"),
    ("Seven more photos of the 2x2", "Your ten are here, and the pictures are drawn from them. Two other things are missing: all six sides of the scrambled cube, to test the app's camera, and the solved cube from a corner, for the top of the guide. Daylight, on a table that isn't white.", ""),
    ("Listen to the Hebrew of the 3x3 videos", "One by one, a long-term task. I remind you every day at 10:23.", ""),
    ("Review the apps", "New versions: 3x3 1.15, 2x2 1.3, Skewb 1.12, bandaged 2.16.", SITE + "apps/"),
    ("Make a new Google secret", "At a computer, two minutes, free. Ask me for the line.", ""),
    ("Archive the old \"bandaged guide\"", "The only ended session that is still open. In its chat: the menu (⋯), Archive.", CHAT + "session_01YRgLpcSus17HDidjBPZrBE"),
    ("Delete archived sessions", "Only if you like: tap a light grey \"Archived\", then delete it from the menu of its chat. No hurry.", "#archived"),
    ("Your queue: five questions, two tasks", "Write \"next\" in the manager's chat.", CHAT + "session_01YRgLpYDGDf9wvbULmxCJH7"),
]

WORD = {"work": "Working", "wait": "Idle", "you": "For you", "archived": "Archived", "closed": "Closed"}
ROLES = ("QA", "Guide", "App", "Video")
e = html.escape


def sticker(role, cube, state, text, sid, url=""):
    inner = f"<b>{role}</b><span>{WORD[state]}</span>"
    return (f'<a class="s {state}" href="{CHAT}{sid}" aria-label="{e(cube)} {role}: {WORD[state]}, open the chat">{inner}</a>'
            if sid else f'<div class="s {state}">{inner}</div>')


def row(name, state, text, sid, url=""):
    assert sid or state != "you", f"{name}: a 'For you' needs its chat"
    assert sid or state != "archived", f"{name}: an 'Archived' needs its chat"
    tag = (f'<a class="tag {state}" href="{CHAT}{sid}" aria-label="{WORD[state]}: open the chat of {e(name)}">{WORD[state]}</a>' if state in ("you", "archived")
           else f'<span class="tag {state}">{WORD[state]}</span>')
    chat = f'<a class="open" href="{CHAT}{sid}" aria-label="Open the chat of {e(name)}">Open chat</a>' if sid and state not in ("you", "archived") else ""
    what = f' <a href="{url}">Open the {"guide" if "/guides/" in url else "app"}</a>' if url else ""
    return f'<li>{tag}<h3>{e(name)}</h3><p>{e(text)}{what}</p>{chat}</li>'


# "Refresh" (Boaz, 2026-12-27: "add to the session page a refresh button"): a comment for the manager, which wakes its session.
# It updates the page, and the open page loads the new version by itself. The artifact declares {"comments": {}} for this.
REFRESH = """{
const button = document.getElementById('refresh'), told = document.getElementById('told'), KEY = 'refresh-asked', WAIT = 5 * 60000;
const made = Number(button.dataset.made);
const show = (label, text) => { button.textContent = label; told.textContent = text; };
const clock = time => new Date(time).toLocaleTimeString('en-GB', { hour: '2-digit', minute: '2-digit' });
let asked = 0;
const keep = time => { asked = time; try { time ? sessionStorage.setItem(KEY, time) : sessionStorage.removeItem(KEY); } catch {} };
const waiting = () => asked && Date.now() - asked < WAIT;
const wait = () => show('Asked, please wait', 'Asked at ' + clock(asked) + '. The manager looks now; this page changes by itself in a minute or two.');
try { asked = Number(sessionStorage.getItem(KEY)) || 0; } catch {}
if (asked && made > asked) { keep(0); show('Refresh', 'Done: new since ' + clock(made) + '.'); }
else if (waiting()) wait();
setInterval(() => { if (asked && !waiting()) { keep(0); show('Refresh', 'No news yet: the manager is busy with something else. Tap to ask again.'); } }, 5000);
button.addEventListener('click', async () => {
  if (button.dataset.busy || waiting()) { if (waiting()) wait(); return; }
  button.dataset.busy = 1;
  show('Asking ...', 'One moment. If a question appears, allow this page to write to the manager.');
  try {
    const comments = await window.claude?.use('comments');
    if (!comments || await comments.canSendToClaude() !== 'available') show('Refresh', 'The manager is not reachable from here now. Write "refresh" in its chat.');
    else {
      const now = Date.now();
      await comments.sendToClaude({ anchor: await comments.anchorFor(button), text: 'Refresh the page "Cube sessions" now.' });
      keep(now); wait();
    }
  } catch (error) {
    show('Refresh', error?.code === 'consent_required' ? 'Not sent: the page needs your OK to write to the manager. Tap again and allow it.' : 'That failed. Write "refresh" in the chat of the manager.');
  }
  delete button.dataset.busy;
});
}"""


def page():
    every = [x[0] for r in ROWS.values() for x in r] + [o[1] for o in OTHERS]
    n = {s: every.count(s) for s in WORD}
    board = "".join(f"<h3>{e(c)}</h3><div class='four'>{''.join(sticker(r, c, *cell) for r, cell in zip(ROLES, cells))}</div>"
                    for c, cells in ROWS.items())
    lists = "".join(f"<section><h2>{e(c)}</h2><ul>{''.join(row(r, *cell) for r, cell in zip(ROLES, cells))}</ul></section>"
                    for c, cells in ROWS.items())
    lists += f"<section><h2>For all cubes</h2><ul>{''.join(row(*o) for o in OTHERS)}</ul></section>"
    old = "".join(row(t, "wait", d, sid) for t, d, sid in NOT_ARCHIVED) + "".join(row(t, "archived", d, sid) for t, d, sid in OLD)
    lists += f"<section class='old' id='archived'><h2>Older sessions</h2><p>Nothing of theirs is in work. Everything needed is on main, or went on in a newer session.</p><ul>{old}</ul></section>"
    todo = "".join(f"<li><h3>{f'<a href={json.dumps(u)}>{e(t)}</a>' if u else e(t)}</h3><p>{e(d)}</p></li>" for t, d, u in TODO)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Cube sessions</title>
<meta name="claude:search" content="Status board of the sessions that work on the cube guides, apps and videos. A black board of coloured stickers shows one row per cube and one sticker per session: working, idle, for you, archived, or closed. Below it, what each session does now, with a link to its chat, and a to-do list.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Rubik:wght@400;500;700&display=swap">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#fff,#0f0f10);--ink:light-dark(#161616,#f4f4f0);--soft:light-dark(#55554f,#b9b9b2);--line:light-dark(#dcdcd6,#34343a);--link:light-dark(#0046ad,#8db8ff)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.5 Rubik,system-ui,sans-serif;overflow-x:clip}}
header,main,.wrap{{max-width:1160px;margin:auto;padding:0 max(16px,4vw)}}
header{{padding-top:28px;padding-bottom:20px}}
h1{{font-size:clamp(32px,6vw,46px);line-height:1.05;margin:0 0 8px}}header p{{margin:0 0 8px;color:var(--soft)}}
.now{{display:flex;flex-wrap:wrap;align-items:center;gap:8px 14px}}#refresh{{font:inherit;font-weight:500;min-height:44px;padding:0 20px;border:0;border-radius:9px;background:#0046ad;color:#fff;cursor:pointer}}#refresh:hover{{background:#003a90}}#refresh:active{{transform:scale(.96)}}#told{{color:var(--ink);font-weight:500}}
.board{{background:#161618;color:#fff;padding:24px 0 30px}}
.board .wrap{{display:grid;grid-template-columns:minmax(0,9rem) minmax(0,1fr);gap:8px 20px;align-items:center}}
.board h3{{margin:0;font-size:18px;font-weight:500}}
.four{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}}
.s{{display:flex;flex-direction:column;justify-content:center;min-height:64px;padding:8px 10px;border-radius:9px;text-decoration:none;line-height:1.25;font-size:14px}}
.s b{{font-size:17px}}
.work{{background:#00793a;color:#fff}}.you{{background:#c01a34;color:#fff}}.wait{{background:#ff8000;color:#161616}}.closed{{background:#3a3a3e;color:#d6d6d1}}.archived{{background:#a6a6aa;color:#161616}}
a:focus-visible{{outline:3px solid #4d94ff;outline-offset:2px}}
.todo{{background:#c01a34;color:#fff;padding:26px 0 30px}}.todo a{{color:#fff}}
h2{{font-size:25px;line-height:1.15;margin:0 0 12px}}
.todo ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px 32px}}
ul{{list-style:none;margin:0;padding:0}}li h3{{margin:0;font-size:17px}}li p{{margin:2px 0 0}}
main{{padding-top:32px;padding-bottom:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:36px 48px}}
main li{{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:2px 10px;align-items:center;padding:12px 0;border-top:1px solid var(--line)}}
main li p{{grid-column:1/-1;color:var(--soft)}}
.tag{{border-radius:6px;padding:2px 8px;font-size:13px;font-weight:500}}
main p a{{color:var(--link)}}.s.you span,.s.archived span,a.tag{{text-decoration:underline;text-underline-offset:3px}}
a.tag{{display:inline-flex;align-items:center;min-height:44px;font-size:15px;padding:0 12px}}
.open{{grid-column:3;grid-row:1;color:var(--link);display:inline-flex;align-items:center;min-height:44px;font-size:15px}}
@media(max-width:640px){{.board .wrap{{grid-template-columns:minmax(0,1fr);gap:6px}}.board h3{{margin-top:8px;font-size:16px}}.s{{padding:8px;font-size:13px}}.s b{{font-size:16px}}}}
.old{{grid-column:1/-1}}.old>p{{margin:0 0 12px;color:var(--soft)}}.old ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:0 48px}}
</style></head><body>
<header><h1>Cube sessions</h1><p class="now"><button id="refresh" type="button" data-made="{int(datetime.now().timestamp() * 1000)}">Refresh</button><span id="told" role="status"></span></p><p>As of {e(STAMP)}, your time. {n['work']} work, {n['wait']} are idle, {n['archived']} are archived, {n['closed']} are closed. {str(n['you']) + ' need your answer in their chat' if n['you'] else 'No chat needs an answer from you'}. Tap a sticker to open the chat of its session. The manager looks every ten minutes and updates the page when something has changed. Refresh asks for a new look now.</p><p><b>Idle:</b> the session is open and has nothing to do now. <b>Archived:</b> the session has ended and I have closed it, nothing is in work and everything needed is on main; tap it to open the chat, and delete it there if you like. Something of it may still wait for your look, any time: that stays in the issues. <b>Closed:</b> no session is left. When there is work, a new one starts.</p></header>
<div class="board"><div class="wrap">{board}</div></div>
<div class="todo"><div class="wrap"><h2>What waits for you</h2><ul>{todo}</ul></div></div>
<main>{lists}</main>
<script>{REFRESH}</script>
</body></html>
"""


if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(page())
