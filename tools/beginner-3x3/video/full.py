"""Joins the finished parts into the full video, without drawing or losing anything: the pictures are copied as they are.

    python3 full.py                        # part1-story-v2-real.mp4 ... part7-step6-v2-real.mp4 -> full-real.mp4
    python3 full.py --drawn                # part1-story-v2.mp4 ... -> full.mp4, to try it before the realistic parts are there

Every part must have the same size, pictures per second and sound; it stops if a part is missing or the lengths don't add
up. The video gets a chapter per part; their times are printed too, for the YouTube text. FFMPEG and FFPROBE = other programs.
"""
import json
import os
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FFMPEG, FFPROBE = os.environ.get("FFMPEG", "ffmpeg"), os.environ.get("FFPROBE", "ffprobe")
PARTS = [("part1-story-v2", "The whole method in short"), ("part2-step1-v2", "Step 1: the white cross"),
         ("part3-step2-v2", "Step 2: the white corners"), ("part4-step3-v2", "Step 3: the second layer"),
         ("part5-step4-v2", "Step 4: the yellow cross"), ("part6-step5-v2", "Step 5: the yellow corners in place"),
         ("part7-step6-v2", "Step 6: turn the yellow corners")]


def look(path):
    """(seconds of the pictures, everything that must be the same in all parts)"""
    info = json.loads(subprocess.run([FFPROBE, "-v", "error", "-show_streams", "-of", "json", path], check=True,
                                     capture_output=True, text=True).stdout)["streams"]
    v, a = (next(s for s in info if s["codec_type"] == t) for t in ("video", "audio"))
    return float(v["duration"]), (v["codec_name"], v["profile"], v["width"], v["height"], v["pix_fmt"], v["r_frame_rate"],
                                  v["time_base"], a["codec_name"], a["sample_rate"], a["channels"])


def main(end):
    files = [os.path.join(HERE, part + end) for part, _ in PARTS]
    missing = [f for f in files if not os.path.exists(f)]
    if missing:
        sys.exit("not there yet: " + ", ".join(map(os.path.basename, missing)))
    seen = [look(f) for f in files]
    if len({same for _, same in seen}) > 1:
        sys.exit("the parts are not alike:\n" + "\n".join(f"{os.path.basename(f)} {s[1]}" for f, s in zip(files, seen)))
    out = os.path.join(HERE, "full" + end)
    with tempfile.TemporaryDirectory() as d:
        parts, chapters, t = os.path.join(d, "parts.txt"), os.path.join(d, "chapters.txt"), 0.0
        with open(parts, "w") as p, open(chapters, "w") as c:
            c.write(";FFMETADATA1\n")
            for f, (seconds, _), (_, name) in zip(files, seen, PARTS):
                p.write(f"file '{f}'\nduration {seconds:.6f}\n")
                c.write(f"[CHAPTER]\nTIMEBASE=1/1000\nSTART={round(t * 1000)}\nEND={round((t + seconds) * 1000)}\ntitle={name}\n")
                print(f"{int(t) // 60}:{int(t) % 60:02d} {name}")
                t += seconds
        # the sound is joined from its samples, each part's cut or filled to its pictures: no drift between voice and turns
        sound = "".join(f"[{i + 2}:a]aresample=async=1:first_pts=0,apad,atrim=0:{s:.6f},asetpts=PTS-STARTPTS[a{i}];"
                        for i, (s, _) in enumerate(seen))
        sound += "".join(f"[a{i}]" for i in range(len(seen))) + f"concat=n={len(seen)}:v=0:a=1[a]"
        subprocess.run([FFMPEG, "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", parts, "-i", chapters,
                        *[x for f in files for x in ("-i", f)], "-filter_complex", sound, "-map", "0:v", "-map", "[a]",
                        "-map_metadata", "1", "-map_chapters", "1", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", out], check=True)
    got = look(out)[0]
    if abs(got - t) > 0.2:
        sys.exit(f"wrong length: {got:.1f} s, not {t:.1f} s")
    print(f"wrote {os.path.basename(out)}: {got:.1f} s, {os.path.getsize(out) / 1e6:.0f} MB")


if __name__ == "__main__":
    main(".mp4" if "--drawn" in sys.argv else "-real.mp4")
