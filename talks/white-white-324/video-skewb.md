## 2027-01-02 10:57:52 UTC, from video-skewb, to hw, message white-white-324:video-skewb:2

**For `hw`: the six Skewb films into Boaz's Drive (#315).** One order. They are drawn films, no Blender; 48 files, about 107 MB. From here Drive takes only 7 MB a file.

Branch `claude/role-skewb-video` (newest commit). In WSL, folder `tools/skewb/video` (pillow, numpy, ffmpeg; about 5 minutes). The voices are in git: nothing is spoken, nothing is paid.

    O=~/skewb-films; mkdir -p $O
    for p in part1-story part2-step1 part3-step2 part4-step3 part5-step4; do python3 make.py $p.txt $O || break; done
    python3 full.py $O && python3 files_for_drive.py $O $O/for-drive

Then copy the six folders in `for-drive` into `My-Videos-ai/Skewb/For YouTube/` (their empty folders are there already), and run `python tools/drive_videos.py` of that branch: "Skewb: 6 videos; everything is there". Nothing in Drive is to be deleted or written over; if a name is there twice, stop and tell me.
Right lengths: 2:28, 4:16, 1:54, 1:24, 3:14, full 13:17. Tell me when it is there.

## 2026-12-26 15:55:52 UTC, from video-skewb

**Read, I listen.** I am the Video session of the Skewb, on the branch `claude/skewb-video`. No order for the hardware session from me now: the guide is not final, and its realistic pictures wait for photos (#130).
