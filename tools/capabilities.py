#!/usr/bin/env python3
"""The app's features in how-to-create-a-cube/CAPABILITIES.md without reading the file (28,000 characters): one line for each row.

    python3 tools/capabilities.py open [CUBE]              # what is not "yes" and not "no": all apps, or one: 3x3, bandaged, skewb, 2x2, polaris, "bandaged 3x3", 2x2x3, "redi barrel"
    python3 tools/capabilities.py show WORD [CUBE]         # the rows with this word or number (#274), whole, with their cells; CUBE: only its cell
    python3 tools/capabilities.py set WORD CUBE "VALUE"    # one cell: yes, "#14", "todo: ...", "no: why". Only when WORD finds exactly one row
    python3 tools/capabilities.py add "HEADING" "FEATURE"  # a new row at the end of that part ("The guiding"), todo for every app

set and add change only the file: commit and push yourself. A "yes" is written by the QA after the test. --file F: another file, for the test.
"""
import pathlib, re, sys

args = sys.argv[1:]
file = pathlib.Path(__file__).parent.parent / "how-to-create-a-cube/CAPABILITIES.md"
if "--file" in args:
    i = args.index("--file"); file = pathlib.Path(args[i + 1]); del args[i:i + 2]
what, rest = (args[:1] or [""])[0], args[1:]
lines = file.read_text(encoding="utf-8").split("\n")
top = next(i for i, l in enumerate(lines) if l.startswith("| Feature |"))
end = next((i for i in range(top, len(lines)) if not lines[i].startswith("|")), len(lines))
cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
apps = [re.sub(r" app$", "", c) for c in cells(lines[top])[1:]]
rows, part = [], ""      # (line, part, feature, cells)
for i in range(top + 2, end):
    c = cells(lines[i])
    if not any(c[1:]):
        part = c[0].replace("**", ""); continue
    if len(c) != len(apps) + 1:
        sys.exit(f"line {i + 1}: {len(c) - 1} cells, not {len(apps)}. Repair it first")
    rows.append((i, part, c[0], c[1:]))


def column(name):
    norm = lambda s: re.sub(r" app$", "", s.lower().replace("-", " ").strip()).replace("bandaged 3x3 tiles", "bandaged 3x3")
    hit = [k for k, a in enumerate(apps) if a.lower() == norm(name)]
    return hit[0] if hit else sys.exit(f"{name}: no such app. There are: {', '.join(apps)}")


def find(word):
    pattern = re.escape(word) + (r"(?!\d)" if word[-1].isdigit() else "")
    return [r for r in rows if re.search(pattern, r[2], re.I)]


def short(s, n=95):
    s = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", s).replace("**", "")
    issues = " ".join(dict.fromkeys(re.findall(r"#\d+", s)))
    return s if len(s) <= n else s[:n].rstrip() + "…" + (f" {issues}" if issues and issues not in s[:n] else "")


if what == "open" and len(rest) < 2:
    only, n = ([column(rest[0])] if rest else range(len(apps))), 0
    for _, part, f, c in rows:
        miss = [(apps[k], c[k]) for k in only if c[k] != "yes" and not c[k].startswith("no")]
        if miss:
            n += 1; print(f"- {short(f)} | " + "; ".join(v if rest else f"{a}: {v}" for a, v in miss))
    print(f"{n} of {len(rows)} features open" + (f" in the {apps[only[0]]} app" if rest else ""))
elif what == "show" and 0 < len(rest) < 3:
    for _, part, f, c in find(rest[0]):
        print(f"- [{part}] {f} | " + (c[column(rest[1])] if len(rest) > 1 else "; ".join(f"{a}: {v}" for a, v in zip(apps, c))))
    find(rest[0]) or sys.exit(f"no row with {rest[0]}")
elif what == "set" and len(rest) == 3:
    hit, k, value = find(rest[0]), column(rest[1]), rest[2].strip()
    if len(hit) != 1:
        sys.exit(f"{rest[0]}: {len(hit)} rows, nothing changed" + "".join(f"\n- {short(r[2])}" for r in hit))
    if not re.match(r"(yes$|#\d+|todo($|: )|no: .)", value) or "|" in value or "\n" in value:
        sys.exit('VALUE: yes, "#14", "todo", "todo: what is missing", "no: why"')
    i, _, f, c = hit[0]; was, c[k] = c[k], value
    lines[i] = "| " + " | ".join([f] + c) + " |"
    file.write_text("\n".join(lines), encoding="utf-8"); print(f"{apps[k]}: {was} -> {value} | {short(f)}")
elif what == "add" and len(rest) == 2:
    parts = list(dict.fromkeys(r[1] for r in rows))
    if rest[0] not in parts or not rest[1].strip() or "|" in rest[1] or "\n" in rest[1]:
        sys.exit("HEADING is one of: " + "; ".join(parts) + ". FEATURE: one line without |")
    i = [r[0] for r in rows if r[1] == rest[0]][-1] + 1
    lines.insert(i, "| " + " | ".join([rest[1].strip()] + ["todo"] * len(apps)) + " |")
    file.write_text("\n".join(lines), encoding="utf-8"); print(f"added to \"{rest[0]}\", todo for {len(apps)} apps")
else:
    sys.exit(__doc__)
