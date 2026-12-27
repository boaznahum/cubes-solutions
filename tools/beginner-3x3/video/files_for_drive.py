"""Everything that goes with the finished videos into Google Drive, one folder per video, with the names Boaz knows.

    python files_for_drive.py VIDEOS DEST          # on Boaz's Windows computer, where Drive is a disk; or anywhere, to look

VIDEOS: where the PART-real.mp4 and full-real.mp4 are. DEST: a folder in "3x3/Temp, not for YouTube", where
the Hebrew sound is already: DEST/<video>/<video>, Hebrew voice.m4a ("1 The story/1 The story, Hebrew voice.m4a"). For each video
DEST/<video>/ gets title, description and tags, subtitles and thumbnail, all in both languages; and, only to look at it, "<video>, with the Hebrew voice.mp4" (the pictures as they are,
nothing is drawn or made smaller). The English .mp4 itself is not copied. A file that is there already is never written over:
it stops. A video or voice that is missing is named, the rest is made. FFMPEG = another program. Prints the sha256 of each .m4a and .mp4.
"""
import hashlib
import os
import shutil
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(os.path.dirname(HERE)))
VIDEOS, DEST = map(os.path.abspath, sys.argv[1:3])
sys.argv = sys.argv[:1]
import full  # noqa: E402  (the parts, in order)
import srt_to_ytt  # noqa: E402
import youtube  # noqa: E402  (the videos' names)

THUMBS = sorted((n[:-7] for n in os.listdir(os.path.join(HERE, "thumbnails")) if n.endswith("-he.png")), key=lambda n: int(n.split("-")[0]))


def sha(path):
    with open(path, "rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def put(source, target):
    if os.path.exists(target):
        sys.exit(f"there already, nothing is written over: {target}")
    shutil.copyfile(source, target)


for label, name, thumb in zip(youtube.LABELS, ["full"] + [p for p, _ in full.PARTS], THUMBS, strict=True):
    folder, texts = os.path.join(DEST, label), os.path.join(HERE, "youtube")
    os.makedirs(folder, exist_ok=True)
    at = os.path.join(folder, label)
    for lang in ("English", "Hebrew"):
        put(os.path.join(texts, f"{label}, {lang} title, description, tags.txt"), f"{at}, {lang} title, description, tags.txt")
    put(os.path.join(texts, f"{name}-real.en.srt"), f"{at}, English subtitles.srt")
    if os.path.exists(f"{at}, Hebrew subtitles.ytt"):
        sys.exit(f"there already: {at}, Hebrew subtitles.ytt")
    srt_to_ytt.convert(os.path.join(texts, f"{name}-real.he.srt"), f"{at}, Hebrew subtitles.ytt")
    put(os.path.join(HERE, "thumbnails", f"{thumb}.png"), f"{at}, thumbnail.png")
    put(os.path.join(HERE, "thumbnails", f"{thumb}-he.png"), f"{at}, Hebrew thumbnail.png")
    voice, video, both = f"{at}, Hebrew voice.m4a", os.path.join(VIDEOS, f"{name}-real.mp4"), f"{at}, with the Hebrew voice.mp4"
    if not os.path.exists(voice):
        print("no Hebrew voice yet:", label)
        continue
    print(sha(voice), f"{label}, Hebrew voice.m4a")
    if not os.path.exists(video):
        print("no video yet:", label)
        continue
    subprocess.run([os.environ.get("FFMPEG", "ffmpeg"), "-v", "error", "-n", "-i", video, "-i", voice, "-map", "0:v", "-map", "1:a", "-c", "copy",
                    "-movflags", "+faststart", both], check=True)
    print(sha(both), os.path.basename(both))
