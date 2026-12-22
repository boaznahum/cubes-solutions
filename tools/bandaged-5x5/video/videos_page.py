"""A private page (artifact) with all the finished videos: play one, save it to the phone, copy its title and description.

    python3 videos_page.py YTDIR OUTDIR      # YTDIR: the text files youtube.py wrote
    python3 videos_page.py YTDIR OUTDIR --real       # the realistic videos (publish them as part1-story.mp4, ... too)

Writes OUTDIR/index.html and a still of each video. A video goes on the page once its mp4 is here. Then publish index.html,
the stills and the mp4 files (as part1-story.mp4, ...) with the "downloads" capability declared. The full video (YTDIR/0 The full video.mp4) is over the 32 MB a file may have there,
so it is cut in pieces that Save video puts together again; it has a still and no player. A page holds 256 MB at most, so
the full video has a page of its own (OUTDIR/full: publish all its files), linked from the first one (FULL below).
"""
import json
import os
import subprocess
import sys

YT, OUT = sys.argv[1], sys.argv[2]
REAL = "-real" if "--real" in sys.argv else ""
sys.argv = ["youtube.py", os.path.join(OUT, "unused")]
import youtube as Y  # noqa: E402

PIECE = 30_000_000
FULL = "https://claude.ai/artifact/5rbLeGzR7BTSt3NUKJFtor"      # the full video's own page
DRIVE = "https://drive.google.com/drive/folders/16QHvUg-F5Mw1znIDpf4tbN6vD1KB8LxT"
PAGE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><title>Bandaged cube videos</title>
<meta name="claude:search" content="A list of videos that solve the bandaged 5x5 cube, step by step. Play a video, save it to the phone, or copy its title and description for an upload. Dark strip on top, one large still per video.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<style>
:root{color-scheme:light dark;--bg:light-dark(#fff,#14161a);--ink:light-dark(#15171b,#f2f2ee);--soft:light-dark(#5b6068,#a9aeb6);--line:light-dark(#d9dbdf,#343840);--go:light-dark(#1d5fbf,#8ab8ff);--on:light-dark(#fff,#10131a)}
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
*{box-sizing:border-box;min-width:0}
body{margin:0;background:var(--bg);color:var(--ink);font:17px/1.5 Inter,system-ui,sans-serif;overflow-x:clip}
header{background:#ffd21f;color:#15171b;padding:26px max(5vw,16px)}
h1{margin:0;font-size:clamp(32px,6vw,46px);line-height:1.05}
header p{margin:10px 0 0;max-width:60ch}header a{color:inherit}
footer{padding:0 max(5vw,16px) 60px;font-size:19px}footer a{color:var(--go)}
main{padding:24px max(5vw,16px) 60px;display:grid;gap:40px 28px;grid-template-columns:repeat(auto-fill,minmax(min(100%,420px),1fr));max-width:1320px}
h2{margin:12px 0 8px;font-size:21px;line-height:1.2}h2 span{color:var(--soft);font-weight:400}
video{display:block;width:100%;aspect-ratio:16/9;background:#fcfaf5;border:1px solid var(--line);border-radius:6px}
.row{display:flex;flex-wrap:wrap;gap:8px}
button{font:inherit;min-height:44px;padding:8px 16px;border-radius:6px;border:1px solid var(--line);background:none;color:var(--ink);cursor:pointer}
button.save{background:var(--go);border-color:var(--go);color:var(--on);font-weight:600}
button:focus-visible{outline:3px solid var(--go);outline-offset:2px}button:disabled{opacity:.7}
.say{margin:8px 0 0;color:var(--soft);font-size:15px;min-height:1.5em}
</style></head><body>
<header><h1>Bandaged cube videos</h1>
<p>Tap Save video, then choose Save Video in the menu. The subtitles files are in <a href="DRIVE">your Drive folder</a>.</p></header>
<main id="list"></main>MORE
<script>{
const V=DATA;
const list=document.getElementById('list');
const make=(tag,cls,text)=>{const e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e};
const saver=window.claude?.use?window.claude.use('downloads'):Promise.resolve(null);
for(const v of V){
  const s=make('section'),film=make('video'),h=make('h2','',v.name+' '),row=make('div','row'),say=make('p','say');
  film.poster=v.still;film.preload='none';
  if(v.films.length===1){film.controls=true;film.playsInline=true;film.src=v.films[0]}
  h.append(make('span','',v.length));say.setAttribute('role','status');
  const save=make('button','save','Save video');
  save.onclick=async()=>{
    save.disabled=true;film.pause();
    try{
      say.textContent='Getting the video…';
      const bits=[];let got=0;
      for(const f of v.films){const r=await fetch(f);if(!r.ok)throw new Error('The video did not load.');const reader=r.body.getReader();
      for(;;){const {done,value}=await reader.read();if(done)break;bits.push(value);got+=value.length;say.textContent='Getting the video… '+Math.min(100,Math.round(got/v.size*100))+'%'}}
      if(got!==v.size)throw new Error('The video did not load whole. Try again.');
      const d=await saver;
      if(!d)throw new Error('Saving does not work in this view. Open the page in the Claude app.');
      say.textContent='Confirm, then choose where to save.';
      await d.save({filename:v.file,data:new Blob(bits,{type:'video/mp4'})});
      say.textContent='Saved.';
    }catch(e){say.textContent=e&&e.code==='declined'?'Not saved.':(e&&e.message)||'Not saved. Try again.'}
    save.disabled=false};
  const copy=(label,text)=>{const b=make('button','',label);b.onclick=async()=>{
    try{await navigator.clipboard.writeText(text);say.textContent=label.replace('Copy','Copied:')}catch{say.textContent='Copying is blocked here. The text is in your Drive folder.'}};return b};
  row.append(save,copy('Copy title',v.title),copy('Copy description',v.about));
  s.append(film,h,row,say);list.append(s)}
}</script></body></html>
"""

os.makedirs(os.path.join(OUT, "full"), exist_ok=True)
data = []
for name, label, *_ in [*Y.PARTS, ("full", "0 The full video")]:
    film = os.path.join(YT, label + ".mp4") if name == "full" else os.path.join(Y.K.HERE, name + REAL + ".mp4")
    text = os.path.join(YT, label + ".txt")
    if not (os.path.exists(film) and os.path.exists(text)):
        continue
    words = open(text, encoding="utf-8").read()
    title = words.split("TITLE\n")[1].split("\n")[0]
    about = words.split("DESCRIPTION\n")[1].split("\n\n\nSCRIPT\n")[0]
    secs = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", film]))
    subprocess.check_call(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(secs * 0.3), "-i", film, "-frames:v", "1",
                           "-q:v", "4", os.path.join(OUT, "full" if name == "full" else "", name + ".jpg")])
    films = [name + ".mp4"]
    if name == "full":
        whole = open(film, "rb").read()
        bits = [whole[i:i + PIECE] for i in range(0, len(whole), PIECE)]
        films = [f"full-{i + 1}.mp4" for i in range(len(bits))]
        for f, b in zip(films, bits):
            open(os.path.join(OUT, "full", f), "wb").write(b)
    data.append({"name": label[2:] if name == "full" else label.replace(" ", ". ", 1), "films": films, "still": name + ".jpg", "file": label + ".mp4",
                 "size": os.path.getsize(film), "length": Y.clock(secs), "title": title, "about": about})
    print(label)
for sub, title, some, more in (
        ("", "Bandaged cube videos", [d for d in data if d["still"] != "full.jpg"],
         f'<footer><a href="{FULL}">All nine in one video, 53 minutes</a></footer>'),
        ("full", "Bandaged cube full video", [d for d in data if d["still"] == "full.jpg"], "")):
    page = PAGE.replace("Bandaged cube videos", title).replace("MORE", more).replace("DRIVE", DRIVE)
    page = page.replace("DATA", json.dumps(some, ensure_ascii=False).replace("<", "\\u003c"))
    open(os.path.join(OUT, sub, "index.html"), "w", encoding="utf-8").write(page)
