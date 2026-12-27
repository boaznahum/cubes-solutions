"""Films the Skewb app in a real WebKit (Safari's engine, its Linux edition), at iPhone size, as a reader sees the screen. By default the files of the private page (build/preview.py).
    apt-get install gir1.2-webkit2-4.1 python3-gi python3-gi-cairo xvfb
    WEBKIT_DISABLE_SANDBOX_THIS_IS_DANGEROUS=1 xvfb-run -a -s "-screen 0 800x900x24" /usr/bin/python3.12 tools/skewb/webkit-film.py OUTDIR [--tap SECONDS] [--seconds 20] [--ready 5: this one of the list; 0: a scramble]
--tap: Next is tapped every so many seconds; without it: Next is tapped only when the page waits for the reader (the button Repeat is there).
OUTDIR gets shot-00001.png ... and times.json: [second, page, turning]; turning: the pictures that the app has drawn in the middle of a turn so far. At the end: how many turns there were, how many were seen."""
import functools, http.server, json, os, subprocess, sys, tempfile, threading, time  # noqa: E401
import gi
gi.require_version("Gtk", "3.0"); gi.require_version("WebKit2", "4.1")  # noqa: E702
from gi.repository import GLib, Gtk, WebKit2  # noqa: E402
ROOT, OUT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../..")), os.path.abspath(sys.argv[1])


def option(name, d):
    return float(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else d


TAP, SECONDS, READY = option("--tap", 0), option("--seconds", 20), int(option("--ready", 5))
os.makedirs(OUT, exist_ok=True)
page = tempfile.mkdtemp()
subprocess.run([sys.executable, os.path.join(ROOT, "apps/skewb/build/preview.py"), page], check=True, stdout=subprocess.DEVNULL)


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=page))
threading.Thread(target=server.serve_forever, daemon=True).start()
WATCH = """(() => { window.errors = []; addEventListener('error', e => errors.push(e.message)); addEventListener('unhandledrejection', e => errors.push(String(e.reason))); window.turning = 0;
  window.turns = []; window.note = (move, f) => { turning++; const t = turns[turns.length - 1]; if (t && t.over && t.move === move && f === 1) return; if (!t || t.over || t.move !== move) turns.push({ move, n: 1, f, at: (performance.now() - window.zero) / 1000 }); else { t.n++; t.f = f; } if (f === 1) turns[turns.length - 1].over = true; }; })();"""
START = """await new Promise(r => setTimeout(r, 800)); const { Drawing } = await import(new URL('src/draw.js', location.href).href), show = Drawing.prototype.show;
Drawing.prototype.show = function (c, m, t) { if (t && this.el.id === 'cube') note(JSON.stringify(t.move), t.f); return show.call(this, c, m, t); };
if (%d < 0) { document.getElementById('scramble').click(); await new Promise(r => setTimeout(r, 300)); document.getElementById('mixGo').click(); } else { document.getElementById('choose').click(); for (let i = 0; i < 100 && !document.querySelector('#list button'); i++) await new Promise(r => setTimeout(r, 50)); document.querySelectorAll('#list button')[%d].click(); } window.zero = performance.now();
const next = () => { const n = document.getElementById('next'); if (!n.disabled) { n.click(); window.taps = (window.taps || 0) + 1; } }; window.taps = 0; if (%s) next();
if (%s) setInterval(next, %s * 1000); else setInterval(() => { if (document.getElementById('next').classList.contains('calls')) next(); }, 400); return 'started';""" % (READY - 1, READY - 1, json.dumps(TAP > 0), json.dumps(TAP > 0), TAP or 1)
manager = WebKit2.UserContentManager()
manager.add_script(WebKit2.UserScript.new(WATCH, WebKit2.UserContentInjectedFrames.ALL_FRAMES, WebKit2.UserScriptInjectionTime.START, None, None))
view, window = WebKit2.WebView.new_with_user_content_manager(manager), Gtk.OffscreenWindow()
view.get_settings().set_enable_webgl(True); window.set_default_size(390, 760); window.add(view); window.show_all()  # noqa: E702
begun, shots = [0], []


def shot(v=None, r=None):
    if r is not None:
        s = v.get_snapshot_finish(r); shots.append(time.time() - begun[0]); s.write_to_png(f"{OUT}/shot-{len(shots):05d}.png")  # noqa: E702
    if time.time() - begun[0] < SECONDS:
        view.get_snapshot(WebKit2.SnapshotRegion.VISIBLE, WebKit2.SnapshotOptions.NONE, None, shot)
    else:
        view.call_async_javascript_function("return JSON.stringify({ turns, taps: window.taps, errors, at: JSON.parse(localStorage.getItem('skewb')).at, title: document.getElementById('title').textContent });", -1, None, None, None, None, end)


def end(v, r):
    x = json.loads(v.call_async_javascript_function_finish(r).to_string())
    json.dump({"times": shots, **x}, open(f"{OUT}/times.json", "w"))
    print(f"WebKit, {'a tap every %s s' % TAP if TAP else 'Next only when the page waits'}: {len(shots)} shots in {SECONDS:.0f} s, {x['taps']} taps, page {x['at']} \"{x['title'].strip()}\"; turns begun {len(x['turns'])}, to their end {sum(1 for t in x['turns'] if t.get('over'))}; "
          f"first turn after {x['turns'][0]['at'] if x['turns'] else 0:.1f} s; pictures for each: {', '.join(str(t['n']) for t in x['turns'])}; errors: {x['errors'] or 'none'}")
    Gtk.main_quit()


def started(v, r):
    v.call_async_javascript_function_finish(r); begun[0] = time.time(); shot()  # noqa: E702


view.connect("load-changed", lambda v, e: v.call_async_javascript_function(START, -1, None, None, None, None, started) if e == WebKit2.LoadEvent.FINISHED else None)
view.load_uri(f"http://127.0.0.1:{server.server_port}/")
GLib.timeout_add_seconds(int(SECONDS) + 60, Gtk.main_quit)
Gtk.main()
