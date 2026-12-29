#!/usr/bin/env python3
"""Every kind of the logo, and one sheet that shows them all with their file names (Boaz, 2026-12-29, #214: "a directory with all kind of logos").

    python3 tools/logo/kinds.py [OUT]          OUT: guides/assets/logo if left out
    python3 tools/logo/kinds.py OUT names FILE.png      only one picture of those with the name, to show

The drawing itself is make_logo.py's. The files that were there before (logo-gmail, logo-documents, logo-wide, logo-wide-white, logo.svg, logo-small.webp) are not
made again here, only shown on the sheet. 256 in a name: the small one, 256 px. Without it: 1024 px. Needs node with playwright (NODE_PATH) and Pillow.
"""
import base64
import io
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from make_logo import INK, S, c_tiles, idea_c_cubes_on_shelf, photo_in, svg, tile, tile_d  # noqa: E402

HERE = Path(__file__).resolve().parent
HOME = HERE.parent.parent / "guides/assets/logo"
FONT = (HERE.parent / "fonts" / "Heebo.ttf").resolve()
EDGE = 12                                            # of the B that stands alone: the dark line round its tiles needs room
SHAPES = {"square": "0", "rounded": "190px", "round": "50%"}
NAME = "Boaz Cubes"                                  # Boaz, 2026-12-29; the site keeps its own name
PROFILE = {"google-profile-logo": "logo-gmail", "google-profile-letter": "letter-square", "google-profile-letter-colours": "letter-colours-square"}      # the same pictures, under a name that says what they are for


def tiles(kind, key):
    """The six tiles: with the photos, in plain colours, or all in one colour (kind is that colour)."""
    if kind == "photos":
        return "".join(photo_in([tile_d(x, y, w, h, r)], n, (x, y, w, h), f"{key}{i}") for i, (x, y, w, h, r, _, n) in enumerate(c_tiles()))
    return "".join(tile(x, y, w, h, c if kind == "colours" else kind, r) for x, y, w, h, r, c, _ in c_tiles())


def alone(kind, key):
    """Only the letter, nothing behind it. A dark line round the tiles, so that a white tile is seen on white paper too; not when it has one colour."""
    x0, y0, x1, y1 = c_tiles()[0][0], c_tiles()[0][1], c_tiles()[4][0] + c_tiles()[4][2], c_tiles()[0][1] + c_tiles()[0][3]
    line = "" if kind.startswith("#") else "".join(
        f'<path d="{tile_d(x, y, w, h, r)}" fill="{INK}" stroke="{INK}" stroke-width="{2 * EDGE}" stroke-linejoin="round"/>' for x, y, w, h, r, _, _ in c_tiles())
    e = 0 if kind.startswith("#") else EDGE
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0 - e} {y0 - e} {x1 - x0 + 2 * e} {y1 - y0 + 2 * e}">{line}{tiles(kind, key)}</svg>')


def kinds():
    """name: (its SVG, corners or None for the letter alone, gray, the name beside it in this colour or None)"""
    k = {}
    k["logo-round"] = (idea_c_cubes_on_shelf("a"), "50%", False, None)
    for shape, corner in SHAPES.items():
        k[f"logo-{shape}-gray"] = (idea_c_cubes_on_shelf("b" + shape), corner, True, None)
        k[f"letter-{shape}"] = (svg(tiles("photos", "c" + shape)), corner, False, None)
        k[f"letter-{shape}-gray"] = (svg(tiles("photos", "d" + shape)), corner, True, None)
        k[f"letter-colours-{shape}"] = (svg(tiles("colours", "")), corner, False, None)
    for name, kind, gray in (("letter", "photos", False), ("letter-gray", "photos", True), ("letter-colours", "colours", False), ("letter-black", "#000", False), ("letter-white", "#fff", False)):
        k[name] = (alone(kind, "e" + name), None, gray, None)
    for name, kind, ink in (("letter-wide", "photos", INK), ("letter-wide-white", "photos", "#fff"), ("letter-colours-wide", "colours", INK), ("letter-colours-wide-white", "colours", "#fff"),
                            ("letter-black-wide", "#000", "#000"), ("letter-white-wide", "#fff", "#fff")):
        k[name] = (alone(kind, "f" + name), None, False, ink)
    return k


