"""How many new cube pictures a changed script needs, before it is ordered; seconds, draws nothing.

    git worktree add OLD COMMIT              # the state whose pictures are drawn already
    python3 new_pictures.py OLD part3-step2.txt     # new ones, against all part*.txt of OLD; then: git worktree remove OLD
"""
import glob
import os
import subprocess
import sys


def names(scripts):
    import make as K
    import realistic
    need = set()
    for script in scripts:
        K.play(script, lambda pic, n: need.update(realistic.file_of("", key) for key in realistic.cubes(pic, K)), voiced=False, half=True)
    return need


if __name__ == "__main__":
    if sys.argv[1] == "--names":             # run in the folder of OLD, with its own make.py
        sys.path.insert(0, os.getcwd())
        print("\n".join(names(sys.argv[2:])))
        sys.exit()
    old = os.path.join(sys.argv[1], "tools", "2x2", "video")
    drawn = subprocess.run([sys.executable, "-P", os.path.abspath(__file__), "--names", *sorted(map(os.path.basename, glob.glob(old + "/part*.txt")))],
                           cwd=old, check=True, stdout=subprocess.PIPE, text=True).stdout.split()
    need = names(sys.argv[2:])
    print(f"{len(need)} cube pictures, {len(need - set(drawn))} new")
