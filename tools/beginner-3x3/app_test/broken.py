"""The 3x3 app of this checkout, broken on purpose: does a test still catch the fault? (#157, #83)

python3 tools/beginner-3x3/app_test/broken.py        serves the app once for each fault and prints the addresses, until it is stopped; it writes no files
Then:  node test/comments.cjs 157 ADDRESS      must say OPEN       (sentences, jump, unseen)
       node test/fast.cjs - ADDRESS            must say WRONG      (waits, slow)"""
import http.server, os  # noqa: E401
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
APP = "apps/beginner-3x3"
FAULTS = {      # name: (what is wrong then, the text in src/app.js, what stands there instead)
    "sentences": ("Next: the sentences are still said", "if (leaving) return true; if (rush)", "if (rush)"),
    "jump": ("Next jumps over the turns", "if (!busy || leaving || turned", "if (true || turned"),
    "unseen": ("Next: the turns are too quick to be seen", "drawing.play(cube, [a.move], drawn)", "drawing.play(cube, [a.move], drawn, leaving ? 1000 : 1)"),
    "waits": (">> waits as long as without it", "t < ms && !rush && !leaving", "t < ms && !leaving"),
    "slow": (">> turns at the normal speed", "rush ? PACE.fast : tempo()", "tempo()"),
}


class Broken(http.server.SimpleHTTPRequestHandler):
    """/<fault>/<path>: the file of this checkout, app.js with that fault"""

    def __init__(self, *a):
        super().__init__(*a, directory=ROOT)

    def do_GET(self):
        _, fault, path = (self.path.split("?")[0] + "//").split("/", 2)
        if fault not in FAULTS:
            return self.send_error(404)
        if path.strip("/") != f"{APP}/src/app.js":
            self.path = self.path[len(fault) + 1:]
            return super().do_GET()
        body = broken(fault).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/javascript")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *a):
        pass


def broken(fault):
    _, old, new = FAULTS[fault]
    text = open(f"{ROOT}/{APP}/src/app.js").read()
    assert text.count(old) == 1, f"{fault}: app.js has changed, repair FAULTS"
    return text.replace(old, new)


if __name__ == "__main__":
    server = http.server.ThreadingHTTPServer(("localhost", 0), Broken)
    for name, (what, *_) in FAULTS.items():
        broken(name)
        print(f"http://localhost:{server.server_port}/{name}/{APP}/   {what}", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
