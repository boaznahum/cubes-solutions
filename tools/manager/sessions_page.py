"""The page "Cube sessions" for Boaz: every session, its state and what it does now (Boaz, 2026-12-27).

    python3 tools/manager/sessions_page.py OUT.html

Change STAMP, ROWS, OTHERS and TODO, run it, publish OUT.html again on the same artifact (its address is in the
manager's memory, never in git). States: work; wait, on the page "Idle" (its work is done, or it waits for another session or a
review); you: only when Boaz must answer IN that chat (Boaz opened a "For you" and found an idle session, 2026-12-27);
closed. A page to review stands in TODO, and its session is idle.
"""
import html
import json
import sys

STAMP = "27 December, 16:24"
CHAT = "https://claude.ai/code/"
SITE = "https://boaznahum.github.io/cubes-solutions/"

# cube: (QA, Guide, App, Video), each one (state, what it does now, session id); A page to review can
# follow as a fourth value. "For you" looks like a link and opens the chat of the session (Boaz, 2026-12-27); the page has its own link
ROWS = {
    "3x3": [
        ("work", "Tests app 1.15 and checks the finished videos, one part after the other. Part 1 is checked.", "session_01YRgLpaH7TAdm3pLwUrN9jp"),
        ("closed", "The guide is live. Nothing in work.", ""),
        ("wait", "Has built 1.15: a second tap on Next goes straight to the next move. Waits for the QA's test.", "session_01YRgLpYqVZ5taXYG2Uxn1SP"),
        ("work", "Makes the seven parts and the full video, English and Hebrew.", "session_01YRgLpZeW2vCDHyhh8pAnHw"),
    ],
    "2x2": [
        ("work", "Tests app 1.2 and checks the video sample.", "session_01YRgLpbRkszsPoFGJZN8u3C"),
        ("work", "Puts your advanced algorithm for two swapped corners in, and no more links to the 3x3 guide for a step.", "session_01YRgLpba9A4G7evyEXbtxem"),
        ("work", "Tests your own sequence for two swapped corners, also in cubesolve. Then 1.2, the second tap on Next.", "session_01YRgLpb8tcwdaoJKCmiY4Gq"),
        ("work", "The sample for you, 26 seconds, is ordered from the home computer, English and Hebrew.", "session_01YRgLpavZiEwDeyjpSEXBTu"),
    ],
    "Skewb": [
        ("wait", "App 1.12 is live and tested. Nothing open.", "session_01YRgLpYZcpupFi5uwpVvawu"),
        ("closed", "The guide is live. Nothing in work.", ""),
        ("wait", "1.12 is live: the second tap on Next. Nothing open.", "session_01YRgLpbgPhsMND2dTyuJ5kH"),
        ("closed", "No videos ordered yet.", ""),
    ],
    "Polaris": [
        ("work", "Leads the three clips and checks them.", "session_01YRgLpcv7ihbiaZByZL9Cso"),
        ("closed", "The guide is live. Starts again when you have comments: write them to the manager.", "", SITE + "guides/polaris-cube/"),
        ("work", "Brings its tests to the site. Builds the steps when you have approved the guide.", "session_01YRgLpaQUTXwZbFHiVovnL7", SITE + "guides/polaris-cube/"),
        ("work", "Makes sure that no piece goes through another, then orders the three clips.", "session_01YRgLpYPgXftdrJrR2X3yyb"),
    ],
    "Bandaged 5x5": [
        ("wait", "Nothing in work. The second tap on Next is tested and works.", "session_01YRgLpbDZumUfWytRPKunMB"),
        ("closed", "The guide is live, with new parts for your review.", ""),
        ("wait", "App 2.16 is live and finished. Starts again when you have comments: write them to the manager.", "session_01YRgLpYUVFd5ExuJeF22k3a", SITE + "apps/bandaged-5x5-step2/"),
        ("closed", "Nothing in work.", ""),
    ],
}

OTHERS = [
    ("Manager", "work", "This is me. Brings your answers to the sessions, and their news to you.", "session_01YRgLpYDGDf9wvbULmxCJH7"),
    ("Home computer", "work", "Puts the 3x3 videos together. Next: the 2x2 sample, then the Polaris clips.", "session_01YRgLpYm78de65kZ4M4DSwV"),
    ("Google (reserve)", "wait", "The comparison is done. It draws nothing without your yes.", "session_01YRgLpaVqup5FTN9TLM6KXj"),
    ("Shared code", "closed", "The code that all the apps use. Nothing in work.", ""),
]

TODO = [
    ("Review the Polaris guide", "Best: solve the corners once by hand, only from the text of Step 1. Then the app gets its steps.", SITE + "guides/polaris-cube/"),
    ("Send seven photos of the 2x2", "Six of the scrambled cube, one of each side; one of the solved cube from a corner. Daylight, on a table that isn't white.", ""),
    ("Review the apps", "Skewb and bandaged 2.16. The 3x3 gets a new version soon.", SITE + "apps/"),
    ("Make a new Google secret", "At a computer, two minutes, free. Ask me for the line.", ""),
    ("Archive four old sessions", "The old \"2x2 video\", \"Bandaged   app\" and \"bandaged guide\", and the empty \"New session\".", ""),
    ("Answer three questions", "Write \"next q\" in the manager's chat.", CHAT + "session_01YRgLpYDGDf9wvbULmxCJH7"),
]

