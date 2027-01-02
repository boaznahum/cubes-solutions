"""The stress test of the solution: all 241,920 positions of a 2x2x3, both ways, a referee after every case. The test itself is stress.mjs; the cube it turns is compared with the guide's model by cube_model.py.
    python3 test/stress.py            # the model, then all positions: about half a minute
    python3 test/stress.py broken     # is the test strict? Spoiled pages and engines: each must be found"""
import os, subprocess, sys  # noqa: E401

HERE = os.path.dirname(os.path.abspath(__file__))
bad = subprocess.run([sys.executable, os.path.join(HERE, "cube_model.py")]).returncode
sys.exit(subprocess.run(["node", os.path.join(HERE, "stress.mjs"), *sys.argv[1:]]).returncode or bad)
