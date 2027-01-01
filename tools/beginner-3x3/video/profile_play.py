"""Where does the time go when make.py plays a script? Nothing is drawn or spoken (the sentence lengths are guessed), so it costs nothing.

    python3 profile_play.py part7-step6-v2.txt
"""
import cProfile
import os
import pstats
import sys

import make as K

script = os.path.abspath(sys.argv[1])
p = cProfile.Profile()
p.runcall(K.play, script, lambda pic, n: None, voiced="guess")
pstats.Stats(p).sort_stats("cumtime").print_stats(12)
