#!/usr/bin/env python3
"""Where a day's tokens went, for the daily run of the Token saver. First the skill `usage` with 1d; then, in the same chat:

    python3 -I tools/cube-infra/day_cost.py ~/.claude/projects/-home-user-cubes-solutions/SESSION     # the folder with tool-results/ and subagents/

Prints: each session's steps and context; the kinds of steps; the big chats that were written anew after a pause (the cache holds an hour).
Cost is relative: read again 0.1, written 2, output 5 (times the input price), the same for all models. It sees only the steps in the saved records.
"""
import collections, glob, json, multiprocessing as mp, re, sys
from datetime import datetime

NAME = re.compile(r"list_events-\w+\.txt")
PARTS = ("role.sh news", "role.sh save", "role.sh clear-ready", "talk.sh", "wake.sh")


def walk(o):
    if isinstance(o, dict):
        yield o
        o = list(o.values())
    for v in o if isinstance(o, list) else ():
        yield from walk(v)


def one(name):
    steps, calls = {}, collections.defaultdict(dict)
    try:
        data = json.loads(max(open(name, encoding="utf-8").read().split("\n"), key=len))["ccr"]["data"]
    except (ValueError, KeyError):
        return name, {}, {}
    for e in data:
        for b in walk(e.get("assistant") or {}):
            if b.get("role") == "assistant" and b.get("id") and isinstance(b.get("usage"), dict):
                u = b["usage"]
                steps[b["id"]] = (e["created_at"], *(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens", "output_tokens")))
                for x in b.get("content") or []:
                    if isinstance(x, dict) and x.get("type") == "tool_use":
                        calls[b["id"]][x["id"]] = label(x)
    return name, steps, dict(calls)


def label(x):
    if x["name"] == "Bash":
        return next((p for p in PARTS if p in (x.get("input") or {}).get("command", "")), "work")
    return x["name"].split("__")[-1] if x["name"] in ("ReadNotifications", "WrapUp") or "claude-code-remote" in x["name"] else "work"


def names(base):
    asked, of, title = {}, {}, {}
    for f in glob.glob(base + "/subagents/*.jsonl"):
        for line in open(f, encoding="utf-8"):
            for b in walk(json.loads(line)):
                if b.get("type") == "tool_use" and "session_id" in (b.get("input") or {}):
                    asked[b["id"]] = b["input"]["session_id"]
                if b.get("type") == "tool_result":
                    text = json.dumps(b.get("content"))
                    of.update({n: asked.get(b["tool_use_id"]) for n in NAME.findall(text)})
                    title.update(re.findall(r'\\"id\\":\\"(session_\w+)\\",\\"title\\":\\"([^"\\]+)', text))
    for f in glob.glob(base + "/tool-results/*list_sessions*"):
        title.update(re.findall(r'"id":"(session_\w+)","title":"([^"]+)"', open(f, encoding="utf-8").read()))
    return of, title


def cost(s):
    return s[1] + s[2] * .1 + s[3] * 2 + s[4] * 5


if __name__ == "__main__":
    base = sys.argv[1].rstrip("/"); of, title = names(base)
    steps, calls = {}, collections.defaultdict(dict)
    with mp.Pool(4) as pool:
        for name, st, ca in pool.imap_unordered(one, glob.glob(base + "/tool-results/*list_events*.txt")):
            who = of.get(NAME.search(name)[0])
            steps.update({k: (*v, who) for k, v in st.items()})
            for k, v in ca.items():
                calls[k].update(v)
    total = sum(map(cost, steps.values())) or 1
    print(f"{len(steps)} steps seen, {sum(sum(s[1:5]) for s in steps.values()) / 1e6:.0f} M tokens")
    by = collections.defaultdict(list)
    for s in steps.values():
        by[s[5]].append(s)
    print("\nsession | steps | context on average, largest (thousands) | share of the cost")
    for who, v in sorted(by.items(), key=lambda x: -sum(map(cost, x[1])))[:25]:
        c = [sum(s[1:4]) for s in v]
        print(f"{title.get(who, who)} | {len(v)} | {sum(c) // len(c) // 1000}, {max(c) // 1000} | {sum(map(cost, v)) / total:.1%}")
    kind, n = collections.Counter(), collections.Counter()
    for i, s in steps.items():
        if s[3] <= 100000:
            k = set(calls[i].values()); k = "an answer, no tool" if not k else "work" if "work" in k else " + ".join(sorted(k)); kind[k] += cost(s); n[k] += 1
    print("\nkind of step (without the ones below) | steps | share")
    for k, c in kind.most_common(12):
        print(f"{k} | {n[k]} | {c / total:.1%}")
    at = lambda s: datetime.fromisoformat(s[0].replace("Z", "+00:00"))
    late = []
    for who, v in by.items():
        v.sort(key=lambda s: s[0])
        late += [(b[3], title.get(who, who), b[0][5:16], round((at(b) - at(a)).total_seconds() / 60)) for a, b in zip(v, v[1:]) if b[3] > 100000]
    print(f"\nchats written anew, over 100,000 tokens: {len(late)}, {sum(x[0] for x in late) / 1e6:.1f} M, {sum(x[0] * 2 for x in late) / total:.1%} of the cost")
    for x in sorted(late, reverse=True)[:25]:
        print(f"{x[0]:,} | {x[1]} | {x[2]} UTC | after {x[3]} minutes")
