"""Turns in a real WebKit (the engine of Safari, here its Linux edition, without a graphics chip): does the app open there, and how many pictures does each turn have?
    apt-get install gir1.2-webkit2-4.1 python3-gi xvfb
    xvfb-run -a /usr/bin/python3.12 tools/skewb/turn-webkit.py [skewb|beginner-3x3] [--noshadow] [--picture OUT.png]"""
import functools, http.server, json, os, sys, threading  # noqa: E401
import gi
gi.require_version("Gtk", "3.0"); gi.require_version("WebKit2", "4.1")  # noqa: E702
from gi.repository import GLib, Gtk, WebKit2  # noqa: E402
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
APP = "beginner-3x3" if "beginner-3x3" in sys.argv else "skewb"
OUT = sys.argv[sys.argv.index("--picture") + 1] if "--picture" in sys.argv else None
MOVES = ["R'", "L", "y", "y2", "side"] if APP == "skewb" else ["R", "U", "y"]


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=server.serve_forever, daemon=True).start()
JS = """
const load = f => import(new URL('src/' + f, location.href).href), { Drawing } = await load('draw.js'), { Cube, SOLVED } = await load('cube.js');
if (%s) { const g = CanvasRenderingContext2D.prototype; Object.defineProperty(g, 'shadowColor', { set() {}, get() { return '#0000'; } }); }
const c = document.createElement('canvas'); c.style.cssText = 'position:fixed;left:0;top:0;width:350px;z-index:9;background:#fbfaf6'; document.body.append(c);
Object.defineProperty(window, 'devicePixelRatio', { get: () => 3 });
const d = new Drawing(c), cube = new Cube(SOLVED), out = [], look = d.show.bind(d); d.show(cube); let n = 0, t = 0;
d.show = (...x) => { const s = performance.now(); look(...x); c.getContext('2d').getImageData(5, 5, 1, 1); if (x[2]) { n++; t += performance.now() - s; } };
for (const m of %s) { n = t = 0; await d.play(cube, [m]); out.push(`${m}: ${n} pictures, ${(t / n).toFixed(0)} ms each`); }
return navigator.userAgent.match(/Version.*/) + ' | ' + c.width + ' px | ' + out.join('; ');
""" % (json.dumps("--noshadow" in sys.argv), json.dumps(MOVES))
view, window = WebKit2.WebView(), Gtk.OffscreenWindow()
view.get_settings().set_enable_webgl(True)
window.set_default_size(390, 760); window.add(view); window.show_all()  # noqa: E702


def done(v, r):
    try:
        print(APP + (", no shadow" if "--noshadow" in sys.argv else "") + ":", v.call_async_javascript_function_finish(r).to_string())
    except GLib.Error as e:
        print("ERROR", e.message)
    if OUT:
        window.get_pixbuf().savev(OUT, "png", [], [])
    Gtk.main_quit()


def loaded(v, event):
    if event == WebKit2.LoadEvent.FINISHED:
        GLib.timeout_add(2500, lambda: v.call_async_javascript_function(JS, -1, None, None, None, None, done) and False)


view.connect("load-changed", loaded)
view.load_uri(f"http://127.0.0.1:{server.server_port}/apps/{APP}/")
GLib.timeout_add_seconds(100, Gtk.main_quit)
Gtk.main()
