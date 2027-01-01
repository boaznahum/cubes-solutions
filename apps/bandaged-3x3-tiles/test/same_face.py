#!/usr/bin/env python3
"""\"The same face?\" only when two photos really show the same face. Real photos: one taken twice, the second in another light and turned: it must be said. And six different faces under a lamp, Boaz's normal 3x3
(apps/beginner-3x3/test/sets, #255): never, and never a cube that is sure.      python3 test/same_face.py"""
import json, os, random, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageOps
from photos import HERE, KINDS, MIDDLES, TOOLS, raw
SETS = os.path.join(HERE, "../../beginner-3x3/test/sets")
def ask(files):
    """files: [(photo, how it is changed), ...]"""
    rnd = random.Random(5)
    with tempfile.TemporaryDirectory() as d:
        out = []
        for i, (f, kinds) in enumerate(files):
            im = ImageOps.exif_transpose(Image.open(f)).convert("RGB")
            for k in kinds: im = KINDS[k](im, rnd)
            out.append(os.path.join(d, str(i))); raw(im, out[-1])
        return json.loads(subprocess.run(["node", os.path.join(HERE, "photos.mjs"), *out], capture_output=True, text=True, check=True).stdout)
jobs = []
for p in ("scrambled",):      # (on the solved cube each face has one colour: a face twice can be read as the cube that it is)
    six = [os.path.join(TOOLS, "photos", f"{p}-{m}.jpg") for m in MIDDLES]
    for a in range(6):
        how = ([], ["dark", "turned"], ["warm"])[(a) % 3]; b = (a + 1 + len(how)) % 6
        jobs.append((f"{p}: {MIDDLES[a]} again in place of {MIDDLES[b]} {' '.join(how)}", True, [(f, []) if i != b else (six[a], how) for i, f in enumerate(six)]))
for s in sorted(os.listdir(SETS)):
    six = [os.path.join(SETS, s, f"{i}.jpg") for i in range(1, 7)]
    for how in ([], ["warm"]): jobs.append((f"a normal 3x3, {s} {' '.join(how)}", False, [(f, how) for f in six]))
bad, n = 0, {True: 0, False: 0}
with ThreadPoolExecutor(4) as pool:
    for (name, twice, _), r in zip(jobs, pool.map(lambda j: ask(j[2]), jobs)):
        said = r.get("error") == "twice"; ok = not r.get("sure") if twice else not said and not r.get("sure"); n[twice] += said; bad += not ok
        if not ok or said != twice: print("ok   " if ok else "WRONG", name, "-> the same face" if said else f"-> bent {r.get('bent') or 0:.0f}, sure {r.get('sure')}")
many = sum(t for _, t, _ in jobs); print(f"a face twice: said {n[True]} of {many}, the others with other words; six different faces: said {n[False]} of {len(jobs) - many}"); sys.exit(1 if bad or n[True] < .8 * many else 0)
