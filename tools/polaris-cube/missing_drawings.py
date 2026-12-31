"""How many single drawings some pictures still lack in the store of real3d_guide.py (each takes minutes to draw). Draws nothing.

    python3 -B tools/polaris-cube/missing_drawings.py s1-ex-1.webp ... [--store DIR] [--bw]
    --keys: also prints what each drawing's name is made of, to see why one isn't found.
"""
import hashlib
import os
import sys
import types

KEYS = "--keys" in sys.argv
sys.argv = [sys.argv[0], "--count"] + [a for a in sys.argv[1:] if a != "--keys"]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import real3d_guide as M  # noqa: E402


def sha1(b=b"", **k):
    print(b.decode())
    return hashlib.sha1(b, **k)


if KEYS:
    M.hashlib = types.SimpleNamespace(sha1=sha1)
M.main()
print("missing", sum(not os.path.exists(p + ".npy") for p in M.shot.asked), "of", len(M.shot.asked))
