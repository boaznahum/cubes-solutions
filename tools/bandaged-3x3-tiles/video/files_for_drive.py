"""Everything that goes with the finished Bicube films into Google Drive: a folder for each video, with the names that Boaz knows.

    python3 files_for_drive.py FILMS DEST            # FILMS: part1-story-real.mp4 ... and full-real.mp4; DEST/<video>/ gets eight files
    python3 files_for_drive.py FILMS DEST --drawn    # the same with the drawn films, part1-story.mp4 ... and full.mp4

Film, both texts, both subtitles, both thumbnails and the Hebrew voice. A file that is there already stops it: nothing is written over.
At the end it prints the size of every film. As in tools/skewb/video/files_for_drive.py. Needs FFPROBE or ffprobe.
"""
import glob
import os
import shutil
import subprocess
import sys
import tempfile

import youtube as Y
import voice_he_full

HERE = Y.K.HERE


def seconds(path):
    return float(subprocess.run([os.environ.get("FFPROBE", "ffprobe"), "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path],
                                capture_output=True, text=True, check=True).stdout)


def main(films, dest, end):
    thumbs = {os.path.basename(p)[0]: p[:-4] for p in glob.glob(os.path.join(HERE, "thumbnails", "*.png")) if not p.endswith("-he.png")}
    lengths = [Y.timed(part)[0] for part, _ in Y.PARTS]
    with tempfile.TemporaryDirectory() as tmp:
        voice_he_full.main(tmp)
        rows = []
        for i, (label, name, length) in enumerate(zip(Y.LABELS, ["full"] + [p for p, _ in Y.PARTS], [sum(lengths), *lengths], strict=True)):
            film = os.path.join(films, name + end)
            if abs(seconds(film) - length) > 0.5:
                sys.exit(f"{film} lasts {seconds(film):.1f} s, its script {length:.1f} s: an old film")
            texts = [os.path.join(HERE, "youtube", label + x) for x in (", English title, description, tags.txt", ", Hebrew title, description, tags.txt",
                                                                       ", English subtitles.srt", ", Hebrew subtitles.ytt")]
            pairs = [(film, label + ".mp4"), *[(p, os.path.basename(p)) for p in texts], (thumbs[str(i)] + ".png", label + ", thumbnail.png"),
                     (thumbs[str(i)] + "-he.png", label + ", Hebrew thumbnail.png"), (os.path.join(tmp, label + ", Hebrew voice.m4a"), label + ", Hebrew voice.m4a")]
            rows += [(a, os.path.join(dest, label, b)) for a, b in pairs]
        for a, b in rows:
            if os.path.exists(b) or not os.path.exists(a):
                sys.exit(f"there already: {b}" if os.path.exists(b) else f"missing: {a}")
        for a, b in rows:
            os.makedirs(os.path.dirname(b), exist_ok=True)
            shutil.copyfile(a, b)
            if b.endswith(".mp4"):
                print(f"{os.path.getsize(b) / 1e6:6.1f} MB  {b}")
    print(f"{len(rows)} files")


if __name__ == "__main__":
    words = [x for x in sys.argv[1:] if x != "--drawn"]
    main(*words, ".mp4" if "--drawn" in sys.argv else "-real.mp4") if len(words) == 2 else sys.exit(__doc__)
