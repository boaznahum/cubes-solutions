"""One-time edit of tools/manager/sessions_page.py, 2026-12-28 21:53 (the rebuild after Boaz pressed Refresh).
Kept as the record of how the rows were replaced; run once from the repository root, it does not run a second time.
    python3 tools/sessions-watcher/page_rows_2026-12-28.py
"""
import re, pathlib
p = pathlib.Path("tools/manager/sessions_page.py"); s = p.read_text()
S = lambda x: "session_01YRgLp" + x
def q(t): return '(' + ", ".join(repr(v) for v in t) + ')'
rows = {
 "3x3": [("wait","3x3 app 1.24 is live. Nothing in work.",S("Yu7LSEYavN68BtMxB")),
         ("wait","Nothing in work.",S("ZtKzSRJWMhC5i5J6i")),
         ("held","Blocked by infra: the next version waits for the shared drawing (#140).",S("azTrc6Bsb23fp3KLm")),
         ("wait","No order from the QA.",S("bLJDpMkN8d74MmKMv"))],
 "2x2": [("wait","2x2 app 1.14 is live. Part 3 of the films is on hold.",S("cCqXdAukM7HyJ5MYi")),
         ("wait","Nothing in work.",S("cH8jgRy95KwaaLjnm")),
         ("held","Blocked by infra: 1.16 waits for the shared drawing (#140).",S("bHZ1jxwqB1oN2cpSk")),
         ("blocked","Blocked by your answer about part 3 of the films. The realistic film also waits for the home computer.",S("Z64tuQ2SBZELDJugh"))],
 "Skewb": [("archived","Shut down on your word. App 1.18 is live.",S("ZB6mTfj5tTBQ2bAdR")),
         ("archived","Shut down. Nothing left off main.",S("c6NLRQLES4evR1UsS")),
         ("archived","Shut down. App 1.18 is live.",S("aPLzJA8oJnP1Nvu6v")),
         ("archived","Shut down. No videos in work.",S("bneycAcbVbGgwa8XK"))],
 "Polaris": [("archived","Shut down. The test of #140 is not finished: 23 of 55 passed, 31 not run.",S("caWm63WXW37P1Manj")),
         ("archived","Shut down. Nothing left off main.",S("YYz8FBnYUb6cQfpvK"), "SITE+guides"),
         ("archived","Shut down. App 1.7 is on main.",S("cjta4KCDRYGvagtxQ"), "SITE+apps"),
         ("archived","Shut down. Nothing left off main.",S("bXtUVKSBLpDTEqQFq"))],
 "Bandaged 5x5": [("archived","Shut down on your word. Nothing left off main.",S("bXHWcAQXVXRT1PA99")),
         ("archived","Shut down. Nothing left off main.",S("czf5U72b8C7H5sMVn")),
         ("archived","Shut down. Nothing left off main.",S("bjtHfPqDRygzhw31E"), "SITE+b"),
         ("archived","Shut down. Nothing left off main.",S("be53QYohBF73eZrw3"))],
}
urls = {"SITE+guides":'SITE + "guides/polaris-cube/"', "SITE+apps":'SITE + "apps/polaris-cube/"', "SITE+b":'SITE + "apps/bandaged-5x5-step2/"'}
def row(t):
    base = ", ".join(repr(v) for v in t[:3])
    return f"({base}, {urls[t[3]]})" if len(t) > 3 else f"({base})"
