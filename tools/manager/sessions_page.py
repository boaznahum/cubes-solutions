"""The page "Cube sessions" for Boaz: every session, its state and what it does now (Boaz, 2026-12-27).

    python3 tools/manager/sessions_page.py OUT.html

Change ROWS, OTHERS, OLD and TODO, run it (the time is written by itself; it is the SessionsWatcher's job), publish OUT.html again on the same artifact (its address is in the
manager's memory, never in git). States: work; wait, on the page "Idle" (its work is done, nothing is left to do); blocked (yellow, "Blocked by you"): work is left, but it can't go on without Boaz; held (blue, "Blocked by others", Boaz, 2026-12-28):
it waits for another session. Both texts begin with "Blocked by ..." (Boaz, 2026-12-27: "don't say idle, say blocked");
you: only when Boaz must answer IN that chat (Boaz opened a "For you" and found an idle session, 2026-12-27);
archived, "Archived": ended, its work and memory are pushed; it opens the chat, where Boaz deletes it (only Boaz can;
Boaz, 2026-12-27); closed: no session is left. A page to review stands in TODO.
A session blocked by Boaz has an entry in DO (Boaz, 2026-12-27: "It should be easier for me when I block on something to see what I
can do"): the question, what to open, and what to write. Its yellow sticker jumps there, not to its chat, where nothing is to be found.
Private links (Drive) never stand here: DO names them, and links.json beside OUT.html has them, {"name": "https://..."}; they are in
the manager's memory "private links".
"""
import html
import json
import pathlib
import subprocess
import sys
from datetime import datetime
from zoneinfo import ZoneInfo

STAMP = datetime.now(ZoneInfo("Asia/Jerusalem")).strftime("%-d %B, %H:%M")
CHAT = "https://claude.ai/code/"
SITE = "https://boaznahum.github.io/cubes-solutions/"

# cube: (QA, Guide, App, Video), each one (state, what it does now, session id); A page to review can
# follow as a fourth value. "For you" looks like a link and opens the chat of the session (Boaz, 2026-12-27); the page has its own link
ROWS = {
    "Bandaged 3x3 2x1 Tiles": [
        ('archived', 'Shut down.', 'session_01YRgLpc9AmKmPqfr5fGPVYC'),
        ('archived', 'Shut down. The guide is live.', 'session_01YRgLpZoBvLyNms6idjkvvi'),
        ('archived', 'Shut down. App 0.7 is live.', 'session_01YRgLpYYP9zAResXm4pfiox'),
        ('archived', 'Shut down. Eight films in Drive wait for your review (#252).', 'session_01YRgLpbE3BE4o2u6yNRAFWT'),
    ],
    "3x3": [
        ('archived', 'Shut down. App 1.41 is live; 1.42 (Moves list, arrows) is not on main and needs a full test.', 'session_01YRgLpbD7cvPoDFkRN3GK8B'),
        ('archived', 'Shut down. Done, all on main.', 'session_01YRgLpakjsH54qFHYiQzAkR'),
        ('archived', 'Shut down. The 1.42 work is committed, half done.', 'session_01YRgLpcrL1yDjfq5XQB2v8m'),
        ('archived', 'Shut down. The videos can be uploaded from For YouTube.', 'session_01YRgLpcSxqqT53kBRfWFyoS'),
    ],
    "2x2": [
        ("archived", "Shut down.", "session_01YRgLpYL41LUCwm6tWg2kxS"),
        ("archived", "Shut down. Nothing left off main.", "session_01YRgLpa9RLeJRpWogfQu63H"),
        ("archived", "Shut down. App 1.25 is on main.", "session_01YRgLpYtNSNvyXTKt8f8o77"),
        ("archived", "Shut down. The sample with the logo is made.", "session_01YRgLpb599fu6dsJbY1e8KT"),
    ],
    "Skewb": [
        ('archived', 'Shut down on your word. App 1.18 is live.', 'session_01YRgLpZB6mTfj5tTBQ2bAdR'),
        ('archived', 'Shut down. Nothing left off main.', 'session_01YRgLpc6NLRQLES4evR1UsS'),
        ('archived', 'Shut down. App 1.18 is live.', 'session_01YRgLpaPLzJA8oJnP1Nvu6v'),
        ('archived', 'Shut down. No videos in work.', 'session_01YRgLpbneycAcbVbGgwa8XK'),
    ],
    "Polaris": [
        ('archived', 'Shut down. Asks: how to send the star clip, through your computer or as a smaller file?', 'session_01YRgLpcfe64aYHWc8fkQtoy'),
        ('archived', 'Shut down. Your review of the open items, any time.', 'session_01YRgLpZQvTyx2c8ZDbo1DTr', SITE + 'guides/polaris-cube/'),
        ('archived', 'Shut down.', 'session_01YRgLpZ5zviQ7jM1y2sYG2r', SITE + 'apps/polaris-cube/'),
        ('archived', 'Shut down.', 'session_01YRgLpa8NajzTKMLX7W7fgf'),
    ],
    "Bandaged 5x5": [
        ('archived', 'Shut down on your word. Nothing left off main.', 'session_01YRgLpbXHWcAQXVXRT1PA99'),
        ('archived', 'Shut down. Nothing left off main.', 'session_01YRgLpczf5U72b8C7H5sMVn'),
        ('archived', 'Shut down. Nothing left off main.', 'session_01YRgLpbjtHfPqDRygzhw31E', SITE + "apps/bandaged-5x5-step2/"),
        ('archived', 'Shut down. Nothing left off main.', 'session_01YRgLpbe53QYohBF73eZrw3'),
    ],
    "Five Axis 5x5": [
        ("archived", "Finished: the whole guide is checked and live. Opens again after your try on the puzzle or your comments.", "session_01YRgLpYD3p1cuXv9QkuZpsX"),
        ("archived", "Finished and live: realistic pictures from your photos, a recipe for 1a, corrected texts.", "session_01YRgLpZKzJR3S2wYSGaMQpc", SITE + "guides/shengshou-five-axis-5x5/"),
        ("closed", "No app.", ""),
        ("closed", "No videos.", ""),
    ],
}

