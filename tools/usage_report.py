#!/usr/bin/env python3
"""Token use of all sessions in a time window, per cube and job (the skill "usage").

Python can't ask for another session's data. The session that runs the skill asks with its tools
(list_sessions, get_session, list_events); this script reads the answers from that session's own
record on disk, so no number is typed again.

    python3 tools/usage_report.py start current          # or: 5h, 2d, or FROM TO ("2026-12-28 07:20" "2026-12-28 12:20")
    python3 tools/usage_report.py todo                   # which tool calls are still missing; repeat until "nothing"
    python3 tools/usage_report.py report                 # the tables, in Markdown
    python3 tools/usage_report.py report --html FILE     # the same, and a page for the phone in FILE
    python3 tools/usage_report.py ask                    # asks the video server at home through the git inbox, and waits
    python  tools/usage_report.py local FROM TO ID       # on that computer: its own count, one line to send back

Times without an offset are in --tz (default Asia/Jerusalem). "current" is the running 5-hour limit window.
A session that began inside the window is counted by its own total; an older one, turn by turn.
The turns of every session are read too: they are its wakes.
"""
import argparse, contextlib, glob, html, io, json, os, re, subprocess, sys, time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

HOME = os.path.expanduser("~")
SID = os.environ.get("CLAUDE_CODE_SESSION_ID", "")
STATE = os.path.join(os.environ.get("TMPDIR", "/tmp"), f"usage-report-{SID or 'x'}.json")
ROLES = ["qa", "app", "guide", "video", "other"]
TALK = "white-white-324"  # the talk of the video server (roles/hw.md on the inbox branch)
INBOX = "claude/step2-video-inbox"


def when(text):
    return datetime.fromisoformat(text.replace("Z", "+00:00"))


def records():
    files = glob.glob(f"{HOME}/.claude/projects/*/{SID or '*'}.jsonl")
    files += glob.glob(f"{HOME}/.claude/projects/*/{SID or '*'}/**/*.jsonl", recursive=True)
    for path in files:
        with open(path, encoding="utf-8") as f:
            for line in f:
                try:
                    yield json.loads(line)
                except ValueError:
                    pass  # a line that is still being written


def payload(text):
    """The {"ccr": ...} object in a tool's answer, also when the answer went to a file."""
    saved = re.search(r"(?:Output has been saved to|Full output saved to:) (\S+\.(?:txt|json))", text)
    if saved and os.path.exists(saved.group(1)):
        text = open(saved.group(1), encoding="utf-8").read()
        if text.startswith("["):  # [{"type": "text", "text": ...}]
            text = "".join(b.get("text", "") for b in json.loads(text))
    at = text.find('{"ccr":')
    if at < 0:
        return None
    return json.JSONDecoder().raw_decode(text[at:])[0]["ccr"]


def calls(since):
    """(tool, input, answer) of every session tool call made after `since`, oldest first."""
    asked, out = {}, []
    for r in records():
        content = (r.get("message") or {}).get("content")
        if not isinstance(content, list) or not r.get("timestamp") or when(r["timestamp"]) < since:
            continue
        for block in content:
            if block.get("type") == "tool_use":
                name = block["name"].rsplit("__", 1)[-1]
                if name in ("list_sessions", "get_session", "list_events", "get_event"):
                    asked[block["id"]] = (name, block.get("input") or {})
            elif block.get("type") == "tool_result" and block.get("tool_use_id") in asked:
                c = block.get("content")
                text = c if isinstance(c, str) else "".join(b.get("text", "") for b in c or [])
                answer = payload(text)
                if answer is not None:
                    out.append((r["timestamp"], *asked[block["tool_use_id"]], answer))
    return [c[1:] for c in sorted(out, key=lambda c: c[0])]


def collect(state):
    sessions, pages, listing, limit_end = {}, {}, [], 0
    for name, arg, answer in calls(when(state["since"])):
        if name == "list_sessions":
            listing.append((arg, answer))
            for s in answer.get("data", []):
                sessions.setdefault(s["id"], {}).update(s)
        elif name == "get_session":
            sessions.setdefault(answer["id"], {}).update(answer)
            sessions[answer["id"]]["asked"] = True
            info = (answer.get("external_metadata") or {}).get("rate_limit_info") or {}
            if info.get("rateLimitType") == "five_hour":
                limit_end = max(limit_end, info.get("resetsAt", 0))
        elif name == "get_event":
            events = sessions.setdefault(arg["session_id"], {}).setdefault("events", {})
            events[arg["event_uuid"]] = next(iter(answer.get("data", [])), answer)
        else:
            pages.setdefault(arg["session_id"], []).append((arg, answer))
    return sessions, pages, listing, limit_end


