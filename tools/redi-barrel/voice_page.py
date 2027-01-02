"""One page to hear every clip of the app, in both languages, with the clips inside the file; and a short sample of each language.

    python3 tools/redi-barrel/voice_page.py OUTDIR      # redi-barrel-voice.html, sample-en.m4a, sample-he.m4a. Needs node and ffmpeg."""
import base64, html, json, pathlib, subprocess, sys  # noqa: E401
ROOT = pathlib.Path(__file__).resolve().parents[2]; APP, OUT = ROOT / "apps/redi-barrel", pathlib.Path(sys.argv[1])
en, he = (json.loads((APP / "voice" / f / "index.json").read_text(encoding="utf-8")) for f in ("", "he"))
said = json.loads(subprocess.run(["node", "--input-type=module", "-e", "import fs from 'node:fs'; import { he } from './src/he.js'; console.log(JSON.stringify(Object.fromEntries(Object.keys(JSON.parse(fs.readFileSync('voice/index.json'))).map(t => [t, he(t)]))))"], cwd=APP, capture_output=True, check=True, text=True).stdout)
data = lambda f: "data:audio/mp4;base64," + base64.b64encode(f.read_bytes()).decode()  # noqa: E731
rows = "".join(f'<tr><td><button data-a="{data(APP / "voice" / en[t])}">&#9654;</button> {html.escape(t)}</td><td dir="rtl"><button data-a="{data(APP / "voice/he" / he[t])}">&#9654;</button> {html.escape(said[t])}</td></tr>' for t in en)
(OUT / "redi-barrel-voice.html").write_text(f"""<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Redi Barrel: the voice</title>
<style>body{{font:17px/1.4 system-ui;margin:16px;max-width:1000px}}td{{vertical-align:top;padding:7px;border-bottom:1px solid #ccc;width:50%}}button{{min-width:44px;min-height:40px;font-size:17px}}.on{{background:#fd6}}</style>
<h1>Redi Barrel: the voice</h1><p>Tap a sentence to hear it. <button id="en">All, English</button> <button id="he">All, Hebrew</button> <button id="stop">Stop</button></p><table>{rows}</table>
<script>const a=new Audio();let l=[];const play=b=>{{document.querySelectorAll('.on').forEach(e=>e.classList.remove('on'));b.classList.add('on');b.scrollIntoView({{block:'nearest'}});a.src=b.dataset.a;a.play()}};a.onended=()=>{{const b=l.shift();if(b)play(b)}};
document.querySelectorAll('[data-a]').forEach(b=>b.onclick=()=>{{l=[];play(b)}});for(const [id,n] of [['en',1],['he',2]])document.getElementById(id).onclick=()=>{{l=[...document.querySelectorAll(`td:nth-child(${{n}}) [data-a]`)];play(l.shift())}};document.getElementById('stop').onclick=()=>{{l=[];a.pause()}}</script>""", encoding="utf-8")
SOME = ["We solve it in three steps.", "Step 1: the first layer, at the top. We begin with its four corners.", "R turns it clockwise, as you look straight at it. R': anticlockwise.", "Corner R is red, so a red edge belongs at the top front, highlighted in cyan.", "Now do the moves.", "R'.", "L.", "D'.", "You know these moves.", "The goal: each middle edge is between the two corners of its colour."]
SOME += [t for t in en if "solved" in t and "!" in t][:1]
for name, l, folder in (("en", en, "voice"), ("he", he, "voice/he")):
    files = [APP / folder / l[t] for t in SOME]; n = len(files)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *(x for f in files for x in ("-i", f)), "-filter_complex", "".join(f"[{i}]apad=pad_dur=0.6[a{i}];" for i in range(n)) + "".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1", "-c:a", "aac", "-b:a", "64k", OUT / f"sample-{name}.m4a"], check=True)
