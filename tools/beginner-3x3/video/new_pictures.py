"""Which cube pictures a changed script needs that the scripts of another commit didn't: the number to draw after a correction.

    python3 new_pictures.py HEAD part2-step1-v2.txt      # against all the scripts (PART-v2.txt, sample) as they are in that commit
"""
import glob
import os
import subprocess
import sys

import make as K
import realistic


def keys(script):
    need = {}

    def look(pic, n):
        need.update(dict.fromkeys(realistic.cubes(pic, K)))
    K.play(script, look, voiced=False, half=True)
    return need


old, name = {}, os.path.join(K.HERE, "new_pictures.tmp")
for script in sorted(glob.glob(os.path.join(K.HERE, "part*-v2.txt")) + [os.path.join(K.HERE, "sample-step1.txt")]):
    then = subprocess.run(["git", "show", f"{sys.argv[1]}:./{os.path.basename(script)}"], cwd=K.HERE, capture_output=True, check=True).stdout
    with open(name, "wb") as f:
        f.write(then)
    old.update(keys(name))
os.remove(name)
for script in sys.argv[2:]:
    print(script, "new cube pictures:", len([k for k in keys(os.path.join(K.HERE, script)) if k not in old]))
print("in that commit:", len(old))