def window(state, limit_end):
    if state["from"]:
        return when(state["from"]), when(state["to"])
    if not limit_end:
        return None
    end = datetime.fromtimestamp(limit_end, timezone.utc)
    return end - timedelta(hours=5), end


def kind(s, start, end):
    """'skip' (no work in the window), 'total' (its own total is the answer) or 'turns'."""
    created, updated = when(s["created_at"]), when(s["updated_at"])
    running = s.get("session_status") == "SESSION_STATUS_RUNNING"
    if created > end or (updated < start and not running):
        return "skip"
    if created >= start and (updated <= end or end >= datetime.now(timezone.utc)):
        return "total"
    return "turns"


def next_page(pages, start):
    """None when the turns are read back to the start of the window, else the arguments of the next call."""
    if not pages:
        return {}
    for _, answer in pages:
        older = any(when(e["created_at"]) < start for e in answer.get("data", []))
        if older or (not answer.get("has_more")):
            return None
    used = {arg.get("before_id") for arg, _ in pages}
    ends = [a["first_id"] for _, a in pages if a.get("first_id") and a["first_id"] not in used]
    return {"before_id": ends[-1]} if ends else {}


def todo(state):
    sessions, pages, listing, limit_end = collect(state)
    if not listing:
        return ["list_sessions limit=100"]
    after = {arg.get("after_id") for arg, _ in listing}
    # newest first by creation: stop once a page reaches sessions begun long before the window
    far = when(state["from"] or state["since"]) - timedelta(days=30)
    more = [a["last_id"] for _, a in listing if a.get("has_more") and a["last_id"] not in after
            and not any(when(s["created_at"]) < far for s in a.get("data", []))]
    if more:
        return [f"list_sessions limit=100 after_id={more[-1]}"]
    span = window(state, limit_end)
    if not span:  # "current": the end of the limit window is in a session that is working now
        newest = max(sessions.values(), key=lambda s: s["updated_at"])
        return [f"get_session session_id={newest['id']}"]
    out = []
    for i, s in sessions.items():
        k = kind(s, *span)
        if k == "skip":
            continue
        if not s.get("asked"):
            out.append(f"get_session session_id={i}")
        if not at_home(s):  # every session: its turns are the wakes
            page = next_page(pages.get(i, []), span[0])
            if page is not None:
                extra = "".join(f" {a}={b}" for a, b in page.items())
                out.append(f'list_events session_id={i} kinds=["user","assistant","result","other"] limit=100{extra}')
            elif (mark := unread_boundary(s, pages.get(i, []))):  # was it a /clear, and when
                out.append(f"get_event session_id={i} event_uuid={mark}")
    return out


def counts(source, names):
    return [sum(source.get(n) or 0 for n in names[0]), source.get(names[1]) or 0]


def from_total(s):
    u = (s.get("external_metadata") or {}).get("usage")
    if not u:
        return None
    return counts(u, (("input_tokens", "output_tokens", "cache_read_tokens", "cache_write_tokens"), "cost_usd"))


def from_turns(pages, start, end):
    seen, total = set(), [0, 0.0]
    for _, answer in pages:
        for e in answer.get("data", []):
            if "result" not in e or not start <= when(e["created_at"]) <= end:
                continue
            body = e["result"].get("internal_anthropic_catchall") or e["result"]
            uid = e["result"].get("uuid") or e["created_at"]
            if uid in seen:
                continue
            seen.add(uid)
            for m in (body.get("model_usage_since_last_result") or {}).values():
                t, c = counts(m, (("inputTokens", "outputTokens", "cacheReadInputTokens",
                                   "cacheCreationInputTokens"), "costUSD"))
                total = [total[0] + t, total[1] + c]
    return total