SHOOT = """const { chromium } = require('playwright');
(async () => { const [, , page, out, scale] = process.argv, b = await chromium.launch(), p = await b.newPage({ viewport: { width: 2600, height: 1400 }, deviceScaleFactor: +scale });
await p.goto('file://' + page); await p.evaluate(() => document.fonts.ready);
for (const e of await p.$$('[data-file]')) await e.screenshot({ path: out + '/' + await e.getAttribute('data-file'), omitBackground: true }); await b.close(); })().catch(e => { console.error(e); process.exit(1); });"""
CSS = f"""@font-face{{font-family:Heebo;src:url("file://{FONT}");font-weight:100 900}} body{{margin:0;background:transparent}} svg{{display:block}} .gray{{filter:grayscale(1)}}
.box,.box svg{{width:1024px;height:1024px}} .alone{{display:table}} .alone svg{{height:1024px}} .wide{{display:table;font:800 190px/1 Heebo,sans-serif;letter-spacing:-.02em;white-space:nowrap}}
.wide div{{display:flex;align-items:center;gap:56px;padding:40px 64px 40px 40px}} .wide svg{{height:320px;flex:none}}"""


def shoot(html, out, scale=1):
    with tempfile.TemporaryDirectory() as t:
        Path(t, "p.html").write_text(html, encoding="utf-8")
        Path(t, "p.cjs").write_text(SHOOT)
        root = os.environ.get("NODE_PATH") or subprocess.run(["npm", "root", "-g"], capture_output=True, text=True).stdout.strip()
        subprocess.run(["node", f"{t}/p.cjs", f"{t}/p.html", str(out), str(scale)], check=True, env={**os.environ, "NODE_PATH": root})


