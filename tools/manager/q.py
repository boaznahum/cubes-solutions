#!/usr/bin/env python3
"""The queue for Boaz (QUESTIONS.md) without reading it: one short line comes back.

    python3 tools/manager/q.py list [KIND]                        # one line each; KIND: question, notification, money, answer, task, pending, blocks, long
    python3 tools/manager/q.py next [KIND]                        # the first one, whole; without KIND by Boaz's order (QUEUE-RULES.md)
    python3 tools/manager/q.py show ID                            # one item, whole
    python3 tools/manager/q.py add KIND "[Who] text" [--id Q-1a2b] [--first]   # id and time come by themselves; --first: it goes to the top
    python3 tools/manager/q.py answered ID "his words; to whom"   # out of the queue, into ANSWERED.md; also for a notification or money that was shown

It changes only the two files: commit and push them yourself.
"""
import argparse, pathlib, re, secrets, sys
from datetime import datetime
from zoneinfo import ZoneInfo

HERE = pathlib.Path(__file__).parent
ORDER = ["blocks", "pending", "answer", "notification", "money", "question", "task"]
QUEUE = "## The queue"


def items(text):
    """(kind, id, start, end) of every open item, in the order of the file. An item ends at the next empty line that a new item or heading follows."""
    out, section, lines = [], "", text.split("\n")
    at, pos = [], 0
    for line in lines:
        at.append(pos); pos += len(line) + 1
    begin = re.compile(r"(?:(\d+[a-z]?|Q-[0-9a-f]{4})\. \*(\w+)\.\*|(\*\*\[)|(- ))")
    for i, line in enumerate(lines):
        if line.startswith("## "):
            section = line[3:]
            continue
        m = begin.match(line)
        kind = name = None
        if m and section.startswith("The queue") and m[1]:
            kind, name = m[2].lower(), m[1]
        elif m and m[3] and section.startswith(("Blocks others", "Pending")):
            kind = "blocks" if section.startswith("Blocks") else "pending"
        elif m and m[4] and section.startswith("Long-term"):
            kind = "long"
        if not kind:
            continue
        end = next((j for j in range(i + 1, len(lines)) if begin.match(lines[j]) or lines[j].startswith("## ") or not lines[j].strip()), len(lines))
        end = i + 1 if kind == "long" else end      # one line each; a rule can stand between them
        whole = "\n".join(lines[i:end])
        found = re.search(r"Q-[0-9a-f]{4}", whole)
        name = name if name and name.startswith("Q-") else name or (found[0] if found else f"{kind}{1 + sum(k == kind for k, *_ in out)}")
        out.append((kind, name, at[i], at[end - 1] + len(lines[end - 1]), found[0] if found else None))
    return out


def find(text, name):
    hit = [x for x in items(text) if name in (x[1], x[4] if x[0] in ("question", "pending", "blocks") else None)]
    if len(hit) != 1:
        sys.exit(f"{name}: {len(hit)} items, nothing done. See: q.py list")
    return hit[0]


def main():
    p = argparse.ArgumentParser()
    p.add_argument("what", choices=["list", "next", "show", "add", "answered"]); p.add_argument("a", nargs="?"); p.add_argument("text", nargs="?")
    p.add_argument("--id"); p.add_argument("--first", action="store_true"); p.add_argument("--dir", default=HERE)
    a = p.parse_args()
    file, done = pathlib.Path(a.dir) / "QUESTIONS.md", pathlib.Path(a.dir) / "ANSWERED.md"
    text = file.read_text()
    if a.a and a.what in ("list", "next") and a.a not in ORDER + ["long"]:
        sys.exit("KIND: " + ", ".join(ORDER + ["long"]))
    if a.what == "list":
        for kind, name, s, e, _ in items(text):
            if a.a in (None, kind):
                short = re.sub(r"^(\S+\. \*\w+\.\*|- ) ?", "", text[s:e]).replace("**", "").replace("\n", " ")
                print(f"{name} {kind}: {short[:110]}{'…' if len(short) > 110 else ''}")
    elif a.what == "next":
        hit = next((x for k in ([a.a] if a.a else ORDER) for x in items(text) if x[0] == k), None)
        print(text[hit[2]:hit[3]] if hit else "nothing")
    elif a.what == "show":
        x = find(text, a.a); print(text[x[2]:x[3]])
    elif a.what == "add":
        if a.a not in ("pending", "answer", "notification", "money", "question", "task") or not (a.text or "").strip():
            sys.exit('q.py add pending|answer|notification|money|question|task "[Who] text"')
        now = datetime.now(ZoneInfo("Asia/Jerusalem"))
        who = re.match(r"(\*\*)?\[([^\]]+)\](\*\*)? *(.*)", a.text, re.S)
        if not who:
            sys.exit("begin with [Who], as [3x3 app]")
        name = a.id or "Q-" + secrets.token_hex(2)
        if not re.fullmatch(r"Q-[0-9a-f]{4}", name) or name in text:
            sys.exit(f"{name}: not an id, or in the queue already")
        item = f"{name}. *{a.a.capitalize()}.* **[{who[2]}]** ({now.day} {now:%B, %H:%M}) {who[4].strip()}"
        if a.a == "pending":        # its own section, above the queue
            i = text.index("## Pending\n") + len("## Pending\n")
            j = text.index("\n## ", i)
            body = text[i:j].strip()
            body = "" if body == "Nothing." else body + "\n\n"
            text = text[:i] + "\n" + body + f"**[{who[2]}]** {name} ({now.day} {now:%B, %H:%M}) {who[4].strip()}\n" + text[j:]
        elif a.first:
            i = text.index("\n", text.index(QUEUE)) + 1
            text = text[:i] + "\n" + item + "\n" + text[i:]
        else:
            i = text.index("\n## Long-term")
            text = text[:i].rstrip() + "\n\n" + item + "\n" + text[i:]
        file.write_text(text); print("added", name)
    else:
        if not (a.text or "").strip():
            sys.exit('q.py answered ID "his words; to whom"')
        kind, name, s, e, qid = find(text, a.a)
        old = " ".join(text[s:e].split())
        now = datetime.now(ZoneInfo("Asia/Jerusalem"))
        log = done.read_text(); i = log.index("\n\n", log.index("\n\n") + 2) + 2
        done.write_text(log[:i] + f"Answered: ({name}, {now.day} {now:%B, %H:%M}: {a.text.strip()}) It was: {old}\n" + log[i:])
        text = text[:s].rstrip("\n") + "\n\n" + text[e:].lstrip("\n")
        if kind in ("blocks", "pending") and not any(x[0] == kind for x in items(text)):
            head = "## Blocks others" if kind == "blocks" else "## Pending"
            text = text.replace(head + "\n", head + "\n\nNothing.\n", 1)
        file.write_text(text); print(f"out of the queue: {name}")


main()