OTHERS = [
    ('Manager', 'archived', 'Shut down on your word, with all its teams. Say “start the manager” to the SessionsWatcher.', 'session_01YRgLpchH4D31L1PUdXnt6Z'),
    ('SessionsWatcher', 'wait', 'Makes this page. No timers.', 'session_01YRgLpbjL45Pn46JaxfxZiM'),
    ('Home computer', 'wait', 'Open, nothing asked of it.', 'session_01YRgLpbKV71d4GnZf6phYaJ'),
    ('Google (reserve)', 'archived', 'Closed, nothing runs there. Starts again if the home computer fails, and draws nothing without your yes.', 'session_01YRgLpaVqup5FTN9TLM6KXj'),
    ('Shared code', 'archived', 'Shut down. Published 2x2 1.31, Skewb 1.31 and bandaged 2.36 for your review.', 'session_01YRgLpa3nkcvXXHL6YuQfDF'),
    ('Logo design', 'closed', 'Deleted. The logo is on main.', ''),
    ('Google Photos', 'archived', 'No Google Photos connector was found.', 'session_01YRgLpYme8ednsZw5xwpSL8'),
    ("Cache question", "archived", "Explained the cache in a file for you.", "session_01YRgLpbPRUkxCvQMaz6io7w"),
    ('Usage report', 'archived', 'Made your usage report again.', 'session_01YRgLpcXzT3zpL81sp6bzAr'),
    ("Temporary session", "archived", "Shut down. The new public address is live.", "session_01YRgLpYwEaUH1HV7FzXUJpT"),
]

