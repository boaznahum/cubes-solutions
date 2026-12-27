"""When six photos fit more than one 2x2, the app asks "Which one is your cube?" and says how to hold it by a photo of one face (#174).
A face that looks the same after a half or a quarter turn doesn't say it. How often is that so for the first photo, and is there another photo that does say it?

    python3 tools/2x2/qa/hold_by_photo.py [CUBES] [SEED]      (1200 random cubes: under a minute)
"""
import random
import sys

import photo_fits as P

n, seed = (int(a) for a in (sys.argv[1:] + ["1200", "5"][len(sys.argv) - 1:])[:2])
rnd, asked, first, never, twice = random.Random(seed), 0, 0, 0, 0


def same(p):
    """Looks the same when it is turned."""
    return p[:2] == p[2:]


for _ in range(n):
    ph = P.photos(P.M.run(" ".join(rnd.choice("RUF") + rnd.choice(("", "'", "2")) for _ in range(40))))
    rnd.shuffle(ph)
    if len(P.fits(ph)) < 2:
        continue
    asked += 1
    first += same(ph[0])
    never += all(same(p) for p in ph)
    shape = [min(p[r:] + p[:r] for r in range(4)) for p in ph]
    twice += not any(not same(p) and shape.count(s) == 1 for p, s in zip(ph, shape))
print(f"{n} random cubes, {asked} are asked for; the first photo looks the same when it is turned: {first}; all six do: {never}; no photo that says it and is there only once: {twice}")