WORD = {"work": "Working", "wait": "Idle", "you": "For you", "closed": "Closed"}
ROLES = ("QA", "Guide", "App", "Video")
e = html.escape


def sticker(role, cube, state, text, sid, url=""):
    inner = f"<b>{role}</b><span>{WORD[state]}</span>"
    return (f'<a class="s {state}" href="{CHAT}{sid}" aria-label="{e(cube)} {role}: {WORD[state]}, open the chat">{inner}</a>'
            if sid else f'<div class="s {state}">{inner}</div>')


def row(name, state, text, sid, url=""):
    assert sid or state != "you", f"{name}: a 'For you' needs its chat"
    tag = (f'<a class="tag you" href="{CHAT}{sid}" aria-label="For you: open the chat of {e(name)}">For you</a>' if state == "you"
           else f'<span class="tag {state}">{WORD[state]}</span>')
    chat = f'<a class="open" href="{CHAT}{sid}" aria-label="Open the chat of {e(name)}">Open chat</a>' if sid else ""
    what = f' <a href="{url}">Open the {"guide" if "/guides/" in url else "app"}</a>' if url else ""
    return f'<li>{tag}<h3>{e(name)}</h3><p>{e(text)}{what}</p>{chat}</li>'


def page():
    every = [x[0] for r in ROWS.values() for x in r] + [o[1] for o in OTHERS]
    n = {s: every.count(s) for s in WORD}
    board = "".join(f"<h3>{e(c)}</h3><div class='four'>{''.join(sticker(r, c, *cell) for r, cell in zip(ROLES, cells))}</div>"
                    for c, cells in ROWS.items())
    lists = "".join(f"<section><h2>{e(c)}</h2><ul>{''.join(row(r, *cell) for r, cell in zip(ROLES, cells))}</ul></section>"
                    for c, cells in ROWS.items())
    lists += f"<section><h2>For all cubes</h2><ul>{''.join(row(*o) for o in OTHERS)}</ul></section>"
    todo = "".join(f"<li><h3>{f'<a href={json.dumps(u)}>{e(t)}</a>' if u else e(t)}</h3><p>{e(d)}</p></li>" for t, d, u in TODO)
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Cube sessions</title>
<meta name="claude:search" content="Status board of the sessions that work on the cube guides, apps and videos. A black board of coloured stickers shows one row per cube and one sticker per session: working, idle, for you, or closed. Below it, what each session does now, with a link to its chat, and a to-do list.">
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
.board{{background:#161618;color:#fff;padding:24px 0 30px}}
.board .wrap{{display:grid;grid-template-columns:minmax(0,9rem) minmax(0,1fr);gap:8px 20px;align-items:center}}
.board h3{{margin:0;font-size:18px;font-weight:500}}
.four{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:7px}}
.s{{display:flex;flex-direction:column;justify-content:center;min-height:64px;padding:8px 10px;border-radius:9px;text-decoration:none;line-height:1.25;font-size:14px}}
.s b{{font-size:17px}}
.work{{background:#00793a;color:#fff}}.you{{background:#c01a34;color:#fff}}.wait{{background:#ffd500;color:#161616}}.closed{{background:#e6e6e1;color:#4a4a45}}
.board .closed{{background:#3a3a3e;color:#c9c9c4}}
a:focus-visible{{outline:3px solid #4d94ff;outline-offset:2px}}
.todo{{background:#c01a34;color:#fff;padding:26px 0 30px}}.todo a{{color:#fff}}
h2{{font-size:25px;line-height:1.15;margin:0 0 12px}}
.todo ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px 32px}}
ul{{list-style:none;margin:0;padding:0}}li h3{{margin:0;font-size:17px}}li p{{margin:2px 0 0}}
main{{padding-top:32px;padding-bottom:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:36px 48px}}
main li{{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:2px 10px;align-items:center;padding:12px 0;border-top:1px solid var(--line)}}
main li p{{grid-column:1/-1;color:var(--soft)}}
.tag{{border-radius:6px;padding:2px 8px;font-size:13px;font-weight:500}}
main p a{{color:var(--link)}}.s.you span,a.tag{{text-decoration:underline;text-underline-offset:3px}}
a.tag{{display:inline-flex;align-items:center;min-height:44px;font-size:15px;padding:0 12px;color:#fff}}
.open{{grid-column:3;grid-row:1;color:var(--link);display:inline-flex;align-items:center;min-height:44px;font-size:15px}}
@media(max-width:640px){{.board .wrap{{grid-template-columns:minmax(0,1fr);gap:6px}}.board h3{{margin-top:8px;font-size:16px}}.s{{padding:8px;font-size:13px}}.s b{{font-size:16px}}}}
</style></head><body>
<header><h1>Cube sessions</h1><p>As of {e(STAMP)}, your time. {n['work']} work, {n['wait']} are idle, {n['closed']} are closed. {str(n['you']) + ' need your answer in their chat' if n['you'] else 'No chat needs an answer from you'}. Tap a sticker to open the chat of its session. This page doesn't change by itself: ask the manager for a new one.</p><p><b>Idle:</b> the session is open and has nothing to do now. <b>Closed:</b> no session runs, all its work is saved, and a new one starts when there is work.</p></header>
<div class="board"><div class="wrap">{board}</div></div>
<div class="todo"><div class="wrap"><h2>What waits for you</h2><ul>{todo}</ul></div></div>
<main>{lists}</main>
</body></html>
"""


if __name__ == "__main__":
    open(sys.argv[1], "w", encoding="utf-8").write(page())