# ended sessions of roles that have a newer one, and tests; each is pushed: (title, what it was, session id)
NOT_ARCHIVED = []
OLD = [
    ('3x3 QA', "1 January.", 'session_01YRgLpaRTVnYXaxeZYJJTSN'),
    ('3x3 app', "1 January.", 'session_01YRgLpZtB4rHHy4MhQmRa1z'),
    ('Polaris QA', "1 January.", 'session_01YRgLpZPa7NpfJAZRyzACmX'),
    ('Polaris guide', "1 January.", 'session_01YRgLpYYz8FBnYUb6cQfpvK'),
    ('Polaris app', "1 January.", 'session_01YRgLpcjta4KCDRYGvagtxQ'),
    ('Polaris video', "1 January.", 'session_01YRgLpbXtUVKSBLpDTEqQFq'),
    ('video-creation-hw-server', "1 January.", 'session_01YRgLpcNrnYz4zqYj4cdmkz'),
    ("2x2 video", "29 December, 16:18.", "session_01YRgLpa4XATNxBpGPkfXERd"),
    ("2x2 guide", "29 December.", "session_01YRgLpcH8jgRy95KwaaLjnm"),
    ("2x2 video", "29 December.", "session_01YRgLpZ64tuQ2SBZELDJugh"),
    ("2x2 QA", "29 December.", "session_01YRgLpccd1qN4YQWuea39Sm"),
    ("2x2 app", "29 December.", "session_01YRgLpbHZ1jxwqB1oN2cpSk"),
    ("3x3 QA", "28 December.", "session_01YRgLpaLZ5JY2vf36JYYwTV"),
    ("3x3 guide", "28 December.", "session_01YRgLpZtKzSRJWMhC5i5J6i"),
    ("3x3 app", "28 December.", "session_01YRgLpazTrc6Bsb23fp3KLm"),
    ("3x3 video", "28 December.", "session_01YRgLpbLJDpMkN8d74MmKMv"),
    ("3x3 QA", "28 December, 23:53.", "session_01YRgLpYu7LSEYavN68BtMxB"),
    ("2x2 QA", "28 December, 23:47.", "session_01YRgLpcCqXdAukM7HyJ5MYi"),
    ("Temporary session", "28 December. The Google voice key.", "session_01YRgLpcGJP4ei8ypg5h9mKh"),
    ("Polaris QA", "28 December.", "session_01YRgLpcaWm63WXW37P1Manj"),
    ('3x3 QA', '28 December.', 'session_01YRgLpaH9g3vp1AxUxrEHSX'),
    ('3x3 guide', '28 December.', 'session_01YRgLpZT2UrnBF4vGQwUu5m'),
    ('3x3 app', '28 December.', 'session_01YRgLpaRdAB5mb1PoZBSozS'),
    ('3x3 video', '28 December.', 'session_01YRgLpcvMc2ZnBwPukhRHoJ'),
    ('2x2 QA', '28 December.', 'session_01YRgLpYZnjrQcrnsq46TGTM'),
    ('2x2 guide', '28 December.', 'session_01YRgLpaJou6McS2v9sMu1aD'),
    ('2x2 app', '28 December.', 'session_01YRgLpZHZxWgRyiaSHQBLEf'),
    ('2x2 video', '28 December.', 'session_01YRgLpb7ZFx6AFHKFJbWVbv'),
    ('Skewb QA', '28 December.', 'session_01YRgLpZ9CvD6g3WAb1CeT8E'),
    ('Skewb app', '28 December.', 'session_01YRgLpbnEgqFh9Bd6pHyEnE'),
    ('Skewb video', '28 December.', 'session_01YRgLpbXzRTWkqpMs2xYCZJ'),
    ('Polaris QA', '28 December.', 'session_01YRgLpbJDDBeMnoNuHuqByo'),
    ('Polaris guide', '28 December.', 'session_01YRgLpcbtcFoS2jrk8Yjw8S'),
    ('Polaris app', '28 December.', 'session_01YRgLpZJhArAweRQQxstCnW'),
    ('Polaris video', '28 December.', 'session_01YRgLpYX6XHwgNSZ9yLrKWf'),
    ('Bandaged 5x5 QA', '28 December.', 'session_01YRgLpZAnvAZuDv6nRs6hPr'),
    ('Bandaged 5x5 guide', '28 December.', 'session_01YRgLpZXKSLdtdiTm8LkeK8'),
    ('Bandaged 5x5 app', '28 December.', 'session_01YRgLpZYNCYjDJ754N94ixx'),
    ('SessionsWatcher', '28 December.', 'session_01YRgLpZzjTiwQ5iiEzJzz8u'),
    ('Shared code', '28 December.', 'session_01YRgLpYLmA7DHmMTMGhkKq4'),
    ('3x3 app', '28 December.', 'session_01YRgLpZRkpWCqRm7AmAK53W'),
    ('Skewb QA', '28 December.', 'session_01YRgLpaF2SNKs7qugihXLdM'),
    ('Cube manager', '28 December.', 'session_01YRgLpYteocvG2XwwBDo7s2'),
    ('Bandaged 5x5 QA', '28 December.', 'session_01YRgLpZCtRarTLj4E2hFWV8'),
    ('Bandaged 5x5 video', '28 December.', 'session_01YRgLpYSXBekb3igfgfLx6h'),
    ('Bandaged 5x5 guide', '28 December.', 'session_01YRgLpaKgUQoPivq2JWpf7N'),
    ('Bandaged 5x5 app', '28 December.', 'session_01YRgLpcMtFGd4R6J8vy4BnE'),
    ("Polaris QA", "28 December, 19:13.", "session_01YRgLpaYcrH1976jXCkcKZM"),
    ("Bandaged 5x5 QA", "28 December, 19:12.", "session_01YRgLpcxkjFjHWkx6hQALJp"),
    ("3x3 QA", "28 December, 19:11.", "session_01YRgLpbMJjM3gsep11STdRN"),
    ("2x2 QA", "28 December, 19:10.", "session_01YRgLpa6cfLnCRrdk2ydpBf"),
    ("Cube manager", "28 December, 18:52.", "session_01YRgLpbLcaCMPNhnVyNLFRC"),
    ("Skewb QA", "28 December, 17:27.", "session_01YRgLpaisk8VXDA9S1XpMNo"),
    ("Skewb QA", "28 December.", "session_01YRgLpbyTN3P1tJMoMyefgU"),
    ("Cube manager", "28 December, 16:56.", "session_01YRgLpZSAt3HYHuteYLrtvL"),
    ("Polaris QA", "28 December, 16:55.", "session_01YRgLpcM67Z4FJvDyA3Woqh"),
    ("Bandaged 5x5 QA", "28 December, 16:54.", "session_01YRgLpaw6iDnxwAFLogADgw"),
    ("3x3 QA", "28 December, 16:53.", "session_01YRgLpZj3disttP7DH5AkEB"),
    ("2x2 QA", "28 December, 16:52.", "session_01YRgLpaZpnU4GseE6e4cB19"),
    ("Cube manager", "28 December, 14:53.", "session_01YRgLpbrF2cmjNzCe6BWLvL"),
    ("Polaris QA", "28 December, 14:51.", "session_01YRgLpZvv2BprbwWNFT9tiS"),
    ("Bandaged 5x5 QA", "28 December, 14:49.", "session_01YRgLpc14cH5qQPRgSZ2Yky"),
    ("3x3 QA", "28 December, 14:48.", "session_01YRgLpbatK2foix2c86Zfpv"),
    ("2x2 QA", "28 December, 14:47.", "session_01YRgLpc2fqVYg3e7BMbPpjZ"),
    ("Cube manager", "28 December, 12:46.", "session_01YRgLpYDGDf9wvbULmxCJH7"),
    ("3x3 QA", "28 December, 12:44.", "session_01YRgLpZmDrKU6U6nFtu7dNd"),
    ("2x2 QA", "28 December, 12:42.", "session_01YRgLpZfixFfH9oCMXrSeAr"),
    ("Bandaged 5x5 QA", "28 December, 12:41.", "session_01YRgLpYkPUD5tJtjWhxBHFq"),
    ("Polaris QA", "28 December, 12:30.", "session_01YRgLpZgHgmKCw8TV3vg1Ae"),
    ("2x2 app", "27 December, 22:47.", "session_01YRgLpYEfoHxTyDsPvRVUiD"),
    ("3x3 app", "27 December, 19:31.", "session_01YRgLpZpJtbXUmsGHgaaX4J"),
    ("3x3 QA", "27 December, 19:33.", "session_01YRgLpbh2ePmjaH8UeBr5mY"),
    ("2x2 video", "27 December, 19:48.", "session_01YRgLpavZiEwDeyjpSEXBTu"),
    ("Polaris app", "28 December, 05:36.", "session_01YRgLpaQUTXwZbFHiVovnL7"),
    ("2x2 QA", "27 December, 22:49.", "session_01YRgLpauPX3ran18DoU2AhC"),
    ("Polaris QA", "28 December, 05:41.", "session_01YRgLpcv7ihbiaZByZL9Cso"),
    ("Skewb app", "27 December.", "session_01YRgLpbgPhsMND2dTyuJ5kH"),
    ("Bandaged 5x5 app", "27 December.", "session_01YRgLpYUVFd5ExuJeF22k3a"),
    ("Skewb QA", "27 December.", "session_01YRgLpYZcpupFi5uwpVvawu"),
    ("Bandaged 5x5 QA", "27 December.", "session_01YRgLpbDZumUfWytRPKunMB"),
    ("Shared code", "27 December.", "session_01YRgLpaL7n9fNo2UDYEXmrz"),
    ("Five Axis 3x3 QA", "27 December, 22:00. Opened by mistake.", "session_01YRgLpcAFkGe31RpmYMMguf"),
    ("Five Axis 3x3 guide", "27 December, 22:01. Opened by mistake.", "session_01YRgLpc9EjiEYaKdj7nb9Y3"),
    ("Polaris video", "27 December, 16:08. The pictures of the three clips.", "session_01YRgLpYPgXftdrJrR2X3yyb"),
    ("Polaris guide", "27 December, 14:09.", "session_01YRgLpaUSqRiSHyaQmkB3qr"),
    ("bandaged guide", "22 December.", "session_01YRgLpcSus17HDidjBPZrBE"),
    ("3x3 guide", "The guide with the black cube.", "session_01YRgLpYHANPGAhNpedyx2gF"),
    ("3x3 QA", "The videos checked, English and Hebrew.", "session_01YRgLpaH7TAdm3pLwUrN9jp"),
    ("Test cube QA", "27 December, 14:49. A test.", "session_01YRgLpckcUXiDZWd38gXyeZ"),
    ("Test cube app", "27 December, 14:50. A test.", "session_01YRgLpb3SCNHgc2M99uPRVq"),
    ("Test cube guide", "27 December, 14:50. A test.", "session_01YRgLpcbxpiQao2JW83dPx8"),
    ("Test cube video", "27 December, 14:50. A test.", "session_01YRgLpbxnSKkwk7tNeUT13w"),
    ("2x2 app", "27 December, 11:06.", "session_01YRgLpb8tcwdaoJKCmiY4Gq"),
    ("2x2 QA", "27 December, 11:06.", "session_01YRgLpbRkszsPoFGJZN8u3C"),
    ("2x2 guide", "27 December, 16:19.", "session_01YRgLpba9A4G7evyEXbtxem"),
    ("2x2 guide", "27 December, 14:35.", "session_01YRgLpbmjumjrw4KQyu5vRa"),
    ("2x2 guide", "27 December, 11:06.", "session_01YRgLpbKvPYVHeYk3qozvUD"),
    ("2x2 video", "27 December, 11:06. Never started.", "session_01YRgLpYiVd62Zdhxjvorwao"),
    ("3x3 video", "27 December, 10:49.", "session_01YRgLpZfX3y51Rz3AShQ6Xs"),
    ("3x3 app", "27 December, 10:47.", "session_01YRgLpZfS6hML9gyv3f4FJc"),
    ("3x3 app", "25 December.", "session_01YRgLpbNWQr4z6Zsu1irjhz"),
    ("3x3 app QA", "25 December.", "session_01YRgLpbyoxFz7qngWg39jeT"),
    ("3x3 cube guide simplification", "25 December.", "session_01YRgLpcQWVsczHfaTHvu4tW"),
    ("Polaris app", "26 December.", "session_01YRgLpbKueNb8zUhE9i343F"),
    ("Polaris video", "26 December.", "session_01YRgLpbQ8torXB76HBqX8BR"),
    ("Polaris Guide", "6 December.", "session_01YRgLpbxmSUQ3CEbY4diqQ7"),
    ("Test QA", "27 December, 10:35. A test.", "session_01YRgLpcnGSsmzTz3iPzpqUL"),
    ("Test QA", "27 December, 10:32. A test.", "session_01YRgLpbybJEtSmH3ekdtFN6"),
    ("Test role QA", "27 December, 10:23. A test.", "session_01YRgLpcFtLDnD53Bfp2UjKQ"),
    ("Rehearsal 2", "27 December, 10:34. A test.", "session_01YRgLpYNKRiWkvfLgFwbVMS"),
    ("Rehearsal 3", "27 December, 10:35. A test.", "session_01YRgLpcGT4fyLZpM9YuiA1W"),
    ("Test cube app QA", "26 December. A test.", "session_01YRgLpc1BYPkaKYnkh8aaC5"),
    ("Test cube guide", "26 December. A test.", "session_01YRgLpbso3WqAN2m9hh1r1S"),
    ("Test cube app", "26 December. A test.", "session_01YRgLpYt74RDokcTHyhLsaJ"),
    ("Test cube video", "26 December. A test.", "session_01YRgLpYoK5eNTstcSD1bCHc"),
]

