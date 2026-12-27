"""The gate: a small machine without a graphics card, the only one with an address on the internet.

It asks for the secret in the header X-Cloud-Hw-Key and passes only a good order on to server.py. Without it everybody who finds the
address, robots too, would start the machine with the card, which costs money. GPU_URL: the address of server.py; GATE_KEY: the secret.
"""
import hmac
import http.client
import os
import urllib.parse
import urllib.request
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

KEY = os.environ["GATE_KEY"].strip().encode()
GPU = urllib.parse.urlsplit(os.environ["GPU_URL"])
if len(KEY) < 32:
    raise SystemExit("GATE_KEY is too short")


def pass_for(url):
    """Google's proof that it is the gate that asks (only for the https address of Cloud Run)."""
    ask = urllib.request.Request("http://metadata.google.internal/computeMetadata/v1/instance/service-accounts/default/identity?audience="
                                 + urllib.parse.quote(url, safe=""), headers={"Metadata-Flavor": "Google"})
    with urllib.request.urlopen(ask, timeout=10) as r:
        return r.read().decode()


class Gate(BaseHTTPRequestHandler):
    def say(self, code, words):
        body = (words + "\n").encode()
        self.send_response(code)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def good(self):
        return hmac.compare_digest(self.headers.get("X-Cloud-Hw-Key", "").encode(), KEY)

    def do_GET(self):                      # is the gate there, and the secret right? Doesn't start the card
        self.say(200, "the gate is open") if self.good() else self.say(403, "no")

    def do_POST(self):
        if not self.good():
            return self.say(403, "no")
        size = self.headers.get("Content-Length", "")
        if self.path != "/draw" or not size.isdigit() or int(size) > 200_000:
            return self.say(400, "POST /draw, with an order")
        body, answered = self.rfile.read(int(size)), False
        kind = http.client.HTTPSConnection if GPU.scheme == "https" else http.client.HTTPConnection
        there = kind(GPU.netloc, timeout=600)
        try:
            head = {"Content-Type": "application/json"}
            if GPU.scheme == "https":
                head["Authorization"] = "Bearer " + pass_for(GPU.geturl())
            there.request("POST", "/draw", body, head)
            r = there.getresponse()
            self.send_response(r.status)
            answered = True
            self.end_headers()             # HTTP/1.0: the answer ends when the line closes
            while data := r.read1(65536):
                self.wfile.write(data)
        except (OSError, http.client.HTTPException) as e:
            print("cut:", type(e).__name__, e, flush=True)
            if not answered:
                self.say(502, "the machine with the card doesn't answer")
        finally:
            there.close()


if __name__ == "__main__":
    ThreadingHTTPServer(("", int(os.environ.get("PORT", "8080"))), Gate).serve_forever()
