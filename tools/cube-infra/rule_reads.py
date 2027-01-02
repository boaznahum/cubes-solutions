#!/usr/bin/env python3
"""What did sessions read of the rule files, and how much? From saved list_events results (claude-code-remote, limit 100: so large that it goes to a file).

    python3 -I tools/cube-infra/rule_reads.py SAVED.txt ...        # several pages of one session or of many
    python3 -I tools/cube-infra/rule_reads.py --first SAVED.txt    # only the first_id, for before_id of the next page
"""
import collections, json, re, sys

FILES = re.compile(r"(HOW-TO-MAKE-AN-APP|HOW-TO-MAKE-A-GUIDE|HOW-TO-MAKE-A-VIDEO|CAPABILITIES|ISSUES|rules/(?:start/)?[\w-]+|QUESTIONS|STATE)\.md")


def walk(o):
    if isinstance(o, dict):
        yield o
        for v in o.values():
            yield from walk(v)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v)


args = sys.argv[1:]; only = args[:1] == ["--first"]; args = args[only:]
calls, sizes, seen = {}, {}, set(); span = []
for name in args:
    line = max(open(name, encoding="utf-8").read().split("\n"), key=len)
    d = json.loads(line)["ccr"]
    if only:
        print(d["first_id"], d["has_more"], d["data"][0]["created_at"][:16]); continue
    for e in d["data"]:
        span.append(e["created_at"])
        for b in walk(e):
            if b.get("type") == "tool_use" and b.get("id"):
                calls[b["id"]] = (e["created_at"], e.get("session_id") or name[-10:-4], b["name"], b["input"])
            if b.get("type") == "tool_result" and b.get("tool_use_id"):
                c = b.get("content"); sizes[b["tool_use_id"]] = len(c if isinstance(c, str) else "".join(x.get("text", "") for x in c or [] if isinstance(x, dict)))
if not only:
    tot, per = 0, collections.defaultdict(list)
    for i, (at, who, tool, arg) in calls.items():
        n = sizes.get(i, 0); tot += n
        text = arg.get("file_path", "") if tool == "Read" else arg.get("command", "") if tool == "Bash" else arg.get("path", "") if tool == "Grep" else ""
        if tool == "Bash" and re.search(r"git (add|commit)|python3 - <<", text) and not re.search(r"\b(cat|sed -n|head|tail|grep|awk|git (show|diff))\b", text):
            continue
        for f in set(FILES.findall(text)):
            per[f].append((n, tool, at[5:16], text[-110:].replace("\n", " ") if tool == "Bash" else f"{arg.get('offset', '')} {arg.get('limit', '')}"))
    print(f"{min(span)[:16]} to {max(span)[:16]} UTC, {len(calls)} calls, results {tot // 4:,} tokens")
    for f, v in sorted(per.items(), key=lambda x: -sum(n for n, *_ in x[1])):
        print(f"{f}: {len(v)} reads, {sum(n for n, *_ in v) // 4:,} tokens; the largest: " + "; ".join(f"{n // 4:,} {t} {a} [{w.strip()}]" for n, t, a, w in sorted(v, reverse=True)[:2]))