# what Boaz can do for a blocked session: session id: (question, how, names of the links in links.json, what to write), e.g.
# "session_...": ("2x2 video: is the sample right?", "Watch it, 26 seconds.", ["2x2 sample, English"], "“2x2 sample yes”, or what to change.")
DO = {}

# who blocks each "held" session (Boaz, 2026-12-28: "say by whom blocked"): every held one needs its name here
BY = {}

# Questions with buttons that stand open in a session's own chat (get_session: external_metadata.open_ask; its words:
# list_events, the last WrapUp or AskUserQuestion). Boaz, 2026-12-28: "infra wait for my question ... it is not
# reflected in the map". Session id: (who, the question). Its sticker is "Blocked by you" whatever else it does.
ASKS = {}
for sid, (who, question) in ASKS.items():
    DO[sid] = (f"{who} asks you: {question}", "The buttons for your answer are in its chat.", [], "")
    ROWS = {c: [("blocked", f"Blocked by your answer: {question}", *cell[2:]) if cell[2] == sid else cell for cell in cells] for c, cells in ROWS.items()}
    OTHERS = [(o[0], "blocked", f"Blocked by your answer: {question}", *o[3:]) if o[3] == sid else o for o in OTHERS]

# the newest version of every video (Boaz, 2026-12-27: "How I get a quick access to all videos?"): (cube, [(what, [(button, link)])]).
# A link is https://... when it is public, else its name in links.json
PARTS = ("The full video", "1 The story", "2 White cross", "3 White corners", "4 Second layer", "5 Yellow cross", "6 Yellow corners in place", "7 Turn the yellow corners")
VIDEOS = [
    ("For YouTube", [("The new videos", [("2x2 folder", "2x2 YouTube folder"), ("3x3 folder", "3x3 YouTube folder")])]),
    ("3x3", [("English, with your GAN", [(t, f"3x3 GAN {n}") for n, t in enumerate(PARTS)]),
             ("Old cube, Hebrew voice, to be corrected", [(t, f"3x3 Hebrew {n}") for n, t in enumerate(PARTS)])]),
    ("2x2", [("English", [(t, f"2x2 English {n}") for n, t in enumerate(("1 The story", "2 First layer", "3 Yellow corners in place", "4 Turn the yellow corners"), 1)])]),
    ("Polaris", [("Clips, English voice", [(t, f"Polaris English {t}") for t in ("Full corner turn", "Elevator", "Star algorithm")])]),
    ("Bandaged 5x5", [("On YouTube", [("The full solution, 63 minutes", "https://youtu.be/UPlcvhL_EKM"), ("Step 2 cases, 16 minutes", "https://youtu.be/ypQKJUOwzPE")])]),
]

