"""The videos in Boaz's Google Drive: is everything there, and bring them back when the folder on the computer is lost.

    python tools/drive_videos.py                 # check: what is missing for YouTube, and what the tools need
    python tools/drive_videos.py restore         # copy the videos the tools need from Drive to tools/<guide>/video/

For Boaz's Windows computer, where Drive is the disk G: (another place: set CUBE_DRIVE to the folder My-Videos-ai).
The layout is described in how-to-create-a-cube/HOW-TO-MAKE-A-VIDEO.md. Nothing in Drive is changed, and restore never writes over a file.
"""
import os
import shutil
import sys

DRIVE = os.environ.get("CUBE_DRIVE", r"G:\My Drive\Puzzles\Cubic-Solvig\My-Videos-ai")
TOOLS = os.path.dirname(os.path.abspath(__file__))
YOUTUBE, KEEP = "For YouTube", os.path.join("Temp, not for YouTube", "Needed by the tools, keep")
PARTS = [".mp4", ", thumbnail.png"] + [f", {lang} {what}" for lang, what in (
    ("English", "title, description, tags.txt"), ("English", "subtitles.srt"), ("Hebrew", "title, description, tags.txt"), ("Hebrew", "subtitles.ytt"), ("Hebrew", "voice.m4a"))]
CUBES = {                    # folder in Drive: (folder in tools/, {folder of a video: its name for the tools}, drawn videos needed too)
    "Bandaged Cube": ("bandaged-5x5", {
        "0 The full video": None, "1 The story": "part1-story", "2 Step 1, the yellow layer": "part2-step1",
        "3 Step 2, the long tiles up": "part3-step2", "4 Step 3, the long tiles home": "part4-step3",
        "5 Step 4, the yellow centres": "part5-step4", "6 Step 5, finish the 3x3": "part6-step5", "7 Step 6a, the side edges": "part7-step6a",
        "8 Step 6b, the white edges": "part8-step6b", "9 Step 6c, the last centres": "part9-step6c",
        "Step 2 cases, advanced 1": None},
        ["part3-step2-short.mp4", "part3-step2-short-real.mp4"]),
    "3x3": ("beginner-3x3", {
        "0 The full video": None, "1 The story": "part1-story-v2", "2 Step 1, the white cross": "part2-step1-v2",
        "3 Step 2, the white corners": "part3-step2-v2", "4 Step 3, the second layer": "part4-step3-v2", "5 Step 4, the yellow cross": "part5-step4-v2",
        "6 Step 5, the yellow corners in place": "part6-step5-v2", "7 Step 6, turn the yellow corners": "part7-step6-v2"}, None),
    "Polaris Cube": ("polaris-cube", {
        "0 The full video": None, "1 The story": None, "2 Step 1, the corners": None, "3 Step 2, the stars": None, "4 Step 3, the leaves": None}, None),
    "Skewb": ("skewb", {
        "0 The full video": None, "1 The story": None, "2 Step 1, the white face": None, "3 Step 2, the yellow corners": None,
        "4 Step 3, the yellow centre": None, "5 Step 4, the last centres": None}, None),
    "2x2x3": ("2x2x3", {
        "0 The full video": None, "1 The story": None, "2 Step 1, white on top": None, "3 Step 2, the corners in order": None,
        "4 Step 3, the middle layer": None}, None),
}


def needed(cube):
    """[(file in Drive, file beside the scripts)]: the 3x3 has its voice in git (sound/), so it needs no drawn videos."""
    tools, videos, extra = CUBES[cube]
    here = os.path.join(TOOLS, tools, "video")
    pairs = [(os.path.join(DRIVE, cube, YOUTUBE, v, v + ".mp4"), os.path.join(here, p + "-real.mp4")) for v, p in videos.items() if p]
    names = [] if extra is None else [p + ".mp4" for p in videos.values() if p] + extra
    return pairs + [(os.path.join(DRIVE, cube, KEEP, n), os.path.join(here, n)) for n in names]


def there(path):
    """Is the file in Drive? A new file can show on the disk as "name (1).srt" while an old one of its name is in the trash."""
    base, end = os.path.splitext(path)
    return os.path.exists(path) or os.path.exists(f"{base} (1){end}")


def parts(cube):
    """The files of every video; a Hebrew thumbnail too where the guide has them (tools/thumb_he.py)."""
    pictures = os.path.join(TOOLS, CUBES[cube][0], "video", "thumbnails")
    return PARTS + [", Hebrew thumbnail.png"] * any(f.endswith("-he.png") for f in os.listdir(pictures))


def check():
    bad = 0
    for cube, (_, videos, _) in CUBES.items():
        want = [os.path.join(DRIVE, cube, YOUTUBE, v, v + p) for v in videos for p in parts(cube)]
        lost = [f for f in dict.fromkeys(want + [a for a, _ in needed(cube)]) if not there(f)]
        other = [a for a, b in needed(cube) if os.path.exists(a) and os.path.exists(b) and os.path.getsize(a) != os.path.getsize(b)]
        print(f"{cube}: {len(videos)} videos;", "everything is there" if not lost + other else "")
        for f in lost:
            print("   missing in Drive:", os.path.relpath(f, DRIVE))
        for f in other:
            print("   another version than on this computer:", os.path.relpath(f, DRIVE))
        bad += len(lost) + len(other)
    return bad


def restore():
    for cube in CUBES:
        for a, b in needed(cube):
            if not os.path.exists(b) and os.path.exists(a):
                shutil.copy2(a, b + ".tmp")
                os.replace(b + ".tmp", b)
                print("back:", os.path.relpath(b, TOOLS))


if __name__ == "__main__":
    if not os.path.isdir(DRIVE):
        raise SystemExit(f"Drive isn't here: {DRIVE}")
    if sys.argv[1:] == ["restore"]:
        restore()
    sys.exit(1 if check() else 0)