def wakes(s, pages, start, end):
    """(turns ended in the window, the same per hour of the session's time in it); None when not all was read."""
    if next_page(pages, start) is not None:
        return None
    ids = {e["result"].get("uuid") or e["created_at"] for _, a in pages for e in a.get("data", [])
           if "result" in e and start <= when(e["created_at"]) <= end}
    ended = str(s.get("session_status", "")).endswith("ARCHIVED")
    last = when(s["updated_at"]) if ended else datetime.now(timezone.utc)
    hours = (min(end, last) - max(start, when(s["created_at"]))).total_seconds() / 3600
    return len(ids), len(ids) / max(hours, 0.25)  # a session of a few minutes would give a wild rate


def classify(title):
    t = title.lower()
    if t.strip() in ("cube manager", "manager"):  # the role only, not a session that has the word in its name
        return "Manager", ""
    if "infra" in t or "shared app code" in t:
        return "Infra", ""
    if "designer" in t:
        return "Designer", ""
    if "hw-server" in t or "video server" in t or "hardware" in t:
        return "Video server", ""
    cube = next((name for pattern, name in [
        (r"test cube", "Test cube"), (r"five axis 3x3", "Five Axis 3x3"), (r"five axis", "Five Axis 5x5"),
        (r"bandaged", "Bandaged 5x5"), (r"skewb", "Skewb"), (r"polaris", "Polaris"),
        (r"2x2|pocket", "2x2"), (r"3x3", "3x3")] if re.search(pattern, t)), "Other")
    role = next((r for r in ("qa", "video", "app", "guide") if re.search(rf"\b{r}\b", t)), "other")
    return cube, role


PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Token use</title>
<meta name="claude:search" content="Token use and estimated cost of Claude Code sessions in one time window: a total, a bar for each project group, and a table by job. A report page made for reading on a phone.">
<meta name="viewport" content="width=device-width, initial-scale=1">
<style>
:root{color-scheme:light;--bg:#fcfcfb;--ink:#0b0b0b;--muted:#52514e;--line:#e4e3df;--bar:#2a78d6}
@media (prefers-color-scheme:dark){:root:not([data-theme=light]){color-scheme:dark;--bg:#1a1a19;--ink:#fff;--muted:#c3c2b7;--line:#383835;--bar:#3987e5}}
:root[data-theme=dark]{color-scheme:dark;--bg:#1a1a19;--ink:#fff;--muted:#c3c2b7;--line:#383835;--bar:#3987e5}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.45 system-ui,sans-serif}
main{max-width:36rem;margin:0 auto;padding:1.25rem 1rem 2rem}
h1{font-size:1.1rem;margin:0}h3{font-size:.95rem;margin:1.25rem 0 0}h2{font-size:1rem;margin:2rem 0 .5rem}p{color:var(--muted);margin:.25rem 0}
.hero{font-size:2.6rem;font-weight:650;margin:1rem 0 0;color:var(--ink)}
.row{margin:.9rem 0}.label{display:flex;justify-content:space-between;gap:1rem}.label span:last-child{color:var(--muted);white-space:nowrap}
.bar{height:10px;border-radius:0 4px 4px 0;background:var(--bar);margin-top:.3rem;min-width:2px}
.jobs{font-size:.85rem;color:var(--muted)}.total{border-top:2px solid var(--line);padding-top:.6rem;font-weight:650}.total .label span:last-child{color:var(--ink)}
table{width:100%;border-collapse:collapse;font-variant-numeric:tabular-nums}
th,td{text-align:right;padding:.4rem 0 .4rem .5rem;border-bottom:1px solid var(--line)}
th:first-child,td:first-child{text-align:left;padding-left:0}th{color:var(--muted);font-weight:500}
.note{font-size:.85rem;margin-top:1.5rem}
</style></head><body><main>
"""


def job(role):
    return "QA" if role == "qa" else role


def shares(values, target=100):
    """Whole percents in proportion to the values that add up to `target` exactly (largest remainder)."""
    whole = sum(values)
    if not whole:
        return [0] * len(values)
    exact = [target * v / whole for v in values]
    out = [int(x) for x in exact]
    for n in sorted(range(len(values)), key=lambda n: out[n] - exact[n])[:target - sum(out)]:
        out[n] += 1
    return out


def with_shares(groups):
    """(cube, sums, jobs, % of all, [(job, sums, % of cube, % of all)]) with percents that add up in every view."""
    out = []
    for (cube, sub, jobs), of_all in zip(groups, shares([g[1][0] for g in groups])):
        tokens = [v[0] for _, v in jobs]
        rows = [(r, v, c, a) for (r, v), c, a in zip(jobs, shares(tokens), shares(tokens, of_all))]
        out.append((cube, sub, jobs, of_all, rows))
    return out


def body_of(e):
    for key in ("internal_anthropic_catchall", "system", "user", "assistant", "result"):
        if isinstance(e.get(key), dict):
            return e[key]
    return e


def events_of(s, pages):
    return [e for _, a in pages for e in a.get("data", [])] + list(s.get("events", {}).values())


def boundary(s):
    """The id of the last place where the session's context began anew (a /clear or a compaction)."""
    return ((s.get("external_metadata") or {}).get("context_usage") or {}).get("after_boundary")


def resets(s, pages):
    return [when(e["created_at"]) for e in events_of(s, pages) if body_of(e).get("type") == "conversation_reset"]


def unread_boundary(s, pages):
    mark = boundary(s)
    read = {body_of(e).get("uuid") for e in events_of(s, pages)} | set(s.get("events", {}))
    return None if not mark or mark in read or resets(s, pages) else mark


def since_clear(s, pages, start):
    """How long since the last /clear: to now, or to the session's end when it is archived.
    Never cleared: its whole life. "over X": compacted since, and no /clear in the X that was read."""
    if not s.get("created_at"):
        return ""
    ended = str(s.get("session_status", "")).endswith("ARCHIVED")
    last = when(s["updated_at"]) if ended else datetime.now(timezone.utc)
    cleared, over = resets(s, pages), ""
    if cleared:
        begun = max(cleared)
    elif not boundary(s):
        begun = when(s["created_at"])
    elif unread_boundary(s, pages) or next_page(pages, start) is not None:
        return "?"
    else:
        begun = max(start, when(s["created_at"]))
        over = "over " if begun > when(s["created_at"]) else ""
    mins = max(0, int((last - begun).total_seconds() // 60))
    if mins >= 1440:
        return f"{over}{mins // 1440}d {mins % 1440 // 60}h"
    return over + (f"{mins // 60}h {mins % 60:02d}m" if mins >= 60 else f"{mins}m")


def tr(*cells, bold=False):
    cells = [f"<b>{html.escape(str(c))}</b>" if bold and c != "" else html.escape(str(c)) for c in cells]
    return "<tr>" + "".join(f"<td>{c}</td>" for c in cells) + "</tr>"


def th(*cells):
    return "<table><tr>" + "".join(f"<th>{c}</th>" for c in cells) + "</tr>"


def m(tokens):
    return f"{tokens / 1e6:.1f}"


def page(path, window_text, as_of, total, groups, notes, every):
    """groups: [(cube, [tokens, cost, sessions] of the cube, [(role, [tokens, cost, sessions])])]"""
    e = html.escape
    most = max((g[1][0] for g in groups), default=1)
    groups = with_shares(groups)
    out = [PAGE, f"<h1>Token use</h1><p>{e(window_text)}</p><p>Counted at {e(as_of)}</p>",
           f'<p class="hero">{m(total[0])} M</p><p>tokens · est. ${total[1]:.2f} · {total[2]} sessions</p><h2>By cube</h2>']
    for cube, (tokens, cost, _), _, of_all, rows in groups:
        parts = " · ".join(f"{job(r)} {m(v[0])} ({c}%)" for r, v, c, _ in rows)
        out.append(f'<div class="row"><div class="label"><span>{e(cube)}</span><span>{m(tokens)} M · {of_all}% · ${cost:.2f}</span></div>'
                   f'<div class="bar" style="width:{100 * tokens / most:.1f}%"></div><div class="jobs">{e(parts)}</div></div>')
    out.append(f'<div class="row total"><div class="label"><span>Total</span><span>{m(total[0])} M · 100% · ${total[1]:.2f}</span></div></div>')

    out.append("<h2>Per cube</h2>")
    for cube, (tokens, cost, _), _, of_all, rows in groups:
        out.append(f"<h3>{e(cube)}</h3>" + th("Job", "M tokens", "Est. $", "Of cube", "Of all"))
        for r, v, c, a in rows:
            out.append(tr(job(r), m(v[0]), f"{v[1]:.2f}", f"{c}%", f"{a}%"))
        out.append(tr("Total", m(tokens), f"{cost:.2f}", "100%", f"{of_all}%", bold=True) + "</table>")
    out.append("<h3>All together</h3>" + th("", "M tokens", "Est. $", "Of all")
               + tr("Total", m(total[0]), f"{total[1]:.2f}", "100%", bold=True) + "</table>")

    by_job = {}
    for cube, _, jobs, _, _ in groups:
        for name, v in jobs:
            name = name if cube != "Other" or name in ("Manager", "Infra", "Video server") else "Other"
            row = by_job.setdefault(job(name), [0, 0.0, 0])
            by_job[job(name)] = [row[n] + v[n] for n in range(3)]
    ordered = sorted(by_job.items(), key=lambda x: (x[0] == "Other", -x[1][0]))
    out.append("<h2>By job</h2>" + th("Job", "Sessions", "M tokens", "%", "Est. $"))
    for (name, v), pc in zip(ordered, shares([v[0] for _, v in ordered])):
        out.append(tr(name, v[2], m(v[0]), f"{pc}%", f"{v[1]:.2f}"))
    out.append(tr("Total", total[2], m(total[0]), "100%", f"{total[1]:.2f}", bold=True) + "</table>")
    out.append("<h2>All sessions</h2>" + th("Session, started", "M tokens", "%", "Est. $", "Wakes", "/h", "Since clear"))
    for name, started, *cells in every:
        out.append(tr(f"{name}, {started}" if started else name, *cells))
    out.append("</table>")
    out.append("".join(f'<p class="note">{e(n)}</p>' for n in notes) + "</main></body></html>\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write("".join(out))


def at_home(s):
    return s.get("environment_kind") == "bridge"


def count_local(start, end):
    """Tokens in the window in the records of this computer, of the sessions that work in a cube folder."""
    best, sessions = {}, set()
    for path in glob.glob(f"{HOME}/.claude/projects/**/*.jsonl", recursive=True):
        if "cube" not in os.path.relpath(path, f"{HOME}/.claude/projects").lower():
            continue
        with open(path, encoding="utf-8", errors="replace") as f:
            for line in f:
                try:
                    r = json.loads(line)
                    message, stamp = r["message"], when(r["timestamp"])
                    usage, key = message["usage"], message["id"]
                except (ValueError, KeyError, TypeError):
                    continue
                if not start <= stamp <= end:
                    continue
                n = [usage.get(k) or 0 for k in ("input_tokens", "output_tokens",
                                                  "cache_read_input_tokens", "cache_creation_input_tokens")]
                best[key] = [max(a, b) for a, b in zip(best.get(key, n), n)]  # one answer is written in several lines
                sessions.add(r.get("sessionId"))
    return sum(map(sum, best.values())), len(sessions)


def inbox_reply(request):
    ref = f"refs/remotes/origin/{INBOX}"
    subprocess.run(["git", "fetch", "-q", "origin", f"+refs/heads/{INBOX}:{ref}"], check=False)
    text = subprocess.run(["git", "show", f"{ref}:talks/{TALK}/hw.md"], capture_output=True, text=True).stdout
    found = re.search(rf"USAGE-REPLY {request} tokens=(\d+) sessions=(\d+)", text)
    return [int(found[1]), int(found[2])] if found else None


def ask(state, minutes):
    sessions, _, _, limit_end = collect(state)
    span = window(state, limit_end)
    if not span:
        sys.exit("no window yet: run todo")
    if not any(at_home(s) and kind(s, *span) != "skip" for s in sessions.values()):
        print("the computer at home did no work in this window: nothing asked")
        return
    request = state.get("request")
    if not request:
        request = f"u{int(time.time())}"
        a, b = (x.isoformat(timespec="seconds") for x in span)
        text = (f"For hw: token count {request}, for the skill \"usage\" (Boaz asked for it). Only this, nothing else:\n\n"
                f"    python tools/usage_report.py local {a} {b} {request}\n\n"
                "Send back the one line that it prints. No `local` in your copy of the script: "
                "git fetch origin, git merge --ff-only origin/main (only when nothing is unsaved), then again.")
        env = dict(os.environ)
        number = env.get("CLAUDE_CODE_REMOTE_SESSION_ID", "").split("_")[-1]
        if number:
            env["TALK_TRAILER"] = f"Claude-Session: https://claude.ai/code/session_{number}"
        sent = subprocess.run(["bash", "tools/talk.sh", "send", TALK, "usage"], input=text, text=True, env=env,
                              capture_output=True)
        if sent.returncode:
            sys.exit("not sent: " + (sent.stdout + sent.stderr).strip())
        state["request"] = request
        json.dump(state, open(STATE, "w"))
    until = time.time() + 60 * minutes
    while True:
        if inbox_reply(request):
            print("the video server answered")
            return
        if time.time() >= until:
            print(f"no answer yet from the video server ({request}); the report says so")
            return
        time.sleep(30)


def report(state, tz, html_path=None, quiet=False):
    if quiet:  # the page only: print one line, so that no model has to carry or retype the tables
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            report(state, tz, html_path)
        print(next(line for line in out.getvalue().splitlines() if line.startswith("**Total:")).strip("*"))
        print(html_path)
        return
    sessions, pages, _, limit_end = collect(state)
    span = window(state, limit_end)
    missing = todo(state)
    if not span:
        sys.exit("no window yet: run todo")
    table, unknown, empty, every = {}, [], [], []  # every: (name, started, [tokens, cost], wakes) of each session
    for i, s in sessions.items():
        k = kind(s, *span)
        if k == "skip" or at_home(s):
            continue
        used = from_total(s) if k == "total" else from_turns(pages.get(i, []), *span)
        started = when(s["created_at"]).astimezone(tz).strftime("%d %b %H:%M") if s.get("created_at") else ""
        old = " (old)" if str(s.get("session_status", "")).endswith("ARCHIVED") else ""  # replaced or ended; still counted
        every.append(((s.get("title") or i).replace("|", "/") + old, started, used,
                      wakes(s, pages.get(i, []), *span), since_clear(s, pages.get(i, []), span[0])))
        if used is None:
            unknown.append(s.get("title", i))
        elif used[0]:
            group = classify(s.get("title", ""))
            if group[0] == "Other":  # each by its name (Boaz, 2026-12-28: "in the usage I want to see list of other")
                group = ("Other", (s.get("title") or i).replace("|", "/"))
            row = table.setdefault(group, [0, 0.0, 0])
            row[0] += used[0]
            row[1] += used[1]
            row[2] += 1
        else:
            empty.append(s.get("title", i))
    home = inbox_reply(state["request"]) if state.get("request") else None
    if home and home[0]:
        table[("Video server", "")] = [home[0], 0.0, home[1]]
    total = [sum(r[n] for r in table.values()) for n in range(3)]
    if home and home[0]:
        every.append(("Video server at home", "", [home[0], 0.0], None, ""))
    every.sort(key=lambda x: (-(x[2][0] if x[2] else -1), x[0]))  # most tokens first, unknown last
    parts = iter(shares([x[2][0] for x in every if x[2]]))
    every = [(name, started, m(u[0]) if u else "?", f"{next(parts)}%" if u else "?", f"{u[1]:.2f}" if u else "?",
              str(w[0]) if w else "?", f"{w[1]:.1f}" if w else "?", age)
             for name, started, u, w, age in every]
    local = [x.astimezone(tz).strftime("%d %b %H:%M") for x in span]
    print(f"**{local[0]} to {local[1]}** ({tz.key})\n")
    print(f"**Total: {total[0] / 1e6:.1f} M tokens, est. ${total[1]:.2f}, {total[2]} sessions**\n")
    print("| Cube, job | Sessions | M tokens | % | Est. $ |\n|---|---:|---:|---:|---:|")
    cubes = sorted({c for c, _ in table}, key=lambda c: -sum(v[0] for k, v in table.items() if k[0] == c))
    groups, rest = [], {}
    for cube in cubes:
        rows = sorted(((r, v) for (c, r), v in table.items() if c == cube),
                      key=lambda x: ROLES.index(x[0]) if x[0] in ROLES else 0)
        if cube == "Other":
            rest.update(rows)
        elif rows[0][0] == "":  # not a cube: manager, infra, video server
            rest[cube] = [sum(v[n] for _, v in rows) for n in range(3)]
        else:
            groups.append((cube, [sum(v[n] for _, v in rows) for n in range(3)], rows))
    if rest:  # one group "Other", the last one in every view
        jobs = sorted(rest.items(), key=lambda x: -x[1][0])
        groups.append(("Other", [sum(v[n] for _, v in jobs) for n in range(3)], jobs))
    for cube, sub, _, of_all, rows in with_shares(groups):
        print(f"| **{cube}** | {sub[2]} | **{m(sub[0])}** | **{of_all}%** | **{sub[1]:.2f}** |")
        for role, v, _, a in rows:
            print(f"| {cube}: {job(role)} | {v[2]} | {m(v[0])} | {a}% | {v[1]:.2f} |")
    print(f"| **Total** | **{total[2]}** | **{m(total[0])}** | **100%** | **{total[1]:.2f}** |")
    print("\n**All sessions**\n")
    print("| Session | Started | M tokens | % | Est. $ | Wakes | Per hour | Since clear |\n|---|---|---:|---:|---:|---:|---:|---:|")
    for row in every:
        print("| " + " | ".join(row) + " |")
    notes = ["Wakes: the turns a session ended in the window. Per hour: of its own time in the window "
             "(at least a quarter of an hour). Since clear: the time since its last /clear, to now or to its end "
             "when it is archived; never cleared: its whole life. \"over\": it was compacted since, and no /clear "
             "in that time."]
    if unknown:
        notes.append("No token count: " + ", ".join(sorted(unknown)))
    if empty:
        notes.append("Active in the window, but no tokens recorded: " + ", ".join(sorted(empty)))
    if missing:
        notes.append(f"Not complete: {len(missing)} tool calls are still missing (run todo).")
    if home:
        notes.append("The video server at home gives tokens only: its cost is not in the dollar numbers.")
    elif any(at_home(s) and kind(s, *span) != "skip" for s in sessions.values()):
        notes.append("Video server at home: " + ("asked, no answer" if state.get("request") else "not asked")
                     + ", so it is not counted.")
    notes.append("Cost is the system's estimate, not a bill. A turn still running in an older session is not in yet.")
    for note in notes:
        print("\n" + note)
    if html_path:
        as_of = when(state["since"]).astimezone(tz).strftime("%d %b %H:%M")
        page(html_path, f"{local[0]} to {local[1]} ({tz.key})", as_of, total, groups, notes, every)


def main():
    p = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    p.add_argument("command", choices=["start", "todo", "ask", "report", "local"])
    p.add_argument("window", nargs="*", help="current | 5h | 2d | FROM TO; local: FROM TO ID")
    p.add_argument("--minutes", type=float, default=5, help="with ask: how long to wait for the answer")
    p.add_argument("--tz", default="Asia/Jerusalem")
    p.add_argument("--html", help="with report: also write a page to this file")
    p.add_argument("--quiet", action="store_true", help="with report --html: print only the total and the path")
    a = p.parse_args()
    if a.command == "local":  # no time zone names here: Windows may not have them
        start, end, request = a.window
        tokens, sessions = count_local(when(start), when(end))
        print(f"USAGE-REPLY {request} tokens={tokens} sessions={sessions}")
        return
    if a.command == "start":
        tz = ZoneInfo(a.tz)
        now = datetime.now(timezone.utc)
        w = a.window or ["current"]
        span = [None, None]
        last = re.fullmatch(r"(\d+)([hd])", w[0])
        if len(w) == 2:
            span = [(d if d.tzinfo else d.replace(tzinfo=tz)).isoformat() for d in map(when, w)]
        elif last:
            size = timedelta(**{"hours" if last[2] == "h" else "days": int(last[1])})
            span = [(now - size).isoformat(), now.isoformat()]
        elif w != ["current"]:
            p.error("window: current, 5h, 2d, or FROM TO")
        json.dump({"since": now.isoformat(), "from": span[0], "to": span[1], "tz": a.tz}, open(STATE, "w"))
        print("started; now run todo")
        return
    state = json.load(open(STATE))
    if a.command == "todo":
        left = todo(state)
        print("\n".join(left[:20]) if left else "nothing")
        if len(left) > 20:
            print(f"... and {len(left) - 20} more")
    elif a.command == "ask":
        ask(state, a.minutes)
    else:
        report(state, ZoneInfo(state["tz"]), a.html, a.quiet and bool(a.html))


if __name__ == "__main__":
    main()