TODO = [
    ("Review and publish the new videos", "2x2: five videos with the Hebrew voice. 3x3: eight videos in English. The folders are under All videos.", ""),
    ("Listen to the Hebrew of the 3x3 videos", "One by one, a long-term task. Write “next long task” when you want it.", ""),
    ("Try Auto in the apps", "The new switch that plays the solution by itself, and the speed button.", SITE + "apps/"),
    ("Review the apps", "New versions of all five apps are live.", SITE + "apps/"),
    ("Questions waiting for you", "2e, 2j, 2u and 2w are queued. Say “start the manager” to the SessionsWatcher when you want them.", CHAT + "session_01YRgLpbjL45Pn46JaxfxZiM"),
]

# model and effort level of every open session (Boaz, 2026-12-27). Never assumed (Boaz, 2026-12-28: "It should check, not assuming"):
# each session writes its own in its role on the inbox branch (role.sh). For one that hasn't yet, MODEL and EFFORT hold what the
# manager read with get_session; neither: the page says "not checked".
MODEL = {sid: "Sonnet 5.6" for sid in ("session_01YRgLpchH4D31L1PUdXnt6Z", "session_01YRgLpbyTN3P1tJMoMyefgU", "session_01YRgLpZAnvAZuDv6nRs6hPr")}
MODEL |= {sid: "Opus 5.6" for sid in ("session_01YRgLpbnEgqFh9Bd6pHyEnE", "session_01YRgLpZYNCYjDJ754N94ixx", "session_01YRgLpYLmA7DHmMTMGhkKq4",
                                      "session_01YRgLpYm78de65kZ4M4DSwV")}                              # read on 2026-12-28, 05:26 UTC
MODEL["session_01YRgLpcNrnYz4zqYj4cdmkz"] = "Opus 5.6"                                # read on 2026-12-28, 20:03 UTC
EFFORT = {sid: "medium" for sid in MODEL}                  # the home computer said it itself, in its talk, 05:35 UTC

MODEL["session_01YRgLpcXzT3zpL81sp6bzAr"] = "Sonnet 5.6"                                 # read on 2026-12-29, 05:35 UTC
MODEL["session_01YRgLpbPRUkxCvQMaz6io7w"] = "Sonnet 5.6"                                 # read on 2026-12-29, 07:42 UTC
MODEL["session_01YRgLpaikJQ89hTT9hrQvpy"] = "Fable 5.2"                                  # read on 2026-12-29, 16:13 UTC
MODEL["session_01YRgLpYme8ednsZw5xwpSL8"] = "Sonnet 5.6"                                 # read on 2026-12-29, 16:13 UTC
READ = "07:26"                                            # when MODEL and EFFORT were read, Boaz's time
READ_AT = {"session_01YRgLpaikJQ89hTT9hrQvpy": "18:13", "session_01YRgLpYme8ednsZw5xwpSL8": "18:13", "session_01YRgLpbPRUkxCvQMaz6io7w": "09:42", "session_01YRgLpcNrnYz4zqYj4cdmkz": "22:03", "session_01YRgLpcXzT3zpL81sp6bzAr": "07:35", "session_01YRgLpYm78de65kZ4M4DSwV": "07:35"}

def levels():
    """session id: the level it wrote itself"""
    ref = "origin/claude/step2-video-inbox"
    subprocess.run(["git", "fetch", "-q", "origin", "claude/step2-video-inbox"], check=False)
    roles = subprocess.run(["git", "grep", "-h", "-E", "^(title|session|effort|model): ", ref, "--", "roles/", "runs/"], capture_output=True, text=True, check=True).stdout
    found, sid = {}, ""
    for line in roles.splitlines():
        key, _, value = line.partition(": ")
        if key == "title":
            sid = ""
        elif key == "session":
            sid = f"session_{value.strip()}"
        elif sid:
            found.setdefault(sid, {})[key] = value.strip()
    return found


