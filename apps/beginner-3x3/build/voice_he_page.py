"""One page to compare the takes of a Hebrew voice sample, with play buttons.   python3 build/voice_he_page.py LIST.txt CLIPS OUT.html
LIST: FILE.m4a|words, the files named A-01, B-01 ... (build/voice_he_sample.mjs). For a private artifact: Boaz listens on his phone."""
import base64, html, json, re, subprocess, sys  # noqa: E401
from pathlib import Path
words = dict(x.split('|') for x in Path(sys.argv[1]).read_text(encoding='utf-8').splitlines() if x)
KIND = {'A': 'בלי ניקוד', 'B': 'קצת ניקוד', 'C': 'ניקוד מלא'}
sound = {}
for name in words:
    mp3 = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(Path(sys.argv[2]) / name), '-b:a', '64k', '-f', 'mp3', '-'], check=True, capture_output=True).stdout
    sound[name[:4]] = base64.b64encode(mp3).decode()
rows = ''
for n in sorted({x[2:4] for x in words}):
    text = re.sub('[\u0591-\u05c7]', '', words[f'A-{n}.m4a'])
    rows += f'<section><p>{int(n)}. {html.escape(text)}</p><div>' + ''.join(f'<button data-k="{v}-{n}"><b dir="ltr">{v}</b> {KIND[v]}</button>' for v in KIND) + '</div></section>\n'
allof = ''.join(f'<button data-all="{v}"><b dir="ltr">{v}</b> {KIND[v]}</button>' for v in KIND)
Path(sys.argv[3]).write_text(f'''<!doctype html>
<html lang="he" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Hebrew voice: A, B or C?</title>
<style>:root {{ color-scheme: light dark; --bg: #fbfaf6; --fg: #1f1f1b; --card: #fff; --line: #d9d7ce; --accent: #2f6fd6; }} @media (prefers-color-scheme: dark) {{ :root {{ --bg: #14181f; --fg: #eceae3; --card: #1e242d; --line: #3a424e; --accent: #7fb0ff; }} }}
body {{ margin: 0 auto; max-width: 620px; padding: 1rem; background: var(--bg); color: var(--fg); font: 1.1rem/1.5 system-ui, sans-serif; }} h1 {{ font-size: 1.4rem; }} section {{ border-top: 1px solid var(--line); padding: .4rem 0 .9rem; }} p {{ margin: .4rem 0; }}
div {{ display: grid; grid-template-columns: repeat(3, 1fr); gap: .5rem; }} button {{ font: inherit; font-size: .95rem; min-height: 52px; border: 1px solid var(--line); border-radius: 10px; background: var(--card); color: var(--fg); }} button.on {{ background: var(--accent); border-color: var(--accent); color: var(--bg); }} button:focus-visible {{ outline: 3px solid var(--accent); outline-offset: 2px; }}</style></head>
<body><h1>איזה קול נשמע נכון?</h1><p>אותם משפטים, שלוש דרכי כתיבה. לחצו כדי להשמיע.</p><section><p>הכול ברצף:</p><div>{allof}</div></section>
{rows}<script>
const S = {json.dumps(sound)}, a = new Audio(), url = {{}}; let run = 0;
const src = k => url[k] ||= URL.createObjectURL(new Blob([Uint8Array.from(atob(S[k]), c => c.charCodeAt(0))], {{ type: 'audio/mpeg' }}));
const one = k => new Promise(r => {{ a.onended = r; a.onerror = r; a.src = src(k); a.play().catch(r); }});
document.onclick = async e => {{ const b = e.target.closest('button'); if (!b) return; const mine = ++run, was = b.className; a.pause(); document.querySelectorAll('.on').forEach(x => {{ x.className = ''; }}); if (was) return; b.className = 'on';
  for (const k of b.dataset.k ? [b.dataset.k] : Object.keys(S).filter(k => k[0] === b.dataset.all).sort()) {{ await one(k); if (mine !== run) return; await new Promise(r => setTimeout(r, 500)); if (mine !== run) return; }} b.className = ''; }};
</script></body></html>
''', encoding='utf-8')
