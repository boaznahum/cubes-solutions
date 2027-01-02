"""The voice (#329): each sentence that the app says on random barrels has its own clip, in both languages; no two sentences share one; each is as long as its text needs; nothing silent or broken.

    python3 tools/redi-barrel/qa_app_voice.py [BARRELS]      # default 400, both ways; rare sentences need thousands: 3000 in about a minute; needs node and ffmpeg
"""
import hashlib, json, pathlib, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import numpy as np
ROOT = pathlib.Path(__file__).resolve().parents[2]; V = ROOT / "apps/redi-barrel/voice"
runs = json.loads(subprocess.run(["node", str(ROOT / "tools/redi-barrel/qa_app_words.mjs"), sys.argv[1] if len(sys.argv) > 1 else "400"], capture_output=True, check=True, text=True).stdout)
said = sorted({s for r in runs for p in r["pages"] for s in p["said"]}); bad = 0
def sound(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True, check=True).stdout, np.float32)
    n = len(x) // 320; loud = np.sqrt((x[:n * 320].reshape(n, 320) ** 2).mean(1)); on = np.flatnonzero(loud > .05 * loud.max()); gap = max(np.diff(on), default=0) * .02
    return (on[-1] - on[0]) * .02, gap, float(loud.max()), hashlib.sha1(x.tobytes()).hexdigest()
for name, folder in (("English", V), ("Hebrew", V / "he")):
    index = json.loads((folder / "index.json").read_text()); missing = [s for s in said if s not in index or not (folder / index[s]).exists()]
    with ThreadPoolExecutor(8) as pool: got = dict(zip(index, pool.map(lambda s: sound(folder / index[s]), index)))
    same = len(got) - len({v[3] for v in got.values()}); texts = list(got); n = np.array([len(t) for t in texts]); d = np.array([got[t][0] for t in texts])
    a, b = np.polyfit(n, d, 1); off = d - (a * n + b); far = [(t, round(float(x), 2), round(float(y), 2)) for t, x, y in zip(texts, d, a * n + b) if abs(x - y) > max(1.3, .4 * y) and len(t) > 12]
    gaps = [(t, round(g, 2)) for t, (_, g, _, _) in got.items() if g > 1.1]; quiet = [t for t, v in got.items() if v[2] < .05]; files = {f.name for f in folder.glob("*.m4a")}; extra = files - set(index.values())
    wrong = missing + quiet + ["same sound"] * same + sorted(extra); bad += len(wrong)
    print("WRONG" if wrong else "ok   ", name, f"{len(said)} sentences heard on {len(runs)} solves, {len(index)} clips, {d.sum():.0f} s in all, {1 / a:.0f} letters a second; missing {missing[:3]}, silent {quiet}, same {same}, without a sentence {len(extra)}")
    print("   to listen to: length", far[:8], "a long pause", gaps[:8])
sys.exit(bool(bad))