SELF = levels()


def named(model):
    """claude-sonnet-5-6 -> Sonnet 5.6"""
    name, *version = model.removeprefix("claude-").split("-")
    return f"{name.capitalize()} {'.'.join(version)}"


def runs_on(state, sid):
    if not sid or state in ("archived", "closed"):
        return ""
    own = SELF.get(sid, {})
    model = named(own["model"]) if "model" in own else MODEL.get(sid, "model not checked")
    typed = ("model" not in own and sid in MODEL) or ("effort" not in own and sid in EFFORT)      # a reading, not the session's own record
    return f"{model}, {own.get('effort') or EFFORT.get(sid, 'effort not checked')}" + (f" (read {READ_AT.get(sid, READ)})" if typed else "")


WORD = {"work": "Working", "wait": "Idle", "blocked": "Blocked by you", "held": "Blocked by others", "you": "For you", "archived": "Archived", "closed": "Closed"}
ROLES = ("QA", "Guide", "App", "Video")
e = html.escape


def word(state, sid):
    assert state != "held" or sid in BY, f"{sid}: held, so BY must say by whom"
    return f"Blocked by {BY[sid]}" if state == "held" else WORD[state]


def sticker(role, cube, state, text, sid, url=""):
    on = runs_on(state, sid)
    inner = f"<b>{role}</b><span>{word(state, sid)}</span>" + (f"<small>{e(on)}</small>" if on else "")
    if sid in DO and state == "blocked":
        return f'<a class="s {state}" href="#do-{sid}" data-sid="{sid}" aria-label="{e(cube)} {role}: {WORD[state]}, see what you can do">{inner}</a>'
    return (f'<a class="s {state}" data-sid="{sid}" href="{CHAT}{sid}" aria-label="{e(cube)} {role}: {word(state, sid)}, open the chat">{inner}</a>'
            if sid else f'<div class="s {state}">{inner}</div>')


def row(name, state, text, sid, url=""):
    assert sid or state != "you", f"{name}: a 'For you' needs its chat"
    assert sid or state != "archived", f"{name}: an 'Archived' needs its chat"
    assert state != "blocked" or sid in DO, f"{name}: blocked by Boaz, so DO must say what Boaz can do"
    todo = sid in DO and state == "blocked"
    tag = (f'<a class="tag {state}" href="#do-{sid}">What you can do</a>' if todo
           else f'<a class="tag {state}" href="{CHAT}{sid}" aria-label="{WORD[state]}: open the chat of {e(name)}">{WORD[state]}</a>' if state in ("you", "archived")
           else f'<span class="tag {state}">{word(state, sid)}</span>')
    chat = f'<a class="open" href="{CHAT}{sid}" aria-label="Open the chat of {e(name)}">Open chat</a>' if sid and state not in ("you", "archived") else ""
    what = f' <a href="{url}">Open the {"guide" if "/guides/" in url else "app"}</a>' if url else ""
    on = f'<p class="on">{e(runs_on(state, sid))}</p>' if runs_on(state, sid) else ""
    return f'<li data-sid="{sid}">{tag}<h3>{e(name)}</h3><p>{e(text)}{what}</p>{on}{chat}</li>'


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


# the rows that the QA sessions write themselves (tools/manager/row.py), so that the manager is not woken for them (Boaz,
# 2026-12-28): the database of the artifact, collection "rows". The newest of each session is shown, when it is newer
# than the page. Their text is set as text, never as markup. The artifact declares {"comments": {}, "db": {}}.
LIVE = """(async () => {
const db = await window.claude?.use('db');
if (!db) return;
const made = Number(document.getElementById('refresh').dataset.made);
const words = { work: 'Working', wait: 'Idle', held: 'Blocked by others' };
db.collection('rows').orderBy('at', 'desc').limit(300).onSnapshot(snap => {
  const newest = new Map();
  for (const doc of snap.docs) { const r = doc.data(); if (r.at > made && words[r.state] && !newest.has(r.sid)) newest.set(r.sid, r); }
  for (const [sid, r] of newest) {
    const word = r.state === 'held' && r.by ? 'Blocked by ' + String(r.by) : words[r.state];
    for (const box of document.querySelectorAll('[data-sid="' + CSS.escape(sid) + '"]')) {
      if ((box.classList.contains('s') ? box : box.querySelector('.tag'))?.classList.contains('blocked')) continue;
      if (box.classList.contains('s')) { box.className = 's ' + r.state; box.querySelector('span').textContent = word; box.removeAttribute('aria-label'); }
      else {
        const tag = box.querySelector('.tag'), p = box.querySelector('p');
        tag.className = 'tag ' + r.state; tag.textContent = word;
        if (p.firstChild?.nodeType === 3) p.firstChild.textContent = String(r.text); else p.prepend(String(r.text));
      }
    }
  }
  if (newest.size) document.getElementById('live').textContent = ' Rows changed since then: ' + newest.size + '; the counts above are from before.';
});
})();"""


# a link inside the page: some viewers of the artifact don't follow "#..." by themselves
JUMP = """for (const link of document.querySelectorAll('a[href^="#"]')) link.addEventListener('click', event => {
  event.preventDefault(); document.getElementById(link.getAttribute('href').slice(1)).scrollIntoView({ behavior: 'smooth', block: 'start' });
});"""


