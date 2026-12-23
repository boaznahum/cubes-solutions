"""On how many cubes was each step 2 case used? Reads the result files of step2_robot.py ("new SEED N OUT.txt"), for checking the ranks
on the page (common, sometimes, very rare). A case and its mirror count as one; Boaz's cube (line 1 of each file) is left out.

    python3 tools/bandaged-5x5/step2_case_counts.py OUT1.txt [OUT2.txt ...]

Prints, per case: cubes that used it, share of all cubes, and 1 in how many. (Needs no model: it only reads the text files.)
"""
import re
import sys
from collections import Counter

cubes, used = 0, Counter()
for name in sys.argv[1:]:
    for line in open(name, encoding="utf-8").read().splitlines()[1:]:
        cubes += 1
        cases = line.split(" | ")[3]
        used.update({m for m in re.findall(r": \w+ (\d+)m?:", cases)})
print(f"{cubes} cubes")
for case, n in sorted(used.items(), key=lambda x: int(x[0])):
    print(f"case {case:>2}: {n:6} cubes  {100 * n / cubes:5.1f}%  1 in {cubes / n:.0f}")
