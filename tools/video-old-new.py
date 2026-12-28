"""Compares a video that was drawn again with the old one: the same frames, the same texts, the same cubes?

    python3 tools/video-old-new.py OUTDIR --old OLD.mp4 [OLD2.mp4 ...] --new NEW.mp4 [NEW2.mp4 ...] [--every 2.5]

Several files are taken one after the other, so the small copies of the parts can stand against the pieces of an old full video.
It says how many frames each side has, where the band with the subtitles differs, and writes sheets OUTDIR/s01.png ...:
pairs, old | new, one every 2.5 seconds, 30 pairs on a sheet. Look at all of them. Needs ffmpeg. About a minute for 25 minutes of video.
"""
import argparse
import os
import re
import subprocess
import sys

BAND, LIMIT = 60, 32          # the lowest 60 of 360 lines; below 32 dB the texts are not the same (the same ones: 36 and more)


def frames(files):
    ask = ["ffprobe", "-v", "error", "-select_streams", "v", "-count_packets", "-show_entries", "stream=nb_read_packets", "-of", "csv=p=0"]
    return sum(int(subprocess.run(ask + [f], capture_output=True, text=True, check=True).stdout.strip().strip(",")) for f in files)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("--old", nargs="+", required=True)
    p.add_argument("--new", nargs="+", required=True)
    p.add_argument("--every", type=float, default=2.5)
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    inputs = []
    for name, files in (("old", a.old), ("new", a.new)):
        with open(os.path.join(a.out, name + ".txt"), "w") as f:
            f.writelines(f"file '{os.path.abspath(x)}'\n" for x in files)
        inputs += ["-f", "concat", "-safe", "0", "-i", name + ".txt"]
    many = frames(a.old), frames(a.new)
    print("frames: old %d, new %d%s" % (*many, "" if many[0] == many[1] else "  DIFFERENT"))
    same = "setpts=N/30/TB,scale=640:360,split"
    band = f"crop=640:{BAND}:0:{360 - BAND}"
    small = f"fps=1/{a.every},scale=320:-2"
    graph = (f"[0:v]{same}[o1][o2];[1:v]{same}[n1][n2];[o1]{band}[oc];[n1]{band}[nc];[oc][nc]psnr=stats_file=band.txt[x];"
             f"[o2]{small}[l];[n2]{small}[r];[l][r]hstack,tile=3x10[t]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-an", "-filter_complex", graph, "-map", "[t]", "s%02d.png",
                    "-map", "[x]", "-f", "null", "-"], cwd=a.out, check=True)
    wrong = []
    for line in open(os.path.join(a.out, "band.txt")):
        n, v = int(re.search(r"n:(\d+)", line)[1]), float(re.search(r"psnr_avg:(\S+)", line)[1])
        if v < LIMIT:
            if wrong and n - wrong[-1][1] <= 30:
                wrong[-1][1] = n
            else:
                wrong.append([n, n])
    print("subtitles: " + ("the same in every frame" if not wrong else "DIFFERENT at " + ", ".join(f"{x / 30:.1f}-{y / 30:.1f} s" for x, y in wrong)))
    print("now look at the sheets in", a.out)
    sys.exit(bool(wrong) or many[0] != many[1])


main()