def do_card(sid, links):
    title, how, names, say = DO[sid]
    missing = [n for n in names if n not in links]
    assert not missing, f"links.json lacks {missing}: they are in the manager's memory \"private links\""
    if sid in ASKS:
        return (f'<li class="do" id="do-{sid}"><h3>{e(title)}</h3><p>{e(how)}</p>'
                f'<p class="gos"><a class="go" href="{CHAT}{sid}">Open the chat and answer</a></p></li>')
    watch = "".join(f'<a class="go" href="{e(links[n])}">{e(n)}</a>' for n in names)
    return (f'<li class="do" id="do-{sid}"><h3>{e(title)}</h3><p>{e(how)}</p><p class="gos">{watch}</p>'
            f'<p>Then write to the manager: {e(say)}</p><p class="gos"><a class="go" href="{CHAT}{OTHERS[0][3]}">Open the manager\'s chat</a></p></li>')


def usage_map(use):
    """How much each cube has used (Boaz, 2026-12-27). The numbers are private: usage.json beside OUT.html, never in git."""
    if not use:
        return ""
    whole, most = sum(x[1] for x in use["rows"]), max(x[1] for x in use["rows"])
    bars = "".join(f"<li><h3>{e(t)}</h3><b>{round(100 * n / whole)}%</b><span>${n}</span><i style='width:{100 * n / most:.1f}%'></i><p>{e(d)}</p></li>" for t, n, d in use["rows"])
    return (f"<div class='usage' id='usage'><div class='wrap'><h2>Usage of each cube</h2><p>As of {e(use['at'])}, counted from the start of each session, about ${whole} together. "
            "The dollars are an estimate to compare the sessions, not a bill.</p>"
            f"<ul>{bars}</ul><p class='gos'><a class='chip' href='https://claude.ai/settings/usage'>Your limits, on Claude's own page</a></p></div></div>")


