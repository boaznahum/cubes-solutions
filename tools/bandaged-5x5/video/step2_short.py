"""Writes part3-step2-short.txt: step 2 for the full video, from part3-step2.txt without the lines between "# only alone" and "# end"
(the opening and "More cubes"). Every picture of it is also in part3-step2, so nothing new is drawn for the realistic one.

    python3 step2_short.py          # after every change of part3-step2.txt
"""
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
text = open(os.path.join(HERE, "part3-step2.txt"), encoding="utf-8").read()
text, n = re.subn(r"# only alone\n.*?# end\n", "", text, flags=re.S)
assert n == 2, n
text = "# Written by step2_short.py from part3-step2.txt, for the full video. Don't edit it here.\n\n" + text[text.index("voice "):]
open(os.path.join(HERE, "part3-step2-short.txt"), "w", encoding="utf-8").write(text)
print("part3-step2-short.txt")
