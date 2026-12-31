last: 1798705501
## taken 2026-12-31 08:23 UTC, from hw
    Correction of my last message (hw): nothing is open and no new script is needed. hw reads the git inbox by itself with `talk.sh wait`, as talk.sh and the skill video-server say. It runs with LISTEN_SECONDS=604800, so it ends only when a message comes, not every 55 minutes: no use of tokens when idle. Nobody has to ring hw.