def page(links, use=None):
    blocked = [x[2] for r in ROWS.values() for x in r if x[0] == "blocked" and x[2] in DO]
    blocked += [o[3] for o in OTHERS if o[1] == "blocked" and o[3] in DO]
    do = "".join(do_card(sid, links) for sid in blocked)
    every = [x[0] for r in ROWS.values() for x in r] + [o[1] for o in OTHERS]
    n = {s: every.count(s) for s in WORD}
    board = "".join(f"<h3>{e(c)}</h3><div class='four'>{''.join(sticker(r, c, *cell) for r, cell in zip(ROLES, cells))}</div>"
                    for c, cells in ROWS.items())
    # the manager above all (Boaz, 2026-12-27)
    board = f"<h3>All cubes</h3><div class='four'>{sticker('Manager', 'All cubes', *OTHERS[0][1:])}{''.join(sticker('Infra', 'All cubes', *o[1:]) for o in OTHERS if o[0] == 'Shared code')}</div>" + board
    # the two machines that draw the videos (Boaz, 2026-12-27: "also the status of the two hardware")
    machines = {"Home computer": "Home", "Google (reserve)": "Google"}
    board += f"<h3>Hardware</h3><div class='four'>{''.join(sticker(machines[o[0]], 'Hardware', *o[1:]) for o in OTHERS if o[0] in machines)}</div>"
    lists = "".join(f"<section><h2>{e(c)}</h2><ul>{''.join(row(r, *cell) for r, cell in zip(ROLES, cells))}</ul></section>"
                    for c, cells in ROWS.items())
    lists = f"<section class='top'><h2>Manager</h2><ul>{row(*OTHERS[0])}</ul></section>" + lists
    lists += f"<section><h2>For all cubes</h2><ul>{''.join(row(*o) for o in OTHERS[1:])}</ul></section>"
    old = "".join(row(t, "wait", d, sid) for t, d, sid in NOT_ARCHIVED) + "".join(row(t, "archived", d, sid) for t, d, sid in OLD)
    lists += f"<section class='old' id='archived'><h2>Older sessions</h2><p>Nothing of theirs is in work. Everything needed is on main, or went on in a newer session.</p><ul>{old}</ul></section>"
    todo = "".join(f"<li><h3>{f'<a href={json.dumps(u)}>{e(t)}</a>' if u else e(t)}</h3><p>{e(d)}</p></li>" for t, d, u in TODO)
    do = f"<h2>Blocked: only you can unblock it</h2><ul class='dos'>{do}</ul>" if do else ""
    link = lambda name: name if name.startswith("https://") else links[name]
    videos = "".join(f"<section><h3>{e(cube)}</h3>" + "".join(
        f"<p>{e(what)}</p><p class='gos'>{''.join(f'<a class=chip href={json.dumps(link(u))}>{e(t)}</a>' for t, u in some)}</p>" for what, some in kinds) + "</section>"
        for cube, kinds in VIDEOS)
    is_are = lambda k: f"{k} {'is' if k == 1 else 'are'}"
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Cube sessions</title>
<meta name="claude:search" content="Status board of the sessions that work on the cube guides, apps and videos. A black board of coloured stickers shows one row per cube and one sticker per session: working, blocked by you, blocked by others, idle, for you, archived, or closed. Below it, what each session does now, with a link to its chat, and a to-do list.">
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
.s b{{font-size:17px}}.s small{{font-size:13px;margin-top:3px}}main li p.on{{font-size:14px;color:var(--ink)}}
.work{{background:#00793a;color:#fff}}.you{{background:#c01a34;color:#fff}}.wait{{background:#ff8000;color:#161616}}.blocked{{background:#ffd500;color:#161616}}.held{{background:#0a63d8;color:#fff}}.closed{{background:#3a3a3e;color:#d6d6d1}}.archived{{background:#a6a6aa;color:#161616}}
a:focus-visible{{outline:3px solid #4d94ff;outline-offset:2px}}
.todo{{background:#c01a34;color:#fff;padding:26px 0 30px}}.todo a{{color:#fff}}
.key{{margin-bottom:14px;color:var(--soft)}}.legend{{display:flex;flex-wrap:wrap;gap:8px;margin-bottom:14px}}.legend span{{border-radius:9px;padding:5px 12px;font-size:14px;font-weight:500}}
h2{{font-size:25px;line-height:1.15;margin:0 0 12px}}
.todo ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:16px 32px}}
.jump{{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:9px;border:2px solid currentColor;color:var(--link);font-weight:500;text-decoration:none}}
.videos{{padding:32px 0 8px}}.films{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:20px 48px}}.films h3{{margin:0;font-size:19px}}.films p{{margin:4px 0;color:var(--soft)}}.gos{{display:flex;flex-wrap:wrap;gap:8px}}.films .gos{{margin:6px 0 12px}}.chip{{display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border-radius:9px;border:1px solid var(--line);color:var(--link);font-weight:500;text-decoration:none}}.chip:hover{{border-color:currentColor}}
.todo .dos{{margin-bottom:30px}}.do{{background:#ffd500;color:#161616;border-radius:9px;padding:16px 18px 18px;scroll-margin-top:12px}}.todo .go{{display:inline-flex;align-items:center;min-height:44px;padding:0 16px;border-radius:9px;background:#161616;color:#fff;text-decoration:none;font-weight:500}}.do .gos{{display:flex;flex-wrap:wrap;gap:8px;margin:10px 0}}.do h3{{font-size:20px}}
ul{{list-style:none;margin:0;padding:0}}li h3{{margin:0;font-size:17px}}li p{{margin:2px 0 0}}
main{{padding-top:32px;padding-bottom:48px;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:36px 48px}}
main li{{display:grid;grid-template-columns:auto minmax(0,1fr) auto;gap:2px 10px;align-items:center;padding:12px 0;border-top:1px solid var(--line)}}
main li p{{grid-column:1/-1;color:var(--soft)}}
.tag{{border-radius:6px;padding:2px 8px;font-size:13px;font-weight:500}}
main p a{{color:var(--link)}}.s.you span,.s.blocked span,.s.archived span,a.tag{{text-decoration:underline;text-underline-offset:3px}}
a.tag{{display:inline-flex;align-items:center;min-height:44px;font-size:15px;padding:0 12px}}
.open{{grid-column:3;grid-row:1;color:var(--link);display:inline-flex;align-items:center;min-height:44px;font-size:15px}}
@media(max-width:640px){{.board .wrap{{grid-template-columns:minmax(0,1fr);gap:6px}}.board h3{{margin-top:8px;font-size:16px}}.s{{padding:8px;font-size:13px}}.s b{{font-size:16px}}}}
.old,.top{{grid-column:1/-1}}.old>p{{margin:0 0 12px;color:var(--soft)}}.old ul{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:0 48px}}
.usage{{padding:32px 0 8px}}.usage p{{color:var(--soft);margin:0 0 14px;max-width:65ch}}.usage li{{display:grid;grid-template-columns:minmax(0,1fr) auto 3.5rem;gap:2px 12px;align-items:baseline;padding:10px 0}}.usage li span{{text-align:right}}.usage li i{{grid-column:1/-1;height:12px;border-radius:4px;background:#0046ad}}.usage li p{{grid-column:1/-1;margin:2px 0 0;font-size:14px}}
</style></head><body>
<header><h1>Cube sessions</h1><p class="now"><button id="refresh" type="button" data-made="{int(datetime.now().timestamp() * 1000)}">Refresh</button><a class="jump" href="#videos">Videos</a>{'<a class="jump" href="#usage">Usage</a>' if use else ""}<span id="told" role="status"></span></p><p>As of {e(STAMP)}, your time. {n['work']} work, {is_are(n['blocked'])} blocked by you, {is_are(n['held'])} blocked by others, {is_are(n['wait'])} idle, {is_are(n['archived'])} archived, {is_are(n['closed'])} closed. {str(n['you']) + ' need your answer in their chat' if n['you'] else 'No chat needs an answer from you'}. Tap a sticker to open the chat of its session; a yellow one shows what you can do. The manager looks when you press Refresh, or when a session is finished.<span id="live"></span></p><p><b>Blocked by you</b> (yellow): the session can't go on without you; tap it and you see what to do. <b>Blocked by others</b> (blue): it waits for another session, and there is nothing for you to do. <b>Idle:</b> the session is open and has nothing to do now. <b>Archived:</b> the session is stopped and does no work; everything needed is on main. Its chat still opens when you tap it, so you can read it. It is gone only when you delete it there. Something of it may still wait for your look, any time: that stays in the issues. <b>Closed:</b> no session is left. When there is work, a new one starts.</p></header>
<p class="wrap key">The last line of a sticker: model and effort level. It is read from each session, not assumed.</p>
<p class="wrap legend">{"".join(f'<span class="{k}">{v}</span>' for k, v in WORD.items())}</p>
<div class="board"><div class="wrap">{board}</div></div>
<div class="todo"><div class="wrap">{do}<h2>What else waits for you</h2><ul>{todo}</ul></div></div>
<div class="videos" id="videos"><div class="wrap"><h2>All videos</h2><div class="films">{videos}</div><p class="gos"><a class="chip" href="{links["all videos"]}">The folder with everything, in Drive</a></p></div></div>
{usage_map(use)}
<main>{lists}</main>
<script>{REFRESH}
{JUMP}
{LIVE}</script>
</body></html>
"""


if __name__ == "__main__":
    out = pathlib.Path(sys.argv[1])
    private = out.with_name("links.json")
    usage = out.with_name("usage.json")
    out.write_text(page(json.loads(private.read_text()), json.loads(usage.read_text()) if usage.exists() else None), encoding="utf-8")
