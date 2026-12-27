#!/usr/bin/env python3
"""Are the colours of the new pictures in the same places as in the old ones? Every flat field of the old drawing is looked up in the new one.

    python3 tools/skewb/pictures-compare.py OLD_REV NEW_REV OUTDIR      # guides/skewb/img/*.svg of two commits; needs Chromium, numpy, scipy, Pillow
"""
import base64, json, os, subprocess, sys
import numpy as np
from PIL import Image
from scipy import ndimage as nd

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')


def git(*a): return subprocess.run(['git', '-C', ROOT, *a], capture_output=True, check=True).stdout


def name(rgb):
    """The colour's name by its tone: the old and the new drawing have other shades."""
    import colorsys
    h, s, v = colorsys.rgb_to_hsv(*(np.array(rgb) / 255)); h *= 360
    if s < .13: return 'white' if v > .82 else 'grey'
    return 'red' if h < 9 or h > 330 else 'orange' if h < 38 else 'yellow' if h < 70 else 'green' if h < 170 else 'blue'


def main(old, new, out):
    os.makedirs(out, exist_ok=True)
    files = [f for f in git('ls-tree', '--name-only', old, 'guides/skewb/img/').decode().split() if f.endswith('.svg') and 'icon' not in f]
    jobs = [dict(out=os.path.join(out, f'{os.path.basename(f)[:-4]}-{k}.png'), svg=base64.b64encode(git('show', f'{r}:{f}')).decode()) for f in files for k, r in (('old', old), ('new', new))]
    json.dump(jobs, open(os.path.join(out, 'jobs.json'), 'w'))
    js = """const {chromium}=require('playwright');(async()=>{const b=await chromium.launch(),p=await b.newPage({viewport:{width:1500,height:1700}});
    for(const j of JSON.parse(require('fs').readFileSync(process.argv[1]))){await p.setContent(`<body style="margin:0;background:#fff"><img style="width:1400px;display:block" src="data:image/svg+xml;base64,${j.svg}">`);await p.waitForFunction(()=>document.images[0].complete&&document.images[0].naturalWidth);await p.waitForTimeout(80);await p.locator('img').screenshot({path:j.out});}await b.close()})()"""
    subprocess.run(['node', '-e', js, os.path.join(out, 'jobs.json')], check=True)
    bad = total = 0
    for f in files:
        n = os.path.basename(f)[:-4]; a, b = (np.array(Image.open(os.path.join(out, f'{n}-{k}.png')).convert('RGB')).astype(int) for k in ('old', 'new'))
        if a.shape != b.shape: print(f'LOOK  {n}: another size, {a.shape} and {b.shape}'); bad += 1; continue
        count = 0
        flat = (np.abs(a - np.roll(a, 1, 0)).sum(2) + np.abs(a - np.roll(a, 1, 1)).sum(2)) == 0
        code = a[..., 0] * 65536 + a[..., 1] * 256 + a[..., 2]
        for c in np.unique(code[flat]):
            rgb = (c >> 16, c >> 8 & 255, c & 255)
            if c == 0xffffff or max(rgb) < 60: continue
            lab, k = nd.label(nd.binary_erosion((code == c) & flat, iterations=3))
            for i in range(1, k + 1):
                m = lab == i
                if m.sum() < 150: continue
                was, now = name(rgb), name(np.median(b[m], 0)); count += 1
                if was != now: bad += 1; y, x = nd.center_of_mass(m); print(f'WRONG {n}: at {x:.0f},{y:.0f} it was {was} {rgb}, now {now} {tuple(np.median(b[m], 0).astype(int))}')
        total += count; print(f'ok    {n}: {count} fields' if count else f'LOOK  {n}: no field found')
    print(f'{total} fields, {bad} to look at'); return bad


if __name__ == '__main__':
    sys.exit(1 if main(*sys.argv[1:4]) else 0)
