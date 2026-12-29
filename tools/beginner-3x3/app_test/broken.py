"""Copies of the 3x3 app that are broken on purpose: does a test still catch the fault? (#157, #83)

python3 tools/beginner-3x3/app_test/broken.py DIR        makes DIR/<name> for each fault and serves them; it prints the addresses, and removes the copies when it is stopped
Then:  node test/comments.cjs 157 ADDRESS      must say OPEN       (sentences, jump, unseen)
       node test/fast.cjs - ADDRESS            must say WRONG      (waits, slow)"""
import functools, http.server, os, shutil, sys  # noqa: E401
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
FAULTS = {      # name: (what is wrong then, the text in src/app.js, what stands there instead)
    "sentences": ("Next: the sentences are still said", "if (leaving) return true; if (rush)", "if (rush)"),
    "jump": ("Next jumps over the turns", "if (!busy || leaving || turned", "if (true || turned"),
    "unseen": ("Next: the turns are too quick to be seen", "drawing.play(cube, [a.move], drawn)", "drawing.play(cube, [a.move], drawn, leaving ? 1000 : 1)"),
    "waits": (">> waits as long as without it", "t < ms && !rush && !leaving", "t < ms && !leaving"),
    "slow": (">> turns at the normal speed", "rush ? PACE.fast : tempo()", "tempo()"),
}


class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass


if __name__ == "__main__":
    out = os.path.abspath(sys.argv[1])
    try:
        for name, (_, old, new) in FAULTS.items():
            for d in ("apps/beginner-3x3", "apps/shared", "guides/beginner-3x3", "guides/assets"):
                shutil.copytree(f"{ROOT}/{d}", f"{out}/{name}/{d}", ignore=shutil.ignore_patterns("test", "build"))
            f = f"{out}/{name}/apps/beginner-3x3/src/app.js"
            text = open(f).read()
            assert text.count(old) == 1, f"{name}: app.js has changed, repair FAULTS"
            open(f, "w").write(text.replace(old, new))
        server = http.server.ThreadingHTTPServer(("localhost", 0), functools.partial(Quiet, directory=out))
        for name, (what, *_) in FAULTS.items():
            print(f"http://localhost:{server.server_port}/{name}/apps/beginner-3x3/   {what}", flush=True)
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    finally:
        for name in FAULTS:
            shutil.rmtree(f"{out}/{name}", ignore_errors=True)