a, b = s.index("ROWS = {"), s.index('    "Five Axis 5x5"')
five = s[b:s.index("\nOTHERS = [")]
new_rows = "ROWS = {\n" + "".join(f'    "{c}": [\n' + "".join(f"        {row(t)},\n" for t in v) + "    ],\n" for c, v in rows.items())
others = [("Manager","work","This is me. Brings your answers to the sessions, and their news to you.",S("chH4D31L1PUdXnt6Z")),
 ("SessionsWatcher","work","Restarts the manager and the QAs every two hours, and makes this page.",S("bjL45Pn46JaxfxZiM")),
 ("Home computer","closed","No session of it is found. The 2x2 order to it has had no answer since this morning.",""),
 ("Google (reserve)","archived","Closed, nothing runs there. Starts again if the home computer fails, and draws nothing without your yes.",S("aVqup5FTN9TLM6KXj")),
 ("Shared code","blocked","Blocked by your answer: may the shared drawing (#140) go live without the Polaris test?",S("a3nkcvXXHL6YuQfDF")),
 ("Temporary session","work","A short job that the manager opened.",S("YwEaUH1HV7FzXUJpT"))]
old_a = s[a:s.index("\nNOT_ARCHIVED")]
keep = {r[2] for v in rows.values() for r in v} | {o[3] for o in others}
prev = []
def names():
    cube = None
    for line in old_a.splitlines():
        m = re.match(r'    "(.+)": \[', line)
        if m: cube, i = m.group(1), 0; continue
        m = re.match(r'        \("', line)
        if m and cube:
            sid = re.search(r'"(session_\w+)"', line)
            if sid and cube != "Five Axis 5x5": yield f"{cube} {('QA','guide','app','video')[i]}", sid.group(1)
            i += 1
        m = re.match(r'    \("([^"]+)".*"(session_\w+)"\),', line)
        if m: yield m.group(1), m.group(2)
extra = [("3x3 app",S("ZRkpWCqRm7AmAK53W")),("Skewb QA",S("aF2SNKs7qugihXLdM")),("Cube manager",S("YteocvG2XwwBDo7s2")),
 ("Bandaged 5x5 QA",S("ZCtRarTLj4E2hFWV8")),("Bandaged 5x5 video",S("YSXBekb3igfgfLx6h")),("Bandaged 5x5 guide",S("aKgUQoPivq2JWpf7N")),("Bandaged 5x5 app",S("cMtFGd4R6J8vy4BnE"))]
seen = set(keep) | set(re.findall(r'session_\w+', s[s.index("OLD = ["):s.index("# what Boaz can do")])) | {S("Ym78de65kZ4M4DSwV")} | set(re.findall(r'session_\w+', five))
for t, sid in list(names()) + extra:
    if sid not in seen: seen.add(sid); prev.append((t, "28 December.", sid))
s = s[:a] + new_rows + five + "\nOTHERS = [\n" + "".join(f"    {q(o)},\n" for o in others) + "]\n\n" + s[s.index("# ended sessions of roles"):]
s = s.replace("OLD = [\n", "OLD = [\n" + "".join(f"    {q(o)},\n" for o in prev), 1)
s = s.replace("DO = {}", "DO = {\n" + f'    "{S("Z64tuQ2SBZELDJugh")}": ("2x2 video: what did you mean by “used in next ..”?", "The next step of the 2x2 (the film stays), or bigger cubes later (one sentence is recorded again).", [], "“next step” or “bigger cubes”."),\n    "{S("a3nkcvXXHL6YuQfDF")}": ("May the shared drawing (#140) go live?", "Polaris is closed, so its own test is missing. It would go on the four green QAs and infra\'s Polaris tests, if they pass.", [], "“#140 yes”, or “#140 wait”."),\n' + "}")
s = s.replace("BY = {}", f'BY = {{"{S("azTrc6Bsb23fp3KLm")}": "infra", "{S("bHZ1jxwqB1oN2cpSk")}": "infra"}}')
s = s.replace("New versions: 3x3 1.23, 2x2 1.13, Polaris 1.4, Skewb 1.17, bandaged 2.21.", "New versions: 3x3 1.24, 2x2 1.14, Polaris 1.7, Skewb 1.18, bandaged 2.22.")
s = re.sub(r'\("Your queue: [^\n]*\n', f'("Your queue", "Write \\"next\\" in the manager\'s chat.", CHAT + "{S("chH4D31L1PUdXnt6Z")}"),\n', s)
p.write_text(s)
print(len(prev))
