"""The bandaged 5x5's cases as one table (algs.json), with a secret id for each, kept in step
with model.py and the page.

    python3 algs.py          # build algs.json from model.py, stamp the page, check everything
    python3 algs.py check    # check only (what CI runs): exits 1 on any mismatch

Each case has
  id          readable and stable, e.g. "s2-standing-R"
  conditions  when it is used (conditions.py; format there): hold, turns, set-up turns, the page's words
  secret      8 hex digits from step, id, moves and conditions: it changes whenever any of them changes
On the page every sequence of a case carries data-alg="id:secret" on its <code>. The secret
is not shown to the reader; tools (solve_test.py's cache, CI) use it to see what changed.

The moves come from model.py's tables, so the model checks and this table can't drift apart.
A new table in model.py needs a line in cases() below.
"""
import hashlib
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import model as m  # noqa: E402

PAGE = os.path.join(HERE, "index.html")
DB = os.path.join(HERE, "algs.json")


def secret(step, cid, moves, conditions=None):
    cond = json.dumps(conditions, sort_keys=True, ensure_ascii=False) if conditions else ""
    return hashlib.sha1(f"{step}|{cid}|{norm(moves)}|{cond}".encode()).hexdigest()[:8]


def norm(moves):
    """One space between moves; "(A B) ×2" written out."""
    moves = html.unescape(moves).replace("’", "'")
    moves = re.sub(r"\(([^()]*)\)\s*[×x]\s*(\d)", lambda g: " ".join([g.group(1)] * int(g.group(2))), moves)
    return " ".join(moves.split())


def cases():
    out = []

    def add(step, cid, name, moves):
        out.append({"step": step, "id": cid, "name": name, "moves": norm(moves)})

    for (kind, side), (_, seq) in m.STEP2.items():
        add("2", f"s2-{kind}-{side}", f"one tile down, place {'right' if side == 'R' else 'left'} of centre, tile {kind}", seq)
    for name, (_, seq, (_, side)) in list(m.STEP2_FIG_MAKE.items()) + list(m.STEP2_FIG_MIRROR.items()):
        add("2", f"s2-p1-{name}-{side}", f"phase 1, tile {name}, place {'right' if side == 'R' else 'left'} of centre", seq)
    add("2", "s2-two", "two tiles down (Boaz's photo)", m.STEP2_TWO)
    for name, (_, seq, kind, _) in m.STEP2_BLOCKED.items():
        what = {"standing": "flat tile: make it stand", "up": "lying tile at the edge: up on the side face",
                "same": "lying tile at the edge: turn round it"}[kind]
        add("2", f"s2-unblock-{name}", f"a turn blocked, {what}, {'right' if name[-1] == 'R' else 'left'}", seq)
    for name, (_, seq, _) in m.STEP2_MORE.items():
        side = "right" if name[-1] == "R" else "left"
        if name.startswith("yellow"):
            add("2", f"s2-{name}", f"flat on yellow, the front place full, the back place empty, {side}", seq)
        else:
            what = {"turn": "turn the inner layer with the front half turned round",
                    "stand": "standing under the empty place: up",
                    "wide": "lying tile at the edge, its usual move blocked"}[name.split("-")[0]]
            add("2", f"s2-unblock-{name}", f"a turn blocked, {what}, {side}", seq)
    for name, seq in m.STEP2_GAPS.items():
        side = "right" if name[-1] == "R" else "left"
        what = {"full-standing": "standing, the place behind full", "full-flat": "flat on white, the place behind full",
                "two-yellow": "two tiles flat on yellow in one column"}[name[:-2]]
        add("2", f"s2-{name}", f"{what}, {side}", seq)
    # the cases on the page (2026-12-23): an older id with the same moves gets its new name, the others are added
    byid = {c["id"]: c for c in out}
    for num, colour, title, algs in m.STEP2_LIST:
        for k, (cid, seq, _) in enumerate(algs):
            name = f"case {num}{', mirror' if k else ''} ({colour}): {title[0].lower() + title[1:]}"
            if cid in byid:
                assert byid[cid]["moves"] == norm(seq), f"{cid}: two sequences"
                byid[cid]["name"] = name
            else:
                add("2", cid, name, seq)
    # page order since 2026-12-21 (Boaz: "swap step 3 and 4"): step 3 = model.STEP4 (tiles home),
    # step 4 = model.STEP3 (finish the 3x3)
    for name, seq in m.STEP4.items():
        add("3", "s3-" + re.sub(r"[^a-z0-9]+", "-", name).strip("-"), "swap, " + name, seq)
    for name, seq in m.STEP4_DOUBLE.items():
        add("3", "s3-two-swaps", name, seq)
    for name, seq in m.STEP3:
        add("5", "s5-" + re.sub(r"[^a-z0-9]+", "-", name).strip("-"), name, seq)
    for name, *_, seq in m.STEP5A:
        add("4", "s4-" + name, name, seq)
    for name, *_, seq in m.STEP5B:
        add("6a", "s6a-" + name, name, seq)
    for name, seq, way, a, b in m.STEP5C:
        add("6b", "s6b-" + name.replace("'", "m"), f"{a} to {b}, {'forwards' if way == 1 else 'backwards'}", m.step5c_moves(seq, way))
    for name, setup, seq, way, a, b in m.STEP5C_LAST:
        add("6b", "s6b-" + name.replace("'", "m"), f"part 2, {a} to {b}, {'forwards' if way == 1 else 'backwards'}",
            m.step5c_moves(seq, way, setup))
    add("6b", "s6b-parity", "parity: then 5b and 5c again", m.STEP5C_PARITY)
    for name, *_, seq in m.STEP5D:
        add("6c", "s6c-" + name.replace(" ", "-"), name, seq)
    from conditions import CONDITIONS
    for c in out:
        if c["id"] in CONDITIONS:
            c["conditions"] = CONDITIONS[c["id"]]
        c["secret"] = secret(c["step"], c["id"], c["moves"], c.get("conditions"))
    ids = [c["id"] for c in out]
    assert len(ids) == len(set(ids)), "two cases with one id"
    return out