def draw(out):
    body = ""
    for name, (art, corner, gray, ink) in kinds().items():
        g = " gray" if gray else ""
        if ink:
            body += f'<div class="wide" data-file="{name}.png" style="color:{ink}"><div>{art}{NAME}</div></div>'
        elif corner is None:
            body += f'<div class="alone{g}" data-file="{name}.png">{art}</div>'
        else:
            body += f'<div class="box{g}" data-file="{name}.png">{art.replace("<svg ", f"<svg style=border-radius:{corner} ", 1)}</div>'
    shoot(f'<!DOCTYPE html><meta charset="utf-8"><style>{CSS}</style>{body}', out)
    for name in ("letter", "letter-colours", "letter-black"):
        (out / f"{name}.svg").write_text(kinds()[name][0] + "\n")
    (out / "letter-colours-round.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {S} {S}"><circle cx="{S // 2}" cy="{S // 2}" r="{S // 2}" fill="{INK}"/>{tiles("colours", "")}</svg>\n')
    small = [n for n, k in kinds().items() if not k[3]] + ["logo-gmail", "logo-documents"]
    for name in small:
        im = Image.open((out if name in kinds() else HOME) / f"{name}.png").convert("RGBA")
        im.thumbnail((256, 256), Image.LANCZOS)
        im.save(out / f"{name}-256.png", optimize=True)
    for name in ("logo-round", "logo-round-gray"):                 # for the web, 28 or 30 px on the page: apps, guide pages, sheets
        Image.open(out / f"{name}.png").convert("RGBA").resize((96, 96), Image.LANCZOS).save(out / f"{name}-96.png", optimize=True)
    x0, y0, x1, y1 = c_tiles()[0][0], c_tiles()[0][1], c_tiles()[4][0] + c_tiles()[4][2], c_tiles()[0][1] + c_tiles()[0][3]
    assert max(((x - S / 2) ** 2 + (y - S / 2) ** 2) ** .5 for x in (x0, x1) for y in (y0, y1)) < S / 2 - 20, "the B isn't inside the round crop"
    for name in kinds():
        Image.open(out / f"{name}.png").save(out / f"{name}.png", optimize=True)
    for name, same in PROFILE.items():
        (out / f"{name}.png").write_bytes((out if same in kinds() else HOME).joinpath(f"{same}.png").read_bytes())


GROUPS = (
    ("For the Google profile", list(PROFILE), "square, 1024 px, to the edges; beside it as Google shows it, round"),
    ("The whole logo", ["logo-gmail", "logo-documents", "logo-round"], "square · round corners · round"),
    ("The whole logo, gray", ["logo-square-gray", "logo-rounded-gray", "logo-round-gray"], "for black-and-white printing"),
    ("Only the letter B", ["letter-square", "letter-rounded", "letter-round", "letter"], "the last one has nothing behind it"),
    ("Only the letter B, gray", ["letter-square-gray", "letter-rounded-gray", "letter-round-gray", "letter-gray"], ""),
    ("The letter B in plain colours", ["letter-colours-square", "letter-colours-rounded", "letter-colours-round", "letter-colours"], "not in use"),
    ("Black, white", ["letter-black", "letter-white"], "one colour, nothing behind it"),
    ("With the name, for a light page", ["logo-wide", "letter-wide", "letter-colours-wide", "letter-black-wide"], ""),
    ("With the name, for a dark page", ["logo-wide-white", "letter-wide-white", "letter-colours-wide-white", "letter-white-wide"], ""),
)


def names(out, file):
    """Only the ones with the name, big, one under the other: a picture for a phone."""
    row = "".join(f'<div class="{"dark" if "white" in n else ""}"><img src="file://{(out / (n + ".png")).resolve()}"></div>' for title, ns, _ in GROUPS if title.startswith("With the name") for n in ns)
    shoot(f"""<!DOCTYPE html><meta charset="utf-8"><style>body{{margin:0}} #s{{width:540px;background:#ececea;padding:14px;display:grid;gap:12px}} #s div{{background:#fff;border-radius:12px;padding:16px}} #s .dark{{background:#24252b}} img{{display:block;height:92px}}</style>
<div id="s" data-file="{file.name}">{row}</div>""", file.parent, 2)


def sheet(out):
    """All of them on one picture; the small one beside each is shown as small as on a phone, 36 px."""
    def pic(name, h, more=""):
        im = Image.open((out if (out / f"{name}.png").exists() else HOME) / f"{name}.png").convert("RGBA")
        im.thumbnail((2 * h * 6, 2 * h), Image.LANCZOS)
        f = io.BytesIO()
        im.save(f, "PNG")
        return f'<img src="data:image/png;base64,{base64.b64encode(f.getvalue()).decode()}" style="height:{h}px{more}">'
    body = ""
    for title, names, note in GROUPS:
        wide = "wide" in names[0]
        cards = "".join(f'<div class="card{" dark" if "white" in n else ""}{" w" if wide else ""}"><div class="pics">{pic(n, 62 if wide else 150)}{"" if wide else pic(n, 72, ";border-radius:50%") if n in PROFILE else pic(n, 36)}</div><p>{n}.png</p></div>' for n in names)
        body += f'<h2>{title} <small>{note}</small></h2><div class="row">{cards}</div>'
    shoot(f"""<!DOCTYPE html><meta charset="utf-8"><style>@font-face{{font-family:Heebo;src:url("file://{FONT}");font-weight:100 900}}
body{{margin:0;font:400 15px/1.3 Heebo,sans-serif;color:#222}} #s{{width:1180px;padding:26px;background:#ececea}} h1{{margin:0 0 4px;font-size:30px}} h2{{margin:22px 0 8px;font-size:20px}} small{{font-weight:400;color:#666;font-size:15px}}
.row{{display:flex;flex-wrap:wrap;gap:12px}} .card{{background:#fff;border-radius:10px;padding:14px 14px 8px;width:250px}} .card.w{{width:538px}} .dark{{background:#24252b;color:#eee}} .pics{{display:flex;align-items:flex-end;gap:14px;height:150px}} .w .pics{{height:62px}} p{{margin:8px 0 0;overflow-wrap:anywhere}}</style>
<div id="s" data-file="all-logos.png"><h1>All logos</h1>Big, and beside it as small as in an app on a phone. All but the profile ones and those with the name are there twice: 1024 px, and "-256" at the end of its name for 256 px.{body}</div>""", out, 2)


if __name__ == "__main__":
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else HOME).resolve()
    folder.mkdir(parents=True, exist_ok=True)
    if sys.argv[2:3] == ["names"]:
        names(folder, Path(sys.argv[3]).resolve())
    else:
        draw(folder)
        sheet(folder)
