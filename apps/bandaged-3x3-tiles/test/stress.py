#!/usr/bin/env python3
"""Many mixed cubes: is the app's cube the guide's, and is each one solved with the turns of the guide's method?   python3 test/stress.py [HOW_MANY]
About 1,000 a minute. 1,000 and more only in the background."""
import os, subprocess, sys
HERE, n = os.path.dirname(os.path.abspath(__file__)), int(sys.argv[1]) if len(sys.argv) > 1 else 300
jobs = [subprocess.Popen([sys.executable, os.path.join(HERE, f), str(k)]) for f, k in (("same_as_guide.py", max(20, n // 10)), ("same_solution.py", n))]
sys.exit(1 if any([j.wait() for j in jobs]) else 0)