def version(cs):
    return hashlib.sha1("".join(c["secret"] for c in cs).encode()).hexdigest()[:8]


def step_versions(cs):
    """A secret per step: changes when any case of that step changes."""
    steps = {}
    for c in cs:
        steps.setdefault(c["step"], []).append(c["secret"])
    return {s: hashlib.sha1("".join(v).encode()).hexdigest()[:8] for s, v in steps.items()}


def db_text(cs):
    return json.dumps({"version": version(cs), "steps": step_versions(cs), "cases": cs}, indent=1, ensure_ascii=False) + "\n"


CODE = re.compile(r"<code(?P<attrs>[^>]*)>(?P<text>.*?)</code>", re.S)
STAMP = re.compile(r'\s*data-alg="([^"]*)"')


def stamp(page, cs):
    """Put data-alg="id:secret" on every <code> whose moves are a case's (only multi-move
    sequences and the parity turn: a lone move in the text is a word, not a case)."""
    by_moves = {}
    for c in cs:
        by_moves.setdefault(c["moves"], c)
    byid = {c["id"]: c for c in cs}

    def one(g):
        attrs, text = STAMP.sub("", g.group("attrs")), g.group("text")
        old = STAMP.search(g.group("attrs"))
        mine = byid.get(old.group(1).partition(":")[0]) if old else None
        # two cases can share moves (same move, other conditions): an id already there is kept
        c = mine if mine and mine["moves"] == norm(text) else by_moves.get(norm(text))
        if c and (len(c["moves"].split()) > 1 or STAMP.search(g.group("attrs"))):
            attrs += f' data-alg="{c["id"]}:{c["secret"]}"'
        return f"<code{attrs}>{text}</code>"
    return CODE.sub(one, page)


def check(page, cs):
    """Problems, as lines; empty if all is well."""
    bad = []
    byid = {c["id"]: c for c in cs}
    seen = set()
    for g in CODE.finditer(page):
        s = STAMP.search(g.group("attrs"))
        if not s:
            # 4 or more moves with no id: a sequence that isn't in model.py (shorter ones are
            # parts of a case named in the text, like the set-up r' U' r)
            mv = norm(g.group("text")).split()
            notation = len({x[0] for x in mv}) == len(mv) and not any(x[-1] in "2'" for x in mv)
            if len(mv) >= 4 and not notation and all(re.fullmatch(r"[UDRLFBudrlfbMESxyz]w?[2']?", x) for x in mv):
                bad.append(f"page: {' '.join(mv)!r} is not a case in model.py (add it to a table and to cases())")
            continue
        cid, _, sec = s.group(1).partition(":")
        c = byid.get(cid)
        if not c:
            bad.append(f"page: data-alg {cid} is not a case in model.py")
        elif norm(g.group("text")) != c["moves"]:
            bad.append(f"page: {cid} shows {norm(g.group('text'))!r}, model.py has {c['moves']!r}")
        elif sec != c["secret"]:
            bad.append(f"page: {cid} has an old secret id {sec} (now {c['secret']}): run python3 algs.py")
        else:
            seen.add(cid)
    from conditions import CONDITIONS
    keys = {"hold", "turns", "setup", "when"}
    pred = re.compile(r"(not )?([UDFBRL][1-5][1-5] !?= [UDFBRL]|tile [UDFBRL][1-5][1-5] [UDFBRL][1-5][1-5]|(empty|full) [FBRL] [LR]|(home|place) [UDFBRL][1-5][1-5])$")

    def tests(chk):     # a list of tests, or a list of lists (any one)
        return [t for alt in chk for t in (alt if isinstance(alt, list) else [alt])]
    for c in cs:
        cd = c.get("conditions")
        if cd is None:
            bad.append(f"conditions.py: case {c['id']} has no conditions (ALG-RULES.md rule 2)")
        elif any(not isinstance(t, str) or not pred.match(t) for t in tests(cd.get("check", []))) or \
                len({isinstance(a, list) for a in cd.get("check", [])}) > 1:
            bad.append(f"conditions.py: {c['id']}: a check test isn't in the format (see conditions.py): {cd['check']}")
        elif not keys <= set(cd) <= keys | {"check"} or cd["hold"] not in ("yellow up", "white up") or not set(cd["turns"]) <= {"y"}:
            bad.append(f"conditions.py: {c['id']}: conditions must have exactly {sorted(keys)}, hold yellow up / white up, turns [] or ['y']")
    for k in CONDITIONS:
        if k not in {c["id"] for c in cs}:
            bad.append(f"conditions.py: {k} is not a case in model.py")
    # step 2's cases are model.STEP2_LIST: the older step 2 cases stay in
    # algs.json but are not on the page, so the watcher (page and db only) can't use them
    on_list = {cid for _, _, _, algs in m.STEP2_LIST for cid, _, _ in algs}
    off_page = sorted(c["id"] for c in cs if c["step"] == "2" and c["id"] not in on_list)
    for c in cs:
        if c["id"] not in seen and c["id"] not in off_page:
            bad.append(f"page: case {c['id']} ({c['moves']}) is not on the page with its id")
        if c["id"] in seen and c["id"] in off_page:
            bad.append(f"page: case {c['id']} is on the page but not one of step 2's cases (model.STEP2_LIST)")
    if off_page:
        print(f"note: {len(off_page)} older step 2 cases kept in algs.json, not on the page: {' '.join(off_page)}")
    if os.path.exists(DB):
        with open(DB, encoding="utf-8") as f:
            if f.read() != db_text(cs):
                bad.append("algs.json is out of date: run python3 algs.py")
    else:
        bad.append("algs.json missing: run python3 algs.py")
    return bad


def main():
    cs = cases()
    with open(PAGE, encoding="utf-8") as f:
        page = f.read()
    if sys.argv[1:] != ["check"]:
        with open(DB, "w", encoding="utf-8") as f:
            f.write(db_text(cs))
        new = stamp(page, cs)
        if new != page:
            with open(PAGE, "w", encoding="utf-8") as f:
                f.write(new)
            page = new
    bad = check(page, cs)
    for b in bad:
        print("FAIL", b)
    if bad:
        sys.exit(1)
    print(f"ok  {len(cs)} cases, version {version(cs)}; the page and algs.json match model.py")


if __name__ == "__main__":
    main()
